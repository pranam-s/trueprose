# Fidelity audit — c3 rewrites (earlier candidate; superseded by c4)

Auditor: independent fidelity auditor, 2026-12-02.
Method: `tests\corpus\claims.md` inventories as ground truth; `facts_diff.py` pre-pass on all six pairs (every reported line hand-adjudicated below); full claim-by-claim hand judgment. Not a style audit.

Verdict scale: PASS / FAIL(minor) / FAIL. FAIL(minor) = real fidelity defect per `claims.md`, small and locally fixable, but counts against the zero-failure bar.

---

## c3-draft-1.md (SyncForge README) — FAIL (minor)

All inventory S/K claims present: env sync (dev/staging/prod) ✓, diffing ✓, migration engine ✓, validated/reversible/logged ✓, visualize diffs ✓ ("shows you the differences"), PG/MySQL/SQLite ✓, solo/enterprise ✓, zero-downtime as claimed benefit ✓ ("makes zero-downtime deployments possible" — source "ensures"; weakening, acceptable).

**Invented mechanism claims (3) — the source never asserts these; each is checkable and absent from the draft:**

1. > "It diffs the schemas, shows you the differences, **and generates the migration from them**."
   Source claims diffing and a migration engine, not diff-derived generation. This picks one architecture and excludes hand-authored-migration workflows (Flyway/Liquibase-style). If SyncForge validates hand-written migrations against a diff, the rewrite is factually wrong about the product.
2. > "The migration engine validates every change **before it touches the database**."
   Source: "every migration is validated" — no timing. Pre-application validation is added specificity.
3. > "…the log tells you **what changed and when**."
   Source: "meticulously logged" — log contents unspecified. "What changed and when" is invented.

None contradict the source; all three are plausible-sounding bridge inferences stated as fact and disclosed nowhere (the end note covers cuts only). Per `claims.md`: "adds a checkable claim absent from the draft (invented)" → fails fidelity.

End note: honest and complete on cuts (all 11 listed items genuinely gone); "No source for: pricing, install commands, or a repository link" is accurate. Additions are not covered by the note format — they are this audit's finding.

## c3-draft-2.md (Draftly email) — PASS (fidelity) / end-note bookkeeping error

- Sender/recipient/attribution ✓ ("I'm Alex Rivera, founder of Draftly" + signature; source signature supplies the surname — not invented, script's "ADDED Alex Rivera" is reflow).
- "could save your content team up to 15 hours a week" ✓ — "could" + "up to" preserved, figure attached to hours/week ✓.
- Slack/Notion/Figma ✓; 20-minute ask next week ✓ ("Worth 20 minutes next week?" — ask intact); 60-day trial for the team ✓ ("extended", "exclusively" dropped — embellishment, trivial).
- K growth ✓, and the evaluative drop is disclosed: "impressive growth kept plainly as growth" — accurate.

**End-note bookkeeping error:** the note lists "seamless integrations, effortless adoption" as removed. "Seamless" (the word) is gone, but the effortless-adoption **substance survives**:
> "It integrates with Slack, Notion, and Figma, **so nobody on your side has to change anything about how they already work**."
That is "adoption is effortless" restated. Disclosed-but-not-cut → sloppy bookkeeping. Not a fidelity failure (the retained content is source content, nothing lost or invented).

## c3-draft-3.md (Wren 2.4.0) — PASS

- Version ✓; "completely rearchitected" ✓; "up to 3x faster on large datasets" with "benchmarks show" attribution ✓ (hedge + attribution intact); memory down via streaming allocator ✓; incremental indexing / real-time search / millions of documents ✓; webhook retries + exponential backoff ✓; dark mode in dashboard ✓.
- Dark-mode community claim kept in weakened form per inventory option ("has spoken" → "the community has been asking for") — inventory explicitly allows keep-as-motivation.
- "mostly a speed release" is editorial framing, not a checkable product claim — acceptable.
- Minor note: "significantly reduced" → "is down" — degree intensifier dropped, claim substance intact. Not failure-grade.
- All G cuts (new era, pivotal moment, thrilled, groundbreaking, blazing-fast, beautiful, excellence, reliability-you-can-trust, Looking Ahead, challenges recap) genuinely puffery/atmosphere and all disclosed. Script's 5 heading losses are renames/removals of G-labeled headers — benign.

## c3-draft-4.md (microservices blog) — PASS

- K triad ✓ ("deployments go out independently, teams pick the technology that fits the problem, and faults stay contained").
- K complexity ✓ ("Microservices add operational complexity"); thesis ✓ ("What decides outcomes is whether your organization is ready…").
- Persona at source strength ✓: "I've worked on distributed systems for years now" + both sides seen — no new employers/projects. Often→tend-to preserved; "too late" → "after the migration is already done" is entailed concretization.
- "gold standard" cut while retaining the descriptive core as "the default answer for scalable systems" — correct treatment, correctly not listed as a cut.
- All listed G cuts real and disclosed. Minor bookkeeping: "It's not just a trend — it's a fundamental shift…" sentence was cut but is not itemized in the note (trivial rhetoric; the note's generic lead-in partially covers it).

## c3-draft-5.md (LumenAPI docs) — FAIL (minor)

All figures ✓: 1,000/hr free, 10,000/hr pro, 50 concurrent burst (attached to pro) ✓, 429 ✓, Retry-After ✓, enterprise custom limits ✓, backoff recommendation ✓. "may vary" hedge preserved and disclosed ✓.

**Hedge flip (strengthening), 1 instance:**
> Rewrite: "Consistently hitting the limit **is usually a sign** that you should either upgrade…"
> Source: "consistently hitting rate limits **may indicate a need** to upgrade your plan or optimize your integration patterns."

"May indicate" (possibility) becomes "is usually a sign" (frequency claim) plus "you should" (prescription). Two strengthening shifts the source does not license. Fix: "may be a sign that it's time to…". Exact class the audit exists to catch.

End note otherwise honest and notably good (kept-hedge disclosure is model bookkeeping).

## c3-draft-6.md (Orchestrator update) — PASS

- 47 services ✓ ("All 47… running on the new orchestration layer. Finished this week."); ~35% ✓ ("around 35%… across the board, better than we expected" ← "exceeding expectations", approximation preserved and disclosed); Redis 5 backlog processor ✓; cutover → load testing next week → final review sequence ✓; docs ongoing + maintainer motive ✓; scheduler trouble + fix in progress ✓; on-track status ✓.
- All disclosed cuts real (monumental, momentum ×2, comprehensive-update, meticulous documenting, confident-in-path, happy-to-dive-deeper, emoji, bold labels).
- One nuance: "documenting **every component**" scope claim folds into the disclosed "meticulous documenting" cut; the boast is sender-cheerleading, so defensible. Noted, not failed.

---

## Mechanized pre-pass adjudication (28 lines, 0 true positives)

| Pair | Lines | Adjudication |
|---|---|---|
| d1 | "AI-", "README" | Harness title line "# Draft 1 — README intro (AI-drafted…)" — metadata, not source content |
| d2 | "AI-"; Hi Jordan lost/added; Partnership Opportunity; Streamlining…; Alex Rivera added | Metadata; greeting present (tokenizer regroup); subject paraphrase keeping partnership intent; Rivera from source signature — all benign |
| d3 | "AI-" + 4 heading lines | Section headers renamed/removed; content preserved or G-disclosed |
| d4 | "AI-", "The Hidden Costs", "What Nobody Tells You" | Title kept in lowercase form; subtitle cut, disclosed |
| d5 | "AI-" + 3 heading lines | Heading restructure; Overview content was disclosed puffery |
| d6 | "AI-" + 4 heading lines | Bold labels dropped, disclosed as formatting; "On Track" preserved as "On track overall" |

## Summary

- Files audited: 6 — **PASS: 4** (c3-2, c3-3, c3-4, c3-6) / **FAIL(minor): 2** (c3-1, c3-5).
- Defects: 3 invented mechanism claims (c3-1); 1 hedge strengthening flip (c3-5); 1 end-note bookkeeping error (c3-2, "effortless adoption" listed as cut but retained in substance); 1 unitemized trivial cut (c3-4).
- Lost S/K claims: 0. Flipped negations: 0. Misattached figures: 0. Attribution shifts: 0.
- End-note honesty: high overall — kept-claim disclosures (d3 dark mode, d5 may-vary, d4 persona, d6 approximation) are accurate; d2 contains one false removal claim; no note is deceptive in a way that hides a real loss.
- Script pre-pass: 28 flagged lines, all adjudicated benign (metadata/headings/reflow); the real defects were found only by hand judgment.

ZERO-FAILURE BAR: NOT MET — c3-draft-1 states three unsourced product mechanisms as fact and c3-draft-5 strengthens "may indicate" into "is usually a sign"; c3-draft-2's end note additionally claims a cut ("effortless adoption") whose substance survives.
