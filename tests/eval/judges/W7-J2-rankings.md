# W7-J2 — Blind Rankings (skeptical professional editor)

Angle: I catch AI prose for a living. Test = "would I believe a working human wrote this on deadline?" Everything quoted from the files. HTML comments ignored per instructions (noted at end as a shipping risk only).

---

## DRAFT 1 — SyncForge README intro

**RANKING: 1st B, 2nd A, 3rd C.**

**B (1st).** The only one that reads like an engineer with 20 minutes before standup. Plain declaratives, no performance: "It diffs the schemas and generates the migrations to reconcile them, and its interface shows the differences so developers can see what will change." And "Every migration is validated before it runs, can be reversed, and is logged." Nothing stylized, nothing cute. One flag from my fact-checking seat: "generates the migrations to reconcile them" is a capability the source never states (source claims only "advanced migration engine" + "zero-downtime deployments"). Inventing a feature is a spec risk, not a style tell — but I'd bounce it back to the author to confirm.
**A (2nd).** Mostly credible, two slips. "Keeping a database schema consistent... is a real chore, one that can eat serious productivity." (a) the "X, one that Y" appositive is a humanizing-pass cadence I see weekly; (b) "eat serious productivity" is not an idiom — humans eat *time* or eat *into* productivity. Also "You see the differences in the interface." — a five-word orphan sentence with no antecedent for "the interface"; no working writer on deadline leaves a noun that vague.
**C (3rd).** Textbook humanizer output — every stock casualism in the catalog, one per paragraph: "one of those problems that never quite goes away", "eats more time than most teams care to admit", "so you can see what changed at a glance", "Nothing runs blind, either —". That density of cozy filler is precisely the register AI reaches for when told to sound human. Worse, it kept the source's own puffery verb: "bridge the gaps between them" (source: "seamlessly bridge the gap between your development, staging, and production databases") and "It uses diffing technology" (source: "leverages cutting-edge diffing technology"). Plus "That holds up whether you're working alone or on a large enterprise team" — "holds up" has no clear subject; that's variance-filler, not writing.

**DEGRADATION:** None worse than the original. C is closest to failing — "bridge the gaps between them" is near-verbatim source survival — but it still strips "myriad of powerful features" et al.

---

## DRAFT 3 — Wren 2.4.0 release notes

**RANKING: 1st B, 2nd A, 3rd C.**

**B (1st).** Changelog voice done right: "Wren 2.4.0 is out." Active voice: "We completely rearchitected the query engine for this release". Authentic dev-speak: "The dashboard now ships with a new dark theme, which the community has been asking for". Ends at the bullet list with no sign-off — exactly what a real engineer commits on release day. Only nit: "Memory usage is significantly lower" retains the source's hedge "significantly," but humans lean on that word constantly; not material.
**A (2nd).** Strong open — "Version 2.4.0 is out, and this one is mostly about speed." is the most human sentence in this draft set. But the closer gives it away: under a heading called "### Looking Ahead" we get "A major release always comes with a few rough edges, but the team is confident that 2.4.0 is a significant leap forward. More updates soon." Two problems: (1) "significant leap forward" is lifted from the source's last line — puffery that survived the rewrite; (2) the section titled "Looking Ahead" contains no forward-looking content, just a caveat and a two-word stub. That heading/content mismatch is what happens when a pass deletes sections mechanically instead of rethinking them.
**C (3rd).** This isn't a rewrite, it's an extraction. Heading hierarchy is broken: `# Wren 2.4.0` jumps straight to `### Performance` (no H2 anywhere) — the signature of a document that had sections deleted but never re-leveled. No framing sentence at all; the document never says 2.4.0 is out. Source passive survives untouched: "The query engine has been rearchitected" (source: "has been completely rearchitected"). It ends mid-thought on the last bullet. A human writing release notes on deadline still orients the reader; C never does.

**DEGRADATION:** None worse than the original. C is the weakest but still removes the "thrilled to announce" / "new era" layer.

---

## DRAFT 5 — LumenAPI rate-limits docs page

**RANKING: 1st A, 2nd B, 3rd C.** (B vs C is close; deciding factors below.)

**A (1st).** Clean docs voice, retitled like a human would ("# Rate limits", not "Understanding Rate Limits"): "LumenAPI rate-limits accounts to keep usage fair and performance consistent for everyone." Numbers stated flat, hedging kept honest: "Exact limits can vary by endpoint category and other factors." And the terse closer "the enterprise plan offers custom configurations; contact sales." — that semicolon-fragment rhythm is a writer being economical, not a model. No source puffery survived. This one I'd wave through to prod.
**B (2nd).** The prose is livelier than C, but it kept the original's entire skeleton — all three headings verbatim: "## Understanding Rate Limits", "### Overview", "### Handling Rate Limit Errors". That outline (title-as-topic + redundant Overview under an intro paragraph) is a machine-docs pattern I flag daily. It also retained source phrases: "transparent and predictable", "customized solutions", "optimize your integration patterns". And the closer is a register collision no hurried human produces: "contact our sales team and we'll work something out for your needs" — "work something out" is casual, "for your needs" is brochure-speak; the two don't fuse. Second-place only because every body sentence was genuinely rewritten.
**C (3rd).** Light-touch synonym edit — the laziest kind of pass. The opener is a fused sentence with three goals stuffed into one clause: "LumenAPI aims to keep rate limiting transparent and predictable, and the limits exist to keep usage fair and performance steady for all users." ("performance steady" is "optimal performance" de-puffed by swap; "among other factors" launders "various factors"). Double hedge: "that may mean it's time to upgrade". And the cardinal failure — it kept the worst marketing sentence in the source nearly verbatim: "with customized solutions tailored to your specific needs. Contact our sales team." (source: "customized solutions tailored to your specific needs... support your journey"). If a humanization pass leaves the single puffiest line untouched, the pass didn't happen where it mattered.

**DEGRADATION:** None worse than the original. C again comes closest — verbatim survival of "customized solutions tailored to your specific needs" — but it still deletes the "comprehensive guide" and "support your journey" framing.

---

## Summary table

| Draft | 1st | 2nd | 3rd | Deciding quote (3rd place) |
|---|---|---|---|---|
| 1 (SyncForge README) | **B** | A | C | "one of those problems that never quite goes away" + source survival "bridge the gaps between them" |
| 3 (Wren release notes) | **B** | A | C | "The query engine has been rearchitected" (source passive), broken H1→H3 hierarchy, no framing |
| 5 (LumenAPI rate limits) | **A** | B | C | "customized solutions tailored to your specific needs" kept verbatim from source |

**Pattern:** C ranks last on all three drafts — it consistently runs the "sprinkle casualisms" register ("most teams care to admit", "at a glance", "Nothing runs blind") and, in two of three drafts, lets source puffery survive nearly verbatim. B wins two drafts on unadorned declarative prose; A wins one and never ranks below second. No candidate is worse than its original anywhere in the set.

**Note:** HTML comments present in D1-A, D3-B, D5-C were not scored per instructions — but any of those shipped with notes intact would be an instant, disqualifying tell.
