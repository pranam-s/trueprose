# Changelog

## 1.1.0 - 2026-12-30

### Added

- `shape_stats.py --model claude|gpt|gemini`: scans the filtered per-family
  tell list (December 2026 snapshot, 73/92/86 terms embedded in the script)
  and warns at 2 or more hits per 300 words through its own `model_hits`
  warning; never a hard failure and never mixed into the style lexicon.
- `shape_stats.py --target-words N`: reports `target_words` and
  `length_ratio` against N; a deviation over 25% gets a report-only note.
- `tests/fact-audit/`: runner, pinned requirements, notes, sealed drafts and
  rewrites, manifests, and results for the external checker
  `zwang-devv/humanizer-fact-audit` (commit `b92fc42`). Historical c4
  corpus: 23 of 23 units kept; sealed set of 8 fresh drafts: 96 of 96 for
  the trueprose arm and 95 of 96 for the plain-prompt arm. The checker
  measures retention only. Results ship in `docs/eval.md`.

### Changed

- `shape_stats.py`: JSON `report` dict and printed `report:` lines carry
  `longest_sentence` and `sentence_skew` (plus the target fields when
  requested). Report-only: failures, warnings, score, and `--strict` exit
  code are unchanged.
- `references/lexicon.md`: per-model snapshot table (December 2026),
  warning-grade; template frames and paraphrases, cover-letter boilerplate,
  and crammed fact chains added; tier notes and cross-references fixed.
- `SKILL.md`: fact gate and reshaping rules revised — claims inside template
  frames and reported beliefs stay, capability terms in hype lists and quote
  attribution are protected, absolutes/quantifiers/frequency words stay,
  transformed contribution verbs and "not just" pivots keep their meaning;
  measure-first tiering (clean pass, warnings, fail), wording floor with a
  change review, formal-register routing, discrete-field and parenthetical
  fact-chain handling, correspondence naming/paragraphing, and academic
  phrasing notes. Mechanical-scan sentence and routing row for `--model`;
  metadata version bumped to 1.1.0.
- `references/genres.md`: cold-email order (sender line before the ask),
  sender names and paragraphing, stacked closers and cover-letter
  boilerplate, field-list handling, blog voice note, academic active
  phrasing; table of contents corrected.
- `references/detectors.md`: state-court correction for Newby v. Adelphi;
  StoryScope scope stated as short fiction.
- `docs/install.md`, `docs/methodology.md`: document `--model` and
  `--target-words`.
- Docs corrections: Wave-2 meter (C0 4/6, C1 3/6) and fidelity (14/18;
  maintainer-reported) counts, Wave-5/7 judge attributions, Wave-6 firsts
  (5/9), baseline fidelity (5/6), Wave-2 withholding wording; README table
  aligned with the ballots.

### Fixed

- `scripts/scrub.py`: CommonMark fence handling (a closing fence must match
  the opening fence's character and be at least as long) so nested or
  longer-fenced code stays untouched; each `utm_*` URL is reported
  separately; stdout is reconfigured before argument parsing in all four
  scripts so `--help` works under ASCII stdout.
- `scripts/facts_diff.py`, `scripts/overlap.py`: HTML-comment end notes are
  excluded from analysis and `--claims`/`--academic` count prose only (code
  spans and fences excluded), consistent with `shape_stats.py`.
- `scripts/shape_stats.py`: prose-line order fixed for blocks mixing bullets
  and paragraph lines; `--dir` rejects file-only flags (`--register`,
  `--strict`, `--band`) instead of ignoring them.
- `tests/fact-audit/run_fact_audit.py`: manifest paths also resolve against
  `--root`; version/output parsing guarded; setup hint points to NOTES and
  `requirements.lock.txt`.
- `LICENSE`: canonical MIT wording. `NOTICE`: attribution for the per-model
  tell data (`etodanik/deslop`, MIT).
- `tests/fact-audit/NOTES.md`: run-environment paths (`repos/` and the
  fact-audit venv) marked as recreated, not shipped.

## 1.0.2 - 2026-12-29

### Fixed

- `shape_stats.py` no longer counts Unicode box-drawing (U+2500-257F) or
  block-element (U+2580-259F) characters as possible homoglyphs, and the
  homoglyph and tracking-link scans run on prose only; zero-width and bidi
  detection still covers the whole file (issue #2).
- Unfenced code (plain-text and Google Docs exports) is kept out of prose
  counts: a conservative per-line heuristic excludes JS/TS statements, JSX
  tag lines, HTML entities in markup, `=>`/`===`/`!==`, and balanced-brace
  code. `--fences-only` disables it, and `<!-- prose:start -->` /
  `<!-- prose:end -->` markers override it (issue #1). A prose line with a
  leaked HTML entity is still counted and reported as an artifact.
- New `shape_stats.py --dir DIR` mode aggregates lexicon hits across every
  .md/.txt file and flags a phrase at 5 or more per 300 words aggregate or
  in at least 25% of files (minimum 2 files) for cross-document repetition
  (issue #1). Long documents over 800 words get a recurrence warning for
  each lexicon phrase denser than 1 per 1,000 words.

### Added

- `scripts/overlap.py SOURCE REWRITE`: anti-paraphrase check reporting the
  share of the rewrite's n-grams (default 6-word runs) that occur in the
  source; warns at 50% or more, because that reads as a light edit to
  re-derive.
- `facts_diff.py --claims`: claim-class audit counting negations, modals,
  approximations, and absolutes in source and rewrite and reporting every
  class whose total or word mix changed.

### Changed

- `references/detectors.md`: removed the detector-robustness promise; added
  a section on what prompt-level rewriting can and cannot move (unbot,
  slop-zero, arXiv:2611.00359, arXiv:2605.19516), qualified the Binoculars
  claim, and named polished human text as the false-positive class.
- `SKILL.md`: padding-shape triage in Procedure B, anti-paraphrase check in
  the gate, `--claims` in the fact gate, the code-boundary heuristic and
  prose markers documented, series aggregate check in the files table.
- `references/lexicon.md`: durable vs per-model tells section (durable core
  plus a dated, per-model snapshot).
- `references/genres.md`: series and multi-document note; a dry-first email
  closer note (templated warm closers are the filler tell) and an incident
  postmortem convention (neutral third person, facts first, no performed
  accountability).
- `SKILL.md`: when in doubt, choose the drier option; warmth is a register,
  not a default.
- `README.md`, `docs/install.md`: document the new scripts and flags.

## 1.0.1 - 2026-12-22

### Fixed

- Corrected Wave 5 blind-evaluation totals to match the shipped ballots
  (trueprose 9/18, seed 5/18, baseline 4/18) and the bench
  false-positive rate to 4/46 shipped human entries; removed a phantom
  manifest record from the bench results.
- Marked the calibration table as the historical (buggy-meter) record
  and documented which evaluation artifacts are withheld.
- Added NOTICE attributing MIT-licensed upstream benchmark material.

## 1.0.0 (2026-12-02)

Initial release.

- Three-layer humanizing method (assistant register, statistical shape,
  surface tells), with meter-tiered rewriting: text that measures clean
  is left alone.
- Fact gate: every checkable claim inventoried before drafting and
  reconciled after; `facts_diff.py` mechanizes the check.
- Shape targets calibrated on external human corpora; the meter
  (`shape_stats.py`) verifies them with written counts.
- Two modes: naturalize provided text, or write new text in a voice
  cloned from a sample (voice cards, six presets).
- Genres: docs, READMEs, emails, blogs, release notes, commits, Slack,
  academic papers, fiction.
- Works everywhere skills are read; plain-markdown and subagent
  fallbacks for the rest. See `integrations/README.md`.
