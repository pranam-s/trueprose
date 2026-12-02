# Integrations

One method, every harness. The canonical package is `skills/trueprose/`
(Agent Skills format: a folder with `SKILL.md` + `references/` + `scripts/`).
Everything here is a thin wrapper around that folder; the method lives in one
place and is updated in one place.

| Harness | What to use | Install path |
|---|---|---|
| Claude Code | skills dir (copy, not symlink; CC ignores `.agents/skills/`) | `.claude/skills/trueprose/` |
| Codex CLI | skills dir | `.agents/skills/trueprose/` |
| Cursor | skills dir | `.cursor/skills/trueprose/` (or `.agents/skills/`) |
| Gemini CLI | skills dir | `.agents/skills/trueprose/` (alias) or `.gemini/skills/` |
| OpenCode | skills dir | `.opencode/skills/trueprose/` (also reads `.claude/`, `.agents/`) |
| pi | skills dir (spec-strict) | `.agents/skills/trueprose/` |
| OpenClaw | skills dir | workspace `skills/` or `.agents/skills/` |
| ZCode | skills dir | `.zcode/skills/trueprose/` or `.agents/skills/` |
| Devin / Windsurf | skills dir | `.devin/skills/` / `.agents/skills/` |
| GitHub Copilot (cloud agent) | skills dir | per its add-skills docs |
| Cline | `rules-fallback.md` | `.clinerules/` (paste or link) |
| Roo Code | `rules-fallback.md` | rules dir |
| Kiro | `rules-fallback.md` | `.kiro/steering/trueprose.md` |
| Aider | `rules-fallback.md` | `--read` file / CONVENTIONS.md |
| Amazon Q CLI | `rules-fallback.md` | `.amazonq/rules/` |
| Any chat model | `rules-fallback.md` | paste as system prompt |

Subagent wrappers (run the method in a child agent instead of in-session):
the portable body is `subagent-body.md`, identical for every harness; only
the frontmatter differs. Paste the body under the matching frontmatter:

```yaml
# Claude Code   -> .claude/agents/trueprose-writer.md
name: trueprose-writer
description: Writes or humanizes English text so it reads naturally human. Use for writing tasks and de-AI rewrites.
tools: Read, Write, Edit
```

```yaml
# OpenCode      -> .opencode/agent/trueprose-writer.md
description: Writes or humanizes English text so it reads naturally human. Use for writing tasks and de-AI rewrites.
mode: subagent
```

```yaml
# ZCode         -> .zcode/agents/trueproseWriter.md
name: trueproseWriter
description: Writes or humanizes English text so it reads naturally human. Use for writing tasks and de-AI rewrites.
```

Codex users: skills load from `.agents/skills/` with no extra config.
Rule of thumb for new or unknown harnesses: if it reads SKILL.md,
install the folder; if it only takes rules text, paste `rules-fallback.md`;
if it spawns subagents, wrap the body in its frontmatter format. The body
text is the portable part; frontmatter never is.
