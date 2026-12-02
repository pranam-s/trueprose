# W5-J1 — blind rankings (drafts 1–6, tests\eval\w5-anon)

Judge angle: careful human reader who has read thousands of AI documents; looking for "a person wrote this on a real deadline." End notes judged as contract, not prose.

---

## Draft 1 — README intro (SyncForge)

**Ranking: 1. B, 2. A, 3. C**

**B** — Has voice: "Keeping database schemas consistent across environments is one of those problems that never quite goes away, and it eats more time than most teams care to admit." and "Nothing runs blind, either — every migration is validated, reversible, and logged." Reads like a dev who resents marketing copy.
Residual tells:
- "one of those problems that never quite goes away" — stock conversational-opener pattern, common in AI's "casual" register.
- "bridge the gaps between them" — retains the source cliché "bridge the gap."
- "you can see what changed at a glance" + "without much effort on your part" — "at a glance" cliché; the closer is stilted.

**A** — Clean, terse, credible.
Residual tells:
- "It diffs your schemas and shows you the differences between environments" — says the same thing twice; machine-compression redundancy.
- Uniform short declaratives, zero contractions, and an orphaned one-line paragraph "SyncForge supports PostgreSQL, MySQL, and SQLite." — reads like prose-ified bullets, more compression-bot than hurried human.

**C** — Competent but flat, and it invents.
Residual tells:
- "It diffs the schemas and generates the migrations to reconcile them" — the source never says it *generates* migrations; C added a feature. Paraphrase-bot behavior.
- "suits solo developers as well as large teams" — formal "suits," no voice anywhere.

**Degradation:** None. All three beat the original ("leverages cutting-edge diffing technology," "myriad of powerful features," "empowers you to take control of your schema management journey").

---

## Draft 2 — Cold email (Draftly → MergeStack)

**Ranking: 1. B, 2. A, 3. C**

**B** — "Subject: Quick call next week?" then "I'm Alex Rivera. I run Draftly" and "Questions"-free ending that just stops after the ask. Reads like a founder typing between meetings.
Residual tells:
- "The pitch:" as a paragraph label — clever-clever, reads like a copywriter (or an AI) showing off rather than a first-contact email.

**A** — Safe and clean.
Residual tells:
- "so your team wouldn't have to change its tools" and "I'd also set your team up with a 60-day trial" — conditional mood ("wouldn't," "I'd") where a live seller writes "won't / I'll"; the email hedges like a template, not a person asking for a call.

**C** — Smoothest prose, most residual sales-slop.
Residual tells:
- "Teams using Draftly save up to 15 hours a week" — converts the source's hedged "could potentially help … save" into a flat factual claim. Strengthened an unsupported claim.
- "so adoption is basically painless" — the original's "adoption is effortless" claim back in disguise.
- "I think there's a real partnership opportunity here" — salesy filler; paired em-dashes "— Slack, Notion, and Figma —".

**Degradation:** None. All better than "I hope this email finds you well!" / "revolutionizing the way marketing teams create and manage content."

---

## Draft 3 — Release notes (Wren 2.4.0)

**Ranking: 1. A, 2. C, 3. B**

**A** — Best voice, and it *repairs* the original's bug: the dangling closer "Despite these challenges inherent in any major release…" becomes "A major release always comes with a few rough edges, but the team is confident…" — a human fix, not a deletion. Opener "Version 2.4.0 is out, and this one is mostly about speed." is deadline-human.
Residual tells:
- "by popular request from the community" — keeps the unverifiable community-demand claim (with "The community has spoken, and we listened" inflation retained as fact).
- "a significant leap forward" — source puffery survives.

**C** — Clean minimal changelog.
Residual tells:
- "The query engine is completely rearchitected" and "Memory usage is significantly lower" — passive + intensity adverbs carried over from the source's register.
- Ends dead after the "New:" list with no closer; fine for changelogs, but combined with the passives it tilts machine-compressed.

**B** — Structurally odd: jumps straight from the H1 into "### Performance" with no intro sentence at all, everything passive ("has been rearchitected"), ends after a bullet. Reads like an extraction script's output, not notes a person typed.
Residual tells:
- "The query engine has been rearchitected" — passive; no human intro line anywhere to anchor a voice.

**Degradation:** None. All far better than "A New Era of Performance" / "groundbreaking" / "blazing-fast" / "Stay tuned for more updates!"

---

## Draft 4 — Blog intro (microservices costs)

**Ranking: 1. A, 2. B, 3. C**

**A** — Real rhythm: "I've watched microservices deliver exactly what they promise: … And I've watched teams find out what those promises cost, often too late." That antithesis sounds written, not generated.
Residual tells:
- "Microservices also bring complex operational challenges of their own." — flat filler sentence that then duplicates "the operational complexity they demand" two sentences later.

**B** — Good blog voice, concrete.
Residual tells:
- "their advocates talk about them like a silver bullet" — the source cliché survives.
- "the benefits are real, and so are the costs" — balanced-aphorism tic.
- "what I've learned: the trade-offs, and the problems that conference talks rarely mention" — clipped two-item colon list with a stray comma; slightly telegraphic.

**C** — Reads well sentence-by-sentence but re-slops the source: keeps "gold standard," "silver bullet," "one-size-fits-all solution," and "the honest truths that conference talks rarely mention" — four source clichés in six sentences, plus paired em-dashes. This is the classic humanizer failure: fluent paraphrase of the same slop.

**Degradation:** None. All beat "In the ever-evolving landscape… not just a trend — it's a fundamental shift" and "Buckle up — this journey."

---

## Draft 5 — Docs page (LumenAPI rate limits)

**Ranking: 1. A, 2. C, 3. B**

**A** — Most deadline-human: "custom configurations; contact sales." Full stop, done. "We recommend exponential backoff in your client." terse and correct.
Residual tells:
- H1 "# Rate limits" skips straight to "###" subsections — skipped heading level; plausibly human sloppiness, but sloppy.
- "optimize your integration" — clipped tail of the source phrase ("integration patterns"); reads slightly amputated.

**C** — Clean reference prose.
Residual tells:
- "Exceeding your limit returns an HTTP 429" — gerund-subject formality no rushed doc writer picks first.
- "a `Retry-After` header indicating when you can resume" — "indicating when you can resume" is the source phrasing kept verbatim.

**B** — Keeps the AI scaffolding: headings "Understanding Rate Limits," "Overview," "Handling Rate Limit Errors" all survive from the original, which is where the slop lived.
Residual tells:
- "contact our sales team and we'll work something out for your needs" — chummy, unnatural closer; nobody writes "work something out for your needs" in docs.
- "Use exponential backoff in your application rather than retrying immediately" — added advice with no source ("rather than retrying immediately" is invented).
- "The limits are meant to be transparent and predictable" — the original's "we believe" belief-claim retained as design fact; em-dash before the closer.

**Degradation:** None. All beat "meticulously designed to safeguard the platform while offering generous allowances" and "support your journey."

---

## Draft 6 — Slack project update (Orchestrator migration)

**Ranking: 1. B, 2. C, 3. A**

**B** — Most "typed in 90 seconds": "Hey team. Orchestrator migration update: we're on track." / "The big one this week:" / "Questions about any of this, ping me." and "(fix in progress)" parenthetical. This is deadline Slack.
Residual tells:
- Drops every emoji from a Slack update whose source was emoji-laden (:rocket: :dart: :tada:) — a register choice some humans make, but here it flattens the channel voice.
- "better than we expected" / "across the board" — both carried from source with no friction.

**C** — Reads like a competent person's update, slightly more email than Slack ("Hey team," with comma; full paragraphs).
Residual tells:
- "we hit a big milestone this week" — the source's "significant milestone" framing survives.
- "if you want a deeper dive on any part of this" — "deeper dive" is the source's phrase.

**A** — Good Slack energy ("Related: the backlog processor still runs on Redis 5") but keeps the original's inflation and verbal tics most visibly.
Residual tells:
- "That was a monumental effort and the whole team pulled it off" — "monumental" is exactly the achievement inflation a humanizer should have swapped for "big lift."
- "happy to dive into any area" — direct echo of the source's "dive deeper into any area."
- Four em-dashes in a short message.

**Degradation:** None. All beat "comprehensive update … significant milestone in our journey" / "meticulously documenting" / "Please don't hesitate to reach out."

---

## Summary

| Draft | 1st | 2nd | 3rd | Degradation (worse than original) |
|---|---|---|---|---|
| 1 README | B | A | C | None |
| 2 Cold email | B | A | C | None |
| 3 Release notes | A | C | B | None |
| 4 Blog intro | A | B | C | None |
| 5 Docs page | A | C | B | None |
| 6 Slack update | B | C | A | None |

Pattern: C never places first. Its failure mode is consistent — fluent paraphrase that carries source clichés through ("gold standard," "silver bullet," "honest truths," "milestone," "deeper dive," "indicating when you can resume"), slips into passive/formal register ("has been rearchitected," "Exceeding your limit returns"), and twice crosses into claim changes (D1 invents "generates the migrations"; D2 hardens "could potentially save" into "Teams using Draftly save"). A wins on prose with rhythm but compresses like a bot in bullet-heavy drafts (D1's doubled clause, orphaned spec line). B wins on deadline-voice and claim discipline, but keeps stock conversational tics ("one of those problems that never quite goes away," "at a glance"), retains AI heading scaffolding (D5), and in D3 omits any intro line at all. Every candidate improved on the original in all six drafts; no degradation anywhere.
