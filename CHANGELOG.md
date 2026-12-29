# Changelog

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
