# W5-J3 — Blind rankings (2026-12-02)

Judge: W5-J3. Criterion: "would a human reader scrolling this infer it was AI-written?" Judged from the writing only; end notes ignored per contract.

---

## Draft 1 — README intro (SyncForge)

**Ranking: C > A > B**

**C (1st).** Reads like an engineer's terse docs. Best single move: it breaks the original's triad into clauses — "Every migration is validated before it runs, can be reversed, and is logged" — instead of copying the rhythm. No stock idioms anywhere.
Residuals: "suits solo developers as well as large teams" is faint marketing residue from the original's "Whether you're a solo developer or part of a large enterprise team."

**A (2nd).** Clean vocabulary but mechanical compression. Tell: "It diffs your schemas and shows you the differences between environments" — says the same thing twice; a human engineer doesn't restate "diff" as "shows you the differences". Tell: the intact triad "validated, reversible, and logged". Every sentence carries exactly one fact at near-identical length — the uniform rhythm is the kind readers now associate with "AI summarized this".

**B (3rd).** The performed-casual register, which is the most recognizable AI-trying-to-sound-human mode. Quotes: "one of those problems that never quite goes away, and it eats more time than most teams care to admit" (two stock idioms in one sentence); "bridge the gaps between them" (inherits the original's slop "bridge the gap"); "see what changed at a glance"; "Nothing runs blind, either —"; "That holds up whether you're working alone…" (vague demonstrative opener); "without much effort on your part" (reassurance closer).

**Degradation:** none. All three beat the original's "myriad of powerful features" / "experience the future" slop.

---

## Draft 2 — Cold email

**Ranking: A > B > C**

**A (1st).** Reads like a real SDR email: plain, slightly stiff, no performed personality. Residuals are minor: "so your team wouldn't have to change its tools" (odd subjunctive where a human writes "won't"), and "what a fit with MergeStack could look like" (corporate-AI cadence, but genuinely plausible sales-speak).

**B (2nd).** Clipped busy-founder voice mostly works; "Questions"-less sign-off straight to "Best regards" is plausibly human. Tell: "The pitch:" — announcing your own informality is a humanizer move. "I'd like to explore a partnership." is stiff enough to read either way.

**C (3rd).** Densest residue of the original's sales rhythm. Quotes: "I think there's a real partnership opportunity here" (inherits the original's "partnership opportunity" puffery); "so adoption is basically painless" (the original's "adoption is effortless" claim with a casual gloss painted on); "tools you probably already use — Slack, Notion, and Figma —" (flattery + em-dash aside pattern); "talk through what would actually fit MergeStack's needs" ("actually" as performed candor); "If it's helpful, I can also…".

**Degradation:** none.

---

## Draft 3 — Release notes (Wren 2.4.0)

**Ranking: B > C > A**

**B (1st).** Dry changelog, zero slop vocabulary, no voice theatrics — exactly what a maintainer dashes off. Residual: "a frequent request from the community" is a softened leftover of "The community has spoken, and we listened".

**C (2nd).** "New:" as the list intro is a good human-engineer move. Residuals: intensifiers inherited verbatim — "completely rearchitected" and "significantly lower" both come straight from the original's "completely rearchitected" / "significantly reduced".

**A (3rd).** Has the most voice ("this one is mostly about speed", "a few rough edges") but pays for it in residue: "from the ground up" (lifted from the original's "Built from the ground up"), "the team is confident that 2.4.0 is a significant leap forward" (near-verbatim from the original's closing slop). Structural tell: keeps the "### Looking Ahead" heading over a paragraph that no longer looks ahead — inherited skeleton. Also tonally mixed: casual opener, boilerplate closer.

**Degradation:** none.

---

## Draft 4 — Blog post intro (microservices)

**Ranking: A > B > C** (A vs B close)

**A (1st).** Best vocabulary strip and one genuinely vivid line: "I've watched teams find out what those promises cost, often too late." Flaws: the opening "watched… And I've watched" anaphora is writerly-crafted; paragraph 2 opens with a redundancy artifact — "Microservices also bring complex operational challenges of their own" re-states what paragraph 1 already implied, and its "also" anchors to nothing; the original's rhetorical skeleton survives ("the interesting question isn't whether they're good or bad. It's whether…").

**B (2nd).** Fluent but generic — fluent-generic is itself a machine signal. Tells: "The benefits are easy to list: … The costs are harder to see coming" (the LLM-favorite antithesis pivot); "the trade-offs, and the problems" — comma before "and" in a two-item list, a paraphrase artifact a careful reader notices; "advocates talk about them like a silver bullet" (awkward simile — "like" where "as" or "it's" belongs).

**C (3rd).** Keeps the original's cliché wardrobe almost intact: "gold standard", "silver bullet", "one-size-fits-all", "honest truths". Tell: "— the architecture everyone says you should want" is the self-aware wink an LLM humanizer appends to defuse a cliché it was told to keep. Near-verbatim inheritance: "So the real question isn't whether microservices are good or bad. It's whether your organization is ready for the operational complexity they demand."

**Degradation:** none worse than the original, but C is the closest call in the set — it trims "ever-evolving landscape", "myriad", and "Buckle up" while keeping most of the rest. A skeptical reader could flag C as barely-treated AI.

---

## Draft 5 — Docs page: Rate limits

**Ranking: C > A > B**

**C (1st).** Front-loads the numbers like a real engineer wrote it: "The defaults are 1,000 requests per hour on free and 10,000 requests per hour on pro." and "Exceeding your limit returns an HTTP 429." Residuals: "Contact our sales team to learn more." is a stock marketing close, and "optimize your integration patterns" keeps the original's exact phrase "integration patterns".

**A (2nd).** Cleanest vocabulary; "contact sales." blunt close reads human. Flaws: "custom configurations; contact sales." — the semicolon join is off-register for docs; and like draft-1 A, it's one-fact-per-sentence compression with uniform rhythm, which can itself read as machine summary.

**B (3rd).** Most inherited scaffolding. Quotes: keeps the original's "## Understanding Rate Limits" and "### Overview" headings (structure residue); "The limits are meant to be transparent and predictable" (retains the original's belief-claim "we believe that rate limiting should be transparent and predictable" as fact); "our enterprise plan offers customized solutions — contact our sales team and we'll work something out for your needs" ("customized solutions" verbatim from the original slop, plus an appended casual promise and em-dash).

**Degradation:** none.

---

## Draft 6 — Slack project update

**Ranking: B > C > A**

**B (1st).** Reads like a real engineer's update between meetings: "The big one this week: all 47 services…", "(fix in progress)", "Questions about any of this, ping me.", "~35% faster". Dropping the emoji entirely is a choice a busy human makes. No notable tells.

**C (2nd).** Solid human voice; residuals: "big milestone" (kept the original's milestone framing), "a deeper dive on any part of this" (kept "dive" from "dive deeper"). "still runs Redis 5" is missing a preposition — reads as a typo, which paradoxically helps it pass as human, though it's also just sloppy.

**A (3rd).** Keeps the original's scaffolding and slop words: emoji plus bold labels plus "We hit a significant milestone this week"; "That was a monumental effort and the whole team pulled it off" ("monumental" lifted verbatim, celebration performed); "We're actively working on a solution and have a clear path forward" (near-verbatim from the original's "actively working on a solution and are confident in our path forward"); "Related: the backlog processor still runs on Redis 5" ("Related:" is an odd written connector in chat); "Keep up the momentum! :tada:" (direct inheritance of the closer).

**Degradation:** none.

---

## Summary

| Draft | 1st | 2nd | 3rd | 3rd's main tell |
|---|---|---|---|---|
| 1 README | C | A | B | performed-casual idioms ("never quite goes away", "care to admit") |
| 2 Cold email | A | B | C | sales-slop rhythm ("basically painless", "real partnership opportunity") |
| 3 Release notes | B | C | A | verbatim slop residue ("significant leap forward") + inherited headings |
| 4 Blog intro | A | B | C | cliché wardrobe kept (gold standard, silver bullet, honest truths) |
| 5 Docs: rate limits | C | A | B | inherited headings + "customized solutions" + casual promise |
| 6 Slack update | B | C | A | "monumental", "path forward", "Keep up the momentum!" kept |

Win counts: A 2, B 2, C 2.

**Verdict.** No candidate degraded below its original anywhere; the originals were uniformly heavy slop and every rewrite beat them. The failure modes split cleanly by strategy: compression-based rewrites (A in drafts 1 and 5) remove the vocabulary but leave uniform one-fact-per-sentence rhythm, which an attentive reader can still smell; performed-casual rewrites (B in draft 1, C in draft 2) fail on stock idiom density — "one of those problems that never quite goes away" and "basically painless" are exactly the register readers have learned to flag as "AI told to sound human"; and the worst failures are inheritance failures — draft-4 C keeping "gold standard… silver bullet… honest truths" with a self-aware wink, draft-3 A keeping "significant leap forward" under an inherited "Looking Ahead" heading, draft-6 A keeping "path forward" and the momentum closer. The winners shared two traits: breaking the original's triads and parallel structures rather than re-flowing them (draft-1 C), and front-loading concrete facts in a terse register (drafts 3 B, 5 C, 6 B). Verbatim word-level residue from the source — "customized solutions", "integration patterns", "completely", "significantly" — was the most common single tell across all candidates and all methods.
