#!/usr/bin/env python3
"""shape_stats.py — countable shape and lexicon meter for the trueprose skill.

Scores a text against the skill's shape floors/ceilings (SKILL.md, "Shape")
and scans for lexicon hits. Stdlib only; no dependencies.

Usage:
    python3 scripts/shape_stats.py FILE [--json] [--lexicon FILE]
            [--lexicon-md references/lexicon.md] [--register default]
            [--band 10-20] [--strict]

Checks are split into FAILURES (mechanical facts: dash budgets, curly
quotes, residue phrases, shape floors/ceilings, lexicon clusters) and
WARNINGS (judgment calls: lone lexicon hits, semicolons in working prose,
decorative formatting). Exit codes: 0 = no failures, 1 = failures (or
warnings under --strict), 2 = usage/IO error.

A composite score is also reported: 100 minus 15 per failure and 3 per
warning, floored at 0, capped at 90 when shape checks are skipped. It
summarizes the verdict for dashboards; PASS/FAIL remains the gate, and the
number is a QA indicator, not a detector.

Shape checks run on prose of 80+ words with 6+ sentences; shorter texts
report shape as "skipped" and only the mechanical checks apply. The
embedded lexicon tracks references/lexicon.md; --lexicon-md parses that
file's bullet lists directly (best effort).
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
]

CODE_FENCE = re.compile(r"```.*?```", re.DOTALL)
INLINE_CODE = re.compile(r"`[^`]*`")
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


def prose_lines(raw: str) -> list[tuple[str, bool]]:
    """Return (merged_line, was_bullet) pairs with noise removed and wrapped
    paragraphs joined. Structural standalone lines — salutations, signatures,
    subject lines: a single-line paragraph that is short and has no end
    punctuation — are dropped like headings."""
    text = CODE_FENCE.sub(" ", raw)
    text = INLINE_CODE.sub(" ", text)
    out = []
    for block in re.split(r"\n\s*\n", text):
        lines = [l.strip() for l in block.splitlines() if l.strip()]
        if not lines:
            continue
        merged: list[tuple[str, bool]] = []
        pending: list[str] = []
        for line in lines:
            if HEADING.match(line):
                continue
            if BULLET.match(line):
                merged.append((BULLET.sub("", line).strip(), True))
                continue
            pending.append(BULLET.sub("", line).strip())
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


def paragraph_arcs(text: str) -> tuple[int, int]:
    """Count (multi-sentence paragraphs, open-short-close-long paragraphs)."""
    multi = 0
    arc = 0
    for block in re.split(r"\n\s*\n", text):
        block = block.strip()
        if not block or BULLET.match(block) or HEADING.match(block):
            continue
        sents = sentences([(l, False) for l in block.splitlines()])
        if len(sents) < 3:
            continue
        multi += 1
        counts = [word_count(s) for s, _ in sents]
        if counts[0] <= FRAG + 2 and counts[-1] >= 20 and counts[-1] > 2 * counts[0]:
            arc += 1
    return multi, arc


def main() -> int:
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument("file", type=Path)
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
    args = ap.parse_args()

    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except AttributeError:
        pass

    try:
        lo, hi = (int(x) for x in args.band.split("-"))
        if not (0 < lo < hi <= 60):
            raise ValueError
    except ValueError:
        print(f"invalid --band {args.band!r}: expected e.g. 10-20", file=sys.stderr)
        return 2

    try:
        text, encoding_used = read_text(args.file)
        # Strip HTML comments before anything counts them (delimiters are
        # two hyphens and would fake dash hits in annotated files).
        text = re.sub(r"<!--.*?-->", " ", text, flags=re.DOTALL)
    except OSError as e:
        print(f"cannot read {args.file}: {e}", file=sys.stderr)
        return 2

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

    lines = prose_lines(text)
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

        multi, arcs = paragraph_arcs(text)
        st["paragraphs_multisent"] = multi
        st["paragraph_arcs_shortlong"] = arcs
        if multi >= 3 and arcs / multi > 0.5:
            warnings.append(
                f"paragraph arc: {arcs}/{multi} multi-sentence paragraphs open "
                "short and close long — vary the arcs"
            )

    # En dashes between non-space characters are joins (year ranges "1924–2004",
    # scores "11–1", compound names "A&M–Kingsville"), not rhetorical dashes.
    # Bench evidence (M4/Beemo, Dec 2026): counting them produced 3 human FPs.
    em_rhetorical = text.count("—")
    en_spaced = len(
        re.findall(r"(?<=\s)–(?=\s)|^–(?=\s)|(?<=\s)–$", text, re.MULTILINE)
    )
    punct = {
        "em_dash": em_rhetorical + en_spaced,
        "double_hyphen_dash": len(re.findall(r"(?<![-\w])--(?![-\w])", text)),
        "semicolon": text.count(";"),
        "curly_quotes": sum(text.count(c) for c in "\u201c\u201d\u2018\u2019"),
        "exclamation": text.count("!"),
        "mid_colons": len(re.findall(r"[a-z]:\s[a-z]", text)),
        "bold_labels": len(BOLD_LABEL.findall(text)),
        "emoji": len(EMOJI.findall(text)),
        "title_case_headings": len(
            re.findall(
                r"^#{1,6}[ \t]+(?:[A-Z][a-z]+[ \t&]+)+[A-Z][a-z]+", text, re.MULTILINE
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
            n = count_hits(text, phrase)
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

    # Machine artifacts: near-zero false positives, so scan hard.
    artifacts = {
        "zero_width": len(re.findall(r"[\u200b\u200c\u200d\u2060\ufeff]", text)),
        "variation_selectors": len(re.findall(r"[\ufe00-\ufe0f]", text)),
        "bidi_controls": len(re.findall(r"[\u202a-\u202e\u2066-\u2069]", text)),
        "utm_links": len(re.findall(r"[?&]utm_", text)),
        "non_ascii_letters": len(
            re.findall(
                r"[^\x00-\x7f\u2013\u2014\u2018\u2019\u201c\u201d\u00e9\u00a0-\u00ff…]",
                text,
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
        "parentheses": per_1k(text.count("(")),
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
        if st["shape"] == "run":
            print(f"  counts: {counts}")
            print(
                f"  mean {st['mean_sentence_len']}  stdev {st['stdev']}  cv {st['cv']}"
                f"  range {st['range']}  mid-band {st['mid_band_frac']}"
                f"  frags {st['fragments']} ({st['frag_per_150w']}/150w)"
            )
        else:
            print("  shape: SKIPPED (too short)")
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
