# meter-results.md — shape_stats.py calibration on 14 verbatim human samples

Historical note: the "3/14 pass" verdict in the wave-5-era tables below
was produced by an earlier meter build whose wrapped-line handling
fragmented hard-wrapped text into fake sentences. That bug is fixed in
the release. The table below is the historical record from the buggy meter
and is kept only as a calibration record; it is not the current result.

Meter: `skills/trueprose/scripts/shape_stats.py --json` (run 2026-12-02 on
provenance-stripped copies; punctuation values reconciled against the UTF-8
originals minus the header's 2 artificial `--` and 1 semicolon).

## Per-sample numbers

| file | words | pass | cv | range | mid-band | frag/150w | max-run | mattr50 | em-dash | curly | lexicon hits |
|---|---|---|---|---|---|---|---|---|---|---|---|
| blog-danluu.md | 2837 | FAIL | 0.54 | 109 | 0.22 | 0.00 | 3 | 0.816 | 0 | 0 | not only x2 |
| blog-drewdevault.md | 843 | FAIL | 0.43 | 39 | 0.31 | 0.00 | 3 | 0.841 | 2 | 24 | — |
| blog-jvns.md | 868 | **PASS** | 0.87 | 136 | 0.24 | 0.35 | 3 | 0.828 | 0 | 0 | — |
| changelog-mastodon.md | 1268 | FAIL | 1.23 | 343 | 0.27 | 0.00 | 2 | 0.787 | 0 | 0 | — |
| changelog-ripgrep.md | 1074 | FAIL | 0.48 | 27 | 0.45 | 0.84 | 11 | 0.871 | 0 | 0 | not just x1 |
| changelog-sqlite.md | 496 | FAIL | 0.48 | 31 | 0.66 | 0.60 | 4 | 0.757 | 0 | 0 | — |
| docs-postgres.md | 1736 | FAIL | 0.56 | 74 | 0.47 | 0.17 | 4 | 0.826 | 0 | 0 | — |
| docs-sqlite.md | 2525 | FAIL | 0.45 | 54 | 0.47 | 0.12 | 6 | 0.768 | 0 | 0 | robust x1 (matches "robustness") |
| readme-disque.md | 1876 | FAIL | 0.57 | 63 | 0.45 | 0.08 | 6 | 0.791 | 0 | 0 | robust x1, moreover x2 |
| readme-redis.md | 1436 | FAIL | 0.56 | 51 | 0.42 | 0.10 | 4 | 0.775 | 0 | 0 | moreover x1, not just x1 |
| readme-ripgrep.md | 1061 | **PASS** | 0.55 | 61 | 0.43 | 0.14 | 3 | 0.831 | 0 | 0 | — |
| short-hn-tptacek.md | 231 | **PASS** | 0.52 | 32 | 0.42 | 1.30 | 2 | 0.840 | 0 | 0 | — |
| short-hn-tptacek-sctp.md | 122 | FAIL | 0.59 | 26 | 0.25 | 0.00 | 2 | 0.860 | 0 | 0 | not just x1 |
| short-ml-alfke.md | 216 | FAIL | 0.54 | 37 | 0.20 | 0.69 | 1 | 0.820 | 2 | 0 | — |

**Historical verdict (buggy meter): 3 / 14.** Current-build results are
reported in `docs/eval.md`; the sample texts are withheld. The failures are dominated by rules the human corpus violates
routinely, not by machine tells.

## Calibration summary — which floors/ceilings/lexicon entries misfire

### Floors that misfire on real human text

1. **"no sentence of <=6 words in ~150+ words"** (frag floor). Fires on
   blog-danluu (2837 words, zero fragments), blog-drewdevault,
   changelog-mastodon, and short-hn-tptacek-sctp. Dan Luu and Drew DeVault
   both write long-sentence, low-fragment prose natively. The assumption
   "humans drop short fragments every ~150 words" does not hold for a large
   share of good human technical writers. Recommend demoting to a soft
   signal or genre-gating it.
2. **"mid_band_frac >= 0.5"** fires on changelog-sqlite (0.66) and is a
   near-miss on readme-ripgrep (0.43), docs-postgres (0.47), docs-sqlite
   (0.47), readme-disque (0.45), changelog-ripgrep (0.45). Release notes and
   reference docs legitimately cluster in the 10–20-word band. This floor is
   essentially guaranteed to flag the changelog/docs genres.

### Ceilings that misfire

3. **"max_consecutive_similar >= 4"** fires on 6/14 samples: changelog-ripgrep
   (run of 11!), changelog-sqlite, docs-postgres, docs-sqlite, readme-disque,
   readme-redis. Bullet lists are a sequence of same-shaped lines by
   construction — hand-written changelogs trip this hardest. Needs
   list-awareness or a much higher threshold for listy genres.
4. **Dash budget ("<300 words ⇒ 0 dashes; else words/300")**: legitimately
   violated by short-ml-alfke (2 em-dashes in 216 words, both verbatim Jens
   Alfke). Real humans use em-dashes freely in short email/forum posts, so
   the 0-dash floor for short texts misfires on genuine human email style.
   (Note: after fixing a harness artifact — see below — the two HN comments
   pass on dashes.)
5. **Curly-quote ban**: fires on blog-drewdevault (24 curly quotes — he
   publishes with real typographic quotes, as do many personal blogs).
   Reasonable as a style rule for *our generated output*, but as a
   detection signal it misfires: straight-vs-curly is a formatting choice,
   not a human/machine boundary.

### Lexicon entries that misfire on verbatim human text

| entry | sample(s) | why it matters |
|---|---|---|
| `not only` | blog-danluu x2 | ordinary human contrast construction |
| `not just` | changelog-ripgrep, readme-redis, short-hn-sctp | extremely common human idiom; also substring-matches inside other words? (no, but see below) |
| `robust` | docs-sqlite, readme-disque | **matcher bug: no word boundary** — docs-sqlite's only "hit" is the word "robust**ness**"; antirez genuinely writes "very robust and scalable" |
| `moreover` | readme-disque x2, readme-redis | antirez uses "Moreover..." naturally at paragraph starts |

All lexicon hits in this corpus are on pre-LLM-era human text (2016–2020
antirez, 2013–2026 Hipp, 2020 Alfke), so these entries are not reliable
discriminators. `robust` at minimum needs `\b` anchoring (it currently
counts "robustness"); `not just` / `not only` / `moreover` should probably be
dropped or demoted to weighted soft signals.

### Meter quirks discovered during calibration

- The meter counts the `<!--` / `-->` HTML-comment delimiters as 2
  double-hyphen dashes (the `--` inside each delimiter matches the
  `(?<![-\w])--(?![-\w])` pattern). Any file with a provenance header or
  HTML comment auto-fails the dash checks. Fix: strip comments in
  `prose_text()` or exclude `<!--`/`-->`.
- The lexicon regex lacks word boundaries: `robust` matches `robustness`,
  and any entry that is a prefix of another word will over-count.
- Sentence splitting merges a sentence ending in `!**` (bold paragraph end)
  into the next sentence because the split lookahead only tolerates
  quotes/brackets after the punctuation, not `*`/backticks. Minor, but it
  hid changelog-mastodon's only 5-word sentence ("Mastodon has a new
  look!").

## What the human corpus actually looks like (for band design)

- cv: 0.43–1.23 (median ≈ 0.55). Changelogs are bimodal (1.18–1.23); blogs
  and docs sit at 0.43–0.87.
- range (longest−shortest): 26–343; every sample passes the >=20 range floor.
- frag/150w: 0.00–1.30 (median ≈ 0.30). The 1.30 outlier is a tptacek HN
  comment; the ceiling of 2 is never approached anywhere else.
- mid_band_frac: 0.20–0.66. Only the sqlite releaselog exceeds 0.5.
- mattr50: 0.757–0.871, no outliers.

## Surprises

1. Corporate-current Redis README (redis/redis unstable, 2026) reads far more
   machine-register than the 6.2.6 antirez original — worth keeping as a
   future *machine-side* contrast sample.
2. BurntSushi's changelog is the most human thing in the corpus ("I left a
   `todo!()` in the source. Oof.") and it is the sample most harshly failed
   by the meter (11-run similar). Shape meters that punish list rhythm will
   punish the most authentic changelogs hardest.
3. The best-calibrated sample (only ones passing with zero edits) are the
   fragment-heavy, dash-free, straight-quoted ones — i.e., the meter's
   "human" region is really "jvns/ripgrep-README style", a narrow slice of
   human writing.
