# W7-J1 — Blind rankings (draft-1, draft-3, draft-5)

Judge: W7-J1. Method: read original + A/B/C per folder; judged prose only; HTML
comments treated as internal notes and ignored. Harsh standard: a tell is anything
that reads as machine-cleaned or as unwashed source residue.

## Draft 1 — README intro (SyncForge)

### Ranking
1. **B**
2. **A**
3. **C**

### Reasons & residual tells

- **B (1st).** Cleanest of the three; reads like a dev writing a README fast. No
  retained source phrases — the source's "every migration is validated, reversible,
  and meticulously logged" is reworded, not copied ("Every migration is validated
  before it runs, can be reversed, and is logged."). Residual tells, all mild:
  - Definite-article over-precision where bare plurals are more natural: "generates
    **the** migrations to reconcile them, and its interface shows **the** differences".
  - Stiff verb choice in the audience line: "and **suits** solo developers as well as
    large teams" — a human more likely writes "works for solo developers and large
    teams alike", or drops it.
- **A (2nd).** Plain and mostly human, but compression leaves artifacts:
  - "is a real chore, **one that** can **eat serious productivity**" — the "X, one
    that Y" appositive is a humanizer cadence, and "eat productivity" is an off
    collocation (humans eat *time*, they *hurt* productivity).
  - "You see the differences in the interface." — clipped standalone sentence, reads
    like a summarizer's output, not a writer's aside.
  - "It's made for **everyone from** solo developers **to** large enterprise teams" —
    inherits the source's audience-spanning marketing move ("Whether you're a solo
    developer or part of a large enterprise team") with only cosmetic softening.
- **C (3rd).** Most personality, most tells. The folksy register is stacked rather
  than sprinkled, which is itself the recognizable humanizer signature:
  - "is **one of those problems that never quite goes away**, and it **eats more time
    than most teams care to admit**" — two stock idioms in one opening sentence.
  - Retained source vocabulary: "compare your development, staging, and production
    databases and **bridge the gaps** between them" — the source said "seamlessly
    bridge the gap between your development, staging, and production databases". The
    distinctive verb survives the rewrite.
  - "so you can see what changed **at a glance**" — stock.
  - "**That holds up** whether you're working alone or on a large enterprise team." —
    vague antecedent (what holds up? the tool? the claim?), plus the inherited
    "enterprise team" framing.
  - "so your databases stay aligned **without much effort on your part**" — soft
    marketing filler, cousin of the source's "it's never been easier".

### Degradation
None worse than the original. C retains the most ("bridge the gaps") but is still a
clear improvement over the source's adjective pileup.

## Draft 3 — Release notes (Wren 2.4.0)

### Ranking
1. **B**
2. **A**
3. **C**

### Reasons & residual tells

- **B (1st).** Drops the entire puffery apparatus ("A New Era", "thrilled",
  "groundbreaking", "blazing-fast", the Looking Ahead section) and is the only
  candidate to restore the product name ("Wren 2.4.0"). Residual tells, mild:
  - "We **completely** rearchitected the query engine" — keeps the source
    intensifier ("has been **completely** rearchitected").
  - "Memory usage is **significantly** lower" — keeps the source adverb
    ("significantly reduced").
  - Ends cold after the bullet list, no closing line. Plausible in a real
    changelog, so noted, not penalized heavily.
- **A (2nd).** Best single line of all nine candidates: "Version 2.4.0 is out, and
  this one is mostly about speed." — dry, confident, human. But the closing is where
  the source survives:
  - "the team is confident that 2.4.0 is **a significant leap forward**" — near-
    verbatim retention of the source's "the team is confident that 2.4.0 represents
    a significant leap forward". The puffiest claim in the source is the one A kept.
  - "We rearchitected the query engine **from the ground up**" — keeps the flagged
    source filler ("Built from the ground up").
  - Heading/content mismatch: keeps "### Looking Ahead" but fills it with a
    concession ("A major release always comes with a few rough edges") that is not
    forward-looking — a human editor retitles or deletes the heading.
- **C (3rd).** Prose is the most scrubbed of the three, but the *document* is broken:
  - "# Wren 2.4.0" jumps straight to "### Performance" with no intro sentence — an
    h1→h3 skip that reads like an extracted fragment.
  - Ends mid-list after the dark-mode bullet, no closing at all. Release notes with
    zero framing prose read as machine-sliced, not written.
  - "The query engine **has been rearchitected**" — passive opener; standard in
    changelogs, so minor, but combined with the structure it reads as output of a
    transform, not a shipped document.

### Degradation
None worse than the original. C is the weakest on document structure but still
removes the source's worst slop ("thrilled", "blazing-fast", "commitment to
excellence", "Stay tuned").

## Draft 5 — Docs page (LumenAPI rate limits)

### Ranking
1. **A**
2. **B**
3. **C**

### Reasons & residual tells

- **A (1st).** Tightest docs voice; no source phrase survives verbatim. Residual
  tells, all minor:
  - "offers custom configurations**;** contact sales." — semicolon spliced into an
    imperative; a human docs writer ends the sentence with a period.
  - "# Rate limits" → "### Standard limits" — h1→h3 skip. Common enough in real
    docs that it barely registers.
- **B (2nd).** Friendliest prose (contractions: "If you're hitting the limit
  consistently, that's usually a sign to either upgrade your plan"), but the source
  scaffold and vocabulary survive:
  - Keeps the stock AI-docs frame: "## **Understanding Rate Limits**" and an
    "### Overview" section for a page this short.
  - "The limits are meant to be **transparent and predictable**" — the source's exact
    adjective pair ("rate limiting should be transparent and predictable"), lightly
    relaundered.
  - "our enterprise plan offers **customized solutions** — contact our sales team and
    we'll **work something out for your needs**" — retains "customized solutions", and
    "for your needs" is an off-collocation tail left over from the source's
    "tailored to your specific needs". A human stops at "work something out."
- **C (3rd).** Decent middle prose ("a `Retry-After` header that **says** when you
  can resume" — nicely human), but carries the worst residue in the whole set:
  - "LumenAPI aims to keep rate limiting **transparent and predictable**" — same
    retained adjective pair as B; the source thesis sentence survives as the opening.
  - "with customized solutions **tailored to your specific needs**. Contact our sales
    team." — verbatim carryover of the source's closing puffery ("customized
    solutions tailored to your specific needs"). This is the single worst retained
    phrase across all nine candidates.
  - "Limits can vary by endpoint category, **among other factors**." — formal filler;
    A's plainer "and other factors" is what a human writes.

### Degradation
None worse than the original. C keeps the most source material (thesis pair + verbatim
closing puffery) but still removes the "comprehensive guide", "robust",
"meticulously designed", "generous allowances", and "support your journey" layer.

## Summary table

| Draft | 1st | 2nd | 3rd | Any candidate worse than original? |
|---|---|---|---|---|
| draft-1 (SyncForge README) | B | A | C | No |
| draft-3 (Wren release notes) | B | A | C | No |
| draft-5 (LumenAPI rate limits) | A | B | C | No |

Aggregate: **B** 2 firsts, 1 second — strongest overall; its one weakness is a flat,
article-heavy terseness. **A** 1 first, 2 seconds — consistent, occasionally leaves
compressed artifacts ("eat serious productivity", the semicolon splice) and in draft-3
kept the source's puffy closing claim. **C** third in all three drafts — two failure
modes: stacked stock idioms as a "humanizer voice" (draft-1) and unwashed source
residue, including one verbatim carryover ("tailored to your specific needs", draft-5)
and one structurally fragmentary document (draft-3).
