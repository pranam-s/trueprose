# trueprose

A skill for AI coding agents that writes English like a person, and reshapes
AI-sounding text until a careful human reader finds nothing machine-made in
it. It works in two modes: hand it text to naturalize, or hand it a writing
sample and have it write new text in that voice.

```text
$ trueprose-writer, humanize this README intro:
  "In today's fast-paced development landscape, leveraging robust tooling is
  not just a convenience, it's a paradigm shift. Let's dive in."
$ trueprose-writer:
  Tooling moves fast, and good tools are more than a convenience: they
  change how you work. Let's look closer.
```

## Why this one

Most humanizer tools swap words. That is the one intervention measurably
shown to make detection *worse*, and it leaves the two layers that actually
make text read as machine-made untouched: the helpful-assistant register,
and the statistically uniform shape of model prose. Trueprose fixes all
three layers in order, and refuses the failure modes common to the category:

- **The fact gate.** Every checkable claim is inventoried before drafting
  (source-backed / general knowledge / unsupported) and reconciled after.
  Rewrites stay inside the bounds: nothing deleted without account,
  nothing invented, code and citations byte-identical.
- **Tiered rewriting.** Text that measures clean gets left alone (at most
  a character scrub); only tell-heavy text gets the full re-derivation.
  Clean text that comes back rearranged is a regression.
- **Shape control with floors and ceilings.** Sentence-spread targets
  calibrated on external human corpora kill uniformity without producing
  the staccato "humanizer voice" that overshooting creates.
- **Voice cards.** Paste a sample, get a checkable profile (counted
  punctuation rates, length bands, pet phrases); the sample wins over
  every default.
- **A mechanical scrub.** `scripts/scrub.py` lists and fixes the character
  layer: zero-width and bidi characters, curly quotes, non-breaking spaces,
  tracking parameters. Code fences stay byte-identical.
- **Reshape checks beyond the meter.** `scripts/overlap.py` flags a rewrite
  that reuses half or more of the source's 6-word runs (a light edit, not a
  re-derivation). `facts_diff.py --claims` reports changed negations, modals,
  approximations, and absolutes. `shape_stats.py --dir DIR` catches phrases
  repeated across a series, and unfenced code is kept out of prose counts by
  a conservative line heuristic, with `<!-- prose:start -->` /
  `<!-- prose:end -->` markers as an explicit override.
- **Review mode.** Asked whether a text reads as AI, it runs the same gate,
  quotes each finding by audit number, and changes nothing.
- **A countable gate.** The skill audits its own output with written
  numbers, because the model that wrote a draft is the worst judge of it.

## Works in your harness

Native Agent Skills format (`SKILL.md` + `references/`): Claude Code,
Codex, Cursor, Gemini CLI, OpenCode, pi, OpenClaw, ZCode, Devin, Windsurf,
GitHub Copilot. Rules-file fallback for Cline, Roo, Kiro, Aider, Amazon Q,
and any chat model. Subagent wrappers included. See `integrations/README.md`.

```sh
# copy into a temp dir so re-running never nests folders
git clone https://github.com/pranam-s/trueprose.git /tmp/trueprose
mkdir -p .agents/skills .claude/skills
rm -rf .agents/skills/trueprose .claude/skills/trueprose
cp -r /tmp/trueprose/skills/trueprose .agents/skills/trueprose
cp -r /tmp/trueprose/skills/trueprose .claude/skills/trueprose
```

PowerShell (same result, no symlinks):

```powershell
git clone https://github.com/pranam-s/trueprose.git "$env:TEMP\trueprose"
New-Item -ItemType Directory -Force .agents\skills, .claude\skills | Out-Null
Remove-Item .agents\skills\trueprose, .claude\skills\trueprose -Recurse -Force -ErrorAction SilentlyContinue
Copy-Item "$env:TEMP\trueprose\skills\trueprose" .agents\skills\trueprose -Recurse
Copy-Item "$env:TEMP\trueprose\skills\trueprose" .claude\skills\trueprose -Recurse
```

## Or just ask your agent

Paste this into whatever harness you're running:

```text
Install the trueprose skill from https://github.com/pranam-s/trueprose.
Clone the repo, copy skills/trueprose/ into your skills folder
(.agents/skills/ or .claude/skills/, whichever you read), then confirm
it's loaded.
```

The agent figures out its own skills directory and confirms when it's
live. No config files, no keys, nothing to build.

## Measured results

From the December 2026 blind evaluation (3 independent judges, anonymized
candidates, 6 genres; protocol and artifacts in `docs/eval.md`):

| Condition | Blind 1st places (6 drafts, 3 judges each; 18 ballots) | Meter pass (shipped outputs) | Claim fidelity |
|---|---|---|---|
| **trueprose (release build)** | **9 / 18** | 6 / 6 | **6/6 clean** (final build audited clean; the audit of an earlier build drove the release fixes) |
| popular humanizer skill | 5 / 18 | 3 / 6 | 5/6 (maintainer-reported; one invented mechanism) |
| no-skill baseline | 4 / 18 | 4 / 6 | 5/6 (maintainer-reported; one hedge flip) |

Six drafts, three judges; ballots ship in `tests/eval/judges/`. Wave-2 (earlier build, shipped ballots):
trueprose 14/18 firsts, seed 3, baseline 1; fidelity 4/6 (maintainer-reported,
hand-checked against `tests/corpus/claims.md`; the c3 and c4 audit reports ship
in `tests/eval/`). The earlier
build won more ballots by rewriting aggressively and also mutated claims;
the final build holds fidelity absolutely. Per-draft in the final waves:
trueprose leads on email, blog and Slack ballots, while the baseline took the release-notes drafts; the seed skill
takes README and docs ballots on some judges. On fact-thin sources it
invents confident, domain-plausible detail (a "generates migrations from
the diff" mechanism the source never claims), and model judges reward
confident specificity even when fabricated — one who flagged the invented
capability as a fact risk still ranked the seed first for style. Our fact
gate forbids that by design. See `docs/eval.md`, "Why 9 and not 14", for
the full analysis.

- External fact-audit (pinned December checker, `tests/fact-audit/`): **96 of
  96** claim units kept on an 8-draft sealed set (95 of 96 for the
  plain-prompt baseline; **23 of 23** on the corpus pairs).
- Voice mode: **4/5** same-author plausibility vs **2/5** without the
  sample (blind judge, real human blogger as target).
- Meter false-positive rate on shipped human-side entries from public
  research corpora: **8.7%** (4 of 46; per-file results in
  `tests/bench/meter-results.json`; calibration-sample provenance in
  `tests/samples/meter-results.md`, texts withheld).
- Benchmark replication (third-party harness, verbatim prompt and judge
  rubric): facts **9/9**, AI-tell count 1→0, em-dashes 6→0, reads_human
  **4/5** and **3/5** across the two English test texts (judge
  draws vary ±1; the clean story is returned byte-identical by design).
  Details in `docs/eval.md`.

## The method, compressed

1. **Classify**: factual or voice content; sample-based or preset voice.
2. **Inventory** every checkable claim before writing (S/K/G marks).
3. **Draft or re-derive** from principles: lead with the thing, take a
   position where the text has one, ground abstractions in real anchors,
   earn structure, name real things and plain feelings, let one thread
   stay open, end where the content ends.
4. **Gate** the draft audit by audit with written counts (mechanical scan,
   shape, register coherence, claim fidelity, read-aloud), two fix cycles
   at most, then redraft.
5. **Reconcile** the claim inventory, deliver the text only.

Long inputs are re-derived in 300-500-word chunks with sliding context so
the back half doesn't revert to its old register.

## Repository layout

```
skills/trueprose/        the skill (install this folder)
  SKILL.md               method, procedures, gate
  references/            lexicon · voice · genres · detectors
  scripts/               shape_stats.py · facts_diff.py · overlap.py · scrub.py (stdlib-only)
integrations/            per-harness wrappers, portable rules, subagent body
docs/                    install · methodology · evaluation protocol + results
tests/                   evaluation evidence (corpus, rewrites, judges, audits, bench)
LICENSE · CHANGELOG.md
```

## Honest limits

English only. It won't fabricate facts, quotes, or experiences to sound
specific, and it makes no promises about detector scores, which swing too
much to chase. Trueprose optimizes for the human reader, which expert
studies show is the better detector anyway. It works across genres:
academic papers keep their claims and hedges byte-identical, fiction
follows voice cards over rules, and the method adapts to whatever prose
you hand it.

## License

MIT. It builds on the open literature and the open-source humanizer
skills that came before; the ideas were paraphrased and tested. Third-party benchmark inputs
and the mirrored scorer in `tests/selfeval/` are MIT-licensed (see `NOTICE`).
