"""Offline, review-only English line edits. All offsets refer to the original."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
from statistics import mean, pstdev
import sys

WORD = re.compile(r"\w+(?:['’\-]\w+)*")
CITATION = re.compile(r"\[[^\]\n]*\]|\([^()\n]*\b(?:19|20)\d\d\b[^()\n]*\)")
# Exclude whole structured lines. Ambiguous syntax costs a missed suggestion
# rather than a change inside a quotation, formula, link or table.
STRUCTURE = re.compile(r'''["“”‘`$<>|{}\\]|(?<!\w)['’]|['’](?!\w)|https?://|\w@|\]\(|^\s*(?:#|//|\[|>|---)|^    |^\t''')
LEVELS = {
    "light": {
        "in order to": "to", "at this point in time": "now",
        "on a daily basis": "daily", "in the event that": "if",
        "for the purpose of": "for", "in the near future": "soon",
        "at all times": "always", "each and every": "each",
    },
    "standard": {
        "prior to": "before", "subsequent to": "after", "utilize": "use",
        "utilized": "used", "approximately": "about", "commence": "begin",
        "in addition to": "besides", "a large number of": "many",
        "with regard to": "about", "due to the fact that": "because",
    },
    "strong": {
        "make a decision": "decide", "provide assistance": "help",
        "conduct a review of": "review", "give consideration to": "consider",
        "has the ability to": "can", "have the ability to": "can",
        "is required to": "must", "are required to": "must",
    },
}
SPOKEN = {"we are": "we're", "you are": "you're", "they are": "they're",
          "do not": "don't", "does not": "doesn't", "did not": "didn't",
          "cannot": "can't", "will not": "won't", "is not": "isn't",
          "are not": "aren't", "we will": "we'll", "you will": "you'll"}


def load(path):
    with Path(path).open("rb") as stream:
        data = stream.read(1000001)
    if len(data) > 1000000 or b"\x00" in data:
        raise ValueError("Expected UTF-8 prose up to 1 MB")
    text = data.decode("utf-8")
    if not WORD.search(text):
        raise ValueError("No words found")
    return text


def profile(text):
    words = WORD.findall(text)
    lengths = [len(WORD.findall(s)) for s in re.split(r"[.!?]+(?:\s+|$)|\n+", text)]
    lengths = [n for n in lengths if n]
    return dict(words=len(words), sentence_units=len(lengths),
                mean_words=round(mean(lengths), 2), spread=round(pstdev(lengths), 2),
                contractions=len(re.findall(r"(?i)\w+['’](?:t|re|ll|ve|m|d)\b", text)),
                long_sentences=sum(n > 25 for n in lengths))


def overlap(text, reference):
    def index(value):
        tokens = WORD.findall(value.casefold())
        return set(tokens), set(zip(*(tokens[i:] for i in range(5))))
    a, x = index(text)
    b, y = index(reference)
    return dict(vocabulary_jaccard=round(len(a & b) / len(a | b), 4),
                shared_five_word_sequences=len(x & y), distinct_sequences=len(x),
                examples=[" ".join(t) for t in sorted(x & y)[:5]])


def protection(text, locks):
    if len(locks) > 64:
        raise ValueError("At most 64 locks")
    mask = bytearray(len(text))
    def freeze(start, end):
        mask[start:end] = b"\1" * (end - start)
    for phrase in locks:
        if not phrase.strip() or len(phrase) > 256 or phrase not in text:
            raise ValueError("Locks must match literally and contain 1 to 256 characters")
        start = text.find(phrase)
        while start >= 0:
            freeze(start, start + len(phrase))
            start = text.find(phrase, start + 1)
    citations = []
    offset = 0
    fence = None
    delimiters = set()
    for line in text.splitlines(keepends=True):
        marker = re.match(r"^\s*(`{3,}|~{3,})", line)
        if fence or marker:
            freeze(offset, offset + len(line))
            if not fence:
                fence = marker[1]
            elif re.fullmatch(r"\s*" + fence[0] + "{%d,}" % len(fence) + r"\s*", line):
                fence = None
        else:
            if delimiters or STRUCTURE.search(line):
                freeze(offset, offset + len(line))
            for family, pattern in (("double", r'["“”]'), ("single", r"(?<!\w)['‘]|['’](?!\w)"),
                                    ("math", r"\$\$"), ("inline", r"`+")):
                if len(re.findall(pattern, line)) % 2:
                    if family == "single" and family not in delimiters and not re.search(r"(?<!\w)['‘]", line):
                        continue
                    delimiters.symmetric_difference_update([family])
            for match in CITATION.finditer(line):
                span = [offset + match.start(), offset + match.end()]
                freeze(*span)
                citations.append(span)
        offset += len(line)
    return mask, citations


REASONS = {
    "light": "Trim a multiword expression.",
    "standard": "Use a more familiar expression.",
    "strong": "Shorten the verb phrase. Check agency and obligation.",
    "contraction": "Use spoken phrasing. Check emphasis.",
    "expansion": "Spell out a contraction for formal prose.",
}


def candidates(text, mask, level, register):
    rules = {}
    for key, entries in LEVELS.items():
        rules.update({a: (b, key) for a, b in entries.items()})
        if key == level:
            break
    if register == "spoken":
        rules.update({a: (b, "contraction") for a, b in SPOKEN.items()})
    if register == "formal":
        rules.update({a.replace("'", mark): (b, "expansion")
                      for b, a in SPOKEN.items() for mark in ("'", "’")})
    pattern = r"(?<![\w'’/\-])(?:" + "|".join(map(re.escape, sorted(rules, key=len, reverse=True))) + r")(?![\w'’/\-])"
    for m in re.finditer(pattern, text, re.I):
        old = m[0]
        if any(mask[m.start():m.end()]) or old.lower() not in rules:
            continue
        if old != old.lower() and old != old.capitalize():
            continue
        new, kind = rules[old.lower()]
        if old[0].isupper():
            new = new.capitalize()
        if kind == "contraction" and old.lower().split()[-1] in ("are", "will"):
            if not re.match(r"\s+\w", text[m.end():m.end() + 80]):
                continue
        yield dict(start=m.start(), end=m.end(), original=old, replacement=new,
                   category=kind, reason=REASONS[kind], delta=len(WORD.findall(new)) - len(WORD.findall(old)))


def select(edits, count, low, high):
    # Start with all shortening edits. Omitting one or adding an expansion
    # raises the count. A bitset preserves gaps in the reachable counts.
    base = count + sum(min(e["delta"], 0) for e in edits)
    preferred = count + sum(e["delta"] for e in edits)
    if low <= preferred <= high:
        return edits
    reachable = 1
    parents = {}
    for i, edit in enumerate(edits):
        step = abs(edit["delta"])
        if not step:
            continue
        fresh = (reachable << step) & ~reachable
        reachable |= fresh
        while fresh:
            bit = fresh & -fresh
            parents[bit.bit_length() - 1] = i
            fresh ^= bit
    valid = [n for n in [base] + [base + d for d in parents] if low <= n <= high]
    if not valid:
        return None
    d = min(valid, key=lambda n: abs(n - preferred)) - base
    toggle = set()
    while d:
        i = parents[d]
        toggle.add(i)
        d -= abs(edits[i]["delta"])
    return [e for i, e in enumerate(edits) if (e["delta"] <= 0) != (i in toggle)]


def configure(parser):
    parser.add_argument("draft")
    parser.add_argument("--level", choices=list(LEVELS), default="standard")
    parser.add_argument("--register", choices=["neutral", "spoken", "formal"], default="neutral")
    parser.add_argument("--lock", action="append", default=[])
    parser.add_argument("--sample", help="reference prose for cadence comparison")
    parser.add_argument("--compare", help="second text for lexical overlap")
    parser.add_argument("--words", help="exact count or inclusive MIN-MAX")
    parser.add_argument("--text", action="store_true", help="print only the proposed draft")
    parser.set_defaults(func=run)


def propose(text, level="standard", register="neutral", words=None, locks=()):
    """One proposal engine shared by the standalone CLI and Studio."""
    before = profile(text)
    low, high = 0, 2000000
    if words is not None:
        if not re.fullmatch(r"[0-9]{1,7}(-[0-9]{1,7})?", words):
            raise ValueError("Expected N or MIN-MAX")
        bounds = list(map(int, words.split("-")))
        low, high = bounds[0], bounds[-1]
        if not 0 < low <= high:
            raise ValueError("Invalid word range")
    mask, citations = protection(text, locks)
    options = list(candidates(text, mask, level, register))
    if len(options) > 10000:
        raise ValueError("More than 10000 suggestions. Review in sections.")
    edits = select(options, before["words"], low, high)
    if edits is None:
        raise ValueError("Word budget unreachable with available edits and locks")
    chunks, cursor = [], 0
    for e in edits:
        chunks.extend([text[cursor:e["start"]], e["replacement"]])
        cursor = e["end"]
    draft = "".join(chunks) + text[cursor:]
    after = profile(draft)
    if not low <= after["words"] <= high:
        raise ValueError("Final word count outside budget")
    report = dict(status="REVIEW" if edits else "UNCHANGED", draft=draft,
                  source_sha256=hashlib.sha256(text.encode()).hexdigest(),
                  draft_sha256=hashlib.sha256(draft.encode()).hexdigest(),
                  before=before, after=after, edits=edits, citation_spans=citations,
                  totals=Counter(e["category"] for e in edits))
    return report


def run(args):
    try:
        text = load(args.draft)
        report = propose(text, args.level, args.register, args.words, args.lock)
        draft = report["draft"]
        if args.sample:
            report["sample"] = profile(load(args.sample))
            if report["sample"]["sentence_units"] < 3:
                report["sample_warning"] = "Too short for a reliable cadence comparison"
        if args.compare:
            reference = load(args.compare)
            report["overlap"] = {"before": overlap(text, reference), "after": overlap(draft, reference)}
        if args.text:
            sys.stdout.buffer.write(draft.encode())
        else:
            print(json.dumps(report, indent=2))
        return 0
    except (OSError, ValueError) as error:
        print(json.dumps(dict(status="HOLD", reason=str(error))), file=sys.stderr)
        return 3
