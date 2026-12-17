"""Canonical Studio dispatcher, shared by command line and loopback editor."""
import hashlib
import json
import re
import subprocess
import time

from scripts import wi_revision as revision
from .patterns import optimize
from .structured import rewrite_comments, math_review

ACTIONS = ("revise", "paraphrase", "restructure", "voice", "expand", "compare",
           "comments", "math", "evaluate", "optimize")
FIELDS = {"action", "text", "sample", "compare", "words", "register", "level", "locks", "consent"}
FACT = re.compile(r'\d+(?:[.,:/-]\d+)*%?|\[[^\]\n]+\]|"[^"\n]+"|“[^”\n]+”|https?://\S+')
NEGATION = re.compile(r"\b(?:never|not|no|cannot|without|neither|none)\b|n['’]t\b", re.I)


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def reorder(text):
    """Stable ordering for labelled prose. Move whole paragraphs only."""
    sections = re.split(r'(\r?\n[ \t]*\r?\n(?:[ \t]*\r?\n)*)', text)
    if len(sections) < 3 or any(not p.strip() for p in sections[::2]):
        raise ValueError("Supply at least two paragraphs separated by blank lines.")
    if re.search(r'(?m)^\s*(?:```|~~~|#|[-*+] |\d+[.)] )', text):
        raise ValueError("Use plain paragraphs without lists, fences or Markdown headings.")
    groups = (
        ("decision", r"decision|recommend(?:ation)?|we recommend|i recommend|proposal|summary|purpose"),
        ("context", r"context|background|problem|challenge|history"),
        ("evidence", r"evidence|findings|results|data|research|for example|because"),
        ("qualification", r"risks?|limitations?|however|caveat|exception"),
        ("next step", r"next steps?|action|deadline|please|in conclusion|finally|conclusion"))
    def rank(p):
        return next((i for i, (_, r) in enumerate(groups)
                     if re.match(r"(?:" + r + r")\b", p.strip(), re.I)), 2)
    order = sorted(range(len(sections[::2])), key=lambda i: rank(sections[2*i]))
    ordered = sections[:]
    ordered[::2] = [sections[2*i] for i in order]
    return dict(draft=''.join(ordered), paragraph_order=[i+1 for i in order],
                strategy="Decision, context, supporting material, qualifications, action. "
                         "Unclassified paragraphs stay with supporting material.")


class Declined(ValueError):
    """The writer refused one request. Another wording may be accepted."""


OUTAGE_PAUSES = (2, 5)
_running = set()


def stop_writers():
    """End any writer still working. An orphan can block the model for other programs."""
    for process in list(_running):
        process.kill()


def run_writer(program, prompt):
    process = subprocess.Popen([program], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                               stderr=subprocess.DEVNULL)
    _running.add(process)
    try:
        output, _ = process.communicate(prompt.encode(), timeout=75)
        return process.returncode, output
    finally:
        if process.poll() is None:
            process.kill()
            process.communicate()
        _running.discard(process)


def invoke(program, prompt):
    for pause in OUTAGE_PAUSES + (None,):
        try:
            code, output = run_writer(program, prompt)
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise ValueError("Local writer unavailable or timed out.") from exc
        if code != 4 or pause is None:
            break
        # The model service failed before judging the request. Give it a moment.
        time.sleep(pause)
    if code == 4:
        raise ValueError("The local model service is not responding. Wait a minute and try again, "
                         "or restart the computer if it continues.")
    if code or len(output) > 64000:
        raise Declined("Local writer declined, failed or returned too much text.")
    return output.decode().strip()


def fit_length(draft, target, locks):
    """Meet small count gaps with whole edits, never arbitrary truncation."""
    length = len(revision.WORD.findall(draft))
    if length == target:
        return draft
    mask, _ = revision.protection(draft, locks)
    edits = list(revision.candidates(draft, mask, "strong",
                                     "formal" if length < target else "spoken"))
    if length < target:
        # Only expand contractions, never manufacture extra details for length.
        edits = [e for e in edits if e["category"] == "expansion"]
    edits = [e for e in edits if e["delta"] * (target-length) > 0]
    chosen = revision.select(edits, length, target, target)
    if chosen is None:
        return None
    for edit in sorted(chosen, key=lambda e: e["start"], reverse=True):
        draft = draft[:edit["start"]] + edit["replacement"] + draft[edit["end"]:]
    return draft


# Expansions must stay close to the supplied vocabulary. A functional word
# can still change meaning, so any output remains a proposal for review.
FUNCTION = frozenset("""
a an the this these that those its their his her your our
is are was were be being been do does did have has had
and or as of on at to in for by with from they it
which where when what who whom also each every one another
purpose place time order part between through into more about
""".split())


def unfamiliar(source, candidate):
    def content(text):
        return {re.sub(r"(?<=\w\w\w)(?:ing|ed|es|s)$", "", w) for w in
                revision.WORD.findall(text.casefold()) if w not in FUNCTION}
    return content(candidate) - content(source)


def combine_sentences(source, alternatives, target, locks):
    """Choose one version per sentence when sentence boundaries align."""
    def split(value):
        return re.split(r"(?<=[.!?]) +(?=[A-Z])", value.strip())
    if "\n" in source or len(split(source)) > 24:
        return None
    original = split(source)
    aligned = [split(a) for a in alternatives if len(split(a)) == len(original)]
    paths = {0: []}
    for i, sentence in enumerate(original):
        options = [v[i] for v in aligned] + [sentence]
        following = {}
        for option in options:
            if unfamiliar(sentence, option):
                continue
            if FACT.findall(option) != FACT.findall(sentence):
                continue
            if any(option.count(p) != sentence.count(p) for p in locks):
                continue
            if len(NEGATION.findall(option)) != len(NEGATION.findall(sentence)):
                continue
            count = len(revision.WORD.findall(option))
            for total, path in paths.items():
                if total + count <= target:
                    following.setdefault(total + count, path + [option])
        paths = following
    return ' '.join(paths[target]) if target in paths else None


def sentence_options(write, source, target, locks):
    """Use bounded sentence alternatives for short prose after a whole-draft miss."""
    parts = re.split(r"(?<=[.!?]) +(?=[A-Z])", source.strip())
    if len(parts) > 4 or "\n" in source or target > 180:
        return []
    original_count = len(revision.WORD.findall(source))
    alternatives = []
    for sentence in parts:
        n = round(target * len(revision.WORD.findall(sentence)) / original_count)
        prompt = ("Write six different longer versions of one sentence. Reuse its own nouns and verbs. One complete sentence per line. "
                  "No headings. Preserve the precise event, people, place, purpose and time. "
                  "Expand grammatical relationships. Avoid adding any new objects, causes, opinions, "
                  "events or descriptions. Aim for %d to %d words per version.\nSentence: " %
                  (max(2, n-2), int(n*1.8)+2)) + sentence
        rows = []
        try:
            reply = write(prompt)
        except Declined:
            reply = ""
        for line in reply.splitlines():
            line = re.sub(r"^(?:[-*]|[0-9]+[.)]) +", "", line.strip())
            if not line.endswith(('.', '!', '?')) or len(line) > 2000:
                continue
            if re.search(r"[.!?] +[A-Z]", line):
                continue
            rows.append(line)
        alternatives.append(rows[:8])
    return [' '.join(rows[i] if i < len(rows) else parts[j] for j, rows in enumerate(alternatives))
            for i in range(max(map(len, alternatives), default=0))]


def grounded_expansion(text, target, locks):
    """Expand purpose clauses into independent statements without new evidence."""
    mask, _ = revision.protection(text, locks)
    # Require an affirmative action with an explicit purpose, never a modal,
    # plan, question or report of someone else's intention.
    pattern = re.compile(
        r"(?m)(?:^|(?<=[.!?] ))([A-Z][a-zA-Z]+(?: [a-zA-Z]+){0,3}?) "
        r"(meet|meets|met|gather|gathered|travel|traveled|travelled|came|come|went|arrived|returned)"
        r"((?: [a-zA-Z]+){0,8}?) to ([a-z]+(?: [a-zA-Z]+){1,14})\.")
    paths = {0: []}
    gap = target - len(revision.WORD.findall(text))
    for match in pattern.finditer(text):
        if any(mask[match.start():match.end()]) or NEGATION.search(match[0]):
            continue
        if re.search(r"\b(?:if|may|might|could|would|should|must|will|can|to|unless|only)\b",
                     match[1] + match[3], re.I):
            continue
        lead = match[1] + " " + match[2] + match[3]
        past = match[2] in ("met", "gathered", "traveled", "travelled", "came", "went", "arrived", "returned")
        purpose = match[4] + "."
        verb = "was" if past else "is"
        options = [lead + ". The purpose " + verb + " to " + purpose,
                   lead + " in order to " + purpose]
        if match[2] in ("meet", "meets", "met"):
            options.insert(0, lead + ". The purpose of the meeting " + verb + " to " + purpose)
        fresh = dict(paths)
        for option in options:
            extra = len(revision.WORD.findall(option)) - len(revision.WORD.findall(match[0]))
            for n, edits in paths.items():
                if n + extra <= gap:
                    fresh.setdefault(n + extra, edits + [(match.start(), match.end(), option)])
        paths = fresh
        if gap in paths:
            break
    draft = text
    for start, end, replacement in reversed(paths.get(gap, [])):
        draft = draft[:start] + replacement + draft[end:]
    if draft == text:
        draft = fit_length(text, target, locks)
    if draft and len(revision.WORD.findall(draft)) == target:
        return draft
    return None


UNVERIFIED = ("Generated text can introduce unsupported details. "
              "Verify all new terms, claims and obligations.")


def new_terms(source, draft):
    return sorted(set(revision.WORD.findall(draft.casefold())) -
                  set(revision.WORD.findall(source.casefold())))[:60]


def cadence(mean_words, spread, contractions, word_length):
    return " Aim for sentences averaging %.1f words with %s length variation. %s Prefer %s words." % (
        mean_words, "high" if spread > 5 else "low",
        "Use natural contractions." if contractions else "Avoid contractions.",
        "short" if word_length < 5 else "precise, formal")


# Each pass asks for a different structure so the scorer has real alternatives.
PASSES = ("Vary how sentences open.",
          "Mix short sentences with longer ones. Change the order of clauses.",
          "Prefer plain verbs and direct statements. Join or split sentences where it reads better.")


def rewrites(program, text, locks, style):
    """Independent whole-draft rewrites that passed every check, plus refusals."""
    accepted, refused = [], []
    for direction in PASSES:
        try:
            draft = generate(program, "paraphrase", text, "", None, locks, None,
                             cadence(**style) + " " + direction)["draft"]
        except ValueError as error:
            refused.append(str(error))
            continue
        if draft not in accepted:
            accepted.append(draft)
    return accepted, refused


def generate(program, action, text, sample, words, locks, consent, guidance=""):
    if action == "voice" and (consent is not True or len(revision.WORD.findall(sample)) < 30):
        raise ValueError("Provide 30 or more words and confirm permission to use the sample.")
    if len(text) > 6500 or len(sample) > 3000:
        raise ValueError("Use at most 6500 manuscript and 3000 sample characters per model run.")
    if re.search(r'[`$<>]|(?m:^\s*~~~)', text):
        raise ValueError("Remove code, markup and formulas before model editing.")
    instructions = {
        "paraphrase": "Rewrite the whole text the way a careful person would say it, in plain everyday words. Rebuild sentence structure and reasoning flow. "
                      "Keep all facts, attribution and uncertainty. Do not summarize.",
        "expand": "Develop the existing ideas by spelling out relationships already implied. "
                  "Keep all facts, avoid new examples or numbers. Do not add filler.",
        "voice": "Rewrite the manuscript using these style measurements. Follow its cadence, "
                 "punctuation and register. Never mention the measurements."}
    count = len(revision.WORD.findall(text))
    if action == "expand" and not words:
        raise ValueError("Expansion requires an exact word count.")
    target = None
    if words:
        if not re.fullmatch(r"[1-9][0-9]{0,3}", words) or int(words) > 1000:
            raise ValueError("Choose an exact target of 1 to 1000 words.")
        target = int(words)
        if action == "expand" and target <= count:
            raise ValueError("Expansion needs a higher target than the original count.")
    if action == "expand":
        grounded = grounded_expansion(text, target, locks)
        if grounded:
            return dict(draft=grounded, origin="source_rules", model_calls=0,
                        review="Review the expanded phrasing against the original purpose.")
    if not program:
        raise ValueError("No rule-based proposal available. Enable a local writer with --apple or --writer PATH.")
    task = instructions[action] + guidance + " Return plain prose only. No headings or introduction."
    if target:
        task += " Write exactly %d words." % target
    material = {"draft": text, "keep_verbatim": list(locks) + FACT.findall(text)}
    if action == "voice":
        style = revision.profile(sample)
        task += cadence(style["mean_words"], style["spread"], style["contractions"],
                        sum(map(len, revision.WORD.findall(sample))) / style["words"])
    if len(json.dumps(material, ensure_ascii=False)) > 11000:
        raise ValueError("Too much protected text. Work on a smaller section.")
    reason = "No valid candidate"
    calls = 0
    def write(prompt):
        nonlocal calls
        calls += 1
        return invoke(program, prompt)

    variants = []
    if action == "expand":
        task += " Use only the original content words and connecting words. Keep the same number of sentences in the same order. Develop each sentence separately."
    for attempt in range(1, 5):
        prompt = task + "\n" + json.dumps(material, ensure_ascii=False)
        try:
            draft = write(prompt)
        except Declined as error:
            reason = str(error)
            continue
        if draft == text.strip() or not revision.WORD.search(draft):
            reason = "The model returned no revision."
        elif FACT.findall(text) != FACT.findall(draft) or any(
                draft.count(p) != text.count(p) for p in locks):
            reason = "The model changed a protected phrase, number, URL, quote or citation."
        elif len(NEGATION.findall(text)) != len(NEGATION.findall(draft)):
            reason = "The model changed negation."
        elif action != "expand" and not target and not 0.6 * count - 3 <= len(revision.WORD.findall(draft)) <= 1.4 * count + 3:
            reason = "The model added or dropped material (%d words became %d)." % (
                count, len(revision.WORD.findall(draft)))
        elif action == "voice" and len(sample.split()) > 7 and sample.strip() in draft:
            reason = "The model repeated the sample."
        else:
            if target and (len(revision.WORD.findall(draft)) != target or
                           (action == "expand" and unfamiliar(text, draft))):
                measured = len(revision.WORD.findall(draft))
                variants.append(draft)
                adjusted = fit_length(draft, target, locks)
                if action == "expand" and (not adjusted or unfamiliar(text, adjusted)):
                    if attempt == 1:
                        variants.extend(sentence_options(write, text, target, locks))
                    adjusted = combine_sentences(text, variants, target, locks)
                if (adjusted and FACT.findall(adjusted) == FACT.findall(text)
                        and len(NEGATION.findall(adjusted)) == len(NEGATION.findall(text))):
                    draft = adjusted
                if action == "expand" and unfamiliar(text, draft):
                    reason = "Expansion introduced unverified vocabulary. Use only the source words and grammatical connectors."
                    task = instructions[action] + " " + reason + " Write exactly %d words." % target
                    continue
                if len(revision.WORD.findall(draft)) != target:
                    reason = "Previous result had %d words. Return exactly %d." % (measured, target)
                    # Vary the requested lengths by sentence instead of repeating a failed prompt.
                    units = re.split(r"(?<=[.!?]) +(?=[A-Z])", text.strip())
                    base, extra = divmod(target, len(units))
                    sizes = [base + int(j < extra) for j in range(len(units))]
                    if len(sizes) > 1 and min(sizes) > 5:
                        shift = (1 if attempt % 2 else -1) * attempt
                        sizes[0] += shift
                        sizes[-1] -= shift
                    task = instructions[action] + " Return only the prose. " + reason
                    task += " Keep each sentence in order. Target words per sentence: " + str(sizes)
                    if measured < target:
                        task += ". Unpack the purpose and context in longer complete sentences."
                    else:
                        task += ". Use shorter wording."
                    continue
            return dict(draft=draft, attempts=attempt, model_calls=calls, origin="local_model", release_authorized=False,
                        new_terms=new_terms(text, draft), review=UNVERIFIED)
        task += "\n" + reason + " Try a different phrasing."
    raise ValueError("No acceptable proposal after four local attempts. " + reason)


class Engine:
    def __init__(self, writer=None, model=None, library=None):
        self.writer, self.model, self.library = writer, model, library

    def run(self, request):
        if not isinstance(request, dict) or set(request) - FIELDS:
            raise ValueError("Unknown request field.")
        for k, v in request.items():
            if k not in ("locks", "consent") and (not isinstance(v, str) or '\0' in v or len(v.encode()) > 256000):
                raise ValueError("Provide UTF-8 text up to 256000 bytes per field.")
        action, text = request.get("action"), request.get("text", "")
        if action not in ACTIONS or not text.strip():
            raise ValueError("Choose an action and provide a draft.")
        if action == "comments":
            return rewrite_comments(text)
        if action == "math":
            return math_review(text)
        if not revision.WORD.search(text):
            raise ValueError("The draft contains no words.")
        locks = request.get("locks", [])
        if not isinstance(locks, list) or not all(isinstance(p, str) for p in locks):
            raise ValueError("Provide a list of exact phrases.")
        if locks:
            revision.protection(text, locks)
        words = request.get("words") or None
        other = request.get("compare", "")
        if action == "compare":
            if other.strip():
                if not revision.WORD.search(other):
                    raise ValueError("No words in the comparison document.")
                return dict(status="REVIEW", overlap=revision.overlap(text, other))
            if self.library is None:
                raise ValueError("Provide a second document or open Studio with --library FOLDER.")
            return self.library.search(text)
        if action in ("evaluate", "optimize"):
            if self.model is None:
                raise ValueError("Select both reference collections at launch with --human and --machine.")
            if action == "evaluate":
                return self.model.compare(text, other)
            drafts, refused = rewrites(self.writer, text, locks, self.model.style()) if self.writer else ([], [])
            report = optimize(self.model, text, locks, words, drafts)
            report.update(rewrites_accepted=len(drafts), rewrites_refused=refused)
            if report.get("origin") == "local_model":
                report.update(new_terms=new_terms(text, report["draft"]), review=UNVERIFIED)
        elif action == "revise":
            level = request.get("level") or "standard"
            register = request.get("register") or "neutral"
            if level not in revision.LEVELS or register not in ("neutral", "formal", "spoken"):
                raise ValueError("Unknown revision setting.")
            report = revision.propose(text, level, register, words, locks)
            if request.get("sample", "").strip():
                if not revision.WORD.search(request["sample"]):
                    raise ValueError("No words in sample.")
                report["sample"] = revision.profile(request["sample"])
            if other.strip():
                report["overlap"] = revision.overlap(report["draft"], other)
        elif action == "restructure":
            report = reorder(text)
        else:
            report = generate(self.writer, action, text, request.get("sample", ""), words,
                              locks, request.get("consent"))
        draft = report["draft"]
        if any(draft.count(p) != text.count(p) for p in locks):
            raise ValueError("A protected phrase changed. Review the draft manually.")
        report.update(status="REVIEW" if draft != text else "UNCHANGED",
                      before=revision.profile(text), after=revision.profile(draft),
                      source_sha256=digest(text), draft_sha256=digest(draft))
        if action == "voice":
            report["sample"] = revision.profile(request["sample"])
        return report
