#!/usr/bin/env python3
"""shape_stats.py — countable shape and lexicon meter for the trueprose skill.

Scores a text against the skill's shape floors/ceilings (SKILL.md, "Shape")
and scans for lexicon hits. Stdlib only; no dependencies.

Usage:
    python3 scripts/shape_stats.py FILE [--json] [--lexicon FILE]
            [--lexicon-md references/lexicon.md] [--register default]
            [--band 10-20] [--strict] [--fences-only]
            [--model claude|gpt|gemini] [--target-words N]
    python3 scripts/shape_stats.py --dir DIR [--json] [--lexicon FILE]
            [--lexicon-md references/lexicon.md] [--fences-only]

Report-only metrics live in the JSON "report" dict and print as "report:"
lines: longest_sentence, sentence_skew (third standardized moment of the
sentence word counts), and with --target-words N the target_words and
length_ratio (a deviation over 25% is noted there, never as a warning).
They never enter failures, warnings, the score, or the --strict exit code.

--model claude|gpt|gemini scans that family's filtered tell list (December
2026 snapshot, embedded below) and warns at 2 or more hits per 300 words
through a dedicated model_hits warning. It is warning-grade only: never a
hard failure, and never mixed into the style lexicon.

Checks are split into FAILURES (mechanical facts: dash budgets, curly
quotes, residue phrases, shape floors/ceilings, lexicon clusters) and
WARNINGS (judgment calls: lone lexicon hits, semicolons in working prose,
decorative formatting, long-document recurrence). Exit codes: 0 = no
failures, 1 = failures (or warnings under --strict), 2 = usage/IO error.

A composite score is also reported: 100 minus 15 per failure and 3 per
warning, floored at 0, capped at 90 when shape checks are skipped. It
summarizes the verdict for dashboards; PASS/FAIL remains the gate, and the
number is a QA indicator, not a detector.

Shape checks run on prose of 80+ words with 6+ sentences; shorter texts
report shape as "skipped" and only the mechanical checks apply. The
embedded lexicon tracks references/lexicon.md; --lexicon-md parses that
file's bullet lists directly (best effort).

Code/prose boundary (issue #1). Fenced blocks and inline code are always
skipped. When code is not fenced (Google Docs / plain-text exports), each
prose line also passes through a conservative looks_like_code()
classifier: JS/TS statement keywords at line start, JSX tag lines, HTML
entities in markup/JSX context, => / === / !==, symbol-only lines, and
balanced-brace code with no terminal sentence punctuation are treated as
code and excluded from sentence splitting, shape, punctuation, lexicon and
artifact counts. This is a heuristic, not a parser: it errs toward prose,
so terse code can slip through and oddly shaped prose can be dropped;
report misclassified lines in the note. --fences-only disables it. Explicit
markers override it: a line that is exactly <!-- prose:start --> opens a
prose region and a line that is exactly <!-- prose:end --> closes it; when
any such marker exists, lines outside prose regions are ignored entirely.
(Marker comments inside code fences or backticked inline code are not
markers, so documentation that mentions them does not arm them.)

Artifacts: zero-width, variation-selector and bidi characters are scanned
on the whole file; non-ASCII homoglyph and utm-parameter scans run on prose
only, and Unicode Box Drawing (U+2500-257F) and Block Elements
(U+2580-259F) are never counted as homoglyphs (issue #2).

Long documents (> 800 words) get a recurrence warning for each lexicon
phrase denser than 1 per 1,000 words. --dir DIR aggregates lexicon hits
across every .md/.txt file in DIR and flags a phrase as an aggregate
cluster when its aggregate density is >= 5 per 300 words or when it appears
in >= 25% of the files (at least 2 files) — the cross-document repetition
check for a series. Exit 1 if any aggregate flag fires.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

MIN_WORDS_FOR_SHAPE = 80
MIN_SENTS_FOR_SHAPE = 6
FRAG = 6  # sentences this short count as fragments
SIMILAR = 5  # consecutive sentences within this many words of each other
CV_BAND = (
    0.35,
    1.3,
)  # observed human sentence-length CV neighborhood (14-sample corpus, Dec 2026)
LONG_DOC_WORDS = 800  # recurrence warnings start above this many words
RECURRENCE_PER_1K = 1.0  # warn when a phrase exceeds this density
AGG_DENSITY_PER_300W = 5.0  # aggregate cluster threshold
AGG_FILE_SHARE = 0.25  # ... or appears in >= 25% of files
AGG_MIN_FILES = 2  # ... with at least this many files

# Zero-tolerance chat residue (SKILL.md gate: fail on any hit).
RESIDUE = [
    "i hope this helps",
    "great question",
    "you're absolutely right",
    "certainly!",
    "of course!",
    "would you like me to",
    "want me to",
    "should i continue",
    "let me know if you'd like",
    "as of my training",
    "based on my last update",
    "here's the humanized version",
    "here is an overview",
    "i've rewritten this",
    "happy to dive deeper",
]

# Style markers: judged by density, not banned outright (lexicon.md).
STYLE = [
    "delve",
    "leverage",
    "utilize",
    "robust",
    "comprehensive",
    "streamline",
    "foster",
    "facilitate",
    "pivotal",
    "multifaceted",
    "nuanced",
    "crucial",
    "garner",
    "tapestry",
    "interplay",
    "intricate",
    "intricacies",
    "showcase",
    "underscore",
    "seamless",
    "myriad",
    "plethora",
    "in the realm of",
    "in today's fast-paced",
    "it is important to note",
    "it is worth noting",
    "it's worth noting",
    "furthermore",
    "moreover",
    "it is clear that",
    "as previously mentioned",
    "in conclusion",
    "at its core",
    "the real question",
    "what really matters",
    "let's dive in",
    "let's explore",
    "here's what you need to know",
    "stands as a testament",
    "marks a pivotal moment",
    "evolving landscape",
    "setting the stage for",
    "indelible mark",
    "plays a vital role",
    "nestled in",
    "breathtaking",
    "must-visit",
    "rich heritage",
    "renowned for",
    "not just",
    "not only",
    "serves as",
    "stands as",
    "boasts",
    "landscape of",
    "testament to",
    "in order to",
    "due to the fact that",
    "game-changer",
    "unlock the",
    "elevate your",
    "embark on a journey",
    "in the ever-evolving",
    "under the hood",
]

# Per-model tell lists (filtered, December 2026 snapshot). Source data:
# Graphite "AI Tells" via etodanik/deslop (MIT) graphite_tells_lexicon.json;
# latest model per family, frames dropped, multi-word ratio >= 10,
# bare word ratio >= 15 with human_rate < 0.05: 73/92/86 terms.
MODEL_TELLS = {
    "claude": [  # claude-opus-5, 73 terms
        "a broader",
        "a familiar",
        "a genuine",
        "a genuinely",
        "a meaningful",
        "a modest",
        "a practical",
        "a shared",
        "a straightforward",
        "a substantial",
        "and genuinely",
        "any single",
        "becomes a",
        "built around",
        "comes next",
        "considerably",
        "deliberate",
        "deliberately",
        "enormously",
        "far less",
        "far more",
        "genuine",
        "genuinely",
        "in practice",
        "is exactly",
        "is genuinely",
        "is precisely",
        "is straightforward",
        "is the single",
        "it matters",
        "keeps the",
        "looking ahead",
        "matters because",
        "matters for",
        "matters more",
        "matters more than",
        "meaningfully",
        "measurable",
        "modest",
        "none of this",
        "not simply",
        "noticeably",
        "payoff",
        "practical",
        "precisely",
        "quietly",
        "rather than",
        "rather than a",
        "rather than an",
        "rather than simply",
        "rather than the",
        "reflects a",
        "remarkably",
        "result is",
        "result is a",
        "separates",
        "single most",
        "taken together",
        "that actually",
        "that combination",
        "that distinction",
        "that gap",
        "the bottom line",
        "the payoff",
        "the practical",
        "the result is",
        "the single",
        "the single most",
        "this matters",
        "together these",
        "turns a",
        "well beyond",
        "which is exactly",
    ],
    "gpt": [  # gpt-6-astra, 92 terms
        "a broader",
        "a central",
        "a clearer",
        "a familiar",
        "a meaningful",
        "a practical",
        "a shared",
        "a straightforward",
        "a stronger",
        "a useful",
        "adds another",
        "alone does",
        "alone does not",
        "arrangements",
        "beyond the",
        "broader",
        "built around",
        "can become",
        "can reduce",
        "can reveal",
        "can support",
        "central to",
        "central to the",
        "clearer",
        "connects",
        "coordinated",
        "dependable",
        "depends on",
        "distinction",
        "distinction is",
        "does not automatically",
        "does not mean",
        "does not necessarily",
        "extends beyond",
        "foundation for",
        "gives the",
        "goal is not",
        "helps explain",
        "is central",
        "is central to",
        "is not simply",
        "is straightforward",
        "it easier to",
        "lesson is",
        "manageable",
        "matters because",
        "more useful",
        "not automatically",
        "not establish",
        "not mean",
        "not merely",
        "not necessarily",
        "not need",
        "not simply",
        "not simply a",
        "practical",
        "priorities",
        "rather than",
        "rather than a",
        "rather than assuming",
        "rather than relying",
        "rather than simply",
        "recognizable",
        "relying",
        "relying on",
        "repeated",
        "requires more than",
        "result is",
        "room for",
        "starting point",
        "straightforward",
        "strongest",
        "than an",
        "than assuming",
        "than relying",
        "than relying on",
        "than simply",
        "that combination",
        "that distinction",
        "the broader",
        "the central",
        "the distinction",
        "the goal is",
        "the practical",
        "the result is",
        "the strongest",
        "together these",
        "treating",
        "unfamiliar",
        "useful when",
        "whether a",
        "without requiring",
    ],
    "gemini": [  # gemini-3-1-pro-preview, 86 terms
        "a complex",
        "a crucial",
        "a dedicated",
        "a deeply",
        "a highly",
        "a massive",
        "a profound",
        "a reliable",
        "a vital",
        "acts as",
        "and highly",
        "are highly",
        "are incredibly",
        "at the heart",
        "commonly known as",
        "comprehensive guide",
        "deeply",
        "directly into",
        "do not need",
        "ensures that",
        "ensures that the",
        "ensuring that",
        "entirely on",
        "exact same",
        "exactly how",
        "far beyond",
        "foundation of",
        "foundational",
        "fundamentally",
        "furthermore",
        "furthermore the",
        "heart of this",
        "heavily",
        "heavily on",
        "highly anticipated",
        "highly effective",
        "immense",
        "incredibly",
        "is a highly",
        "is a massive",
        "is absolutely",
        "is entirely",
        "is highly",
        "is incredibly",
        "is its",
        "is not just",
        "landscape of",
        "lies in",
        "massive",
        "much more than",
        "navigating",
        "navigating the",
        "not have to",
        "prioritizing",
        "profound",
        "proves that",
        "proving that",
        "relies",
        "relies on",
        "relying on",
        "remarkably",
        "secret to",
        "serves as a",
        "standout",
        "the absolute",
        "the broader",
        "the core",
        "the exact",
        "the exact same",
        "the foundation of",
        "the heavy",
        "the modern",
        "the secret",
        "the secret to",
        "the true",
        "the ultimate",
        "this comprehensive",
        "this comprehensive guide",
        "this specific",
        "to truly",
        "top tier",
        "transforms",
        "ultimately the",
        "understanding the",
        "whether you are",
        "you are searching",
    ],
}

MODEL_WARN_PER_300W = 2.0  # warn at >= 2 model-tell hits per 300 words
TARGET_TOLERANCE = 0.25  # report a length_ratio deviation beyond 25%

# Code/prose boundary. Fences are tick or tilde runs; inline code is one
# backtick span on a line. HTML comments are blanked (newlines kept) so
# marker line indices stay aligned with the raw file.
FENCE_OPEN = re.compile(r"^[ \t]{0,3}(`{3,}|~{3,})")
FENCE_CLOSE = re.compile(r"^[ \t]{0,3}(`{3,}|~{3,})[ \t]*$")
INLINE_CODE = re.compile(r"`[^`]*`")
HTML_COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)
# Markers must be HTML comments on their own line (outside code fences and
# not inside an inline code span, so documenting the marker never arms it).
PROSE_START = re.compile(r"^\s*<!--\s*prose:start\s*-->\s*$", re.IGNORECASE)
PROSE_END = re.compile(r"^\s*<!--\s*prose:end\s*-->\s*$", re.IGNORECASE)
HEADING = re.compile(r"^#{1,6}\s")
BULLET = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+")
SENT_SPLIT = re.compile(r"(?<=[.!?])\s+(?=[\"'(\[*]?[A-Z0-9])")
# Words, versions (v1.2), decimals (0.19), hyphenated compounds, apostrophes.
WORD = re.compile(r"[A-Za-z0-9][A-Za-z0-9'’-]*(?:\.[A-Za-z0-9]+)*")
ABBREVIATIONS = [
    "e.g.",
    "i.e.",
    "etc.",
    "vs.",
    "Dr.",
    "Mr.",
    "Mrs.",
    "Ms.",
    "Prof.",
    "cf.",
    "Jr.",
    "Sr.",
    "approx.",
    "Fig.",
    "Inc.",
    "Ltd.",
    "U.S.",
    "U.K.",
    "Ph.D.",
]
BOLD_LABEL = re.compile(r"\*\*[^*\n]{1,40}:?\*\*:?")
EMOJI = re.compile(r"[\U0001F300-\U0001FAFF\u2190-\u21FF\u2600-\u27BF]")
SENTINEL = "\x00"

# Unfenced-code heuristic (issue #1): conservative, syntax-evidenced.
ENTITY = re.compile(r"&(?:[A-Za-z][A-Za-z0-9]{1,10}|#\d{1,5}|#x[0-9A-Fa-f]{1,5});")
ENTITY_AT_END = re.compile(
    r"&(?:[A-Za-z][A-Za-z0-9]{1,10}|#\d{1,5}|#x[0-9A-Fa-f]{1,5});\s*$"
)
TAG_START = re.compile(r"^</?[A-Za-z][A-Za-z0-9._-]*(?:\s[^<>]*?)?/?>")
TAG_CLOSE_END = re.compile(r"</[A-Za-z][A-Za-z0-9._-]*\s*>\s*$")
ANY_TAG = re.compile(r"</?[A-Za-z][A-Za-z0-9._-]*(?:\s[^<>]*?)?/?>")
JS_STATEMENT = [
    # import x from '...' | import '...' | import { ... } | import * as x
    re.compile(
        r"^import\s+(?:['\"`]|type\s+[\w$*{]|\{[^}]*\}|\*\s+as\s+"
        r"|[\w$]+\s*(?:,\s*\{[^}]*\}\s*)?from\s+['\"\w$])"
    ),
    re.compile(
        r"^export\s+(?:default\b|const\b|let\b|var\b|function\b|class\b"
        r"|async\b|type\b|interface\b|enum\b|\{|\*)"
    ),
    re.compile(r"^function\s*\*?\s*[\w$]*\s*\("),
    re.compile(r"^(?:const|let|var)\s+[A-Za-z_${[][\w${}\[\],\s]*(?::[^=]+)?="),
    re.compile(
        r"^return\s*(?:;|\(|\{|\[|<|['\"`]|(?:null|true|false|this|await)\b"
        r"|[\w$]+\(|[\w$]+(?:\.\w+)+|[\w$]+;)"
    ),
    re.compile(r"^(?:if|for|while|switch|catch)\s*\("),
    re.compile(r"^class\s+[A-Z_$][\w$]*(?:\s|\{|$)"),
    re.compile(r"^interface\s+[A-Z_$][\w$]*(?:\s|\{|$)"),
    re.compile(r"^type\s+[A-Z_$][\w$]*(?:<[^>]*>)?\s*="),
    re.compile(r"^async\s+(?:function\b|\(|[\w$]+\s*=>)"),
    re.compile(r"^await\s+(?:new\b|[\w$]+\s*[.(])"),
    re.compile(r"^try\s*\{"),
    re.compile(r"^new\s+[A-Za-z_$][\w$.]*(?:<[^>]*>)?\("),
    re.compile(r"^throw\s+(?:new\b|['\"`]|[\w$]+\s*\()"),
    re.compile(r"^break\s*(?:;|[A-Za-z_$][\w$]*\s*;?)$"),
]


def read_text(path: Path) -> tuple[str, str]:
    raw = path.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        raw = raw[3:]
    for enc in ("utf-8", "cp1252"):
        try:
            return raw.decode(enc), ("" if enc == "utf-8" else enc)
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", errors="replace"), "utf-8/replace"


def protect_abbreviations(text: str) -> str:
    for abbr in ABBREVIATIONS:
        text = text.replace(abbr, abbr.replace(".", SENTINEL))
    return text


def restore(text: str) -> str:
    return text.replace(SENTINEL, ".")


def _jsx_line(s: str) -> bool:
    """True when the whole stripped line is a JSX/HTML tag line."""
    if not (s.startswith("<") and s.endswith(">")):
        return False
    m = TAG_START.match(s)
    if not m:
        return False
    if m.end() == len(s):
        return True
    return bool(TAG_CLOSE_END.search(s))


def looks_like_code(line: str) -> bool:
    """Conservative per-line classifier for unfenced code (issue #1).

    True when a line reads as JS/TS/JSX rather than prose:
      - contains => or === or !==
      - symbol-only line (brackets/braces/semicolons, no letters or digits)
      - HTML entity in markup/JSX context (a tag, 2+ entities, or a trailing
        entity); a lone leaked entity in a prose line stays prose
      - JSX tag line: <Tag ...> / </Tag> / <Tag>...</Tag>
      - JS/TS statement: keyword at line start plus code-shaped syntax
      - balanced-brace code: { not glued to a word (so N_{tot} stays prose),
        { } and ( ) balanced, no terminal . ! ?

    A heuristic, not a parser. It requires syntax evidence so wrapped prose
    lines starting "for example" or "new tools" stay prose; terse code
    without punctuation can slip through, and prose shaped like the patterns
    above can be dropped. Report misclassifications in the note;
    --fences-only turns the classifier off, and prose:start/end markers
    override it.
    """
    s = line.strip()
    if not s:
        return False
    if "=>" in s or "===" in s or "!==" in s:
        return True
    if not re.search(r"[A-Za-z0-9]", s) and re.search(r"[{}()\[\];=<>]", s):
        return True
    ents = ENTITY.findall(s)
    jsx = _jsx_line(s)
    if ents and (jsx or ANY_TAG.search(s) or len(ents) >= 2 or ENTITY_AT_END.search(s)):
        return True
    if jsx:
        return True
    if any(rx.match(s) for rx in JS_STATEMENT):
        return True
    brace_start = re.search(r"(?:^|[\s(,:=\[])\{", s)
    if (
        brace_start is not None
        and s.count("{") == s.count("}")
        and s.count("(") == s.count(")")
        and not re.search(r"[.!?][\"'\)\]]?$", s)
    ):
        return True
    return False


def _fence_step(
    line: str, in_fence: bool, fence_char: str, fence_len: int
) -> tuple[bool, str, int, bool]:
    """Advance Markdown fence state for one line (returns is_fence_line)."""
    line = line.rstrip("\r")  # CRLF files: split("\n") leaves a trailing \r
    if not in_fence:
        m = FENCE_OPEN.match(line)
        if m:
            tok = m.group(1)
            return True, tok[0], len(tok), True
        return False, "", 0, False
    m = FENCE_CLOSE.match(line)
    if m:
        tok = m.group(1)
        if tok[0] == fence_char and len(tok) >= fence_len:
            return False, "", 0, True
    return True, fence_char, fence_len, False


def _marker_lines(raw: str) -> tuple[bool, set[int]]:
    """Locate <!-- prose:start --> ... <!-- prose:end --> regions (outside
    fences). Returns (marker_mode, 0-based line indices inside regions)."""
    in_fence, fc, fl = False, "", 0
    marker_mode = False
    inside = False
    keep: set[int] = set()
    for i, line in enumerate(raw.split("\n")):
        in_fence, fc, fl, is_fence = _fence_step(line, in_fence, fc, fl)
        if is_fence or in_fence:
            continue
        scan = INLINE_CODE.sub(" ", line)
        if PROSE_START.match(scan):
            marker_mode = True
            inside = True
            continue
        if PROSE_END.match(scan):
            inside = False
            continue
        if inside:
            keep.add(i)
    return marker_mode, keep


def extract_prose(raw: str, *, fences_only: bool = False) -> dict:
    """Split a document into prose blocks, prose-only text, and code counts.

    Fenced code (``` or ~~~) and inline code are always removed. Lines the
    unfenced-code heuristic classifies as code are dropped unless
    fences_only. When <!-- prose:start --> / <!-- prose:end --> markers
    exist, only lines inside marked regions count. HTML comments are blanked
    with newlines preserved so line indices stay aligned.
    """
    marker_mode, keep = _marker_lines(raw)
    text = HTML_COMMENT.sub(lambda m: re.sub(r"[^\n]", " ", m.group(0)), raw)
    blocks: list[list[tuple[str, bool]]] = []
    cur: list[tuple[str, bool]] = []
    prose_parts: list[str] = []
    in_fence, fc, fl = False, "", 0
    unfenced = 0
    fenced_lines = 0

    def flush() -> None:
        nonlocal cur
        if cur:
            blocks.append(cur)
            cur = []

    for i, line in enumerate(text.split("\n")):
        in_fence, fc, fl, is_fence = _fence_step(line, in_fence, fc, fl)
        if is_fence:
            flush()
            fenced_lines += 1
            continue
        if in_fence:
            continue
        if marker_mode and i not in keep:
            flush()
            continue
        if not line.strip():
            flush()
            continue
        if HEADING.match(line.strip()):
            flush()
            prose_parts.append(INLINE_CODE.sub(" ", line).strip())
            continue
        content = INLINE_CODE.sub(" ", line).strip()
        if not content:
            continue
        is_bullet = bool(BULLET.match(content))
        if is_bullet:
            content = BULLET.sub("", content).strip()
        if not content:
            continue
        if not fences_only and looks_like_code(content):
            unfenced += 1
            continue
        prose_parts.append(content)
        cur.append((content, is_bullet))
    flush()
    return {
        "blocks": blocks,
        "prose_text": "\n".join(prose_parts),
        "unfenced_code_lines": unfenced,
        "fenced_lines": fenced_lines,
        "marker_mode": marker_mode,
    }


def prose_lines(blocks: list[list[tuple[str, bool]]]) -> list[tuple[str, bool]]:
    """Return (merged_line, was_bullet) pairs with wrapped paragraphs joined.
    Structural standalone lines — salutations, signatures, subject lines: a
    single-line paragraph that is short and has no end punctuation — are
    dropped like headings."""
    out: list[tuple[str, bool]] = []
    for block in blocks:
        merged: list[tuple[str, bool]] = []
        pending: list[str] = []
        for line, is_bullet in block:
            if is_bullet:
                if pending:
                    merged.append((" ".join(pending), False))
                    pending = []
                merged.append((line, True))
            else:
                pending.append(line)
        if pending:
            merged.append((" ".join(pending), False))
        for line, is_bullet in merged:
            if (
                not is_bullet
                and len(merged) == 1
                and word_count(line) <= 8
                and not re.search(r"[.!?][\"'\)\]]?$", line)
            ):
                continue
            if line:
                out.append((line, is_bullet))
    return out


def sentences(lines: list[tuple[str, bool]]) -> list[tuple[str, bool]]:
    """Each bullet is its own unit; other lines split on sentence enders.
    Returns (unit, was_bullet) so prose shape checks can exclude list items."""
    units: list[tuple[str, bool]] = []
    for line, is_bullet in lines:
        if is_bullet:
            units.append((line, True))
            continue
        protected = protect_abbreviations(line)
        for piece in SENT_SPLIT.split(protected):
            piece = restore(piece).strip()
            if len(WORD.findall(piece)) >= 2:
                units.append((piece, False))
    return units


def word_count(s: str) -> int:
    return len(WORD.findall(s))


def count_hits(text: str, phrase: str) -> int:
    esc = re.escape(phrase).replace(r"\ ", r"\s+")
    if " " not in phrase:
        return len(re.findall(r"\b" + esc + r"\b", text, re.IGNORECASE))
    return len(re.findall(r"\b" + esc + r"\b", text, re.IGNORECASE))


def parse_lexicon_md(path: Path) -> list[str]:
    """Best-effort extraction of scannable phrases from lexicon.md bullets."""
    phrases: list[str] = []
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        stripped = line.strip()
        if not stripped.startswith("- ") or "://" in stripped:
            continue
        item = stripped[2:]
        spans = re.findall(r"\*\*([^*]+)\*\*|`([^`]+)`", item)
        candidates = [a or b for a, b in spans] if spans else []
        if not candidates:
            item = re.sub(r"[**`]", "", item).split(" — ")[0]
            item = item.split(":")[0] if len(item) > 60 else item
            candidates = [item]
        for cand in candidates:
            cand = cand.strip().strip('"').rstrip(".,;:")
            if 3 <= len(cand) <= 60 and not cand.endswith(".md"):
                phrases.append(cand.lower())
    return phrases


def paragraph_arcs(blocks: list[list[tuple[str, bool]]]) -> tuple[int, int]:
    """Count (multi-sentence paragraphs, open-short-close-long paragraphs)."""
    multi = 0
    arc = 0
    for block in blocks:
        if not block or any(is_bullet for _, is_bullet in block):
            continue
        text = " ".join(line for line, _ in block)
        sents = sentences([(text, False)])
        if len(sents) < 3:
            continue
        multi += 1
        counts = [word_count(s) for s, _ in sents]
        if counts[0] <= FRAG + 2 and counts[-1] >= 20 and counts[-1] > 2 * counts[0]:
            arc += 1
    return multi, arc


def run_aggregate(
    dir_path: Path,
    style: list[str],
    residue: list[str],
    fences_only: bool,
    as_json: bool,
) -> int:
    """Cross-document lexicon aggregation (--dir DIR): the series check."""
    if not dir_path.is_dir():
        print(f"not a directory: {dir_path}", file=sys.stderr)
        return 2
    files = sorted(
        p
        for p in dir_path.iterdir()
        if p.is_file() and p.suffix.lower() in (".md", ".txt")
    )
    if not files:
        print(f"no .md/.txt files in {dir_path}", file=sys.stderr)
        return 2

    style_stats: dict[str, dict] = {}
    residue_stats: dict[str, dict] = {}
    total_words = 0
    for p in files:
        try:
            raw, _ = read_text(p)
        except OSError as e:
            print(f"cannot read {p}: {e}", file=sys.stderr)
            return 2
        ex = extract_prose(raw, fences_only=fences_only)
        lines = prose_lines(ex["blocks"])
        total_words += sum(word_count(l) for l, _ in lines)
        for table, phrases in ((style_stats, style), (residue_stats, residue)):
            for phrase in phrases:
                n = count_hits(ex["prose_text"], phrase)
                if n:
                    rec = table.setdefault(phrase, {"hits": 0, "files": 0})
                    rec["hits"] += n
                    rec["files"] += 1

    n_files = len(files)
    phrases: list[dict] = []
    flags = 0
    for phrase, rec in style_stats.items():
        density = rec["hits"] / max(1.0, total_words / 300)
        reasons: list[str] = []
        if density >= AGG_DENSITY_PER_300W:
            reasons.append(
                f"aggregate density {density:.1f}/300w >= {AGG_DENSITY_PER_300W:g}"
            )
        if rec["files"] >= AGG_MIN_FILES and rec["files"] / n_files >= AGG_FILE_SHARE:
            reasons.append(
                f"appears in {rec['files']}/{n_files} files (>=25%, >=2 files)"
            )
        phrases.append(
            {
                "phrase": phrase,
                "hits": rec["hits"],
                "files": rec["files"],
                "files_total": n_files,
                "density_per_300w": round(density, 2),
                "flag": bool(reasons),
                "reasons": reasons,
            }
        )
    phrases.sort(key=lambda r: (not r["flag"], -r["hits"], r["phrase"]))
    flags += sum(1 for r in phrases if r["flag"])
    residue_rows: list[dict] = []
    for phrase, rec in sorted(residue_stats.items()):
        flags += 1
        residue_rows.append(
            {
                "phrase": phrase,
                "hits": rec["hits"],
                "files": rec["files"],
                "files_total": n_files,
            }
        )

    if as_json:
        print(
            json.dumps(
                {
                    "mode": "dir",
                    "dir": str(dir_path),
                    "files": n_files,
                    "words": total_words,
                    "phrases": phrases,
                    "residue": residue_rows,
                    "flags": flags,
                    "pass": flags == 0,
                },
                indent=2,
                ensure_ascii=False,
            )
        )
    else:
        print(f"{dir_path}: {n_files} files, {total_words} words [aggregate]")
        if not phrases and not residue_rows:
            print("  lexicon: no hits across the directory")
        for r in phrases:
            dens = f"{r['density_per_300w']:.1f}/300w"
            base = (
                f"  style {r['phrase']!r}: {r['hits']} hits in "
                f"{r['files']}/{n_files} files ({dens})"
            )
            if r["flag"]:
                print(f"{base} — FLAG aggregate cluster: {'; '.join(r['reasons'])}")
            else:
                print(base)
        for r in residue_rows:
            print(
                f"  residue {r['phrase']!r}: {r['hits']} hits in "
                f"{r['files']}/{n_files} files — FLAG residue (zero tolerance)"
            )
        if flags:
            print(f"  RESULT: FAIL ({flags} aggregate flag(s))")
        else:
            print("  RESULT: PASS")
    return 1 if flags else 0


def _positive_int(value: str) -> int:
    try:
        n = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError(f"invalid int value: {value!r}")
    if n <= 0:
        raise argparse.ArgumentTypeError("must be a positive integer")
    return n


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except AttributeError:
        pass
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument("file", type=Path, nargs="?", default=None)
    ap.add_argument(
        "--dir",
        type=Path,
        default=None,
        dest="dir_path",
        help="aggregate lexicon hits across every .md/.txt file in DIR",
    )
    ap.add_argument("--json", action="store_true", dest="as_json")
    ap.add_argument(
        "--lexicon",
        type=Path,
        default=None,
        help="plain-text lexicon, one phrase per line",
    )
    ap.add_argument(
        "--lexicon-md",
        type=Path,
        default=None,
        dest="lexicon_md",
        help="parse a lexicon.md-style file's bullets for phrases",
    )
    ap.add_argument(
        "--register", choices=["default", "formal", "casual"], default="default"
    )
    ap.add_argument("--band", default="10-20")
    ap.add_argument(
        "--strict", action="store_true", help="treat warnings as failures for exit code"
    )
    ap.add_argument(
        "--fences-only",
        action="store_true",
        help="disable the unfenced-code line heuristic (fences only)",
    )
    ap.add_argument(
        "--model",
        choices=["claude", "gpt", "gemini"],
        default=None,
        help="add that family's tell list as warning-grade model_hits",
    )
    ap.add_argument(
        "--target-words",
        type=_positive_int,
        default=None,
        dest="target_words",
        metavar="N",
        help="report word-count ratio against target N (report-only)",
    )
    args = ap.parse_args()

    try:
        lo, hi = (int(x) for x in args.band.split("-"))
        if not (0 < lo < hi <= 60):
            raise ValueError
    except ValueError:
        print(f"invalid --band {args.band!r}: expected e.g. 10-20", file=sys.stderr)
        return 2

    if args.dir_path is None and args.file is None:
        ap.error("FILE or --dir DIR is required")
    if args.dir_path is not None and args.file is not None:
        ap.error("give FILE or --dir DIR, not both")
    if args.dir_path is not None and (
        args.model
        or args.target_words is not None
        or args.register != "default"
        or args.strict
        or args.band != "10-20"
    ):
        ap.error(
            "--model, --target-words, --register, --strict and --band apply to a FILE, not --dir"
        )

    try:
        if args.lexicon:
            style = [
                l.strip().lower()
                for l in args.lexicon.read_text(
                    encoding="utf-8", errors="strict"
                ).splitlines()
                if l.strip() and not l.strip().startswith("#")
            ]
            residue = RESIDUE
        elif args.lexicon_md:
            style = parse_lexicon_md(args.lexicon_md)
            residue = RESIDUE
        else:
            style, residue = STYLE, RESIDUE
    except (OSError, UnicodeDecodeError) as e:
        print(f"cannot read lexicon: {e}", file=sys.stderr)
        return 2

    if args.dir_path is not None:
        return run_aggregate(
            args.dir_path, style, residue, args.fences_only, args.as_json
        )

    try:
        raw, encoding_used = read_text(args.file)
    except OSError as e:
        print(f"cannot read {args.file}: {e}", file=sys.stderr)
        return 2

    # HTML comments are blanked inside extract_prose (newlines preserved), so
    # annotation delimiters never fake dash hits and marker indices stay put.
    extracted = extract_prose(raw, fences_only=args.fences_only)
    blocks = extracted["blocks"]
    prose_text = extracted["prose_text"]
    lines = prose_lines(blocks)
    sents = sentences(lines)
    counts = [word_count(s) for s, _ in sents]
    prose_counts = [word_count(s) for s, b in sents if not b]
    n_bullets = sum(1 for _, b in sents if b)
    prose_words = sum(prose_counts)
    n_words = sum(word_count(l) for l, _ in lines)
    words = [w for l, _ in lines for w in WORD.findall(l)]
    failures: list[str] = []
    warnings: list[str] = []

    st: dict = {
        "file": str(args.file),
        "encoding": encoding_used or "utf-8",
        "register": args.register,
        "words": n_words,
        "sentences": len(sents),
        "sentence_counts": counts,
        "shape": "run",
        "prose_markers": extracted["marker_mode"],
        "unfenced_code_lines": extracted["unfenced_code_lines"],
        "fenced_code_lines": extracted["fenced_lines"],
    }

    shape_ok = n_words >= MIN_WORDS_FOR_SHAPE and len(counts) >= MIN_SENTS_FOR_SHAPE
    if not shape_ok:
        st["shape"] = "skipped"
        warnings.append(
            f"shape checks skipped: {n_words} words / {len(counts)} sentences "
            f"(need {MIN_WORDS_FOR_SHAPE} words and {MIN_SENTS_FOR_SHAPE} sentences)"
        )

    if shape_ok and counts:
        shortest, longest = min(counts), max(counts)
        mean = sum(counts) / len(counts)
        stdev = (sum((c - mean) ** 2 for c in counts) / len(counts)) ** 0.5
        cv = stdev / mean if mean else 0.0
        mid = sum(1 for c in counts if lo <= c <= hi)
        # Fragments are a prose phenomenon; bullets are list items.
        frags = sum(1 for c in prose_counts if c <= FRAG)
        frag_rate = frags / max(1.0, prose_words / 150)

        worst_run = 0
        run = 1
        for i in range(1, len(prose_counts)):
            run = (
                run + 1 if abs(prose_counts[i] - prose_counts[i - 1]) <= SIMILAR else 1
            )
            worst_run = max(worst_run, run)
        # Local same-length runs are normal in human prose (measured: triples
        # appear in most human essays); long runs and whole-text uniformity
        # are the machine signature.

        st.update(
            {
                "mean_sentence_len": round(mean, 1),
                "stdev": round(stdev, 1),
                "cv": round(cv, 2),
                "shortest": shortest,
                "longest": longest,
                "range": longest - shortest,
                "mid_band_frac": round(mid / len(counts), 2),
                "bullets": n_bullets,
                "fragments": frags,
                "frag_per_150w": round(frag_rate, 2),
                "max_consecutive_similar_run": worst_run,
            }
        )

        # Whole-text uniformity is the machine signature; single flat
        # measures appear in human writing too (bench: M4/Beemo, Dec 2026).
        # Hard failure requires the compound: flat spread AND low CV.
        if longest - shortest < 15:
            if cv < 0.35:
                failures.append(
                    f"shape floor: longest-shortest = {longest - shortest} with CV {cv:.2f} "
                    "(< 15 and < 0.35); the text never varies its sentence length"
                )
            else:
                warnings.append(
                    f"shape: longest-shortest = {longest - shortest} (< 15) but CV "
                    f"{cv:.2f} keeps overall variety; add one bigger contrast"
                )
        elif longest - shortest < 20:
            warnings.append(
                f"shape: longest-shortest = {longest - shortest} — one bigger "
                "contrast would help"
            )
        if mid / len(counts) >= 0.7:
            if cv < 0.35:
                failures.append(
                    f"shape floor: {mid}/{len(counts)} sentences in {lo}-{hi} band "
                    f"(>= 70%) with CV {cv:.2f}"
                )
            else:
                warnings.append(
                    f"shape: {mid}/{len(counts)} sentences in {lo}-{hi} band (>= 70%) "
                    "but overall variety is present"
                )
        elif mid / len(counts) >= 0.5:
            warnings.append(
                f"shape: {mid}/{len(counts)} sentences in {lo}-{hi} band (>= half) — "
                "break up the uniform band"
            )
        if args.register != "formal":
            # Fragment floor is a soft target: measured human prose ranges
            # 0.00-1.30 fragments/150w (long-sentence stylists exist).
            if prose_words >= 300 and frag_rate < 1.0:
                warnings.append(
                    f"shape target: {frags} short sentences in {prose_words} prose "
                    f"words ({frag_rate:.2f}/150w) — humans usually land ~1/150w"
                )
            elif prose_words >= 150 and frags == 0:
                warnings.append(
                    "shape target: no sentence of <=6 words in 150+ prose words"
                )
            # Overshoot = staccato WITHOUT contrast (the humanizer voice):
            # many short sentences AND no long counterweight. Punchy human
            # styles (measured: antirez's readme) pair shorts with longs.
            if frag_rate > 2:
                warnings.append(
                    f"shape: {frag_rate:.1f} fragments/150w — punchy; fine if "
                    "the long sentences are there as counterweight"
                )
                if longest - shortest < 15:
                    failures.append(
                        f"shape ceiling: {frag_rate:.1f} fragments/150w with no "
                        "long-sentence contrast — uniform staccato is the "
                        "humanizer-voice signature"
                    )
        if not (CV_BAND[0] <= cv <= CV_BAND[1]):
            warnings.append(
                f"shape calibration: sentence-length CV {cv:.2f} outside the "
                f"observed human neighborhood {CV_BAND}"
            )

        multi, arcs = paragraph_arcs(blocks)
        st["paragraphs_multisent"] = multi
        st["paragraph_arcs_shortlong"] = arcs
        if multi >= 3 and arcs / multi > 0.5:
            warnings.append(
                f"paragraph arc: {arcs}/{multi} multi-sentence paragraphs open "
                "short and close long — vary the arcs"
            )

    # Report-only metrics: stored under "report" and printed as "report:"
    # lines. They never touch failures, warnings, the score, or --strict.
    longest_sentence = max(counts) if counts else 0
    sentence_skew = None
    if len(counts) >= 3:
        smean = sum(counts) / len(counts)
        svar = sum((c - smean) ** 2 for c in counts) / len(counts)
        ssd = svar**0.5
        if ssd > 0:
            m3 = sum((c - smean) ** 3 for c in counts) / len(counts)
            sentence_skew = round(m3 / (ssd**3), 2)
    report: dict = {
        "longest_sentence": longest_sentence,
        "sentence_skew": sentence_skew,
    }
    length_ratio = None
    raw_ratio = None
    if args.target_words is not None:
        raw_ratio = n_words / args.target_words
        length_ratio = round(raw_ratio, 2)
        report["target_words"] = args.target_words
        report["length_ratio"] = length_ratio
    st["report"] = report

    # HTML entities leaked into prose (&apos;, &nbsp;) are counted as an
    # artifact and masked before punctuation, so an entity's own semicolon
    # never reads as a semicolon the writer chose.
    entity_refs = ENTITY.findall(prose_text)
    punct_source = ENTITY.sub("", prose_text)

    # En dashes between non-space characters are joins (year ranges "1924–2004",
    # scores "11–1", compound names "A&M–Kingsville"), not rhetorical dashes.
    # Bench evidence (M4/Beemo, Dec 2026): counting them produced 3 human FPs.
    em_rhetorical = punct_source.count("—")
    en_spaced = len(
        re.findall(r"(?<=\s)–(?=\s)|^–(?=\s)|(?<=\s)–$", punct_source, re.MULTILINE)
    )
    punct = {
        "em_dash": em_rhetorical + en_spaced,
        "double_hyphen_dash": len(re.findall(r"(?<![-\w])--(?![-\w])", punct_source)),
        "semicolon": punct_source.count(";"),
        "curly_quotes": sum(punct_source.count(c) for c in "\u201c\u201d\u2018\u2019"),
        "exclamation": punct_source.count("!"),
        "mid_colons": len(re.findall(r"[a-z]:[ \t][a-z]", punct_source)),
        "bold_labels": len(BOLD_LABEL.findall(punct_source)),
        "emoji": len(EMOJI.findall(punct_source)),
        "title_case_headings": len(
            re.findall(
                r"^#{1,6}[ \t]+(?:[A-Z][a-z]+[ \t&]+)+[A-Z][a-z]+",
                punct_source,
                re.MULTILINE,
            )
        ),
    }
    st["punctuation"] = punct

    dashes = punct["em_dash"] + punct["double_hyphen_dash"]
    dash_budget = 0 if n_words < 300 else max(1, round(n_words / 300))
    if n_words < 300:
        # Humans dash freely in short posts (measured: 2/216 words); the
        # machine fingerprint is *many* dashes, not one.
        if dashes > 2:
            failures.append(
                f"dash: {dashes} found in a <300-word text (humans: 0-2; "
                "budget for longer text is 1 per 300 words)"
            )
        elif dashes > 0:
            warnings.append(f"dash: {dashes} in a short text — consider periods")
    elif dashes > dash_budget:
        failures.append(
            f"dash: {dashes} found, budget is {dash_budget} (1 per 300 words)"
        )
    if punct["curly_quotes"]:
        # House typographic style is human-normal (measured on real blogs).
        warnings.append(
            f"curly quotes: {punct['curly_quotes']} present — fine if that is "
            "your house style; straight quotes read more neutral"
        )
    if punct["bold_labels"]:
        warnings.append(
            f"formatting: {punct['bold_labels']} bold-label items — decorative "
            "formatting is a tell; rewrite as prose"
        )
    if punct["title_case_headings"]:
        warnings.append(
            f"formatting: {punct['title_case_headings']} Title Case headings — use sentence case"
        )
    if punct["emoji"] and args.register != "casual":
        warnings.append(f"formatting: {punct['emoji']} emoji in non-casual text")
    if punct["semicolon"] and args.register != "formal":
        warnings.append(
            f"punctuation: {punct['semicolon']} semicolons — rare outside lists "
            "and formal prose; prefer periods"
        )

    def scan(phrases: list[str]) -> dict[str, int]:
        hits: dict[str, int] = {}
        for phrase in phrases:
            n = count_hits(prose_text, phrase)
            if n:
                hits[phrase] = n
        return hits

    residue_hits = scan(residue)
    style_hits = scan(style)
    st["residue_hits"] = residue_hits
    st["style_hits"] = style_hits

    for phrase, n in sorted(residue_hits.items()):
        failures.append(f"residue: {phrase!r} x{n} — chat residue, remove")
    if style_hits:
        total = sum(style_hits.values())
        rate = total / max(1.0, n_words / 300)
        cluster = rate >= 5
        detail = ", ".join(f"{k} x{v}" for k, v in sorted(style_hits.items()))
        if cluster:
            failures.append(
                f"lexicon cluster: {total} hits ({rate:.1f}/300w) — rewrite: {detail}"
            )
        else:
            warnings.append(
                f"lexicon: {total} hit(s) ({rate:.1f}/300w), judged by density: {detail}"
            )

    # Per-model tells: a dedicated warning-grade branch. Never appended to
    # `style` (which can fail at >=5/300w) and never a hard failure.
    if args.model:
        model_hits = scan(MODEL_TELLS[args.model])
        st["model"] = args.model
        st["model_hits"] = model_hits
        if model_hits:
            total = sum(model_hits.values())
            rate = total / max(1.0, n_words / 300)
            detail = ", ".join(f"{k} x{v}" for k, v in sorted(model_hits.items()))
            if rate >= MODEL_WARN_PER_300W:
                warnings.append(
                    f"model_hits ({args.model}): {total} hit(s) ({rate:.1f}/300w) — "
                    f"warning-grade model tells, not a failure: {detail}"
                )

    # Long-document recurrence: a phrase that looks lone per 300 words can
    # still drum in a long text or across a series (issue #1).
    st["recurrence"] = []
    if n_words > LONG_DOC_WORDS:
        for phrase, n in sorted(style_hits.items()):
            density_1k = 1000 * n / n_words
            if density_1k > RECURRENCE_PER_1K:
                st["recurrence"].append(
                    {"phrase": phrase, "hits": n, "per_1k": round(density_1k, 2)}
                )
                warnings.append(
                    f"recurrence: {phrase!r} x{n} = {density_1k:.1f} per 1k words "
                    f"({n_words} words total) — long-document repetition; vary or cut"
                )

    # Machine artifacts: zero-width/bidi/variation selectors are scanned on
    # the whole file; homoglyph and tracking-link scans run on prose only, and
    # box-drawing / block-element characters are never counted (issue #2).
    whole = raw
    artifacts = {
        "zero_width": len(re.findall(r"[\u200b\u200c\u200d\u2060\ufeff]", whole)),
        "variation_selectors": len(re.findall(r"[\ufe00-\ufe0f]", whole)),
        "bidi_controls": len(re.findall(r"[\u202a-\u202e\u2066-\u2069]", whole)),
        "utm_links": len(re.findall(r"[?&]utm_", prose_text)),
        "html_entities": len(entity_refs),
        "non_ascii_letters": len(
            re.findall(
                r"[^\x00-\x7f\u2013\u2014\u2018\u2019\u201c\u201d\u00e9"
                r"\u00a0-\u00ff\u2500-\u257f\u2580-\u259f…]",
                prose_text,
            )
        ),
    }
    st["artifacts"] = artifacts
    if artifacts["zero_width"]:
        failures.append(f"artifact: {artifacts['zero_width']} zero-width characters")
    if artifacts["bidi_controls"]:
        failures.append(
            f"artifact: {artifacts['bidi_controls']} bidi control characters"
        )
    if artifacts["utm_links"]:
        warnings.append(
            f"artifact: {artifacts['utm_links']} tracking parameters on links"
        )
    if artifacts["html_entities"]:
        warnings.append(
            f"artifact: {artifacts['html_entities']} HTML entity reference(s) "
            "leaked into prose (&apos;, &nbsp;, ...) — decode them; inside "
            "code or JSX they are valid and stay untouched"
        )
    if artifacts["non_ascii_letters"] > 2:
        warnings.append(
            f"artifact: {artifacts['non_ascii_letters']} unusual non-ASCII letters "
            "(possible homoglyphs; verify)"
        )

    # Echo and monotony: repeated trigrams, same-opener monotony, punct rates.
    words_lc = [w.lower() for w in words]
    trigrams: dict[tuple[str, str, str], int] = {}
    for i in range(len(words_lc) - 2):
        key = (words_lc[i], words_lc[i + 1], words_lc[i + 2])
        trigrams[key] = trigrams.get(key, 0) + 1
    echoed = {
        k: v
        for k, v in trigrams.items()
        if v >= 3 and not all(t in ".,;:the a an and of to for in on with" for t in k)
    }
    st["echoed_trigrams"] = {
        f"{a} {b} {c}": n
        for (a, b, c), n in sorted(echoed.items(), key=lambda kv: -kv[1])[:5]
    }
    if echoed:
        warnings.append(
            f"echo: trigram repeated 3+ times: {list(st['echoed_trigrams'])[:3]}"
        )

    prose_units = [s for s, b in sents if not b]
    if len(prose_units) >= 6:
        firsts: dict[str, int] = {}
        for u in prose_units:
            w = WORD.findall(u)
            if w:
                firsts[w[0].lower()] = firsts.get(w[0].lower(), 0) + 1
        top, cnt = max(firsts.items(), key=lambda kv: kv[1])
        st["opener_share"] = f"{top}:{cnt}/{len(prose_units)}"
        if cnt / len(prose_units) >= 0.4:
            warnings.append(
                f"monotony: {cnt}/{len(prose_units)} sentences open with {top!r}"
            )

    per_1k = lambda n: round(1000 * n / max(1, n_words), 2)
    st["punct_rates_1k"] = {
        "em_dash": per_1k(punct["em_dash"]),
        "semicolon": per_1k(punct["semicolon"]),
        "exclamation": per_1k(punct["exclamation"]),
        "parentheses": per_1k(punct_source.count("(")),
    }
    if st["punct_rates_1k"]["em_dash"] > 10:
        warnings.append(
            "punctuation: dash rate >10/1k words (human reference ~3.2/1k) — "
            "check dashes were not merely displaced into other marks"
        )
    if punct["semicolon"] >= 5 and punct["em_dash"] == 0:
        warnings.append(
            "displacement: semicolons present while dashes were removed — "
            "the habit moved, it did not leave"
        )

    st["failures"] = failures
    st["warnings"] = warnings
    st["pass"] = not failures
    st["pass_strict"] = not (failures or (warnings and args.strict))

    # Composite score: one number for dashboards, not a second verdict.
    # Start at 100; each hard failure costs 15, each warning 3; floor 0.
    # A text too short for shape checks is capped at 90 because its rhythm
    # went unmeasured and the number should not look fully earned.
    # PASS/FAIL above remains the gate; this is a QA indicator, not a detector.
    score = max(0, 100 - 15 * len(failures) - 3 * len(warnings))
    if st["shape"] == "skipped":
        score = min(score, 90)
    st["score"] = score

    if args.as_json:
        print(json.dumps(st, indent=2))
    else:
        print(
            f"{args.file}: {n_words} words, {len(sents)} sentences "
            f"[{st['encoding']}] [register={args.register}]"
        )
        if extracted["marker_mode"]:
            print("  prose markers: on (only <!-- prose:start/end --> regions counted)")
        if extracted["unfenced_code_lines"]:
            print(
                f"  unfenced code: {extracted['unfenced_code_lines']} line(s) "
                "excluded by heuristic (--fences-only disables)"
            )
        if st["shape"] == "run":
            print(f"  counts: {counts}")
            print(
                f"  mean {st['mean_sentence_len']}  stdev {st['stdev']}  cv {st['cv']}"
                f"  range {st['range']}  mid-band {st['mid_band_frac']}"
                f"  frags {st['fragments']} ({st['frag_per_150w']}/150w)"
            )
        else:
            print("  shape: SKIPPED (too short)")
        skew_txt = "n/a" if sentence_skew is None else f"{sentence_skew:.2f}"
        print(
            f"  report: longest_sentence {longest_sentence}, "
            f"sentence_skew {skew_txt} (report-only; not a gate)"
        )
        if args.target_words is not None and raw_ratio is not None:
            pct = abs(raw_ratio - 1.0) * 100
            if abs(raw_ratio - 1.0) > TARGET_TOLERANCE:
                direction = "under" if raw_ratio < 1.0 else "over"
                print(
                    f"  report: length_ratio {length_ratio:.2f} ({n_words} words vs "
                    f"target {args.target_words}) — {pct:.0f}% {direction}, deviates "
                    "more than 25% (report-only note, not a warning)"
                )
            else:
                print(
                    f"  report: length_ratio {length_ratio:.2f} ({n_words} words vs "
                    f"target {args.target_words}) — within 25% of target"
                )
        print(f"  punct: {json.dumps(punct)}")
        if residue_hits:
            print(
                "  residue: "
                + ", ".join(f"{k} x{v}" for k, v in sorted(residue_hits.items()))
            )
        if style_hits:
            print(
                "  style hits: "
                + ", ".join(f"{k} x{v}" for k, v in sorted(style_hits.items()))
            )
        if args.model and st.get("model_hits"):
            mtotal = sum(st["model_hits"].values())
            mrate = mtotal / max(1.0, n_words / 300)
            print(
                f"  model hits ({args.model}): "
                + ", ".join(f"{k} x{v}" for k, v in sorted(st["model_hits"].items()))
                + f" ({mtotal} hits, {mrate:.1f}/300w)"
            )
        for w in warnings:
            print(f"  WARN: {w}")
        for f in failures:
            print(f"  FAIL: {f}")
        if failures:
            print("  RESULT: FAIL")
        elif warnings:
            print("  RESULT: PASS (with warnings)")
        else:
            print("  RESULT: PASS")
        print(f"  score: {score}/100 (QA indicator, not a detector)")
    return 1 if (failures or (warnings and args.strict)) else 0


if __name__ == "__main__":
    sys.exit(main())
