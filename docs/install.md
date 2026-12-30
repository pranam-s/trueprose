# Installing trueprose

The whole product is one folder: `skills/trueprose/`. Everything else in this
repo is packaging. Install that folder where your harness looks for skills;
see `integrations/README.md` for the per-harness table.

## One command, two roots (recommended)

The Agent Skills root `.agents/skills/` covers Codex, Cursor, Gemini CLI,
OpenCode, pi, OpenClaw, ZCode, Devin, and Windsurf. Claude Code ignores that
root, so give it its own copy:

```sh
# copy into a temp dir so re-running never nests folders
git clone https://github.com/pranam-s/trueprose.git /tmp/trueprose
mkdir -p .agents/skills .claude/skills
rm -rf .agents/skills/trueprose .claude/skills/trueprose
cp -r /tmp/trueprose/skills/trueprose .agents/skills/trueprose
cp -r /tmp/trueprose/skills/trueprose .claude/skills/trueprose
```

PowerShell: same steps with `$env:TEMP\trueprose` as the clone target and
`Copy-Item -Recurse` in place of `cp -r`.

OpenCode also reads `.claude/skills/`, so the two copies together cover
everything that supports skills natively. Symlinks are fine on Unix; on
Windows use real copies (harnesses differ on symlink support).

## Verify

- Claude Code: `/skills` (or ask "do you have the trueprose skill?")
- OpenCode: the skill appears in the skill list; invoke by name or let the
  description trigger it on writing tasks
- Codex: it lists under skills; no extra metadata needed
- Anything else: see `integrations/README.md`

## After install

- **Writing from scratch**: just describe the task ("draft the README for
  X"); the skill's description triggers on writing tasks.
- **Reshaping text**: "humanize this" / "make this not sound AI" /
  "rewrite this like a person wrote it".
- **Voice**: paste a writing sample in the repo or the prompt and say "match
  this voice", and the skill builds a voice card first.
- **Auditing**: ask "does this read as AI, and why?" Review mode runs the
  gate, reports findings by number with quotes, and leaves the text alone.
- **Measurement** (optional): `uv run skills/trueprose/scripts/shape_stats.py
  FILE`; plain `python3` works too. Stdlib only, no dependencies. Unfenced
  code is filtered by a conservative line heuristic (`--fences-only` turns it
  off; `<!-- prose:start -->` / `<!-- prose:end -->` marks prose explicitly).
  For a series, `shape_stats.py --dir DIR` aggregates lexicon hits across
  every .md/.txt file in the folder and flags cross-document repetition.
  `--model claude|gpt|gemini` adds the family's tell list as warning-grade
  hits, and `--target-words N` reports the length ratio against N. Longest
  sentence, skew, and target deviation are report-only: they never change
  warnings, the score, or the strict exit code.
- **Claim and paraphrase checks** (optional): `scripts/facts_diff.py SOURCE
  REWRITE` lists changed numbers, names, quotes, and citations; add
  `--academic` for hedge counts and `--claims` for negations, modals,
  approximations, and absolutes. `scripts/overlap.py SOURCE REWRITE` reports
  how much of a rewrite's 6-word runs come from the source and warns at 50%
  or more.
- **Cleanup** (optional): `python3 skills/trueprose/scripts/scrub.py FILE`
  lists invisible-character and tracking-parameter fixes; add `--write` to
  apply them. Code fences are preserved.

## Updating

Pull the repo and re-copy the folder. The lexicon is dated; check the date in
`references/lexicon.md` and prefer installs newer than your last one.
