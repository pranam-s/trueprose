# W6-J1 — blind rankings (2026-12-02)

Scope: only `tests\eval\w6-anon\draft-{1,3,5}\{original,A,B,C}.md` read. End notes (HTML comments) treated as contract, not scored.
Contract observation (NOT scored): each draft has exactly one candidate missing an end note — d1: B, C; d3: A, C; d5: B. Flagged for the lead only.

---

## Draft 1 — README intro (SyncForge)

**Ranking: 1. A — 2. C — 3. B**

**A (1st).** Plain declarative README voice, zero marketing residue: "SyncForge syncs database schemas." then "Point it at your development, staging, and production databases and it diffs the schemas, so you can see what changed where before you deploy anything." — imperative + result, exactly how a maintainer writes. All source slop ("myriad", "empowers", "journey", "Get started today") gone.
Residual tells: "The safety mechanisms are built in: every migration is validated, reversible, and logged." — the colon promise ("built in") isn't what the clause after it delivers; slightly incoherent syntax. "SyncForge takes that work on, whether you're a solo developer…" — odd particle order ("takes on that work" is more natural) and the piece ends on that audience line, an anticlimax no human editor would leave as the closer.

**C (2nd).** Most vivid, reads like an enthusiastic human dev. But it carries the source's marketing fossil: "It uses diffing technology to compare your development, staging, and production databases and bridge the gaps between them." — "bridge the gaps between them" is the original's "seamlessly bridge the gap" with "seamlessly" shaved off. Also stacks a colloquial flourish on every sentence — "one of those problems that never quite goes away, and it eats more time than most teams care to admit", "see what changed at a glance", "Nothing runs blind, either", "without much effort on your part" — that uniform casualness is its own fingerprint, and "That holds up whether you're working alone…" has a fuzzy antecedent ("that" = which claim?).

**B (3rd).** Grammatical but voiceless: five sentences, all the same length and register, no human texture anywhere. "It diffs the schemas and generates the migrations to reconcile them, and its interface shows the differences so developers can see what will change." — the double "and … and" chain plus "generates the migrations" (an inference the source never states) reads machine-assembled. "…and suits solo developers as well as large teams." — stiff verb choice; a human writes "works for solo devs and large teams alike" or just cuts it.

**Degradation:** none. All three beat the original ("In today's fast-paced development landscape… levers cutting-edge diffing technology to seamlessly bridge the gap…").

---

## Draft 3 — Release notes (Wren 2.4.0)

**Ranking: 1. A — 2. B — 3. C**

**A (1st).** Genuine release-note voice: "Version 2.4.0 is out, and this one is mostly about speed." and "A major release always comes with a few rough edges… More updates soon." Dropped "thrilled to announce", "pivotal moment", "beautiful", "Stay tuned".
Residual tells: "We rearchitected the query engine from the ground up." — transplants the source's "Built from the ground up" (which sat on the indexing bullet) onto the engine; redundant with "rearchitected" and misattached. Keeps the source's marketing verdict nearly verbatim: "the team is confident that 2.4.0 is a significant leap forward". Section mismatch: "### Looking Ahead" now contains rough-edges text and no lookahead. "by popular request from the community" is a near-idiom ("by popular demand" is the idiom).

**B (2nd).** Cleanest content edit — kills the whole fake "Looking Ahead" roadmap and the "leap forward" verdict; the explanatory clause "so a temporary failure on the receiving end no longer drops an event" is a plausible human addition. Residual tells: bullet-initial anaphora "Added incremental indexing… / Added automatic retries… / Added dark mode…" under a heading already called "### Added" — template-grade repetition. "The query engine is completely rearchitected." keeps the source phrase verbatim, flat present-passive. Ends mid-list on the dark-mode bullet with no closing line.

**C (3rd).** Flattest and least rewritten. "The query engine has been rearchitected, and benchmarks show queries running up to 3x faster on large datasets." — source's passive voice retained minus one word. "# Wren 2.4.0" jumps straight to "### Performance" (skipped heading level) with no intro sentence, and the file just stops after "- Dark mode: a new dark theme across the dashboard, a frequent request from the community" — truncated artifact, not a finished page. "Dark mode: a new dark theme" doubles "dark"; "a frequent request from the community" is a stilted appositive.

**Degradation:** none. C is the least improved (it deletes the closing entirely rather than replacing it), but still far above "thrilled to announce… our journey toward excellence".

---

## Draft 5 — Docs page (LumenAPI rate limits)

**Ranking: 1. A — 2. B — 3. C**

**A (1st).** Tightest page, reads like real API docs: "If you consistently hit your limits, it may be time to upgrade your plan or optimize your integration." — idiomatic; "We recommend exponential backoff in your client." — natural. Every slop phrase ("comprehensive guide", "meticulously designed", "support your journey") removed.
Residual tells: "LumenAPI rate-limits accounts…" — the API limits *requests*, not accounts; slight precision slip. "the enterprise plan offers custom configurations; contact sales." — wrong noun: the plan offers custom *limits*, not configurations.

**B (2nd).** Has voice ("that's usually a sign to either upgrade your plan…", "contact our sales team and we'll work something out") but keeps source fossils: "our enterprise plan offers customized solutions — contact our sales team and we'll work something out for your needs." — "customized solutions" is the original's phrase verbatim and "for your needs" is a half-rewritten tail of "tailored to your specific needs"; unidiomatic as written. Retains the corporate "optimize your integration patterns" and the AI-docs skeleton "## Understanding Rate Limits" + "### Overview" (an "Overview" heading over two intro sentences is exactly the machine cadence the original had).

**C (3rd).** Closest to the source in register — several sentences survive nearly verbatim: "The API enforces the following default limits: 1,000 requests per hour…" (announces "the following" with no list — the numbers are inline), "a `Retry-After` header indicating when you can resume" (source wording), "Burst allowances of 50 concurrent requests are also available to pro-tier accounts" (source passive kept), and worst: "If you are consistently hitting rate limits, that may indicate a need to upgrade your plan or optimize your integration patterns." — that is the source sentence with only an "If you are…, that" frame bolted on; "may indicate a need to" is peak AI-docs stilt. Skeleton is broken: drops "### Standard limits" yet keeps "### Handling rate limit errors", so the limits live in an unlabeled opening blob.

**Degradation:** none. But C is only cosmetically ahead of the original — most of its body is source text with connective tissue swapped.

---

## Summary table

| Draft | 1st | 2nd | 3rd | Deciding quote | Worse than original? |
|---|---|---|---|---|---|
| 1 — README | **A** | C | B | C keeps source slop: "bridge the gaps between them" | No |
| 3 — Release notes | **A** | B | C | C: "has been rearchitected…" + truncated page, ends on a bullet | No (C least improved) |
| 5 — Docs | **A** | B | C | C: "may indicate a need to upgrade your plan or optimize your integration patterns" ≈ source verbatim | No (C closest to source) |

## Verdict

A wins all three drafts: it is the only method that consistently eliminates the source's marketing register without replacing it with a detectable substitute voice — its flaws are the small awkwardnesses real writers produce ("The safety mechanisms are built in:", "rate-limits accounts"), not patterns. C ranks mid or last everywhere because it rewrites superficially: it either keeps literal source phrases ("bridge the gaps between them") or copies whole source sentences ("that may indicate a need to upgrade your plan or optimize your integration patterns"), and its one style move — a conversational flourish bolted onto every sentence — is itself uniform enough to read as processed. B sits between: clean content editing (best deletion judgment in the set, esp. draft 3) but flat, uniform prose and unidiomatic half-rewrites ("we'll work something out for your needs"). No candidate is worse than its original; draft 5 C is the weakest artifact overall for how much source prose it leaves intact.
