# W6-J3 — Blind rankings (drafts 1, 3, 5)

Question per draft: would a reader scrolling this infer it was AI-written? 1st = least inferable.

## Draft 1 — SyncForge README intro

**Ranking: 1st A, 2nd B, 3rd C**

- **A (1st).** Terse declarative README voice; no slop survives, no injected "casual" filler. Sentences do work: "SyncForge syncs database schemas. It supports PostgreSQL, MySQL, and SQLite." Only wobble: the bottleneck paragraph lands oddly at the end ("SyncForge takes that work on" is a slightly forced collocation), but a human dev writes wobbles like that. Nothing here reads machine-made.
- **B (2nd).** Clean and neutral, but the uniform three-paragraph flatness reads like a model's summary of a README more than a README. Two flags: (a) invented capability — "It diffs the schemas and generates the migrations to reconcile them" — the source never says it *generates* migrations, only that a migration engine *deploys* them; that's LLM-summarization fabrication; (b) over-smooth chaining — "It diffs the schemas ..., and its interface shows the differences so developers can see what will change." Also stiff: "suits solo developers as well as large teams."
- **C (3rd).** Textbook humanizer register — performative folksiness a reader now recognizes as AI-trying-not-to-sound-AI: "one of those problems that never quite goes away", "it eats more time than most teams care to admit", "Nothing runs blind, either —" (the tacked-on "either" plus em-dash), "see what changed at a glance", "so your databases stay aligned without much effort on your part". Also keeps the source's skeleton verb phrase "bridge the gaps between them" ("seamlessly bridge the gap" minus the adverb).
- **Degradation:** none worse than the original (which is saturated slop: "In today's fast-paced development landscape", "myriad of powerful features", "empowers you to take control of your schema management journey"). Closest call: B's "generates the migrations" is a fidelity regression (fabricated feature) but still reads better than the original.

## Draft 3 — Wren 2.4.0 release notes

**Ranking: 1st B, 2nd A, 3rd C**

- **B (1st).** Authentic keep-a-changelog voice — "### Performance" / "### Added" with each bullet opening "Added" is how real projects write these. Best sentence in the set: "Added automatic retries with exponential backoff for failed webhook deliveries, so a temporary failure on the receiving end no longer drops an event." Casual-but-specific "which the community asked for" reads human. Zero hype residue.
- **A (2nd).** Great opener — "Version 2.4.0 is out, and this one is mostly about speed." — but press-release residue survives: "We rearchitected the query engine from the ground up" (AI-favored phrase) and, worse, the retained verdict "2.4.0 is a significant leap forward", lifted straight from the source's "significant leap forward". "by popular request from the community" is borderline. Also drops the product name "Wren" entirely (source title/body have it); heading "Looking Ahead" fronts only two sentences.
- **C (3rd).** Reads like the original with adjectives scraped off: same skeleton, passive voice kept — "The query engine has been rearchitected" — and then the document just stops after the dark-mode bullet. No close, no forward note; feels machine-cropped. Structural tell: `#` title followed by `###` sections (h1→h3 skip). "a frequent request from the community" is fine but the overall effect is scrubbed, not rewritten.
- **Degradation:** none worse than the original. The original's own worst line — the non-sequitur "Despite these challenges inherent in any major release" with zero challenges described — is removed by all three.

## Draft 5 — LumenAPI rate-limits docs page

**Ranking: 1st A, 2nd B, 3rd C**

- **A (1st).** Genuine docs-page terseness: "LumenAPI rate-limits accounts to keep usage fair and performance consistent for everyone." then straight to numbers. Close is clipped and human: "For higher limits, the enterprise plan offers custom configurations; contact sales." Tiny wobbles — "custom configurations" is an odd noun for limits, and the semicolon-before-imperative is stiff — but nothing AI-flavored.
- **B (2nd).** Mostly fine, but it retains the corporate framing both in structure and substance: headings "Understanding Rate Limits" and "Overview" survive, and the belief statement comes back as "The limits are meant to be transparent and predictable" — a docs page asserting its own transparency is a press-release move. The close goes oddly chatty: "contact our sales team and we'll work something out for your needs" — "work something out" is sales patter and "for your needs" is a dead tail. "that's usually a sign to either upgrade your plan or optimize your integration patterns" reads fine.
- **C (3rd).** Heavy verbatim carry-through of the source's stiff bureaucratic register: "The API enforces the following default limits:" (word-for-word from the original), "a `Retry-After` header indicating when you can resume", "We recommend exponential backoff in your applications", and the near-verbatim "that may indicate a need to upgrade your plan or optimize your integration patterns". That hedge-laden impersonal register *is* the AI-doc sound; C removed buzzwords but kept the voice. Structure is also flattened: limits are dumped into the opening paragraph with no heading.
- **Degradation:** none worse than the original ("we believe that rate limiting should be transparent", "robust rate limiting infrastructure is meticulously designed", "support your journey" all removed by every candidate).

## Summary table

| Draft | 1st | 2nd | 3rd | Deciding evidence |
|---|---|---|---|---|
| 1 | **A** | B | C | C's humanizer tells: "one of those problems that never quite goes away", "Nothing runs blind, either —"; B invents "generates the migrations" |
| 3 | **B** | A | C | B's changelog voice is clean; A keeps "a significant leap forward", "from the ground up"; C is passive-voiced and stops dead |
| 5 | **A** | B | C | C carries source phrasing verbatim ("The API enforces the following default limits:"); B retains "transparent and predictable" + chatty sales close |

**Verdict.** A is the strongest overall — 1st on two of three drafts, with a consistent terse-docs voice and essentially no surviving slop; its only residues are small stiffness artifacts ("custom configurations; contact sales."). B is close behind and wins draft 3 outright on authentic changelog convention, but it twice shows model habits: fabricating a capability ("generates the migrations") and smoothing everything into uniform flat paragraphs. C is consistently 3rd and would be the one a skeptical reader flags: in draft 1 it swaps AI-slop for the now-recognizable *humanizer* register ("eats more time than most teams care to admit", em-dashed "either" asides), and in draft 5 it leaves the original's bureaucratic voice nearly intact word-for-word. No candidate degrades below its original anywhere; the closest fidelity failure is B's invented migration-generation claim in draft 1.
