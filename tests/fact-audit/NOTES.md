# Fact-audit: external checker setup, c4 corpus run, and sealed set

Date: 2026-12-30. Shipped under `tests/fact-audit/`; all paths below are relative to the repository root. The c4 corpus run ships in `corpus/`, the sealed drafts and arm rewrites in `sealed/`, and the sealed-arm manifests and results in `arm-a/` and `arm-b/`. Paths under `repos/` and `tests/fact-audit/venv/` in the commands and `results.json` are the run environment, recreated by the commands below; neither directory ships.

## Tool and pin
- Checker: `zwang-devv/humanizer-fact-audit` (code MIT; `data/` is CC BY 4.0 and not used here), released with
  arXiv:2611.00359 "Humanized but Still True? Auditing Facts and Detection in AI-Text Humanizers" (Wang, Zhu, Chen).
  https://github.com/zwang-devv/humanizer-fact-audit · https://arxiv.org/html/2611.00359
- Clone: `gh repo clone zwang-devv/humanizer-fact-audit repos/hfa-fact-audit -- --depth 1`
- Pinned commit (HEAD, matches plan pin `b92fc42`): `b92fc42c49f82c8db9df1a72f31e515c74905f42`
  (2026-11-13, "Add arXiv link and citation entry (arXiv:2611.00359)"). Clone is clean.
- `factalign.py` sha256 `9ebcacc5449ce4304186669c738f3f287a0a12d3a89f66865850400ffbb05bc1`; checker `VERSION = "v1"`
  (stamped in every `units.jsonl` line).
- Upstream `requirements.txt`: numpy, `spacy==3.8.7`, `en_core_web_sm` 3.8.0 wheel
  (`https://github.com/explosion/spacy-models/releases/download/en_core_web_sm-3.8.0/en_core_web_sm-3.8.0-py3-none-any.whl`,
  sha256 `1932429db727d4bff3deed6b34cfc05df17794f4a52eeb26cf8928f7c1a0fb85`).

## Environment (`tests/fact-audit/venv`, uv 0.14.0)
- `uv venv tests/fact-audit/venv --python 3.12.10` -> CPython 3.12.10 (managed by uv).
- `uv pip install --python tests/fact-audit/venv/Scripts/python.exe -r repos/hfa-fact-audit/requirements.txt`
  installed `spacy 3.8.7`, `numpy 2.6.0`, `en-core-web-sm 3.8.0` (from the release wheel), `thinc 8.3.11`,
  `pydantic 2.14.4`, `typer 0.31.0`, `weasel 0.4.3`, `blis 1.3.4`, etc.
- **Workaround:** after that install `import spacy` failed with `ModuleNotFoundError: No module named 'click'`.
  spaCy 3.8.7's CLI imports `click` directly, but the resolved `typer 0.31.0` no longer depends on it.
  Fixed with `uv pip install --python tests/fact-audit/venv/Scripts/python.exe click` -> `click 8.5.1`.
  `spacy.load("en_core_web_sm")` then works (model 3.8.0, requires spaCy >=3.8.0,<3.9.0).
- Full freeze (44 packages): `tests/fact-audit/requirements.lock.txt` (`uv pip freeze`).

## Runner: `tests/fact-audit/run_fact_audit.py` (stdlib only)
- Inputs (one of): `--manifest FILE` (TSV `id<TAB>source<TAB>rewrite`, relative paths under `--root`, default repository
  root) · `--pair ID=SRC::RW` (repeatable) · `--pairs-dir DIR` (`DIR/<id>/source.*` + `DIR/<id>/rewrite.*`, or flat
  `DIR/<id>.source.*` + `DIR/<id>.rewrite.*`) · `--pairs-jsonl FILE`. Output dir via `--out-dir`.
- Runs `tests/fact-audit/venv/Scripts/python.exe repos/hfa-fact-audit/factalign.py --in <out>/pairs.jsonl --out <out>/units.jsonl`
  (cwd = repository root) with the resolved venv Python; writes `pairs.jsonl` (texts exactly as fed), `units.jsonl` (raw tool output),
  `results.json` (tool commit + file sha256, interpreter, command, per-input sha256/word counts/strip record, per-pair and
  overall counts, altered-unit list). Prints a kept/altered table; `--json` prints the results object to stdout (ASCII-escaped).
- Rewrite preprocessing before feeding: HTML comments `<!-- ... -->` stripped by default (`--keep-html-comments` disables);
  `--strip-note-prefix TEXT` drops the rewrite from the first line starting with TEXT to the end (plain-text end notes).
  Sources are verbatim unless `--strip-source-title` (drops a leading Markdown `# ` line). Pairs JSONL mode is supported.
- Summaries by the tool's three groups: `num` = numbers/dates (digits, number words, dates, weekdays; compared by value),
  `ent` = names (spaCy PERSON/ORG; surname, variant/acronym or distinctive token survives), `quote` = quoted spans of
  >=3 words kept verbatim (case/punctuation/whitespace ignored). `kept` = tool's `kept: true`; `altered` = not kept.
  Extra derived split `num_detail` (number vs date) is in `results.json` only.
- Runner self-checks (synthetic pairs in a temp dir, not saved): `--pairs-dir` both layouts, `--pair`, `--pairs-jsonl`
  (reproduced canonical pairs/overall), `--json`; a quoted phrase present only inside an HTML-comment end note is counted
  **kept** with `--keep-html-comments` and **altered** by default, the phantom-quote effect the stripping prevents.

## c4 corpus pairs: inputs and preprocessing
- Pairs: `tests/corpus/draft-{1..6}-*.md` -> `tests/rewrites/c4/c4-draft-{1..6}.md`; manifest
  `tests/fact-audit/corpus/manifest.tsv`; ids `c4-draft-1` .. `c4-draft-6`.
- **Rewrite notes are plain text, not HTML comments.** c4 rewrites end with a paragraph starting
  `Unsupported claims removed:` (c3 rewrites use `<!-- ... -->`; c4 does not). HTML-comment stripping removed 0 comments;
  `--strip-note-prefix "Unsupported claims removed"` drops the note paragraph from each rewrite (1 note per rewrite, 283–406
  chars). Control: keeping the notes changes no unit, the c4 notes contain no number, name or quoted span
  (notes-kept run yields the same unit list as notes-stripped).
- **Source labels are read as fact units.** Each draft opens with a file label `# Draft N — ... (AI-drafted, to be
  humanized)`; the tool reads `N` as a number unit, and the rewrites drop the label. Verbatim-source control:
  `1, 2, 4, 5, 6` flagged altered (`value-missing`) in 5/6 pairs (`3` escapes only because "3x faster" is also in draft 3).
  These are file-label artifacts, not content facts, so the canonical run passes `--strip-source-title` (drops the leading
  `# ` title line; the dropped string and chars are recorded per pair in `results.json` -> `inputs[].source_strip`).

## Exact commands
```powershell
# canonical run, PowerShell, cwd = repository root
tests\fact-audit\venv\Scripts\python.exe tests/fact-audit/run_fact_audit.py --manifest tests/fact-audit/corpus/manifest.tsv --strip-source-title --strip-note-prefix "Unsupported claims removed" --out-dir tests/fact-audit/corpus
```
- Checker subprocess (recorded in `results.json` -> `factalign_command`):
  `tests/fact-audit/venv/Scripts/python.exe repos/hfa-fact-audit/factalign.py --in tests/fact-audit/corpus/pairs.jsonl --out tests/fact-audit/corpus/units.jsonl`
- Exit 0; `stderr` empty; `tool_errors: ""`. Outputs: `pairs.jsonl` (6 lines), `units.jsonl` (6 lines), `results.json`.

## Results, c4 corpus (canonical: title lines + note paragraphs stripped)
Cells are kept/altered units (factalign v1).

| pair | numbers/dates | names | quotes | all units | result |
| --- | --- | --- | --- | --- | --- |
| c4-draft-1 | 1/0 | 2/0 | 0/0 | 3/0 | clean |
| c4-draft-2 | 3/0 | 5/0 | 0/0 | 8/0 | clean |
| c4-draft-3 | 2/0 | 1/0 | 0/0 | 3/0 | clean |
| c4-draft-4 | 0/0 | 0/0 | 0/0 | 0/0 | no units |
| c4-draft-5 | 4/0 | 1/0 | 0/0 | 5/0 | clean |
| c4-draft-6 | 3/0 | 1/0 | 0/0 | 4/0 | clean |
| **OVERALL** | **13/0** | **10/0** | **0/0** | **23/0** | **0/6 pairs altered** |

- Overall: 23 kept / 0 altered; 5/6 pairs yielded at least one unit (`pairs_with_units: 5`). `c4-draft-4` (blog intro) has
  0 extractable units, "no units", not evidence of fidelity. All 13 `num` units are plain numbers (0 date units, 0 years).
- Quotes: 0 units in every draft, no source draft contains any quotation mark (straight or curly double quotes), so the
  quote check is **untested** on this corpus.
- Units extracted (source surfaces):
  - numbers/dates: d1 `zero`; d2 `15`, `20`, `60`; d3 `2.4` (from "2.4.0"), `3` (from "3x"); d5 `1,000`, `10,000`, `50`, `429`;
    d6 `47`, `35%`, `5` (Redis 5). All kept (`value-found`).
  - names: d1 `SyncForge` (ORG), `SQLite` (ORG); d2 `Jordan` (PERSON), `Alex` (PERSON), `MergeStack` (ORG),
    `Slack, Notion` (one ORG unit), `Figma` (ORG); d3 `Wren` (PERSON, it is a product name); d5 `` `Retry-After`` (ORG,
    backtick included in surface); d6 `Redis 5` (ORG, includes the number). All kept (surname / variant).
- Coverage against `tests/corpus/claims.md` is partial: "6/6 clean" means 23/23 **extracted** units survived, not full
  inventory coverage. Spotted misses (checker extraction, not a judgement on the rewrite): PostgreSQL (spaCy tags it GPE),
  MySQL, Draftly, LumenAPI and Orchestrator (untagged), full "Alex Rivera\nFounder" (entity spans a line break -> skipped;
  only `Alex` is a unit), `2.4.0` reduced to `2.4`; headings are skipped by the tool; `Wren` is tagged PERSON, `Retry-After`
  ORG with the Markdown backtick, `Slack, Notion` merged into one ORG, `Redis 5` ORG absorbs the number.
- Control runs (temp dirs, not saved): verbatim source + notes stripped -> 23 kept / **5 altered** (the `Draft N` label numbers
  above), 5/6 pairs altered; verbatim source + notes kept -> identical to that (notes have no effect).
  `--strip-source-title` is deterministic and recorded in `results.json`.

## Sealed set (December 2026)

- Pairs: `tests/fact-audit/sealed/drafts/d{1..8}-*.md` -> `tests/fact-audit/sealed/arm-a/` (trueprose) and
  `tests/fact-audit/sealed/arm-b/` (plain prompt); manifests `tests/fact-audit/arm-a/manifest.tsv` and
  `tests/fact-audit/arm-b/manifest.tsv`. Sources are verbatim (titles kept, no note stripping); HTML-comment end notes in
  arm-a are stripped by default (`preprocessing` in each `results.json`).
- Commands (as recorded in `results.json`, cwd = repository root):
  `tests\fact-audit\venv\Scripts\python.exe tests/fact-audit/run_fact_audit.py --manifest tests/fact-audit/arm-a/manifest.tsv --out-dir tests/fact-audit/arm-a --root .`
  and the same with `arm-b`.
- Results: **arm-a 96 of 96** units kept (8/8 pairs clean; 62 number, 21 name, 13 quote units); **arm-b 95 of 96**
  (8/8 pairs with units, 1 pair altered: d6 `Devon Harrow`, `surname-missing`). Both runs exited 0 with no tool errors.
  Retention only, same limitations as below.

## Input hashes (original file bytes, sha256)
Fed-text hashes (after title/note stripping) are in `results.json` -> `inputs[].source_fed_sha256` / `rewrite_fed_sha256`.

```
id          source sha256                                                     rewrite sha256
c4-draft-1  62eb078539dc53965de8fd1d14ab177b019bf063e9330a17a2ff2fcde722803b  d4a80532861d30293cb52d2568afcd5826336e41e3cb48dd5e421635bdf8c97a
c4-draft-2  fcfc15729aec9642484949db6b3ceb9af9d0706f97539e45b6a88f64d5adf300  0e14b2987568cc718bea80bb775aca99dcb47d34855f4948a0650aafa55ea0b0
c4-draft-3  d131cd80b1c7cfe6b250d551c3f0625ba6ef44604cf2fa87939b3866ecbb7edf  4a4d8e4a6edc6f17245cff6f1926bcbc756659797819723034a0795915d04fd0
c4-draft-4  ed6c61e78fde5ad767d47cdaf59f4548c207890dd94fe85e8466f39d5e68a65a  da4e0825dfe3eb9dae010a7514de3f8e41b82d7e309fa7903728777f9597cdf9
c4-draft-5  61cfde0752153ffbe207e367a6e190e0fab8365bd142b9b4bc23d20cd8902d66  5ac9136de6d590c95a9df4e7c4419f7105fbbe23ffd9b1e936df90e7fbdbec00
c4-draft-6  b11b8515d005edf1ef91896ac52ba00fa35aa319ef24bcf403a9de9c7c1f4ba0  88aa30ecc4aa73ce623f6ee416bb118ad2c8f4c54a8bdf71f377830de53d91a0
```

## Limitations (read before quoting numbers)
- **Retention-only.** factalign checks only whether source units survive. It cannot see added or invented facts, a changed
  relation between a value and what it describes, dropped hedges that are not numbers, attribution flips, or meaning drift.
  Paper Sec. 5: "retention of specified number, name and quoted-span units, not the factual accuracy of the whole text."
  Pair it with `facts_diff.py` (ADDED output) and the hand fidelity audit; do not call a clean run "no invention".
- **Numbers/dates by value anywhere.** A value anywhere in the rewrite counts as kept, even attached to something else
  (paper example: "30–40%" vs "40 miles"); rounding or unit change counts as altered even for exact conversions
  ("two decades" -> "twenty years"). 0 or no/none and %/fraction equivalents are lenient; bare "half"/"quarter" in the rewrite
  counts as 0.5/0.25.
- **Names are matched leniently.** PERSON: kept if the surname appears anywhere as a word (`\b`), no context.
  ORG: kept if any normalized variant, acronym, alias, or any "distinctive" capitalized token of the name appears anywhere;
  a single distinctive word is enough. Entity coverage depends on spaCy `en_core_web_sm` (only PERSON/ORG labels, headings
  and line-spanning entities skipped, job-title/known-acronym filters); proper names tagged as GPE or untagged are invisible
  (PostgreSQL, Draftly, LumenAPI, Orchestrator, MySQL here).
- **Quotes:** only spans inside double quotes (straight or curly) with >=3 words after normalization; single quotes ignored;
  verbatim rule is strict ("did not" -> "didn't" counts altered); any quoted span counts equally (reported speech, terms,
  sample phrasing, rhetorical questions); on the rewrite side the phrase's words may appear unquoted and still count kept
  (quotation marks in the rewrite are not required); an unquoted source phrase is never a quote unit.
- English-only; digit/word-number regexes; years are date units; list numbering at line start skipped; values from URLs skipped.
- Paper's own validation used AI annotators only (no human labels): precision 0.84–1.00, recall 0.93–0.95; a minority of
  flags were false (e.g. product name tagged as ORG).
- The paper's altered-document rates (e.g. 13/20) are not comparable to ours: different sources, n=6, different pairing.
