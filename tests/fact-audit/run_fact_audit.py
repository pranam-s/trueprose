#!/usr/bin/env python3
"""Runner for the pinned external fact checker (factalign.py).

Wraps repos/hfa-fact-audit/factalign.py (zwang-devv/humanizer-fact-audit,
pinned; see tests/fact-audit/NOTES.md) around source/rewrite pairs, then
summarizes how many checkable units each rewrite keeps or alters.
Stdlib only. Standalone tool: not part of the installed skill package.

Input modes (choose one):
  --manifest FILE     TSV lines id<TAB>source<TAB>rewrite ('#' comments and
                      blank lines are skipped). Relative paths resolve against
                      --root (default: repository root).
  --pair ID=SRC::RW   one pair; repeatable. Relative paths resolve against --root.
  --pairs-dir DIR     a directory of pairs, either layout:
                        DIR/<id>/source.<ext> + DIR/<id>/rewrite.<ext>   (subdirs)
                        DIR/<id>.source.<ext> + DIR/<id>.rewrite.<ext>   (flat)
  --pairs-jsonl FILE  an existing pairs.jsonl ({"id","source","rewrite"} per line).

Rewrite preprocessing before the checker sees it:
  - HTML comments <!-- ... --> are removed by default: end notes are not part
    of the rewrite, and quoted phrases inside them would create phantom quote
    units. --keep-html-comments disables the removal.
  - --strip-note-prefix TEXT additionally drops everything from the first
    line that begins with TEXT to the end of the rewrite (plain-text end notes).
  Sources are fed verbatim, unless --strip-source-title is given: it drops a
  leading Markdown '# ' title line (corpus file labels such as "# Draft 1 - ...")
  and the blank lines after it, so the label's number is not read as a fact.

Outputs written to --out-dir:
  pairs.jsonl    {"id","source","rewrite"} per line, exactly as fed to the checker
  units.jsonl    raw factalign.py output (one line per pair)
  results.json   input hashes, run metadata, per-pair and overall summary

Unit definitions (factalign.py v1; arXiv:2611.00359 section 3.2):
  num    numbers and dates written as digits or number words, compared by value
         (years are dates; weekday names and month names are units too)
  ent    PERSON and ORG names from spaCy en_core_web_sm 3.8.0; kept if the
         surname, a variant or acronym, or a distinctive token survives
  quote  quoted spans of at least 3 words, kept only if they reappear verbatim
         (case, punctuation and whitespace ignored)
  kept   the checker says the source unit survives; altered = not kept.
  The checker is retention-only: it cannot see added or invented facts.

Examples:
  python tests/fact-audit/run_fact_audit.py --manifest tests/fact-audit/corpus/manifest.tsv \
      --strip-source-title --strip-note-prefix "Unsupported claims removed" \
      --out-dir tests/fact-audit/corpus
  python tests/fact-audit/run_fact_audit.py --pairs-dir sealed/pairs --out-dir sealed/out --json
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

BASE = Path(__file__).resolve().parent
ROOT = BASE.parent.parent

TOOL_REPO = "https://github.com/zwang-devv/humanizer-fact-audit"
PAPER_URL = "https://arxiv.org/html/2611.00359"
DEFAULT_TOOL = ROOT / "repos" / "hfa-fact-audit" / "factalign.py"

GROUPS = ("num", "ent", "quote")
HEADINGS = {
    "num": "numbers/dates",
    "ent": "names",
    "quote": "quotes",
    "all": "all units",
}
HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.S)
FLAT_PAIR_RE = re.compile(r"^(?P<id>.+)\.(?P<role>source|rewrite)(?:\.[^.]*)?$")


def die(msg: str) -> None:
    sys.stderr.write(f"error: {msg}\n")
    raise SystemExit(2)


def default_python() -> Path:
    for tail in ("Scripts/python.exe", "bin/python"):
        p = BASE / "venv" / tail
        if p.exists():
            return p
    return (
        BASE
        / "venv"
        / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")
    )


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_text(s: str) -> str:
    return sha256_bytes(s.encode("utf-8"))


def rel_path(p: Path | str) -> str:
    rp = Path(p).resolve()
    try:
        return rp.relative_to(ROOT).as_posix()
    except ValueError:
        return rp.as_posix()


def resolve(p: str, root: Path) -> Path:
    q = Path(p).expanduser()
    return q if q.is_absolute() else (root / q)


def read_text_file(p: Path) -> str:
    if not p.is_file():
        die(f"file not found: {p}")
    return p.read_text(encoding="utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")


@dataclass
class Spec:
    id: str
    source_path: Path | None = None
    rewrite_path: Path | None = None
    source_text: str | None = None
    rewrite_text: str | None = None


def _add(by_id: dict[str, Spec], spec: Spec, origin: str) -> None:
    if not spec.id:
        die(f"{origin}: empty pair id")
    if spec.id in by_id:
        die(f"{origin}: duplicate pair id {spec.id!r}")
    by_id[spec.id] = spec


def specs_from_manifest(path: Path, root: Path) -> list[Spec]:
    by_id: dict[str, Spec] = {}
    order: list[str] = []
    for lineno, raw in enumerate(read_text_file(path).splitlines(), 1):
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        parts = raw.split("\t")
        if len(parts) != 3:
            die(
                f"{rel_path(path)}:{lineno}: expected 3 tab-separated fields (id, source, rewrite), got {len(parts)}"
            )
        pid, src, rw = (x.strip() for x in parts)
        if not pid or not src or not rw:
            die(f"{rel_path(path)}:{lineno}: empty field")
        _add(
            by_id,
            Spec(pid, resolve(src, root), resolve(rw, root)),
            f"{rel_path(path)}:{lineno}",
        )
        order.append(pid)
    if not order:
        die(f"{rel_path(path)}: no pairs")
    return [by_id[k] for k in order]


def specs_from_pair_args(values: list[str], root: Path) -> list[Spec]:
    by_id: dict[str, Spec] = {}
    for v in values:
        if "=" not in v:
            die(f"--pair expects ID=SOURCE::REWRITE, got: {v}")
        pid, rest = v.split("=", 1)
        if "::" not in rest:
            die(f"--pair expects ID=SOURCE::REWRITE, got: {v}")
        src, rw = rest.split("::", 1)
        pid, src, rw = pid.strip(), src.strip(), rw.strip()
        if not pid or not src or not rw:
            die(f"--pair expects ID=SOURCE::REWRITE, got: {v}")
        _add(by_id, Spec(pid, resolve(src, root), resolve(rw, root)), "--pair")
    return list(by_id.values())


def specs_from_pairs_dir(d: Path) -> list[Spec]:
    if not d.is_dir():
        die(f"pairs directory not found: {d}")
    roles: dict[str, dict[str, Path]] = {}

    def put(pid: str, role: str, path: Path) -> None:
        slot = roles.setdefault(pid, {})
        if role in slot:
            die(
                f"pair {pid!r}: more than one {role} file ({rel_path(slot[role])}, {rel_path(path)})"
            )
        slot[role] = path

    for entry in sorted(d.iterdir(), key=lambda p: p.name.lower()):
        if entry.name.startswith(".") or entry.name == "__pycache__":
            continue
        if entry.is_file():
            m = FLAT_PAIR_RE.match(entry.name)
            if m:
                put(m.group("id"), m.group("role"), entry)
        elif entry.is_dir():
            srcs = sorted(
                p
                for p in entry.iterdir()
                if p.is_file() and p.name.lower().startswith("source")
            )
            rws = sorted(
                p
                for p in entry.iterdir()
                if p.is_file() and p.name.lower().startswith("rewrite")
            )
            if not srcs and not rws:
                continue
            if len(srcs) != 1 or len(rws) != 1:
                die(
                    f"pair dir {rel_path(entry)}: need exactly one source* and one rewrite* file "
                    f"(found {len(srcs)} and {len(rws)})"
                )
            put(entry.name, "source", srcs[0])
            put(entry.name, "rewrite", rws[0])
    if not roles:
        die(
            f"no pairs found in {d} (expected <id>/source.* + <id>/rewrite.* "
            f"or <id>.source.* + <id>.rewrite.*)"
        )
    out = []
    for pid in sorted(roles):
        slot = roles[pid]
        for role in ("source", "rewrite"):
            if role not in slot:
                die(f"pair {pid!r}: missing {role} file")
        out.append(Spec(pid, slot["source"], slot["rewrite"]))
    return out


def specs_from_pairs_jsonl(path: Path) -> list[Spec]:
    by_id: dict[str, Spec] = {}
    order: list[str] = []
    for lineno, raw in enumerate(read_text_file(path).splitlines(), 1):
        if not raw.strip():
            continue
        try:
            rec = json.loads(raw)
        except json.JSONDecodeError as e:
            die(f"{rel_path(path)}:{lineno}: bad JSON: {e}")
        pid = rec.get("id") or rec.get("item_id")
        if (
            not pid
            or not isinstance(rec.get("source"), str)
            or not isinstance(rec.get("rewrite"), str)
        ):
            die(f"{rel_path(path)}:{lineno}: each line needs id, source, rewrite")
        _add(
            by_id,
            Spec(str(pid), source_text=rec["source"], rewrite_text=rec["rewrite"]),
            f"{rel_path(path)}:{lineno}",
        )
        order.append(str(pid))
    if not order:
        die(f"{rel_path(path)}: no pairs")
    return [by_id[k] for k in order]


def preprocess_rewrite(
    text: str, *, keep_html_comments: bool, note_prefix: str | None
) -> tuple[str, dict]:
    """Strip end-note material from a rewrite before it is fed to the checker."""
    meta = {"html_comments_removed": 0, "note_paragraph_removed": 0, "chars_removed": 0}
    before = len(text)
    if not keep_html_comments:
        text, n = HTML_COMMENT_RE.subn("", text)
        meta["html_comments_removed"] = n
    if note_prefix:
        m = re.search(r"(?m)^[ \t]*" + re.escape(note_prefix), text)
        if m:
            text = text[: m.start()]
            meta["note_paragraph_removed"] = 1
    if text.strip():
        text = text.rstrip() + "\n"
    meta["chars_removed"] = before - len(text)
    return text, meta


def strip_source_title(pid: str, text: str) -> tuple[str, dict]:
    """Drop a leading Markdown '# ' title line (a corpus file label) and the blank lines after it."""
    m = re.match(r"# [^\n]*\n+", text)
    if not m:
        die(
            f"pair {pid}: --strip-source-title needs the source to start with a Markdown '# ' title line"
        )
    out = text[m.end() :]
    return out, {
        "title_dropped": text[: m.end()].strip(),
        "chars_removed": len(text) - len(out),
    }


def build_inputs(
    specs: list[Spec], args: argparse.Namespace, root: Path
) -> tuple[list[dict], list[dict]]:
    records: list[dict] = []
    inputs: list[dict] = []
    for spec in specs:
        if spec.source_path is not None and spec.rewrite_path is not None:
            source_raw = read_text_file(spec.source_path)
            rewrite_raw = read_text_file(spec.rewrite_path)
            source_sha = sha256_bytes(spec.source_path.read_bytes())
            rewrite_sha = sha256_bytes(spec.rewrite_path.read_bytes())
            source_file, rewrite_file = (
                rel_path(spec.source_path),
                rel_path(spec.rewrite_path),
            )
        else:
            source_raw = spec.source_text or ""
            rewrite_raw = spec.rewrite_text or ""
            source_sha, rewrite_sha = sha256_text(source_raw), sha256_text(rewrite_raw)
            source_file = rewrite_file = None
        rewrite_fed, rewrite_strip = preprocess_rewrite(
            rewrite_raw,
            keep_html_comments=args.keep_html_comments,
            note_prefix=args.strip_note_prefix,
        )
        source_fed, source_strip = source_raw, None
        if args.strip_source_title:
            source_fed, source_strip = strip_source_title(spec.id, source_raw)
        records.append({"id": spec.id, "source": source_fed, "rewrite": rewrite_fed})
        inputs.append(
            {
                "id": spec.id,
                "source_file": source_file,
                "rewrite_file": rewrite_file,
                "source_sha256": source_sha,
                "rewrite_sha256": rewrite_sha,
                "source_fed_sha256": sha256_text(source_fed),
                "rewrite_fed_sha256": sha256_text(rewrite_fed),
                "source_words": len(re.findall(r"\S+", source_fed)),
                "rewrite_words": len(re.findall(r"\S+", rewrite_fed)),
                "source_strip": source_strip,
                "rewrite_strip": rewrite_strip,
            }
        )
    return records, inputs


def write_jsonl(path: Path, records: list[dict]) -> None:
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        for rec in records:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")


def blank_counts() -> dict:
    return {"units": 0, "kept": 0, "altered": 0}


def _bump(bucket: dict, kept: bool) -> None:
    bucket["units"] += 1
    bucket["kept" if kept else "altered"] += 1


def summarize_units(pid: str, units: list[dict]) -> dict:
    groups = {g: blank_counts() for g in GROUPS}
    num_detail = {"number": blank_counts(), "date": blank_counts()}
    altered_units: list[dict] = []
    for u in units:
        g = u.get("group")
        if g not in groups:
            die(f"pair {pid}: unknown unit group {g!r}")
        kept = bool(u.get("kept"))
        _bump(groups[g], kept)
        if g == "num":
            key = u.get("key") or []
            kind = "date" if (key and key[0] in ("date", "weekday")) else "number"
            _bump(num_detail[kind], kept)
        if not kept:
            item = {
                "group": g,
                "surface": u.get("surface", ""),
                "evidence": u.get("evidence", ""),
            }
            if "label" in u:
                item["label"] = u["label"]
            altered_units.append(item)
    n_units = sum(c["units"] for c in groups.values())
    n_kept = sum(c["kept"] for c in groups.values())
    return {
        "id": pid,
        "units": n_units,
        "kept": n_kept,
        "altered": n_units - n_kept,
        "groups": groups,
        "num_detail": num_detail,
        "altered_units": altered_units,
    }


def git_head(repo: Path) -> str | None:
    try:
        proc = subprocess.run(
            ["git", "-C", str(repo), "rev-parse", "HEAD"],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
    except OSError:
        return None
    if proc.returncode != 0:
        return None
    return proc.stdout.strip() or None


def plural(n: int, word: str) -> str:
    return f"{n} {word}" if n == 1 else f"{n} {word}s"


def short(text: str, limit: int) -> str:
    text = " ".join(str(text).split())
    return text if len(text) <= limit else text[: limit - 1] + "\u2026"


def format_table(results: dict) -> str:
    tool = results["tool"]
    commit = str(tool.get("commit") or "unknown")
    lines = [
        f"factalign {tool.get('version') or '?'} | {TOOL_REPO} @ {commit} | kept/altered checkable source units per pair",
        "",
    ]
    header = ["pair"] + [HEADINGS[g] for g in GROUPS] + [HEADINGS["all"], "result"]
    rows: list[list[str]] = []
    for p in results.get("pairs", []):
        row = [p["id"]]
        row += [f"{p['groups'][g]['kept']}/{p['groups'][g]['altered']}" for g in GROUPS]
        if p["units"] == 0:
            verdict = "no units"
        elif p["altered"] == 0:
            verdict = "clean"
        else:
            verdict = f"{p['altered']} altered"
        row += [f"{p['kept']}/{p['altered']}", verdict]
        rows.append(row)
    o = results.get("overall")
    if o is not None:
        row = [f"OVERALL ({plural(o['pairs'], 'pair')})"]
        row += [f"{o['groups'][g]['kept']}/{o['groups'][g]['altered']}" for g in GROUPS]
        row += [
            f"{o['kept']}/{o['altered']}",
            f"{o['pairs_with_altered_unit']}/{o['pairs']} {'pair' if o['pairs'] == 1 else 'pairs'} altered",
        ]
        rows.append(row)
    if not rows:
        lines.append("(no pairs summarized: the checker did not produce units)")
    else:
        widths = [max(len(r[i]) for r in rows + [header]) for i in range(len(header))]

        def fmt(cells: list[str]) -> str:
            return "  ".join(
                c.ljust(widths[i]) if i == 0 else c.rjust(widths[i])
                for i, c in enumerate(cells)
            ).rstrip()

        lines.append(fmt(header))
        lines.append("  ".join("-" * w for w in widths))
        for r in rows:
            lines.append(fmt(r))
    lines += [
        "",
        "Cells are kept/altered units. Groups follow factalign.py v1: numbers/dates = digits, number words,",
        "dates and weekdays, compared by value; names = spaCy PERSON/ORG entities, kept if surname, variant,",
        "acronym or a distinctive token survives; quotes = quoted spans of >=3 words kept verbatim (case,",
        "punctuation and whitespace ignored). Retention only: the checker cannot see added or invented facts.",
    ]
    handled = [u for p in results.get("pairs", []) for u in p.get("altered_units", [])]
    if handled:
        lines.append("")
        lines.append("Altered units (for hand adjudication):")
        for p in results.get("pairs", []):
            for u in p.get("altered_units", []):
                extra = f" [{u['label']}]" if u.get("label") else ""
                lines.append(
                    f"  {p['id']}: {u['group']}{extra} {short(u.get('surface', ''), 70)!r} ({u.get('evidence', '')})"
                )
    return "\n".join(lines)


def parse_args(argv: list[str] | None) -> argparse.Namespace:
    ap = argparse.ArgumentParser(
        prog="run_fact_audit.py",
        description="Run the pinned factalign.py checker on source/rewrite pairs and summarize kept/altered units.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__.split("Examples:\n", 1)[1] if "Examples:\n" in __doc__ else None,
    )
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument(
        "--manifest",
        type=Path,
        metavar="FILE",
        help="TSV lines: id<TAB>source<TAB>rewrite",
    )
    src.add_argument(
        "--pair", action="append", metavar="ID=SRC::RW", help="one pair; repeatable"
    )
    src.add_argument(
        "--pairs-dir",
        type=Path,
        metavar="DIR",
        help="directory of pairs (subdir or flat layout)",
    )
    src.add_argument(
        "--pairs-jsonl", type=Path, metavar="FILE", help="existing pairs.jsonl to reuse"
    )
    ap.add_argument(
        "--out-dir",
        type=Path,
        required=True,
        help="directory for pairs.jsonl, units.jsonl, results.json",
    )
    ap.add_argument(
        "--root",
        type=Path,
        default=ROOT,
        help="base for relative paths in --manifest/--pair (default: repository root)",
    )
    ap.add_argument(
        "--tool",
        type=Path,
        default=DEFAULT_TOOL,
        help="factalign.py path (default: pinned clone)",
    )
    ap.add_argument(
        "--python",
        type=Path,
        default=None,
        help="interpreter for the checker (default: tests/fact-audit/venv)",
    )
    ap.add_argument(
        "--strip-note-prefix",
        metavar="TEXT",
        default=None,
        help="also cut the rewrite from the first line starting with TEXT to its end (plain-text end notes)",
    )
    ap.add_argument(
        "--keep-html-comments",
        action="store_true",
        help="do not strip <!-- ... --> from rewrites",
    )
    ap.add_argument(
        "--strip-source-title",
        action="store_true",
        help="drop a leading Markdown '# ' title line from each source (corpus file labels such as '# Draft 1 - ...')",
    )
    ap.add_argument(
        "--json",
        action="store_true",
        help="print the results JSON object to stdout instead of the table",
    )
    return ap.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    root = args.root.resolve()
    tool = args.tool.resolve()
    python = (args.python or default_python()).resolve()
    if not tool.is_file():
        die(
            f"checker not found: {tool} (clone zwang-devv/humanizer-fact-audit into {rel_path(DEFAULT_TOOL.parent)})"
        )
    if not python.exists():
        die(
            f"checker interpreter not found: {python}\n"
            "create the environment with: uv venv tests/fact-audit/venv --python 3.12.10 && "
            "uv pip install --python tests/fact-audit/venv/Scripts/python.exe -r repos/hfa-fact-audit/requirements.txt "
            "(see tests/fact-audit/NOTES.md and requirements.lock.txt; repos/ is not shipped)"
        )

    if args.manifest:
        manifest = args.manifest
        if (
            not manifest.is_absolute()
            and not manifest.is_file()
            and (root / manifest).is_file()
        ):
            manifest = root / manifest
        specs = specs_from_manifest(manifest, root)
    elif args.pair:
        specs = specs_from_pair_args(args.pair, root)
    elif args.pairs_dir:
        specs = specs_from_pairs_dir(args.pairs_dir)
    else:
        specs = specs_from_pairs_jsonl(args.pairs_jsonl)

    out_dir = args.out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    pairs_path = out_dir / "pairs.jsonl"
    units_path = out_dir / "units.jsonl"
    results_path = out_dir / "results.json"

    records, inputs = build_inputs(specs, args, root)
    write_jsonl(pairs_path, records)
    if units_path.exists():
        units_path.unlink()  # never summarize a stale units file

    cmd = [str(python), str(tool), "--in", str(pairs_path), "--out", str(units_path)]
    proc = subprocess.run(
        cmd,
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )

    display_cmd = [
        rel_path(python),
        rel_path(tool),
        "--in",
        rel_path(pairs_path),
        "--out",
        rel_path(units_path),
    ]
    try:
        pyver = subprocess.run(
            [str(python), "--version"], capture_output=True, text=True, encoding="utf-8"
        )
        python_version = (pyver.stdout or pyver.stderr).strip()
    except OSError:
        python_version = ""
    results: dict = {
        "schema": "fact-audit-results/1",
        "runner": rel_path(Path(__file__)),
        "runner_command": list(sys.argv),
        "tool": {
            "repo": TOOL_REPO,
            "paper": PAPER_URL,
            "commit": git_head(tool.parent),
            "file": rel_path(tool),
            "sha256": sha256_bytes(tool.read_bytes()),
            "version": None,
        },
        "environment": {
            "python": python_version,
            "python_executable": rel_path(python),
        },
        "factalign_command": display_cmd,
        "factalign_exit": proc.returncode,
        "tool_errors": proc.stderr.strip(),
        "preprocessing": {
            "rewrite_html_comments": "kept" if args.keep_html_comments else "stripped",
            "rewrite_note_prefix": args.strip_note_prefix,
            "source_title": "stripped" if args.strip_source_title else "kept",
        },
        "inputs": inputs,
        "pairs": [],
        "overall": None,
    }

    if proc.returncode == 0 and units_path.is_file():
        try:
            rows = [
                json.loads(line)
                for line in read_text_file(units_path).splitlines()
                if line.strip()
            ]
        except json.JSONDecodeError as e:
            die(f"bad checker output in {rel_path(units_path)}: {e}")
        if len(rows) != len(records):
            die(f"checker wrote {len(rows)} lines for {len(records)} pairs")
        by_id = {r.get("item_id"): r for r in rows}
        versions = sorted(
            {str(r.get("version")) for r in rows if r.get("version") is not None}
        )
        results["tool"]["version"] = "/".join(versions) or None
        pair_summaries: list[dict] = []
        for rec in records:
            row = by_id.get(rec["id"])
            if row is None:
                die(f"checker output has no line for pair {rec['id']!r}")
            pair_summaries.append(summarize_units(rec["id"], row.get("units", [])))
        overall = {
            "pairs": len(pair_summaries),
            "pairs_with_units": sum(1 for p in pair_summaries if p["units"] > 0),
            "pairs_with_altered_unit": sum(
                1 for p in pair_summaries if p["altered"] > 0
            ),
            "units": 0,
            "kept": 0,
            "altered": 0,
            "groups": {g: blank_counts() for g in GROUPS},
            "num_detail": {"number": blank_counts(), "date": blank_counts()},
        }
        for p in pair_summaries:
            overall["units"] += p["units"]
            overall["kept"] += p["kept"]
            overall["altered"] += p["altered"]
            for g in GROUPS:
                for k in ("units", "kept", "altered"):
                    overall["groups"][g][k] += p["groups"][g][k]
            for kind in ("number", "date"):
                for k in ("units", "kept", "altered"):
                    overall["num_detail"][kind][k] += p["num_detail"][kind][k]
        results["pairs"] = pair_summaries
        results["overall"] = overall

    with open(results_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(results, ensure_ascii=False, indent=2) + "\n")

    if args.json:
        sys.stdout.write(json.dumps(results, ensure_ascii=True, indent=2) + "\n")
    else:
        print(format_table(results))
        print("")
        print(
            f"wrote {rel_path(pairs_path)}, {rel_path(units_path)}, {rel_path(results_path)}"
        )
    if proc.returncode != 0:
        sys.stderr.write(
            f"error: factalign.py exited with code {proc.returncode}\n{proc.stderr}\n"
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
