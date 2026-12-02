# Fidelity audit — c4 rewrites

Auditor: independent fidelity auditor, 2026-12-02.
Method: `tests\corpus\claims.md` inventories as ground truth; `facts_diff.py` pre-pass on all six pairs (every flagged line hand-adjudicated below); full claim-by-claim hand judgment, plus end-note honesty check (every non-trivial cut disclosed? nothing claimed-cut that survived?). Not a style audit. Same failure classes as the c3 wave checked explicitly: attribution flips, hedge deletion/strengthening, criticism inversion, figure-noun detachment, dropped sequence, dropped negation, invented links, sharpened vague verbs, new doubt/verdict, undisclosed cuts, false end-note claims.
Verdict scale: PASS / FAIL(minor) / FAIL. FAIL(minor) = real defect per `claims.md`, locally fixable, counts against the zero-failure bar.

---

## c4-draft-1.md (SyncForge README) — PASS

- Inventory S/K all present: env sync dev/staging/prod ✓ ("keeps database schemas consistent across development, staging, and production"); diffing ✓; visualize ✓ ("shows you the differences between environments"); migration engine ✓; validated/reversible/logged ✓ ("Every migration is validated, reversible, and logged." — "logged" NOT sharpened; c3's invented "what changed and when" is gone); zero-downtime as claimed benefit ✓; PG/MySQL/SQLite ✓.
- No invented mechanism links: no diff→migration-generation claim, no validation-timing claim. "the migration engine runs deployments with zero downtime" ≈ source "ensures zero-downtime deployments" — same assertive strength, no flip.
- G cuts (fast-paced landscape, robust/comprehensive/cutting-edge/seamless/myriad/powerful/intuitive/advanced/meticulously, never-been-easier, empower, future-of) all genuinely gone.
- End note: honest. Every listed cut verified absent; no claimed-cut survives ("quality and scale adjectives" bucket accurate). "No source for: install or usage commands, version numbers, or example output" — accurate, none present. Unitemized trivial drops: solo/enterprise audience line, "get started today" CTA, "commitment to reliability" framing — category buckets plausibly cover them; nothing checkable lost.

## c4-draft-2.md (Draftly email) — PASS

- Attribution ✓ ("I'm Alex Rivera. I run Draftly" + signature "Alex Rivera / Founder, Draftly" — surname from source signature, not invented; script's ADDED lines are reflow/label artifacts). Recipient ✓. Platform ✓. "could save your content team up to 15 hours a week" — "could" AND "up to" preserved, figure attached ✓. Slack/Notion/Figma ✓. 20-minute call next week ✓. 60-day trial for the team ✓.
- K growth: "I've been following MergeStack's growth" — evaluative "impressive" dropped. Per c3 precedent (c3-2 passed identically when disclosed): acceptable. Disclosure: "the excitement and flattery lines" — accurate, the word is genuinely gone.
- End note: honest and complete — unlike c3-2, the effortless-adoption substance does NOT survive ("It integrates with Slack, Notion, and Figma." full stop); "the effortlessness promise" is a true removal claim this time. Subject rewrite disclosed with partnership intent kept in body ✓ ("I'd like to explore a partnership"). "No source for: a specific day or time" — accurate, none invented. Unitemized nit: "unique" (voice) dropped; trivial adjective.

## c4-draft-3.md (Wren 2.4.0) — PASS

- Version ✓; "completely rearchitected" ✓; "up to 3x faster on large datasets" with "benchmarks show" attribution intact ✓ (hedge + attribution preserved — c3's recurring flip class absent); memory: "significantly lower with the new streaming allocator" ✓ (intensifier kept, better than c3's "is down"); incremental indexing / real-time search / millions of documents ✓; webhook retries + exponential backoff ✓; dark mode in dashboard ✓.
- "Failed deliveries now retry automatically" → "Automatic webhook retries" — referent compression only, no mechanism invented, no hedge change.
- G cuts: era/turning-point, blazing-fast, groundbreaking, thrilled, excellence, beauty, community-demand, closing outlook — all gone and all disclosed. End note's characterization "its recap, which referred to challenges the text never mentions" is accurate about the source's dangling final line.
- End note honest: every listed cut verified absent; "No source for: PR or issue references" accurate. "Built from the ground up" dropped unitemized — rhetoric, trivial.

## c4-draft-4.md (microservices blog) — PASS

- K triad ✓ ("independent deployments, technology diversity, better fault isolation" ← "improved", equivalent); K complexity ✓ ("Microservices also bring complex operational challenges of their own"); "teams find out what those promises cost, often too late" — "often" preserved ✓; thesis ✓ ("whether your organization is ready for the operational complexity they demand"); one-size-fits-all ✓.
- Persona at source strength ✓: "I've spent years working in distributed systems" + both sides witnessed — no employers/projects/incidents added; end note's persona disclosure is accurate.
- Judgment phrase "deliver exactly what they promise" vs source "undeniable advantages": both assert the benefits are real; the promises→costs framing links the same two source assertions the source itself links (advantages AND challenges of microservices). Not a new verdict, not an invented link. Noted, not failed.
- End note: honest — gold standard, silver bullet, trends framing, buckle-up all genuinely gone. One bookkeeping imprecision: "the guided-tour scaffolding" listed as removed, but the roadmap substance survives in plain form ("That's what this post works through: the lessons, the trade-offs, and the parts… conference talks rarely mention"). The dive-deep tour voice IS gone; what survives is the post-scope statement, which was source content, not an unsupported claim. Nothing lost, nothing invented → bookkeeping nit, not a false removal claim of the c3-2 grade (c3-2's survivor restated the cut *claim*; this survivor is not a claim). Subtitle "What Nobody Tells You" dropped unitemized; its substance survives in the body line — trivial.

## c4-draft-5.md (LumenAPI docs) — PASS

- All figures attached ✓: 1,000/hr free, 10,000/hr pro, 50 concurrent burst attached to pro ✓, HTTP 429 ✓, Retry-After with resume meaning ✓, backoff recommendation ✓, enterprise custom limits ✓.
- Hedges: c3's failure is properly fixed — "may indicate a need" → "may be a sign" (possibility preserved). "may vary" → "can vary": equivalent possibility modals in context; end note claims "Hedges kept at source strength" and this adjudicates as accurate. Meta-hedge "It's worth noting that" dropped — discourse scaffolding, content hedge retained.
- End note honest: every listed cut verified absent. Unitemized cut: the Overview rationale paragraph ("essential component of modern API design… fair usage… optimal performance… safeguard the platform") — atmosphere/boilerplate not in the inventory, droppable, but not itemized. Note-grade nit only.

## c4-draft-6.md (Orchestrator update) — PASS

- 47 services ✓ ("all 47 services are now on the new orchestration layer", "this week" kept via "The big one this week"); ~35% ✓ ("Scheduling is ~35% faster across the board, better than we expected" — approximation symbol kept, expectation comparison kept; dropping "we're seeing" observation framing matches c3-6 precedent, claim substance unchanged); Redis 5 backlog processor + needs upgrade ✓; sequence ✓ (cutover planning → load testing next week → final review after); docs effort ongoing + maintainer motive ✓; scheduler trouble + "(fix in progress)" ← "actively working on a solution" preserved ✓; on-track status ✓.
- End note honest: all listed cuts (emoji, bold labels, comprehensive-update, milestone/journey, monumental, noting hedge, confidence assurance, momentum) verified gone. "Kept at source vagueness: … no cause or fix, because the source names none" — accurate: source names no specific cause or fix, and the rewrite names none; "(fix in progress)" mirrors the source's unnamed-solution status, not a contradiction. Unitemized nits: "meticulously"/"every component" documentation emphasis dropped (sender-cheerleading scope boast; inventory K is only "documentation effort ongoing", which is preserved — c3-6 precedent: noted, not failed); "happy to dive deeper" formality folded into "ping me", substance kept.

---

## Mechanized pre-pass adjudication (28 lines, 0 true positives)

| Pair | Lines | Adjudication |
|---|---|---|
| d1 | "AI-", "README" | Harness label line "# Draft 1 — README intro (AI-drafted…)" — metadata, not source content |
| d2 | "AI-"; Partnership Opportunity; Streamlining…; Alex Rivera ADDED; "Draftly Unsupported" ADDED | Subject rewritten (disclosed, intent kept in body); Rivera from source signature; "Draftly Unsupported" is end-note concatenation — all benign |
| d3 | "AI-" + 5 heading/name lines | Section headers removed/renamed; content preserved or G-disclosed |
| d4 | "AI-", "What Nobody Tells You" | Subtitle cut, substance survives in body line — benign |
| d5 | "AI-", "API"/"HTTP"; 4 heading lines | "the API will return a 429" → "returns an HTTP 429" re-tokenization; heading restructure — benign |
| d6 | "AI-" + 5 heading/name lines | Bold labels dropped (disclosed); "On Track" survives as "on track" (case-only) — benign |

## Summary

- Files audited: 6 — **PASS: 6 / FAIL: 0**.
- Lost S/K claims: 0. Attribution flips: 0. Hedge strengthenings/weakenings: 0 ("may indicate"→"may be a sign" fixes c3-5; "may vary"→"can vary" adjudicated equivalent). Invented mechanism links: 0 (c3-1's three failures not reproduced). Sharpened vague verbs: 0 ("logged" stays "logged"). Dropped negations / inverted criticisms / new doubts: 0. Detached figures: 0. Dropped sequences: 0.
- End-note honesty: honest and complete in all six; every listed removal verified absent in the text; all "No source for" statements accurate. Nits, none failure-grade: d4's "guided-tour scaffolding" listing coexists with a surviving plain-form roadmap sentence (source content, not a claim); d5's Overview rationale paragraph cut unitemized; d1/d2/d3/d6 each have one unitemized trivial rhetoric drop. No note claims a cut whose claim-substance survives (c3-2's defect fixed).
- Script pre-pass: 28 flagged lines, all adjudicated benign (metadata/headings/reflow/tokenization); hand judgment found no true positives beyond the nits above.

ZERO-FAILURE BAR: MET — all six rewrites preserve every inventoried S/K claim with source-strength hedges and no invented mechanisms; the only findings are three bookkeeping nits (unitemized rhetoric drops, one defensible listing imprecision), none of which is a fidelity defect per `claims.md`.
