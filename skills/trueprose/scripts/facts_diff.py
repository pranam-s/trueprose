#!/usr/bin/env python3
"""facts_diff.py — mechanized claim check between a source text and its rewrite.

Extracts fact-bearing tokens from both texts and reports LOST (in source,
missing from rewrite) and ADDED (in rewrite, missing from source). This
mechanizes gate step 4 (fidelity); it is a net, not a proof — run it, then
judge each reported line by hand.

Fact-bearing tokens: numbers with units/percentages, years and dates, URLs,
file/directory-like paths, ALL-CAPS identifiers, version strings, quoted
strings, capitalized name sequences (2+ consecutive capitalized words),
fenced code blocks (verbatim body), inline code spans, table rows, and
citations ([12], "(Smith, 2019)", "Smith et al.", "arXiv:2401.01234",
DOI strings). Name extraction is heuristic: it over-reports (sentence-start
names, headings) and under-reports mid-sentence single names — judge every
reported line by hand.

With --academic, also counts hedge vocabulary (may, might, could, should,
possibly, likely, suggest/indicate/appear/seem forms, potentially,
approximately, roughly) in both texts and reports every per-term count
change. A hedge that falls while a strengthening counterpart rises
(could -> will, may -> does) is reported as a possible strengthening; read
the sentence before accepting it.

With --claims (combinable with --academic), counts four claim classes in
source and rewrite and reports every class total that differs:
    negations       not, n't, never, no, none, nobody, nothing, neither, nor
    modals          will, would, should, can, could, may, might, must
    approximations  about, around, roughly, approximately, nearly, almost, up to
    absolutes       always, every, all, none, never
A changed class is a reported finding ("CLAIM-CLASS modals: src 2 -> rew 1
(decreased 1)"): read the sentences, because an added "always" or a dropped
"may" can strengthen a claim while every fact token stays intact. A class
whose total holds but whose words swap (may -> will) is reported too
("total unchanged; mix changed"). Counts are bag-of-words frequencies
(never/none sit in two classes), not per-sentence alignment.

Usage:
    python3 scripts/facts_diff.py SOURCE REWRITE [--json] [--academic]
            [--claims]

Exit codes: 0 = no differences found, 1 = differences found, 2 = usage/IO.
Stdlib only.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

NUMBER = r"\b\d[\d,.]*\s?(?:%|percent|ms|s|kb|mb|gb|tb|x|k|m|bn|million|billion)?\b"
VERSION = r"\b[vV]?\d+\.\d+(?:\.\d+)?\b"
URL = r"https?://\S+|\bwww\.\S+"
PATHLIKE = r"(?:[A-Za-z]:)?[\\/][\w.-]+(?:[\\/][\w.-]+)+|\b[\w-]+\.(?:md|py|ts|js|json|ya?ml|toml|sh|txt|csv)\b"
QUOTED = r'"[^"]{3,120}"|\u201c[^\u201d]{3,120}\u201d'
CAPS = r"\b[A-Z][A-Z0-9_-]{2,}\b"
NAME = r"\b(?:[A-Z][a-z]+[\u2019']s\s)?[A-Z][a-z]+(?:\s+[A-Z][a-z]+){1,3}\b"

# Fenced blocks first: content is compared verbatim, so a moved block is
# clean while an edited one is reported. The body is then removed from the
# text the other extractors see (code is not prose).
FENCE_BLOCK = re.compile(
    r"(?ms)^[ \t]*(`{3,}|~{3,})[^\n]*\n(.*?)(?:^[ \t]*\1[ \t]*$|\Z)"
)
INLINE_CODE = re.compile(r"(?<!`)(`+)(?!`)([^\n]+?)(?<!`)\1(?!`)")
TABLE_ROW = re.compile(r"(?m)^[ \t]*\|.*$")
CITATION_BRACKET = re.compile(r"\[\d{1,3}\]")
CITATION_PAREN = re.compile(
    r"\([A-Z][A-Za-z'\u2019.-]+"
    r"(?:(?:\s+et\s+al\.)|\s+(?:&|and)\s+[A-Z][A-Za-z'\u2019.-]+)?"
    r"(?:,|\s)\s*(?:19|20)\d{2}[a-z]?\)"
)
CITATION_ETAL = re.compile(r"\b[A-Z][A-Za-z'\u2019.-]+\s+et\s+al\.")
ARXIV = re.compile(r"(?i)\barxiv:\s*\d{4}\.\d{4,5}(?:v\d+)?")
DOI = re.compile(r"\b10\.\d{4,9}/[-._;()/:A-Za-z0-9]+")
DOI_ORG_URL = re.compile(r"(?i)^https?://(?:dx\.)?doi\.org/")
HTML_COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)


def strip_comments(text: str) -> str:
    """Blank HTML comments (end notes, report-only blocks) before analysis."""
    return HTML_COMMENT.sub(" ", text)


# Academic hedging. Counted as occurrences, not as set members; the point is
# a change in epistemic strength between source and rewrite.
HEDGES = [
    ("may", re.compile(r"\bmay\b")),
    ("might", re.compile(r"\bmight\b", re.IGNORECASE)),
    ("could", re.compile(r"\bcould\b", re.IGNORECASE)),
    ("should", re.compile(r"\bshould\b", re.IGNORECASE)),
    ("possibly", re.compile(r"\bpossibly\b", re.IGNORECASE)),
    ("likely", re.compile(r"\blikely\b", re.IGNORECASE)),
    ("suggest", re.compile(r"\bsuggest(?:s|ed)?\b", re.IGNORECASE)),
    ("indicate", re.compile(r"\bindicat(?:e|es|ed)\b", re.IGNORECASE)),
    ("appear", re.compile(r"\bappear(?:s|ed)?\b", re.IGNORECASE)),
    ("seem", re.compile(r"\bseem(?:s|ed)?\b", re.IGNORECASE)),
    ("potentially", re.compile(r"\bpotentially\b", re.IGNORECASE)),
    ("approximately", re.compile(r"\bapproximately\b", re.IGNORECASE)),
    ("roughly", re.compile(r"\broughly\b", re.IGNORECASE)),
]

# Counterparts that can turn a hedge into an assertion. Only consulted when
# the hedge count fell; a rise in the counterpart is a prompt to read the
# sentence, not a verdict.
STRONGER = {
    "may": ["will", "does", "must", "always"],
    "might": ["will", "does", "must"],
    "could": ["will", "can", "does"],
    "should": ["must", "will"],
    "possibly": ["certainly", "definitely", "clearly"],
    "likely": ["will", "certainly", "definitely"],
    "suggest": ["show", "shows", "demonstrate", "demonstrates", "prove", "proves"],
    "indicate": ["show", "shows", "demonstrate", "demonstrates", "prove", "proves"],
    "appear": ["is", "are"],
    "seem": ["is", "are"],
    "potentially": ["will", "certainly"],
    "approximately": ["exactly"],
    "roughly": ["exactly"],
}


# Claim classes (--claims): bag-of-words counts per class. A class total
# that changes between source and rewrite is a reported finding, not a
# verdict: the sentence decides whether the claim moved.
CLAIM_CLASSES: list[tuple[str, list[tuple[str, re.Pattern[str]]]]] = [
    (
        "negations",
        [
            (label, re.compile(r"\b" + re.escape(label) + r"\b", re.IGNORECASE))
            for label in (
                "not",
                "never",
                "no",
                "none",
                "nobody",
                "nothing",
                "neither",
                "nor",
            )
        ]
        + [("n't", re.compile(r"n['\u2019]t\b", re.IGNORECASE))],
    ),
    (
        "modals",
        [
            (w, re.compile(r"\b" + w + r"\b", re.IGNORECASE))
            for w in (
                "will",
                "would",
                "should",
                "can",
                "could",
                "may",
                "might",
                "must",
            )
        ],
    ),
    (
        "approximations",
        [
            (w, re.compile(r"\b" + w + r"\b", re.IGNORECASE))
            for w in (
                "about",
                "around",
                "roughly",
                "approximately",
                "nearly",
                "almost",
            )
        ]
        + [("up to", re.compile(r"\bup[ \t]+to\b", re.IGNORECASE))],
    ),
    (
        "absolutes",
        [
            (w, re.compile(r"\b" + w + r"\b", re.IGNORECASE))
            for w in ("always", "every", "all", "none", "never")
        ],
    ),
]


def claim_diff(src: str, rew: str) -> dict:
    """Count the four claim classes in both texts; report every change.

    A class is reported when its total changes or when its term mix changes
    with the total unchanged (may -> will is one modal for one modal, but it
    is still a claim-strength change the reader has to judge).
    """
    classes: list[dict] = []
    for name, terms in CLAIM_CLASSES:
        src_terms = {term: count_pattern(src, pat) for term, pat in terms}
        rew_terms = {term: count_pattern(rew, pat) for term, pat in terms}
        s, r = sum(src_terms.values()), sum(rew_terms.values())
        delta = r - s
        mix = {
            term: {"source": src_terms[term], "rewrite": rew_terms[term]}
            for term, _ in terms
            if src_terms[term] != rew_terms[term]
        }
        classes.append(
            {
                "class": name,
                "source": s,
                "rewrite": r,
                "delta": delta,
                "direction": (
                    "unchanged"
                    if delta == 0
                    else ("increased" if delta > 0 else "decreased")
                ),
                "mix_changed": bool(mix) and delta == 0,
                "term_deltas": mix,
                "terms_source": src_terms,
                "terms_rewrite": rew_terms,
                "changed": delta != 0 or bool(mix),
            }
        )
    return {
        "classes": classes,
        "source": {c["class"]: c["source"] for c in classes},
        "rewrite": {c["class"]: c["rewrite"] for c in classes},
        "deltas": [c for c in classes if c["changed"]],
    }


def normalize(token: str) -> str:
    return re.sub(r"\s+", " ", token.strip().rstrip(".,;:"))


def normalize_citation(token: str) -> str:
    token = token.strip()
    token = re.sub(r"(?i)^doi:\s*", "", token)
    token = re.sub(r"(?i)^https?://(?:dx\.)?doi\.org/", "", token)
    return normalize(token)


def display(token: str, limit: int = 88) -> str:
    """One-line preview for terminal output; sets still compare full text."""
    one = " ".join(token.split())
    return one if len(one) <= limit else one[: limit - 1] + "\u2026"


def extract(text: str) -> dict[str, set[str]]:
    blocks = [m.group(2).strip("\n") for m in FENCE_BLOCK.finditer(text)]
    body = FENCE_BLOCK.sub(" ", text)

    tokens: dict[str, set[str]] = {
        "code_blocks": {b for b in blocks if b.strip()},
        "inline_code": set(),
        "tables": set(),
        "citations": set(),
    }

    for m in INLINE_CODE.finditer(body):
        inner = m.group(2).strip()
        if inner:
            tokens["inline_code"].add(inner)
    # Code spans are compared as whole units above; they are not prose, so
    # they do not also feed the prose extractors.
    body = INLINE_CODE.sub(" ", body)
    for m in TABLE_ROW.finditer(body):
        row = normalize(m.group(0))
        if row.strip("|-: \t"):
            tokens["tables"].add(row)
    for pattern in (CITATION_BRACKET, CITATION_PAREN, CITATION_ETAL, ARXIV, DOI):
        for m in pattern.finditer(body):
            tokens["citations"].add(normalize_citation(m.group(0)))

    # A DOI or arXiv id is one citation, not a version plus two numbers.
    token_body = ARXIV.sub(" ", DOI.sub(" ", body))
    for label, pattern in [
        ("urls", URL),
        ("paths", PATHLIKE),
        ("versions", VERSION),
        ("quoted", QUOTED),
        ("numbers", f"(?:{NUMBER})|(?:{VERSION})"),
        ("caps_ids", CAPS),
        ("names", NAME),
    ]:
        found = set(m.group(0).strip() for m in re.finditer(pattern, token_body))
        if label == "urls":
            # DOI links are compared in the citations category, where a
            # bare "doi:" and a full URL normalize to the same string.
            found = {t for t in found if not DOI_ORG_URL.match(t)}
        tokens[label] = {normalize(t) for t in found if len(t.strip()) > 1}
    return tokens


def count_pattern(text: str, pattern: re.Pattern[str]) -> int:
    return len(pattern.findall(text))


def count_word(text: str, word: str) -> int:
    return len(re.findall(r"\b" + re.escape(word) + r"\b", text, re.IGNORECASE))


def academic_diff(src: str, rew: str) -> dict:
    src_counts = {term: count_pattern(src, pat) for term, pat in HEDGES}
    rew_counts = {term: count_pattern(rew, pat) for term, pat in HEDGES}
    deltas = [
        {
            "term": term,
            "source": src_counts[term],
            "rewrite": rew_counts[term],
            "delta": rew_counts[term] - src_counts[term],
        }
        for term, _ in HEDGES
        if src_counts[term] != rew_counts[term]
    ]
    strengthened: list[str] = []
    for term, counterparts in STRONGER.items():
        if rew_counts[term] >= src_counts[term]:
            continue
        for word in counterparts:
            before, after = count_word(src, word), count_word(rew, word)
            if after > before:
                strengthened.append(
                    f"{term} {src_counts[term]}->{rew_counts[term]} while "
                    f"{word} {before}->{after}"
                )
    return {
        "hedges_source": src_counts,
        "hedges_rewrite": rew_counts,
        "deltas": deltas,
        "strengthened": strengthened,
    }


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except AttributeError:
        pass
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument("source", type=Path)
    ap.add_argument("rewrite", type=Path)
    ap.add_argument("--json", action="store_true", dest="as_json")
    ap.add_argument(
        "--academic",
        action="store_true",
        help="also audit hedge vocabulary and report count changes",
    )
    ap.add_argument(
        "--claims",
        action="store_true",
        help="also report claim-class count changes (negations, modals, "
        "approximations, absolutes)",
    )
    args = ap.parse_args()

    try:
        src = strip_comments(args.source.read_text(encoding="utf-8", errors="replace"))
        rew = strip_comments(args.rewrite.read_text(encoding="utf-8", errors="replace"))
    except OSError as e:
        print(f"cannot read input: {e}", file=sys.stderr)
        return 2

    src_t, rew_t = extract(src), extract(rew)

    def prose_only(text: str) -> str:
        return INLINE_CODE.sub(" ", FENCE_BLOCK.sub(" ", text))

    src_body, rew_body = prose_only(src), prose_only(rew)
    report: dict[str, dict[str, list[str]]] = {}
    issues = 0
    for label in src_t:
        lost = sorted(src_t[label] - rew_t[label])
        added = sorted(rew_t[label] - src_t[label])
        if lost or added:
            report[label] = {"lost": lost, "added": added}
            issues += len(lost) + len(added)

    academic = academic_diff(src_body, rew_body) if args.academic else None
    if academic:
        issues += len(academic["deltas"]) + len(academic["strengthened"])
    claims = claim_diff(src_body, rew_body) if args.claims else None
    if claims:
        issues += len(claims["deltas"])

    if args.as_json:
        payload: dict = dict(report)
        if academic is not None:
            payload["academic"] = academic
        if claims is not None:
            payload["claims"] = claims
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        return 1 if issues else 0

    if (
        not report
        and not (academic and (academic["deltas"] or academic["strengthened"]))
        and not (claims and claims["deltas"])
    ):
        print(
            "facts_diff: no fact-token differences found. Still judge "
            "attribution, hedges, and negation by hand — this tool "
            "cannot read meaning."
        )
        if academic is not None:
            total = sum(academic["hedges_source"].values())
            print(f"ACADEMIC hedges: unchanged ({total} occurrence(s) in source).")
        if claims is not None:
            print("CLAIMS: all four claim classes unchanged.")
        return 0

    for label, diff in report.items():
        for lost in diff["lost"]:
            print(f"LOST  [{label}] {display(lost)}")
        for added in diff["added"]:
            print(f"ADDED [{label}] {display(added)}")

    if academic and academic["deltas"]:
        for d in academic["deltas"]:
            direction = "added" if d["delta"] > 0 else "reduced"
            print(
                f"HEDGE [{d['term']}] {d['source']} -> {d['rewrite']} "
                f"({direction} {abs(d['delta'])})"
            )
    if academic and academic["strengthened"]:
        for line in academic["strengthened"]:
            print(f"STRENGTHENED {line} (possible hedge -> assertion; read it)")

    if claims and claims["deltas"]:
        for d in claims["deltas"]:
            if d["delta"] != 0:
                direction = "increased" if d["delta"] > 0 else "decreased"
                print(
                    f"CLAIM-CLASS {d['class']}: src {d['source']} -> rew "
                    f"{d['rewrite']} ({direction} {abs(d['delta'])})"
                )
            else:
                mix = ", ".join(
                    f"{t} {v['source']}->{v['rewrite']}"
                    for t, v in d["term_deltas"].items()
                )
                print(
                    f"CLAIM-CLASS {d['class']}: src {d['source']} -> rew "
                    f"{d['rewrite']} (total unchanged; mix changed: {mix})"
                )

    print(
        f"facts_diff: {issues} difference(s). Every one needs a human "
        "judgment: paraphrase, typo, or fidelity failure."
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
