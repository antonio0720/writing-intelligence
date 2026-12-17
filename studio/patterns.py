"""Local reference collections. No online lookups or bundled training corpus."""
from collections import Counter, defaultdict
import hashlib
import math
from pathlib import Path
import re
from statistics import mean
from scripts import wi_revision as revision


def documents(root):
    """Read only direct regular text files from an explicitly selected folder."""
    if not root:
        raise ValueError("Choose a local library folder at launch with --library.")
    folder = Path(root)
    if folder.is_symlink() or not folder.is_dir():
        raise ValueError("Expected a local directory.")
    total = count = 0
    for file in sorted(folder.iterdir()):
        if file.suffix.lower() not in (".txt", ".md") or file.is_symlink() or not file.is_file():
            continue
        count += 1
        total += file.stat().st_size
        if count > 2000 or total > 12000000:
            raise ValueError("Collection exceeds 2000 files or 12 MB. Split it into smaller folders.")
        yield file.name, revision.load(file)
    if not count:
        raise ValueError("The selected folder has no readable .txt or .md files.")


def grams(text):
    tokens = revision.WORD.findall(text.casefold())
    for i in range(len(tokens) - 4):
        yield ' '.join(tokens[i:i + 5])


class Library:
    """In-memory inverted index. Retain hashes and filenames, not the corpus."""
    def __init__(self, root):
        self.postings = defaultdict(list)
        self.size = 0
        for name, doc in documents(root):
            self.size += 1
            for key in set(self.hashes(doc)):
                self.postings[key].append(name)

    @staticmethod
    def hashes(text):
        return (hashlib.blake2b(g.encode(), digest_size=16).digest() for g in grams(text))

    def search(self, text):
        keys = set(self.hashes(text))
        if not keys:
            raise ValueError("Library search requires five words or more.")
        counts = Counter()
        for key in keys:
            counts.update(self.postings.get(key, ()))
        return dict(status="REVIEW", documents_searched=self.size,
                    distinct_five_word_sequences=len(keys), matched_documents=len(counts),
                    matches=[dict(document=n, shared_sequences=c)
                             for n, c in counts.most_common(25)],
                    scope="Local collection only. Check quotation and attribution manually.")


def features(text):
    tokens = revision.WORD.findall(text.casefold())
    if len(tokens) < 20:
        raise ValueError("Pattern comparison requires at least 20 words per document.")
    n = len(tokens)
    stats = revision.profile(text)
    starters = [row.split()[0].casefold() for row in re.split(r'[.!?]+\s+|\n+', text) if row.strip()]
    return [stats["mean_words"], stats["spread"], 100 * stats["contractions"] / n,
            100 * len(set(tokens)) / n, mean(map(len, tokens)), 100 * text.count(',') / n,
            100 * text.count('?') / n, 100 * len(set(starters)) / max(len(starters), 1),
            100 * sum(w in ('i', 'we', 'you', 'me', 'our', 'my') for w in tokens) / n]


class PatternModel:
    """Signed projection between two empirical reference centers, not a probability."""
    def __init__(self, human, machine):
        groups = []
        seen = set()
        for root in (human, machine):
            rows = []
            for _, doc in documents(root):
                digest = hashlib.sha256(' '.join(doc.casefold().split()).encode()).digest()
                if digest in seen:
                    raise ValueError("Duplicate training document. Use independent examples.")
                seen.add(digest)
                rows.append(features(doc))
            if len(rows) < 3:
                raise ValueError("Choose at least three distinct documents per reference class.")
            groups.append(rows)
        self.training = seen
        self.sizes = [len(g) for g in groups]
        self.centers = [[mean(col) for col in zip(*g)] for g in groups]
        # Floors prevent tiny differences in homogeneous samples dominating.
        floors = (4, 3, 1, 6, .4, 2, 1, 8, 3)
        self.scale = [max(floor, max(col)-min(col)) for floor, col in
                      zip(floors, zip(*(groups[0] + groups[1])))]
        a, b = self.centers
        self.direction = [(y-x)/s for x, y, s in zip(a, b, self.scale)]
        self.norm = math.hypot(*self.direction)
        if self.norm < .01:
            raise ValueError("The two reference groups have indistinguishable centers.")

    def score(self, text):
        if hashlib.sha256(' '.join(text.casefold().split()).encode()).digest() in self.training:
            raise ValueError("Use a held-out document outside the training folders.")
        row = features(text)
        mid = [(a+b)/2 for a, b in zip(*self.centers)]
        z = sum((x-m)*d/s for x, m, d, s in zip(row, mid, self.direction, self.scale)) / self.norm
        return round(.5 + .5 * math.tanh(z), 6)

    def style(self):
        """Measurements of the first group, safe to hand to a writer. No source text."""
        center = self.centers[0]
        return dict(mean_words=center[0], spread=center[1], contractions=center[2],
                    word_length=center[4])

    def compare(self, text, draft):
        return dict(status="REVIEW", original_score=self.score(text),
                    candidate_score=self.score(draft), training_counts=self.sizes,
                    model="WI local pattern projection v1",
                    interpretation="Lower is nearer the first reference group on the learned axis. "
                                   "No probability of authorship or outside detector result.")


def optimize(model, text, locks, words, rewrites=()):
    """Score line edits of the source and of each rewrite. Keep the source on a tie."""
    reports = {}
    for number, base in enumerate([text, *rewrites]):
        for level in revision.LEVELS:
            for register in ("neutral", "formal", "spoken"):
                try:
                    report = revision.propose(base, level, register, words, locks)
                except ValueError as error:
                    if str(error).startswith("Word budget unreachable"):
                        continue
                    raise
                draft = report["draft"]
                if draft in reports or report["after"]["words"] < 20:
                    continue
                report = dict(report, level=level, register=register, rewrite=number,
                              origin="local_model" if number else "line_edits")
                if number:
                    # Offsets refer to the rewrite, so they cannot be replayed on the source.
                    report["edits"] = []
                reports[draft] = report
    if not reports:
        raise ValueError("No feasible variant with at least 20 words.")
    original = model.score(text)
    best = min(reports, key=lambda d: (model.score(d), reports[d]["rewrite"], len(reports[d]["edits"])))
    if model.score(best) >= original:
        if words:
            lo, hi = (int(v) for v in (words.split('-')[0], words.split('-')[-1]))
            if not lo <= len(revision.WORD.findall(text)) <= hi:
                raise ValueError("No lower-scoring candidate also met the requested count.")
        best = text
    result = reports.get(best, dict(draft=text, edits=[], before=revision.profile(text),
                                    after=revision.profile(text)))
    result.update(model.compare(text, best))
    result.update(status="UNCHANGED" if best == text else "REVIEW", variants=len(reports))
    return result
