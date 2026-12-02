# J1 — Blind Rankings (draft-1 … draft-6)

Judge: J1 (blind). Material: `tests/eval/anon/draft-1..6` — `original.md` plus rewrites A/B/C.
End notes are part of each candidate's output contract and are judged only insofar as the
prose around them reads human or not. No other files consulted.

Scoring per draft: 1st = most human, 3rd = least. Draft scores summed (lower = better).

---

## Draft 1 — README intro (SyncForge)

Source smells: "In today's fast-paced development landscape", "myriad of powerful
features", "empowers you to take control of your schema management journey", "experience
the future of schema synchronization."

**Ranking: 1st B, 2nd A, 3rd C**

- **B (1st).** Has an actual opinion about its own content: "so when one misbehaves you
  roll it back instead of reconstructing what happened by hand" — a motivated clause that
  explains *why anyone cares*, which the original never did. The bare list under
  "## Supported databases" ("PostgreSQL, MySQL, and SQLite.") is exactly how a bored
  human maintainer writes a README. Restructured rather than paraphrased.
  Residual tell: the composed anaphora "Every migration is validated before it runs, and
  every migration is reversible and logged" — the repeated "every migration" is slightly
  arranged, a touch more rhythmic than a first-draft human would bother with.
- **A (2nd).** Clean, correct, and completely voiceless — "It diffs the schemas and
  generates the migrations to reconcile them, and its interface shows the differences so
  developers can see what will change" is one run-on doing three jobs, and the whole file
  reads like a spec excerpt. A plausible human with no marketing instincts, but no human
  warmth either. "suits solo developers as well as large teams" — "suits" is faintly odd
  word choice. Believable, but it reads as *absence of style* rather than a human style.
- **C (3rd).** The recognizable "humanized marketing copy" register. Tells:
  "one of those problems that never quite goes away, and it eats more time than most
  teams care to admit" — the stock folksy-admission idiom pair; "Nothing runs blind,
  either —" staged aside with em-dash; and the closer "so your databases stay aligned
  without much effort on your part" still lands on the original's pitch arc (problem →
  tool → features → scalability reassurance). An editor would say: rewritten, but still
  selling.

**Degradation:** none worse than the original. A is over-compressed to the point of
voicelessness but still beats the slop it replaced. C is least improved in tone.

---

## Draft 2 — Cold email (Draftly → MergeStack)

Source smells: "I hope this email finds you well!", "revolutionizing", "genuinely
excited", "seamless integrations", "adoption is effortless", "tailored solutions".

**Ranking: 1st B, 2nd C, 3rd A**

- **B (1st).** The ask comes first and the subject is a bare "Draftly and MergeStack" —
  how founders actually send these. Best line: "I'd like 20 minutes on a call with you
  next week, and I'll keep this email short enough to earn them." Also "It plugs into
  Slack, Notion, and Figma, so trying it doesn't mean retooling how the team already
  works" — concrete consequence, not promise-language. Closes "Best," not "Best regards".
  Residual tell: "short enough to earn them" is a touch writerly — the one line you can
  imagine being workshopped rather than typed.
- **C (2nd).** Careful, plain, low-risk. Few tells because little personality:
  "wanted to reach out about working together" and "what a fit with MergeStack could
  look like" are template-adjacent, and it keeps the standard courtesy stack ("Looking
  forward to hearing from you." / "Best regards,"). Reads as a competent human email that
  has been sent ten thousand times — human, but flavorless.
- **A (3rd).** Decent voice, but the seams show: "so adoption is basically painless" is
  the original's "adoption is effortless" with a hedged word swap; the set-off em-dash
  aside "— Slack, Notion, and Figma —" is a machine-typical parenthetical; and "talk
  through what would actually fit MergeStack's needs" inserts the tell-word "actually"
  for staged emphasis. Also "there's a real partnership opportunity here" is half-kept
  from the source's partnering language.

**Degradation:** none.

---

## Draft 3 — Release notes (Wren 2.4.0)

Source smells: "A New Era of Performance", "thrilled to announce", "groundbreaking",
"blazing-fast", "ensuring reliability you can trust", "The community has spoken, and we
listened", "Stay tuned!", plus a non-sequitur closer about "challenges" never mentioned.

**Ranking: 1st C, 2nd B, 3rd A**

- **C (1st).** The most authentic *format*: "## Added" is the convention human
  maintainers actually use, and "This release is about speed." is a crisp human opener.
  "after plenty of requests for it" and "memory usage is down thanks to a new streaming
  allocator" read naturally. Dropped the Looking-Ahead fluff and repaired nothing that
  wasn't there. Residual tell: "built from the ground up for real-time search" carries
  the original's phrase over verbatim — a phrase a picky human would cut.
- **B (2nd).** Best single sentence in the draft: "Version 2.4.0 is out, and this one is
  mostly about speed." And the closer thoughtfully converts the original's dangling
  "challenges" line into "A major release always comes with a few rough edges". But it
  keeps the original's ceremonial scaffold (Performance Enhancements / New Features /
  Looking Ahead) and its verdict language: "the team is confident that 2.4.0 is a
  significant leap forward" — PR-speak surviving the rewrite, which is exactly what an
  editor would flag.
- **A (3rd).** Terse and acceptable but stumbles where a paraphrase-swap left a
  redundancy: "Dark mode: a new dark theme across the dashboard, a frequent request from
  the community" — dark mode *is* a dark theme. No intro line at all, so it opens
  "# Wren 2.4.0" and drops straight into "### Performance" — fragment-adjacent, more
  skeleton than voice.

**Degradation:** none.

---

## Draft 4 — Blog intro (hidden costs of microservices)

Source smells: "ever-evolving landscape", "gold standard", "silver bullet", "witnessed
firsthand", "myriad of complex challenges", "Let's dive deep", "Buckle up — this journey".

**Ranking: 1st A, 2nd B, 3rd C**

- **A (1st).** The only candidate with an actual writer's hand: "Microservices have been
  the default answer for so long that picking a monolith now requires a defense" and the
  controlling metaphor that runs through the piece — "meet its bill" → "So this is a
  post about the bill." Concrete where the source was abstract: "faults that stay
  contained instead of spreading". The colloquial "is your organization actually
  equipped to run this thing?" is human. Residual tells: sentence-initial "Which is why
  I've come down to a single question:" is mannered even for a casual essayist, and the
  roadmap paragraph is suspiciously tidy (benefits-real / costs-real / so-this-post).
  Still, it reads written, not generated.
- **B (2nd).** Competent and flat. The balanced-antithesis pattern twice over: "the
  benefits are real, and so are the costs" then "The benefits are easy to list: … The
  costs are harder to see coming." — that see-saw construction is a rewrite fingerprint.
  Structure shadows the original paragraph-for-paragraph.
- **C (3rd).** Least transformed. Keeps the source lexicon nearly whole: "gold
  standard", "is it actually the silver bullet its advocates claim?", "not a
  one-size-fits-all solution", "the honest truths that conference talks rarely mention",
  and "So the real question isn't whether microservices are good or bad" is lifted
  almost verbatim. Em-dash cadence of the original preserved throughout. An editor would
  call this lightly edited AI, not a humanization.

**Degradation:** none.

---

## Draft 5 — Docs page (LumenAPI rate limits)

Source smells: "we believe that rate limiting should be transparent", "comprehensive
guide", "essential component of modern API design", "robust… meticulously designed",
"tailored to your specific needs", "support your journey".

**Ranking: 1st B, 2nd C, 3rd A**

- **B (1st).** Deletes the AI docs skeleton outright — no "Understanding Rate Limits",
  no Overview section, starts at the substance: "LumenAPI rate-limits accounts to keep
  usage fair and performance consistent for everyone." "it may be time to upgrade your
  plan" is the plain-spoken move; "custom configurations; contact sales." is how short a
  human makes this when they're done pretending. Residual tell: the semicolon in
  "custom configurations; contact sales." is a shade formal for docs, and several
  sentences shadow the source's syntax closely.
- **C (2nd).** Also starts clean ("LumenAPI caps request volume per account.") and has
  the best concrete instruction of the three: "Implement exponential backoff on retries
  rather than calling at a fixed interval." Tells: "Every 429 response includes a
  `Retry-After` header. It tells you when requests can resume." — that short standalone
  "It tells you…" sentence is choppy in a way reads as decomposed-by-rule; and
  "Contact sales to arrange one." ends on a slightly awkward pronoun.
- **A (3rd).** Keeps the original's scaffold wholesale — "Understanding Rate Limits",
  "Overview", the belief claim recycled into "The limits are meant to be transparent and
  predictable" — and the sales tail wobbles: "contact our sales team and we'll work
  something out for your needs" is both casual and awkward, with "for your needs"
  echoing the source's "tailored to your specific needs". Fine middle paragraphs; the
  frame around them is the AI's.

**Degradation:** none.

---

## Draft 6 — Slack-style project update (Orchestrator migration)

Source smells: ":rocket: … comprehensive update … milestone in our journey",
"monumental achievement", "meticulously documenting", "It's worth noting", "confident
in our path forward", "Please don't hesitate", "fantastic momentum! :tada:".

**Ranking: 1st A, 2nd C, 3rd B**

- **A (1st).** Reads like a person typing at 4:55pm: "Orchestrator migration update, and
  it's a good one:", "Migration done.", "The legacy job scheduler gave us the most
  trouble this week.", "Questions about any of it, come find me." Crucially it volunteers
  something the source didn't admit — "there are still a few left to write up" — and
  takes first-person ownership ("I've been writing up each component"). Uneven paragraph
  lengths, no ceremony. Residual tells: "Not everything went smoothly." is a stock pivot
  line, and the incompleteness admission is an *invented* detail — the source claims
  every component is documented, so a careful editor would ask where "a few left" came
  from. Human-flavored, slightly fictionalized.
- **C (2nd).** Solid, restrained. Best move: "Two open issues:" — a summarizing
  structure a human project lead would actually use. "Ping me with questions" is right
  for the channel. Tells: everything is evenly weighted and mildly composed — "the team
  is still on track", "ahead of what we expected", "Load testing happens next week,
  followed by the final migration review" — competent update prose with no rough edges
  anywhere, which itself is faintly machine-neat.
- **B (3rd).** Least transformed — a cosmetic pass on the original. Keeps the entire
  ceremonial scaffold (:rocket:, :dart:, :tada:, bolded "Overall status" / "Key
  achievements this week") and the source's cheerleading lexicon: "That was a monumental
  effort", "have a clear path forward", "Keep up the momentum!" — the last kept nearly
  verbatim from the original's "fantastic momentum!". An editor comparing against the
  source would see the same bones and the same vocabulary.

**Degradation:** none worse than the original — B is merely least improved.

---

## Summary table

| Draft | 1st | 2nd | 3rd |
|-------|-----|-----|-----|
| draft-1 (README)      | B | A | C |
| draft-2 (cold email)  | B | C | A |
| draft-3 (release notes) | C | B | A |
| draft-4 (blog intro)  | A | B | C |
| draft-5 (docs page)   | B | C | A |
| draft-6 (Slack update) | A | C | B |

Score (1st=1 … 3rd=3): **B 10 · A 12 · C 13**

## Judge's overall read

- **B** wins on aggregate. Its signature is *motivated prose* — clauses that explain why
  a fact matters ("so when one misbehaves you roll it back instead of reconstructing what
  happened by hand"), plus a willingness to restructure or delete rather than paraphrase
  (ask-first email, deleted Overview, bare database list). Its failure mode is one bad
  miss: draft-6, where it kept the original's whole emoji-and-bold ceremony and its
  cheerleading words ("monumental effort", "clear path forward", "Keep up the momentum!").
- **A** is the strongest when a personal voice is possible (blog intro with its "bill"
  metaphor; the Slack update's admissions and first person), and the weakest on reference
  material, where it compresses into a voiceless spec (draft-1) or keeps the source's
  AI scaffolding (draft-5). Occasional invented detail (draft-6's "a few left to write
  up") — human-sounding, but a fidelity risk.
- **C** is the smooth professional polish: few outright errors, authentic conventions
  where they exist ("## Added"), but it preserves the source's arc and lexicon more than
  the others ("gold standard", "silver bullet", "one-size-fits-all", "one of those
  problems that never quite goes away"). Consistently reads as *rewritten* rather than
  *written* — third place on three drafts for exactly that reason.
