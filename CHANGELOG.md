# Changelog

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
