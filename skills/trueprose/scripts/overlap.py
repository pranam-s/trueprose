#!/usr/bin/env python3
"""overlap.py — anti-paraphrase check: how much of a rewrite reuses the source.

Mechanized light-edit detector (after writehuman 1.0.0's 6-word-run check).
Tokenizes both texts into lowercase word tokens, takes every n-gram of the
REWRITE, and measures how many of those n-grams already appear in the
SOURCE. A high share means the rewrite kept the source's wording and
sentence runs instead of re-deriving them.

Heuristic, not proof: word-level only (no stemming, no synonyms), and
recurring runs can be legitimate — technical terms, quoted material, or a
taxonomy the source fixes. Read the shared runs before rewriting again;
when the share is high, re-derive structurally rather than swapping words.
Code fences are skipped in both texts; unfenced code is not detected here
(run shape_stats.py on the rewrite for that).

Usage:
    python3 scripts/overlap.py SOURCE REWRITE [--n 6] [--json]

Output: "shared 6-grams: 34% (41/120)" — the share of the rewrite's
n-grams that also occur in the source. Exit codes: 0 = below the threshold,
1 = WARN: at or above 50% of the rewrite's n-grams ("reads as a light edit
— re-derive structurally"), 2 = usage/IO error. Stdlib only.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

FENCE_OPEN = re.compile(r"^[ \t]{0,3}(`{3,}|~{3,})")
FENCE_CLOSE = re.compile(r"^[ \t]{0,3}(`{3,}|~{3,})[ \t]*$")
TOKEN = re.compile(r"[a-z0-9]+(?:['\u2019][a-z0-9]+)*")
HTML_COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)
THRESHOLD = 0.5


def strip_fences(text: str) -> str:
    """Drop fenced code blocks (``` or ~~~), keeping everything else."""
    out: list[str] = []
    in_fence, fence_char, fence_len = False, "", 0
    for line in text.split("\n"):
        if not in_fence:
            m = FENCE_OPEN.match(line)
            if m:
                tok = m.group(1)
                in_fence, fence_char, fence_len = True, tok[0], len(tok)
                continue
            out.append(line)
            continue
        m = FENCE_CLOSE.match(line)
        if m and m.group(1)[0] == fence_char and len(m.group(1)) >= fence_len:
            in_fence = False
    return "\n".join(out)


def tokens(text: str) -> list[str]:
    """Lowercase word tokens from prose (fenced code and HTML comments skipped)."""
    cleaned = HTML_COMMENT.sub(" ", strip_fences(text))
    return TOKEN.findall(cleaned.lower())


def ngrams(toks: list[str], n: int) -> list[tuple[str, ...]]:
    return [tuple(toks[i : i + n]) for i in range(len(toks) - n + 1)]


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
    ap.add_argument(
        "--n", type=int, default=6, help="n-gram length in words (default 6)"
    )
    ap.add_argument("--json", action="store_true", dest="as_json")
    args = ap.parse_args()

    if not 2 <= args.n <= 50:
        print(f"invalid --n {args.n}: expected 2-50", file=sys.stderr)
        return 2
    try:
        src = args.source.read_text(encoding="utf-8", errors="replace")
        rew = args.rewrite.read_text(encoding="utf-8", errors="replace")
    except OSError as e:
        print(f"cannot read input: {e}", file=sys.stderr)
        return 2

    src_toks = tokens(src)
    rew_toks = tokens(rew)
    src_grams = set(ngrams(src_toks, args.n))
    rew_grams = ngrams(rew_toks, args.n)
    total = len(rew_grams)
    shared = sum(1 for g in rew_grams if g in src_grams)
    share = shared / total if total else 0.0
    warn = total > 0 and share >= THRESHOLD
    percent = 100 * share

    if args.as_json:
        print(
            json.dumps(
                {
                    "source": str(args.source),
                    "rewrite": str(args.rewrite),
                    "n": args.n,
                    "source_tokens": len(src_toks),
                    "rewrite_tokens": len(rew_toks),
                    "rewrite_ngrams": total,
                    "shared_ngrams": shared,
                    "shared_share": round(share, 4),
                    "shared_percent": round(percent, 1),
                    "threshold": THRESHOLD,
                    "warn": warn,
                    "verdict": (
                        "no n-grams to compare"
                        if total == 0
                        else ("light edit" if warn else "below threshold")
                    ),
                },
                indent=2,
            )
        )
        return 1 if warn else 0

    if total == 0:
        print(
            f"overlap: rewrite has {len(rew_toks)} word token(s), fewer than "
            f"n={args.n}; no {args.n}-grams to compare"
        )
        return 0
    print(f"overlap: {len(src_toks)} source tokens, {len(rew_toks)} rewrite tokens")
    print(f"shared {args.n}-grams: {percent:.0f}% ({shared}/{total})")
    if warn:
        print(
            f"WARN: {percent:.0f}% of the rewrite's {args.n}-grams come from the "
            "source (>= 50%) — reads as a light edit — re-derive structurally"
        )
        return 1
    print(f"OK: below the {THRESHOLD:.0%} light-edit threshold")
    return 0


if __name__ == "__main__":
    sys.exit(main())
