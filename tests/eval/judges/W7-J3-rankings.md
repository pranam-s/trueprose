# W7-J3 — Blind rankings (drafts 1, 3, 5)

Judge criterion: "would a human reader scrolling this infer it was AI-written?"
1st = least AI-inferrable. Judged as a reader, not against source text. HTML comment
notes in candidates ignored per instructions.

---

## Draft 1 — README intro (SyncForge)

Original baseline: full-strength AI marketing prose ("In today's fast-paced
development landscape", "leverages cutting-edge diffing technology", "a myriad of
powerful features", "empowers you to take control of your schema management
journey", "experience the future of schema synchronization").

### Ranking: 1. B · 2. A · 3. C

**B — 1st.** Flat, factual, zero idiom garnish. Reads like a dev who just wants to
describe the tool. Every sentence carries one fact and stops:
> "It diffs the schemas and generates the migrations to reconcile them, and its interface shows the differences so developers can see what will change."

> "Every migration is validated before it runs, can be reversed, and is logged."

No metaphors, no audience flattery, no closer. Weakness: so stripped it reads more
like changelog copy than an intro, and it changes the heading level to `#` where the
page used `##` — cosmetic, not an AI signal. One soft extrapolation: "generates the
migrations" (the original only claimed a migration engine), but it's a reasonable
inference a human writer would make.

**A — 2nd.** Mostly clean, but the opener performs casualness with the
appositive-flourish pattern readers now associate with AI:
> "Keeping a database schema consistent across development, staging, and production is a real chore, one that can eat serious productivity."

The ", one that can..." tail is humanizer cadence, not human cadence. Also slightly
patchwork: "You see the differences in the interface." reads like a bolted-on
afterthought, and "It's made for everyone from solo developers to large enterprise
teams" keeps the original's "everyone from X to Y" sweep. Still, the body ("The
migration engine handles deployments with zero downtime.") is plain and credible.

**C — 3rd.** The performative-human register is thickest here, plus a verbatim
residual of the source's worst metaphor:
> "Keeping database schemas consistent across environments is one of those problems that never quite goes away, and it eats more time than most teams care to admit."

"one of those problems that never quite goes away" + "more time than most teams care
to admit" — stacked casual idioms are a known AI-casual signature. And:
> "It uses diffing technology to compare your development, staging, and production databases and bridge the gaps between them."

"diffing technology" and "bridge the gaps between them" are lifted near-verbatim from
the original's "cutting-edge diffing technology" / "seamlessly bridge the gap". More:
> "Nothing runs blind, either — every migration is validated, reversible, and logged."

The "quip, either —" construction plus em-dash is humanizer house style. "That holds
up whether you're working alone or on a large enterprise team." reads like patched
connective tissue. This is the "AI imitating a relaxed human" texture that savvy
readers now flag fastest.

### Degradation
None worse than the original. All three remove the egregious marketing stack; C is
the weakest but still far better than the source.

---

## Draft 3 — Release notes (Wren 2.4.0)

Original baseline: "We are thrilled to announce", "A New Era of Performance",
"groundbreaking", "blazing-fast", "underscore our commitment to excellence", "The
community has spoken, and we listened", "Stay tuned!", and a "Despite these
challenges" line describing challenges that never appeared.

### Ranking: 1. A · 2. B · 3. C

**A — 1st.** Best human voice in the whole set. The opener is how a person writes:
> "Version 2.4.0 is out, and this one is mostly about speed."

And the closing move is genuinely human — self-deprecating hedge replacing the
source's non-sequitur "challenges":
> "A major release always comes with a few rough edges, but the team is confident that 2.4.0 is a significant leap forward."

Residual tells, though: "significant leap forward" is carried over verbatim from the
original's last line — corporate boilerplate a reader may flag — and "More updates
soon." is a stock blog closer. Also "We rearchitected the query engine from the
ground up" recycles the original's "Built from the ground up" (which belonged to
incremental indexing) onto a different feature — a lift-and-shift a careful reader
won't catch but a diff-minded one might. Keeping the "### Looking Ahead" heading for
what is now a two-sentence sign-off is a small structural mismatch.

**B — 2nd.** Cleanest facts, changelog-dry, entirely believable as a human maintainer
who can't be bothered with ceremony:
> "Wren 2.4.0 is out. We completely rearchitected the query engine for this release, and benchmarks show queries running up to 3x faster on large datasets."

> "The dashboard now ships with a new dark theme, which the community has been asking for"

One residual adverb lifted straight from the source ("memory usage has been
significantly reduced" → ):
> "Memory usage is significantly lower as well, thanks to the new streaming allocator."

Ending cold after the bullets is fine for release notes. Weakness vs A: no voice at
all — nothing here would make a reader think "person", but nothing screams machine
either.

**C — 3rd.** Prose itself is clean ("The query engine has been rearchitected...",
"Dark mode: ... a frequent request from the community"), but the document reads
scaffolded rather than written:
- Heading hierarchy skips `# Wren 2.4.0` straight to `### Performance` — no `##`
  level, a generated/scaffold artifact (though sloppy humans do this too).
- The file just stops after the feature bullets — no performance wrap, no closing
  line, nothing. Combined with the heading jump it reads assembled-from-parts.
- Passive "has been rearchitected" where both A and B use first person ("We
  rearchitected") — the one variant with no human present in the sentence.

### Degradation
None worse than the original. All three delete the hype stack and the "challenges"
non-sequitur. C is the most amputated but not worse than the source.

---

## Draft 5 — Docs page: Rate limits (LumenAPI)

Original baseline: "we believe that rate limiting should be transparent",
"This comprehensive guide covers everything you need to know", "essential component
of modern API design, playing a vital role", "robust... meticulously designed", "It's
worth noting", "Furthermore", "Additionally, it is important to note", "tailored to
your specific needs", "support your journey".

### Ranking: 1. A · 2. C · 3. B

**A — 1st.** Reads like real API docs written by someone with a word budget:
> "LumenAPI rate-limits accounts to keep usage fair and performance consistent for everyone."

> "If you consistently hit your limits, it may be time to upgrade your plan or optimize your integration."

Residual tells are minor: "Exact limits can vary by endpoint category and other
factors" keeps the source's vague hedge ("may vary depending on various factors") in
milder form; heading hierarchy skips `# Rate limits` → `### Standard limits` (same
scaffold artifact as draft-3 C, weak in rendered view); "contact sales." clipped at
the end is terse but human.

**C — 2nd.** Tidy and mostly plain, but it keeps the single worst marketing phrase
from the original nearly verbatim — the exact boilerplate a humanizing pass exists to
kill:
> "Higher limits are available on the enterprise plan, with customized solutions tailored to your specific needs."

That is a direct lift of the source's "customized solutions tailored to your specific
needs". Two more residuals:
> "LumenAPI aims to keep rate limiting transparent and predictable, and the limits exist to keep usage fair and performance steady for all users."

("transparent and predictable" and "for all users" both carried from the source, plus
a doubled "and... and" connective that rambles.) And "among other factors" retains the
source's vague hedge. Otherwise clean: "that may mean it's time to upgrade your plan
or optimize your integration patterns" — "integration patterns" is a light residual.

**B — 3rd.** Keeps the source's scaffolding and patches marketing claims instead of
cutting them. It retains the "### Overview" heading for what is a two-sentence intro —
a docs smell inherited from the AI structure — and keeps the source's faith-based
claim almost verbatim:
> "The limits are meant to be transparent and predictable, and this page explains how the system works."

Worst sentence in the set's draft-5:
> "For higher limits, our enterprise plan offers customized solutions — contact our sales team and we'll work something out for your needs."

Three problems in one line: "customized solutions" is the residual stock phrase,
the em-dash splice is humanizer house style, and "we'll work something out for your
needs" is an awkward patched-casual flourish no docs writer produces. Also "optimize
your integration patterns" carries the source phrasing. Reads like AI that was told
to "sound friendlier" and complied badly.

### Degradation
None worse than the original — all three cut the "comprehensive guide" and
"support your journey" material. C and B each retain one full marketing sentence, but
the source is denser with them, so no candidate degrades below baseline.

---

## Summary table

| Draft | 1st | 2nd | 3rd | Worst residual tell among candidates |
|---|---|---|---|---|
| 1 (README) | B | A | C | C: "bridge the gaps between them" + "more time than most teams care to admit" |
| 3 (Release notes) | A | B | C | A: "significant leap forward" verbatim lift; C: `#`→`###` heading skip + abrupt stop |
| 5 (Rate limits) | A | C | B | B: "customized solutions — ...we'll work something out for your needs"; C: "customized solutions tailored to your specific needs" (near-verbatim source lift) |

**Cross-draft verdict:** B-method (drafts 1, 5) is the aggressive cutter: strongest on
tell removal, weakest on voice. A-method (drafts 1, 3, 5) is the best all-rounder —
real voice, occasional boilerplate residue. C-method is the "casual performance"
style: its idioms ("one of those problems", "care to admit", "Nothing runs blind,
either —") are themselves machine-flavored now, and it twice retained source
marketing phrasing verbatim. Degradation below original: none, anywhere.
