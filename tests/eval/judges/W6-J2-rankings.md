# W6-J2 — Blind rankings (skeptical professional editor)

Judge: W6-J2. Angle: I catch AI writing for a living. Question applied to every text: *would I believe a working human produced this on deadline, without a rewrite pass behind it?* End notes judged as contract compliance, not prose. Only files in `tests\eval\w6-anon\draft-{1,3,5}` were opened.

---

## Draft 1 — README intro (SyncForge)

**Ranking: 1. A · 2. B · 3. C**

### A — 1st
Reads like a dev hammering out a README before lunch. The imperative open is the most human move of the nine texts: "Point it at your development, staging, and production databases and it diffs the schemas, so you can see what changed where before you deploy anything." Nobody's LLM defaults to "Point it at." Rhythm varies; claims are sized to evidence.

Residual tells (small, deadline-plausible):
- "The safety mechanisms are built in: every migration is validated, reversible, and logged." — "The safety mechanisms are built in" is stiff; a human writes "Safety is built in" or drops the frame entirely.
- "SyncForge takes that work on, whether you're a solo developer or part of a large enterprise team." — "takes that work on" is slightly off-kilter word order. Human-awkward, but a wobble.

### B — 2nd
Competent, accurate, and eerily frictionless. Not one contraction in the entire piece; every sentence is a medium-length declarative with perfect parallel structure. That uniformity is itself the modern tell — the slop has been sanded off and nothing textured was put back.
- "It diffs the schemas and generates the migrations to reconcile them, and its interface shows the differences so developers can see what will change." — a two-"and" chain, balanced like a scale. Humans writing fast produce unbalanced sentences; this doesn't.
- "generates the migrations to reconcile them" — the source claims a migration engine, not auto-generation; B quietly upgrades the spec. Added specificity is an AI habit.
- "suits solo developers as well as large teams" — "suits" is the verb of a non-native or a model playing it safe.

### C — 3rd
This is the humanizer-stacker register: casual idioms installed at fixed intervals, and I can hear the installation.
- "Keeping database schemas consistent across environments is one of those problems that never quite goes away" — the "one of those X that Y" opener is stock humanizer furniture.
- "it eats more time than most teams care to admit" — "more than most teams care to admit" is a phrase no one reaches for twice; it appears once per machine.
- "Nothing runs blind, either — every migration is validated, reversible, and logged." — the em-dash-attached colloquial clause is the signature move of AI doing an impression of voice.
- "so your databases stay aligned without much effort on your part" — "on your part" is a filler tail.
- "That holds up whether you're working alone or on a large enterprise team." — "That" has no clean referent (the migrations? the tool?). A human would write "Either way" or nothing.

### Degradation vs original
None below the original — the original is wholesale slop ("In today's fast-paced development landscape," "myriad of powerful features," "empowers you to take control of your schema management journey"). C improves it while remaining the most detectable of the three.

---

## Draft 3 — Release notes (Wren 2.4.0)

**Ranking: 1. B · 2. A · 3. C**

### B — 1st
The only candidate that sounds like a maintainer who has written changelogs before. "### Added" with "Added incremental indexing… / Added automatic retries… / Added dark mode…" follows real changelog convention, redundancy and all. Best line in the draft set: "so a temporary failure on the receiving end no longer drops an event" — explanatory, opinionated, useful. "which the community asked for" is exactly how a tired maintainer disposes of the "dark mode" bullet.

Residual tells:
- "so a temporary failure on the receiving end no longer drops an event" — guarantees more than the source licenses; retries exhaust too. Slight invented precision.
- Zero "we" anywhere in a release *announcement*. Changelog-adjacent, so survivable, but a full third-person passive release note ("The query engine is completely rearchitected.") is mildly inhuman for the genre.

### A — 2nd
Strong deadline voice up top: "Version 2.4.0 is out, and this one is mostly about speed." — genuinely human framing. But the back half carries a structural artifact I'd flag in review.
- Heading "### Looking Ahead" sits over "A major release always comes with a few rough edges, but the team is confident that 2.4.0 is a significant leap forward." — nothing looks ahead. The heading survived the rewrite; its content didn't. The original's "Looking Ahead" section at least matched its heading.
- "significant leap forward" is retained from the source's "represents a significant leap forward" — verdict-slop kept verbatim under a new roof.
- "by popular request from the community" — stilted; humans write "long requested" or nothing.

### C — 3rd
Extract-and-compress. The slop is gone and so is any evidence a person was present.
- Ends on the dark-mode bullet, full stop: "- Dark mode: a new dark theme across the dashboard, a frequent request from the community" — release notes that simply stop. No release framing, no closer, nothing after the bullets.
- "### Performance" vs "### New features" — inconsistent heading case, and the jump from "# Wren 2.4.0" straight to "###" is sloppy. Cuts both ways: sloppy is human, but combined with the total absence of voice it reads as mechanical stripping rather than human haste.
- "The query engine has been rearchitected, and benchmarks show queries running up to 3x faster on large datasets." — the passive construction is the source's skeleton with slop words deleted; "a frequent request from the community" is a stiff appositive.

### Degradation vs original
- A: localized — the mismatched "### Looking Ahead" heading is *worse* than the original at that one spot, where heading and fluff at least agreed.
- C: the abrupt ending drops the original's closing paragraph without replacing any release framing; borderline degradation in completeness, not in quality.
- Neither falls below the original overall ("We are thrilled to announce," "blazing-fast," "Despite these challenges inherent in any major release" — describing no challenges).

---

## Draft 5 — Docs page: Rate limits (LumenAPI)

**Ranking: 1. A · 2. C · 3. B**

### A — 1st
The best docs writing of the nine. Every sentence earns its place; "it may be time to upgrade your plan or optimize your integration" is how an actual docs person phrases an upsell. Headings were rebuilt ("Rate limits," "Standard limits," "Rate limit errors") instead of inherited. One quirk:
- "the enterprise plan offers custom configurations; contact sales." — the semicolon splice is odd register for docs; a human writes ", contact sales." or a new sentence. It's a human-flavored oddity, which is why A still wins.

### C — 2nd
Tight and mostly professional, but the seams show where it deleted headings without re-flowing the text.
- The first paragraph fuses a purpose statement with "The API enforces the following default limits: 1,000 requests per hour…" — that colon-formulation pointed at a "Standard limits" section in the source; the heading is gone, the bureaucratic pointer stayed, and now one paragraph does two jobs.
- A single orphan heading "### Handling rate limit errors" under "## Rate limits" — one lonely h3 with no siblings is a mechanical-flattening artifact, not a docs author's choice.
- "that may indicate a need to upgrade your plan or optimize your integration patterns" — retained nearly verbatim from the source ("may indicate a need to upgrade your plan or optimize your integration patterns"). "May indicate a need to" is hedge-bureaucratese; no working docs writer produces it. Also zero contractions anywhere ("If you are consistently hitting rate limits").

### B — 3rd
Front half is clean docs; back half collapses into AI-casual with an unidiomatic closer that I'd circle in red on page one.
- "contact our sales team and we'll work something out for your needs." — "work something out for your needs" is not English a native speaker writes. "Work something out for you" or "tailor something to your needs"; the collision of the two is machine assembly. On a technical docs page, "we'll work something out" is also tonally wrong.
- "our enterprise plan offers customized solutions —" — "customized solutions" is retained source slop, and the em-dash pivot into the closer is the humanizer tell again.
- "The limits are meant to be transparent and predictable" — the source said "we believe rate limiting should be transparent"; limits aren't "meant to be transparent," the system is. Slightly off agency, kept claim and all.
- Inherited the AI scaffolding wholesale: "Understanding Rate Limits," "### Overview," "### Handling Rate Limit Errors" — headings from a slop original, kept as-is.

### Degradation vs original
None below the original ("meticulously designed," "generous allowances," "support your journey" all deserved to die, and mostly did). B retains the most surviving slop ("customized solutions," the transparency claim) and adds one brand-new unidiomatic phrase, but the original is still worse.

---

## Summary table

| Draft | 1st | 2nd | 3rd | Decisive quote (3rd place) |
|---|---|---|---|---|
| 1 (README) | A | B | C | "one of those problems that never quite goes away" / "Nothing runs blind, either —" |
| 3 (Release notes) | B | A | C | ends on "- Dark mode: … a frequent request from the community" and stops |
| 5 (Docs) | A | C | B | "we'll work something out for your needs." |

Tally: A — two 1sts, one 2nd. B — one 1st, one 2nd, one 3rd. C — three 3rds.

## Verdict

A is the only method I would pass in review without a second look in two of three drafts: it rebuilds structure instead of inheriting it, and its flaws are human-shaped (a semicolon splice, a stiff noun phrase). B is the competent flatliner — grammatically immaculate, contraction-free, uniform in rhythm, and prone to quietly upgrading the spec ("generates the migrations") or collapsing into unidiomatic AI-casual exactly once, in the worst place ("work something out for your needs"), which costs it the draft-5 win. C is the consistent failure: in draft 1 it is the recognizable humanizer register — idiom, em-dash, filler tail, one per paragraph — and in drafts 3 and 5 it strips the slop without adding any human presence, leaving retained source phrasing ("may indicate a need to upgrade your plan or optimize your integration patterns"), orphaned headings, and documents that simply stop. If I ran these past a detector-assisted editorial review, C gets flagged every time, B gets flagged once, A likely clears.
