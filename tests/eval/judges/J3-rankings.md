# J3 — Blind reader rankings (drafts 1–6)

Judge stance: I am a reader scrolling the page. The question is not "is this good writing" but "would I clock this as machine-written?" I judged only the prose. End notes (gap flags / "no source for" lines) are part of the output contract and were excluded from judgment. Originals were read only to calibrate what the rewrites were working from.

---

## Draft 1 — README intro (SyncForge)

**Ranking: 1. B, 2. A, 3. C**

**B** reads like a specific person wrote it. The line that settles it: *"so when one misbehaves you roll it back instead of reconstructing what happened by hand."* Nobody's template generates "reconstructing what happened by hand" — that's someone who has actually reconstructed a broken migration by hand. The bare section *"PostgreSQL, MySQL, and SQLite."* as a complete paragraph is also a very human kind of laziness-by-design in READMEs. Minor tell: the opening triad *"It diffs the schemas, shows you the differences, and applies the changes"* is a tidy three-beat, and *"a migration engine built for zero-downtime deployments"* keeps the original's phrase.

**A** would not trip an AI alarm, but it has zero pulse. *"SyncForge keeps database schemas consistent... It diffs the schemas and generates the migrations to reconcile them, and its interface shows the differences so developers can see what will change."* Every sentence is the same length, same register, same doc-voice. Humans writing READMEs usually leave one opinionated fingerprint ("We built this because…"); there is none. It reads as documentation, which is plausible — but anonymous enough that a suspicious reader could go either way. *"and suits solo developers as well as large teams"* is slightly stiff.

**C** carries the loudest tells, and they are the specific tells of text that has been *run through a casualizer*: *"Keeping database schemas consistent across environments is one of those problems that never quite goes away, and it eats more time than most teams care to admit."* Both idioms in one sentence — "one of those problems that never quite goes away" + "more than most teams care to admit" — is the signature of AI performing casualness. Also *"Nothing runs blind, either —"* (em-dash + "either" casualizer move) and *"so your databases stay aligned without much effort on your part"* ("on your part" is stilted filler). A scrolling reader who has seen AI casual prose before clocks this pattern.

**Residual tells:** B — "built for zero-downtime deployments" (retained); A — uniform rhythm, no first person anywhere; C — quoted above.

**Degradation:** None. All three are clearly better than the original (*"In today's fast-paced development landscape"*, *"myriad of powerful features"*, *"schema management journey"*). C is the weakest improvement but still a real one.

---

## Draft 2 — Cold email (Draftly → MergeStack)

**Ranking: 1. B, 2. A, 3. C**

**B** sounds like one identifiable founder. *"I'd like 20 minutes on a call with you next week, and I'll keep this email short enough to earn them."* That is a person with a theory of the reader's inbox. Also *"so trying it doesn't mean retooling how the team already works"* — practical, unglamorous, true-sounding. Signing *"Best,"* instead of *"Best regards,"* is a real register drop. Weakness: *"I've been following MergeStack's growth for a while"* survives from the original's flattery line, and the four-paragraph shape (ask → pitch → proof → close) is immaculately organized for someone promising to "keep this short."

**A** is a competent human-sounding email, slightly salesier. *"Do you have 20 minutes next week?"* and *"talk through what would actually fit MergeStack's needs"* — the "actually" does real work. *"so adoption is basically painless"* — "basically" rescues it, but "adoption" is onboarding-deck vocabulary retained from the original's *"ensure that adoption is effortless."* Mild tell: *"I think there's a real partnership opportunity here"* keeps the original's "partnership opportunity" frame, and the value paragraph is a perfectly balanced claim + feature pair.

**C** is the sanitized template. It lifts the original's ask almost verbatim: original *"Would you be open to a brief 20-minute call next week to explore how we might collaborate?"* → C *"Would you be open to a 20-minute call next week?"* — the stiffest sentence in the original, kept. *"what a fit with MergeStack could look like"* is LinkedIn-polish speak. *"Best regards"* retained. Nothing in C is objectionable; nothing in C is a person. It reads as email-as-a-service.

**Residual tells:** B — "I've been following MergeStack's growth"; A — "adoption," "partnership opportunity"; C — quoted above.

**Degradation:** None. All three bury the original (*"I hope this email finds you well!"*, *"revolutionizing"*, *"tailored solutions"*).

---

## Draft 3 — Release notes (Wren 2.4.0)

**Ranking: 1. B, 2. C, 3. A**

**B** opens like a human maintainer: *"Version 2.4.0 is out, and this one is mostly about speed."* "This one is mostly about speed" is exactly the sentence a dev writes when they can't be bothered to hype. Active *"We rearchitected the query engine"* also helps. But the tail spends back what the opener earns: *"A major release always comes with a few rough edges, but the team is confident that 2.4.0 is a significant leap forward."* — "a significant leap forward" is retained PR-speak from the original's *"represents a significant leap forward,"* and *"by popular request from the community"* is stock. Net: still reads human, with a corporate aftertaste in one paragraph.

**C** is a clean, competent changelog. *"## Added"* follows the keep-a-changelog convention humans actually use, and *"Dark mode across the dashboard, after plenty of requests for it"* has the right off-hand tone. The dense opener — *"Benchmarks on large datasets show queries running up to 3x faster after the query engine rearchitecture, and memory usage is down thanks to a new streaming allocator."* — is one breath for two facts, but not implausibly so. Residual cliché: *"built from the ground up"* survives from the original. C never establishes a person, but it never trips an alarm either.

**A** is where a suspicious reader starts to squint. Not because of what's there — because of the shape. Zero first person, passive throughout: *"The query engine has been rearchitected,"* *"The new streaming allocator also reduces memory usage."* — the "also" connective chaining is machine-even. Bullets are all noun-colon-clause in identical rhythm: *"Incremental indexing: real-time search across millions of documents."* Humans write changelogs like this when a bot generates them from commit metadata; humans writing them by hand leave one irregular sentence somewhere. A doesn't.

**Residual tells:** B — "significant leap forward," "by popular request"; C — "built from the ground up"; A — quoted passive/rhythm pattern.

**Degradation:** None. All three kill the original's worst artifact (the non-sequitur *"Despite these challenges inherent in any major release"* — no challenges were ever mentioned). B reattaches a softened version of it (*"a few rough edges"*), but as a hedge it now parses.

---

## Draft 4 — Blog intro (microservices)

**Ranking: 1. A, 2. B, 3. C**

**A** is the only candidate that sounds like a specific writer with a grudge. *"Microservices have been the default answer for so long that picking a monolith now requires a defense."* Then fragments and rhythm breaks humans use and AI mostly doesn't: *"The benefits are real. Independent deployments, the freedom to use different technologies per service, faults that stay contained instead of spreading. None of that is in dispute."* Then concrete cost detail: *"more things to monitor and more ways for the system to fail, plus coordination overhead between teams that used to share a codebase."* And it sets up and pays off a metaphor: *"watching teams adopt this pattern and then meet its bill"* → *"So this is a post about the bill."* One caution: the bill callback is *constructed* — a reader attuned to writerly cleverness might smell a machine doing "voice." It's the only thing in A that could cost it, and it's mild.

**B** is a neutral, faithful digest. Its tells are symmetry: *"the benefits are real, and so are the costs"* followed two sentences later by *"The benefits are easy to list... The costs are harder to see coming."* Two balanced antitheses in one intro is a machine's idea of contrast. *"Whether they're worth it comes down to whether your organization is ready"* — the whether…whether doubling clunks. It keeps the original's title and *"conference talks rarely mention."* Reads like a decent human blog intro written on autopilot.

**C** is the most conservative rewrite and it shows: it keeps the original's entire cliché skeleton — *"gold standard"*, *"silver bullet"*, *"one-size-fits-all"*, *"honest truths"*. Compare original *"the challenges... that teams often discover too late"* → C *"the challenges they introduce tend to surface late"*; original *"The real question isn't whether microservices are good or bad. The deeper issue is whether your organization is ready..."* → C *"So the real question isn't whether microservices are good or bad. It's whether your organization is ready..."* — the original's rhetorical architecture survives intact, one coat of paint applied. A reader who reads a lot of AI blogs will recognize this exact intro shape (question hook / credibility claim / benefits-pitfalls balance / "the real question isn't X, it's Y").

**Residual tells:** C — "gold standard," "silver bullet," "one-size-fits-all," "honest truths," and the not-X-but-Y closer; B — double antithesis; A — the constructed bill-callback.

**Degradation:** None. All three are massive improvements on *"In the ever-evolving landscape"* / *"Buckle up — this journey might change how you think."* C is the thinnest margin but still ahead of the original.

---

## Draft 5 — Docs page: rate limits

**Ranking: 1. B, 2. A, 3. C**

**B** is what a real docs page looks like after a human editor is done. *"LumenAPI rate-limits accounts to keep usage fair and performance consistent for everyone."* No sermon, no self-praise. *"For higher limits, the enterprise plan offers custom configurations; contact sales."* — "custom configurations" is concrete where the original said "customized solutions tailored to your specific needs," and the semicolon plus the clipped "contact sales" is how documentation actually ends. I found no phrase in B that a reader would flag. Cleanest candidate across all six drafts.

**A** is good but carries original DNA. *"The limits are meant to be transparent and predictable"* — retained from the original's *"we believe that rate limiting should be transparent and predictable"*, just re-voiced. Worse: *"our enterprise plan offers customized solutions"* — the original's exact stock phrase, kept whole; that's marketing copy sitting in a docs page, and it's precisely the register that makes readers suspect generated text. The recovery is the very human *"contact our sales team and we'll work something out for your needs"* — though "work something out" is oddly hand-wavy for docs. Heading *"Understanding Rate Limits"* is also retained — the canonical AI-docs title.

**C** mostly reads fine but its final paragraph is a near-verbatim lift of the original's most bureaucratic sentence. Original: *"consistently hitting rate limits may indicate a need to upgrade your plan or optimize your integration patterns."* C: *"Consistently hitting the limit may indicate a need to upgrade your plan or optimize your integration patterns."* — "may indicate a need to" survives word-for-word. That is pure processed-bureaucratese, and it's the tell. *"Contact sales to arrange one."* is stiff; *"Implement exponential backoff on retries rather than calling at a fixed interval"* is actually a good concrete addition. The structural rebuild (*"## Exceeding the limit"*) reads human-authored.

**Residual tells:** C — "may indicate a need to... optimize your integration patterns" (verbatim); A — "transparent and predictable," "customized solutions," "Understanding Rate Limits"; B — none found.

**Degradation:** None. All three exterminate the original's *"meticulously designed to safeguard the platform while offering generous allowances"* and *"support your journey."*

---

## Draft 6 — Slack-style project update

**Ranking: 1. A, 2. C, 3. B**

**A** is the most convincing human artifact in the whole set. Slack-native moves everywhere: *"and it's a good one:"*, the fragment *"Migration done."*, the tilde in *"~35% faster"*, *"Big picture, still on track."*, *"we've got a handle on it."* The decisive line is the honest one: *"I've been writing up each component as it moves over, so whoever maintains this after us isn't starting from zero, and there are still a few left to write up."* The original claimed *"meticulously documenting every component"*; A quietly corrects that overclaim mid-sentence. Self-correction of your own status report is something a machine asked to "humanize" almost never does, and something humans do constantly. *"Questions about any of it, come find me."* is how people actually end Slack posts.

**C** is a clean, plausible update. *"we hit a big milestone this week"* (de-stocked from "significant milestone"), *"future maintainers have something to work from"*, *"Ping me with questions"* — all natural. Tells are structural: the perfectly balanced four-paragraph shape (milestone / perf / issues / next) and the tidy *"Two open issues:"* enumeration make it read *composed* rather than dashed off. Humans do write organized updates, so this is suspicion, not conviction. *"roughly 35% faster across the board"* retains the original's "across the board."

**B** is the original with light sanding. It keeps the emoji scaffolding (*:rocket:*, *:dart:*, *:tada:*) — defensible, teams do have ritual post formats — but it also keeps the original's whole managerial vocabulary: *"We hit a significant milestone this week"*, *"That was a monumental effort"*, *"We're actively working on a solution and have a clear path forward"* (original: *"actively working on a solution and are confident in our path forward"*), *"happy to dive into any area"*, *"Keep up the momentum!"*. That is five stock-manager phrases in twelve lines. A reader who works at a company where everyone pastes their updates through an assistant will read exactly that.

**Residual tells:** B — quoted above; C — "across the board," over-tidy structure; A — none of substance.

**Degradation:** None, but B is the closest call in the set — it stays above the original only because *"It's worth noting"*, *"meticulously"*, *"comprehensive"*, and *"Please don't hesitate"* are gone. Another pass in B's register and it would be indistinguishable from the source.

---

## Summary table

| Draft | 1st | 2nd | 3rd | Deciding quote |
|---|---|---|---|---|
| 1 README | **B** | A | C | B: *"you roll it back instead of reconstructing what happened by hand"* vs C: *"one of those problems that never quite goes away"* |
| 2 Cold email | **B** | A | C | B: *"I'll keep this email short enough to earn them"* vs C: *"Would you be open to a 20-minute call"* (lifted from original) |
| 3 Release notes | **B** | C | A | B: *"this one is mostly about speed"* vs A: uniform passive, zero first person |
| 4 Blog intro | **A** | B | C | A: *"picking a monolith now requires a defense"* vs C: keeps "gold standard"/"silver bullet"/"one-size-fits-all" |
| 5 Docs | **B** | A | C | B: no flags found vs C: *"may indicate a need to"* lifted verbatim |
| 6 Slack update | **A** | C | B | A: *"there are still a few left to write up"* (self-correction) vs B: *"clear path forward… Keep up the momentum!"* |

**Score by candidate:** A: 2 firsts, 3 seconds, 1 third. B: 4 firsts, 2 thirds. C: 0 firsts, 2 seconds, 4 thirds.

## Verdict patterns

The failure modes split cleanly by candidate, and they are *different* failure modes, which suggests genuinely different methods:

- **C's tells are residuals**: it leaves the source's exact vocabulary in place — "Would you be open to," "may indicate a need to," "gold standard," "monumental effort," "diffing technology." Where it does add color, it adds the *stock* casualisms ("one of those problems that never quite goes away," "more than most teams care to admit"), which are themselves recognizable AI-casual signatures. C reads as "the original, washed."
- **A's tells are absence**: uniform sentence rhythm, no first person, no opinion, metronomic paragraphing (drafts 1, 3). When A is allowed a voice (drafts 4, 6) it produces the two best artifacts in the set — the microservices intro and the Slack update are the only passages here I'd unhesitatingly call human.
- **B's tells are one per draft**: strong, specific, person-like prose everywhere, with a single retained stock phrase ("significant leap forward," "I've been following MergeStack's growth") left in each. Most consistent, most often first.

**Degradation: none.** All 18 candidates rank above their originals. Nearest to the floor: draft-6 B, which sandpapers the original without changing its register.
