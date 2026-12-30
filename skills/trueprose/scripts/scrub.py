#!/usr/bin/env python3
"""scrub.py — deterministic character scrub for a text file.

Dry run by default: lists every change it would make. --write applies them.
Stdlib only.

Fixes, and nothing else:
  - zero-width characters (U+200B, U+200C, U+200D, U+2060, U+FEFF)
  - bidi controls and marks (U+061C, U+200E, U+200F, U+202A-U+202E,
    U+2066-U+2069)
  - variation selectors (U+FE00-U+FE0F, U+E0100-U+E01EF)
  - non-breaking spaces -> ordinary spaces (U+00A0)
  - curly quotes -> straight quotes
  - utm_* tracking parameters removed from http(s) URLs
  - a leading BOM removed

Fenced code blocks and inline code spans are preserved verbatim. Dashes are
not touched: dash style is a writing choice, not character corruption. Curly
quotes are converted unconditionally; if they are house style, skip --write.

Usage:
    python3 scripts/scrub.py FILE [--write] [--json]

Exit codes: 0 = done (with or without changes), 2 = usage/IO error.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ZERO_WIDTH = "\u200b\u200c\u200d\u2060\ufeff"
BIDI = "\u061c\u200e\u200f\u202a\u202b\u202c\u202d\u202e\u2066\u2067\u2068\u2069"
VARIATION = re.compile("[\ufe00-\ufe0f\U000e0100-\U000e01ef]")

QUOTES = {
    "\u201c": '"',
    "\u201d": '"',
    "\u201e": '"',
    "\u201f": '"',
    "\u2018": "'",
    "\u2019": "'",
    "\u201a": "'",
    "\u201b": "'",
}

FENCE_OPEN = re.compile(r"^[ \t]{0,3}(`{3,}|~{3,})")
FENCE_CLOSE = re.compile(r"^[ \t]{0,3}(`{3,}|~{3,})[ \t]*$")
INLINE = re.compile(r"(?<!`)(`+)(?!`)([^\n]+?)(?<!`)\1(?!`)")
URL = re.compile(r"https?://[^\s<>\"')\]]+")


def _fence_step(
    line: str, in_fence: bool, fence_char: str, fence_len: int
) -> tuple[bool, str, int, bool]:
    """Advance Markdown fence state for one line (CommonMark length rules)."""
    line = line.rstrip("\r\n")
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


def decode(path: Path) -> tuple[str, str, bool]:
    raw = path.read_bytes()
    if raw.startswith((b"\xff\xfe", b"\xfe\xff")):
        raise OSError("UTF-16 input is not supported; convert to UTF-8 first")
    bom = raw.startswith(b"\xef\xbb\xbf")
    if bom:
        raw = raw[3:]
    for enc in ("utf-8", "cp1252"):
        try:
            return raw.decode(enc), enc, bom
        except UnicodeDecodeError:
            continue
    raise OSError("input is neither valid UTF-8 nor cp1252")


def strip_utm(url: str) -> tuple[str, int]:
    if "?" not in url:
        return url, 0
    base, _, query = url.partition("?")
    fragment = ""
    if "#" in query:
        query, _, fragment = query.partition("#")
    parts = query.split("&")
    kept = [p for p in parts if p and not p.lower().startswith("utm_")]
    removed = sum(1 for p in parts if p and p.lower().startswith("utm_"))
    if not removed:
        return url, 0
    new = base
    if kept:
        new += "?" + "&".join(kept)
    if fragment:
        new += "#" + fragment
    return new, removed


def scrub_segment(seg: str, line_no: int, add) -> str:
    for kind, chars, label in (
        ("zero_width", ZERO_WIDTH, "removed"),
        ("bidi", BIDI, "removed"),
    ):
        n = sum(seg.count(c) for c in chars)
        if n:
            seg = "".join(c for c in seg if c not in chars)
            add(line_no, kind, n, label, "")

    n = len(VARIATION.findall(seg))
    if n:
        seg = VARIATION.sub("", seg)
        add(line_no, "variation_selector", n, "removed", "")

    n = seg.count("\u00a0")
    if n:
        seg = seg.replace("\u00a0", " ")
        add(line_no, "nbsp", n, "U+00A0", "space")

    n = sum(seg.count(c) for c in QUOTES)
    if n:
        for curly, straight in QUOTES.items():
            seg = seg.replace(curly, straight)
        add(line_no, "curly_quotes", n, "curly", "straight")

    pos = 0
    while True:
        m = URL.search(seg, pos)
        if not m:
            break
        url = m.group(0)
        tail = ""
        while url and url[-1] in ".,;:":
            tail = url[-1] + tail
            url = url[:-1]
        new, removed = strip_utm(url)
        if removed:
            seg = seg[: m.start()] + new + tail + seg[m.end() :]
            add(line_no, "url_tracking", removed, url, new)
            pos = m.start() + len(new) + len(tail)
        else:
            pos = m.end()
    return seg


def scrub_line(line: str, line_no: int, add) -> str:
    out: list[str] = []
    pos = 0
    for m in INLINE.finditer(line):
        out.append(scrub_segment(line[pos : m.start()], line_no, add))
        out.append(m.group(0))
        pos = m.end()
    out.append(scrub_segment(line[pos:], line_no, add))
    return "".join(out)


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except AttributeError:
        pass
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument("file", type=Path)
    ap.add_argument(
        "--write", action="store_true", help="apply the fixes (default: dry run)"
    )
    ap.add_argument("--json", action="store_true", dest="as_json")
    args = ap.parse_args()

    try:
        text, encoding_used, had_bom = decode(args.file)
    except OSError as e:
        print(f"cannot read {args.file}: {e}", file=sys.stderr)
        return 2

    changes: list[dict] = []
    index: dict[tuple[int, str, str], dict] = {}

    def add(line_no: int, kind: str, count: int, before: str, after: str) -> None:
        key = (line_no, kind, before if kind == "url_tracking" else "")
        if key in index:
            index[key]["count"] += count
        else:
            index[key] = {
                "line": line_no,
                "kind": kind,
                "count": count,
                "before": before,
                "after": after,
            }
            changes.append(index[key])

    if had_bom:
        add(1, "bom", 1, "U+FEFF", "")

    out: list[str] = []
    in_fence, fence_char, fence_len = False, "", 0
    for line_no, line in enumerate(text.splitlines(keepends=True), 1):
        in_fence, fence_char, fence_len, is_fence = _fence_step(
            line, in_fence, fence_char, fence_len
        )
        if is_fence or in_fence:
            out.append(line)
            continue
        out.append(scrub_line(line, line_no, add))
    new_text = "".join(out)
    total = sum(c["count"] for c in changes)

    if args.as_json:
        print(
            json.dumps(
                {
                    "file": str(args.file),
                    "encoding": encoding_used,
                    "bom": had_bom,
                    "write": args.write,
                    "changes": changes,
                    "total": total,
                },
                indent=2,
                ensure_ascii=False,
            )
        )
    else:
        print(f"{args.file}:")
        for c in changes:
            detail = ""
            if c["kind"] == "url_tracking":
                detail = f": {c['before']} -> {c['after']}"
            elif c["kind"] == "nbsp":
                detail = ": U+00A0 -> space"
            elif c["kind"] == "curly_quotes":
                detail = ": curly -> straight"
            print(f"  line {c['line']}: {c['kind']} x{c['count']}{detail}")
        if not changes:
            print("  clean: no character fixes needed")

    if total and args.write:
        try:
            args.file.write_bytes(new_text.encode(encoding_used))
        except (OSError, UnicodeEncodeError) as e:
            print(f"cannot write {args.file}: {e}", file=sys.stderr)
            return 2
        if not args.as_json:
            print(f"  applied: {total} change(s) written")
    elif not args.as_json:
        if total:
            print(f"  dry run: {total} change(s); re-run with --write to apply")
        elif args.write:
            print("  nothing to apply; file unchanged")
        else:
            print("  dry run: nothing to apply")

    return 0


if __name__ == "__main__":
    sys.exit(main())
