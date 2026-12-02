# W5-J2 — Blind Rankings (skeptical professional editor)

Judged from `tests\eval\w5-anon\draft-1..6` only. End notes treated as output contract, not judged.
Standard applied: would I believe a working human wrote this on deadline? I grade seams, retained
puffery vocabulary, tidy rhetorical arcs, and stock humanizer phrasing.

---

## Draft 1 — README intro (SyncForge)

**Ranking: 1) B  2) A  3) C**

**B — 1st.** Reads like a developer who dislikes marketing copy but still has to sell the tool.
"It uses diffing technology to compare your development, staging, and production databases and
bridge the gaps between them" carries the original's claims without the adjectives, and "Nothing
runs blind, either — every migration is validated, reversible, and logged" is a natural spoken
emphasis. Residual tells: the problem→features→closer arc is lifted wholesale from the original,
just re-voiced; "one of those problems that never quite goes away, and it eats more time than most
teams care to admit" is a stock humanizer pairing (two softeners stapled to one sentence); the
closer "so your databases stay aligned without much effort on your part" re-imports the original's
ease promise in disguise.

**A — 2nd.** Honest and clean, and I'd accept it from a busy maintainer. But the cadence is
machine-uniform: three flat declaratives of near-identical length, then a facts paragraph, then a
one-line spec paragraph. "It diffs your schemas and shows you the differences between
environments" says the same thing twice — a human editor collapses that. No contractions anywhere
also stiffens it. Believable, but it reads like a changelog entry promoted to an intro.

**C — 3rd.** Two problems. It invents capability: "It diffs the schemas and generates the
migrations to reconcile them" — the source never says it *generates* migrations. And "suits solo
developers as well as large teams" is stilted, translated-sounding register ("suits" plus
"as well as" is a construction humans avoid in READMEs). Also silently changed the heading level
from `##` to `#`, which a careful human editor wouldn't do to someone else's doc.

**Degradation:** None worse than the original (the original is saturated slop). C's invented
"generates the migrations" is an accuracy regression, not a writing one.

---

## Draft 2 — Cold email (Draftly → MergeStack)

**Ranking: 1) B  2) A  3) C**

**B — 1st.** Best email on the board. "Subject: Quick call next week?" does what real cold-email
subjects do. "I'm Alex Rivera. I run Draftly, an AI content platform for marketing teams" is how
founders actually introduce themselves. The hedge survives intact: "could save your content team
up to 15 hours a week." Residual tells: "The pitch:" is a writer's stage direction — real emails
rarely label their own paragraphs — and "I'd like to explore a partnership" is formal next to the
terse subject line. Slight register wobble, not enough to break it.

**A — 2nd.** Fully competent and sendable, which is exactly its problem: it's uniformly
competent. Every paragraph is 2–3 even sentences, no rhythm breaks. "wanted to reach out about
working together" is stock outreach phrasing, and the closer "Looking forward to hearing from
you." is the original's closer with the exclamation trimmed. I'd believe a human template-writer
wrote it; I wouldn't believe a specific person did.

**C — 3rd.** The sneaky-humanizer draft. It *upgrades* a hedged claim into a factual one:
original says "could potentially help your content team save up to 15 hours per week"; C asserts
"Teams using Draftly save up to 15 hours a week." It re-imports the effortlessness promise the
others cut: "so adoption is basically painless" (original: "adoption is effortless"), keeps
"extended" from "extended 60-day trial," and wraps the integration list in a paired em-dash aside
— "the tools you probably already use — Slack, Notion, and Figma —" — which is a signature AI
construction. "talk through what would actually fit MergeStack's needs" leans on the "actually"
tic. Casual words sprinkled over unchanged claims: that's cosmetic, not human.

**Degradation:** C's hedge removal is a substantive regression — a reader now treats an
unverified number as established fact. Still not worse than the original overall.

---

## Draft 3 — Release notes (Wren 2.4.0)

**Ranking: 1) A  2) C  3) B**

**A — 1st.** "Version 2.4.0 is out, and this one is mostly about speed" is the only line across
all eighteen candidates that sounds like the engineer actually wrote it — opinionated, specific,
slightly tired. The broken closing of the original ("Despite these challenges inherent in any
major release…" — challenges never mentioned) is repaired into "A major release always comes with
a few rough edges," which is a genuinely human fix. Residual tells: "the team is confident that
2.4.0 is a significant leap forward" retains the original's puffery near-verbatim, and "by popular
request from the community" keeps the community-demand claim in weakened form.

**C — 2nd.** Clean and terse, no arc problems. But it leaves intensifier residue: "The query
engine is completely rearchitected" and "Memory usage is significantly lower" both keep the
original's adverbs ("completely," "significantly") — the exact intensifiers an editor cutting
puffery removes first. Starting cold with "Version 2.4.0 is out." is fine; ending at the bullet
list is fine; the leftovers are the tell.

**B — 3rd.** Reads like an edit log, not release notes. No opener at all — heading straight into
"### Performance" — and the document just stops after the dark-mode bullet. "The query engine has
been rearchitected" is agentless passive; humans writing release notes say who did what.
Formatting break: `# Wren 2.4.0` followed by `### Performance` skips a level. Accurate, minimal,
and bloodless — the least human cadence of the three, even though nothing in it is wrong.

**Degradation:** None. B's dropped closing is defensible since the original's closing was broken.

---

## Draft 4 — Blog post intro (microservices)

**Ranking: 1) B  2) A  3) C**

**B — 1st.** Best structural editing of the six drafts. "The benefits are easy to list:
independent deployments, technology diversity, and better fault isolation. The costs are harder
to see coming" is a real writer's antithesis, and "teams often discover how much only after
they've committed" lands the point. The title is sensibly downcased. Residual tells: "Whether
they're worth it comes down to whether your organization is ready for that complexity" stumbles
on the whether/whether repetition, and "This post goes through what I've learned: the trade-offs,
and the problems that conference talks rarely mention" has a dangling comma in its list. Both are
human-clumsy, which is why B still wins.

**A — 2nd.** The first paragraph is excellent: "I've watched microservices deliver exactly what
they promise… And I've watched teams find out what those promises cost, often too late." Then the
seam shows. Paragraph two opens "Microservices also bring complex operational challenges of their
own" — *also?* The costs were already the subject of paragraph one, so this backtracks and
re-announces them. That's sentence-level rewriting without paragraph-level coherence, the classic
stitched-edit scar. It also retains "the operational complexity they demand" verbatim from the
original.

**C — 3rd.** Cosmetic surgery on the original's skeleton. It keeps the puffery vocabulary —
"gold standard," "silver bullet," "honest truths that conference talks rarely mention" — and
reproduces the original's rhetoric nearly verbatim: "So the real question isn't whether
microservices are good or bad. It's whether your organization is ready for the operational
complexity they demand." That's the original's "The real question isn't… The deeper issue is…"
with one word swapped, keeping the not-X-It's-Y contrast structure and the em-dash cadence. Two
adjacent sentences open with "So" ("So are the pitfalls." / "So the real question…") — a
humanizer tic. Word-swapped originals are the #1 thing I flag in freelance submissions.

**Degradation:** None.

---

## Draft 5 — Docs page (rate limits)

**Ranking: 1) C  2) A  3) B**

**C — 1st.** The best docs page of the set: it frontloads the numbers, merges overview and
defaults into one honest paragraph, and cuts every vanity phrase. "If you're hitting the limit
consistently, that may be a sign you need to upgrade your plan" keeps the source hedge at source
strength. Residual tells are mild: "Exceeding your limit returns an HTTP 429" is a stiff
gerund-subject construction, and "optimize your integration patterns" is retained verbatim from
the original.

**A — 2nd.** Also clean, and "For higher limits, the enterprise plan offers custom
configurations; contact sales" is admirably stripped. But the formatting has a hierarchy break —
`# Rate limits` followed by `### Standard limits`, skipping a level — which a human editor
standardizing a docs page would not leave behind. The clipped semicolon style ("custom
configurations; contact sales") reads slightly formal next to the conversational "it may be time
to upgrade."

**B — 3rd.** Retains the original's puffery verbatim: "our enterprise plan offers customized
solutions — contact our sales team and we'll work something out for your needs" keeps
"customized solutions" word-for-word, bolts on a chatty promise ("we'll work something out for
your needs") the source doesn't support, and decorates it with an em-dash. It also invents an
instruction: "Use exponential backoff in your application rather than retrying immediately" — the
"rather than retrying immediately" clause has no source. And it keeps the original's "Understanding
Rate Limits" title, the section title an editor cutting a docs page renames first.

**Degradation:** None, though B's unsourced retry instruction edges toward making things up.

---

## Draft 6 — Slack project update (Orchestrator)

**Ranking: 1) B  2) C  3) A**

**B — 1st.** The only candidate that fully commits to Slack register: "Hey team. Orchestrator
migration update: we're on track." Then "The big one this week:", "Scheduling is ~35% faster"
(the tilde is doing real human work), "(fix in progress)", and the fragment "Questions about any
of this, ping me." Fragments and tilde are things humans type and models sand down. Dropping the
bold labels and emoji wall was the right call — the original's format *was* the tell. Residual
tell: "A couple of things still need work" is a tidy transition humans use too, but combined with
the evenly sized paragraphs the message is a touch composed.

**C — 2nd.** Natural and sendable. "Two open issues:" is good human labeling, and "still runs
Redis 5" is authentic tech shorthand. Residual tells: "we hit a big milestone this week" keeps the
milestone framing (downgraded from "significant milestone" to "big" — still the corporate beat),
and "or if you want a deeper dive on any part of this" retains the original's "dive" phrasing
rearranged. Minor: "Hey team," with the comma reads more email than Slack.

**A — 3rd.** Rewrites the sentences but keeps the original's performative register almost
untouched: "We hit a significant milestone this week," "That was a monumental effort," and the
closer "Keep up the momentum! :tada:" all survive from the source's rah-rah vocabulary — three
inflations an editor would cut. "Related: the backlog processor still runs on Redis 5" uses a
label-connector no one types mid-Slack-message, and "happy to dive into any area" retains the
original's phrasing. This is the "humanized but still corporate cheerleading" pattern: the words
moved, the tone didn't.

**Degradation:** None.

---

## Summary table

| Draft | 1st | 2nd | 3rd | Weakest's main tell | Worse than original? |
|---|---|---|---|---|---|
| 1 (README) | B | A | C | C invents "generates the migrations"; stilted "suits…as well as" | No |
| 2 (cold email) | B | A | C | C drops hedge, re-imports "basically painless" + em-dash aside | No (accuracy regression) |
| 3 (release notes) | A | C | B | B agentless passive, no opener, abrupt stop, heading skip | No |
| 4 (blog intro) | B | A | C | C word-swaps the original's arc verbatim ("gold standard," not-X-It's-Y) | No |
| 5 (docs) | C | A | B | B keeps "customized solutions" verbatim, adds unsourced promise | No |
| 6 (Slack update) | B | C | A | A keeps "significant milestone"/"monumental effort"/"Keep up the momentum!" | No |

First-place spread: B×4, A×1, C×1. Third-place spread: C×3, B×2, A×1.
No candidate degraded below its original on writing quality; the closest call is draft 2 C, which
converts a hedged claim into a factual assertion — a credibility regression, not a prose one.
The recurring failure mode across all drafts is sentence-level re-voicing that preserves the
original's paragraph arc, retained intensifiers ("completely," "significantly," "customized
solutions"), and stock humanizer phrasing ("never quite goes away," "more than most teams care to
admit," paired em-dash asides).
