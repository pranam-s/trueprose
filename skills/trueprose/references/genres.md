# Genre calibration

Contents: README · documentation · email · incident postmortems · blog ·
release notes · commits and PRs · Slack · cross-genre anchors · academic
papers · fiction and poetry · fiction: structural de-AI mode.

The Gate and Principles are constant across genres; what changes is register,
structure appetite, and where anchors come from. Pick the nearest genre and
adjust; hybrids are normal (a project update is half email, half release notes).

## README / project docs

- Open with what the thing is and does, in one sentence a stranger can act on.
  No "In today's fast-paced development world". A human README often opens
  mid-utility: "Rox is a small proxy that keeps local dev URLs working offline."
- Structure is functional: install, usage, config, limitations. Readers scan;
  headings and code blocks are honest structure here, not decoration.
- Anchors: real commands, version numbers, file paths, actual output. A README
  with zero copy-paste-able commands is not human-typical.
- Register: plain, direct, lightly informal is fine ("you'll need", "don't
  bother with X unless"). Marketing adjectives are the #1 tell in this genre.
- Limitations section written like a person admitting tradeoffs, not a stock
  "Known Issues" table of one vague row.

## Documentation (guides, references)

- Plain-language rules: common words, active voice, one term per concept,
  sentences short enough to read once. Present tense, second person for
  instructions.
- This is the one genre where low texture is correct, and readers expect
  reference prose to be stripped: in a like-for-like comparison, the
  plainest, most number-first version usually reads most human. Do not
  pad stripped docs back to length.
- Do not inject fragments, jokes, or first-person anecdotes into
  reference material; do keep sentence length varied and definitions
  earned (define only what the reader won't know).
- Anchors: parameters with types and defaults, error messages verbatim,
  platform notes. Exactness reads as human competence here.
- Bad examples are specific: not "invalid input fails" but "passing `--since
  2026-13-01` exits 2 with `date out of range`".

## Email

- The ask or the news in sentence one or two. In a cold email, one short
  line identifying the sender and why you are writing comes before the ask;
  don't open with a long question. Recipients decide in the first screen
  whether to keep reading; human writers know this.
- Short paragraphs, 1–3 sentences. Plain closings. No "I hope this email finds
  you well", no template courtesies stacked at both ends.
- Anchors: dates, amounts, names, meeting times. Vagueness about logistics
  ("sometime next week") reads as machine-drafted.
- Register follows the relationship: a cold email is more formal than a reply
  to a colleague, but neither gets sales vocabulary ("thrilled to connect!").
- Replying in a thread: lead with the decision; the other person wrote the
  context. Re-explaining it back is the wrong-reader tell at its worst.
- Stacked templated warm closers are email's filler tell: "I look forward to
  hearing from you", "let me know if you have any questions", "don't
  hesitate to reach out", piled on at the close. A bare "let me know" or a
  plain sign-off is fine in correspondence; a lone courtesy is not the
  tell. Warmth is a register, not a default: keep it only when the
  relationship and the sample carry it, and never stack it at the close.
- Keep the sender's names and paragraphing: a shop, company, or event name
  stays where the body puts it (subject and signature do not excuse dropping
  it), and short paragraphs stay separate. When a message carries discrete
  fields (reference, date, amount), unpack them in the source's order: a
  narrative splits into two or three sentences (what changed, then why; the
  reference stays with its first mention), a record becomes one field per
  line; never reorder facts into a later paragraph or leave a parenthetical
  chain. Match formality to the relationship: no clipped slang against a
  formal signature, and no cover-letter boilerplate ("I would be honored",
  "my background fits your mission") in a cold email.

## Incident postmortems and status reports

- Convention is neutral third person, facts first: impact, timeline, cause,
  what fixed it. Do not stage accountability speeches ("our miss", "the
  lesson is ours") — performed ownership reads forced to engineers who
  write these weekly.
- Ownership is a fact, not a tone: state the rollout decision in plain
  terms once, with times and percentages attached, and move on.
- Keep the response actions specific (what alerted, how long the status
  page lagged, who responded). Cut evaluative praise ("remarkable speed
  and professionalism") and future-facing reassurance ("committed to
  excellence").

## Blog / essay

- Scene-first or fact-first openings. The thesis may emerge; it doesn't have
  to lead.
- Texture is welcome and expected: asides, mixed feelings, one genuine
  digression, a moment of changed mind. First person is natural here.
- Opinion stated as opinion. "I think this is mostly good, but the error
  messages bother me": specific unease is deeply human.
- Keep the writer's voice audible: when the draft carries first-person
  opinion, a wry line, or a plain aside, keep it. Never sand a blog post
  down to neutral corporate prose; a dry piece still has a person in it.
- One changed-register moment per ~500 words (a casual word in a serious
  paragraph, a short blunt sentence after a long one).
- End on a concrete detail, plan, or unresolved question, never an aphorism.

## Release notes / changelogs

- Verb-led lines grouped by user impact (Added/Fixed/Broken), each with the
  actual identifier: PR number, issue, version. Human changelogs are specific
  because they are written from the merge log.
- Breaking changes get migration one-liners with before/after commands.
- No gratitude padding ("We're excited to announce"), no roadmap sections
  promising vision. Dry and specific is human and useful.
- Occasional informality is authentic if the project's voice has it ("finally
  kills the bug where...").

## Commit messages / PR descriptions

- Subject: imperative, ≤72 chars, no conventional-commit theater unless the
  repo uses it.
- Body: why the change exists, what alternative was rejected and briefly why,
  how to verify. The reviewer's questions answered before they ask.
- Anchors: issue numbers, benchmark numbers, reproduction steps. "Should fix
  the flake in CI" without the failing job name is machine-typical.
- Stripped-context tell: a description that re-explains the code the reviewer
  can see. Reference the ticket; don't narrate the diff.

## Slack / team updates

- Register collapse is the tell: a Slack message that reads like a polished
  report. Real messages have abbreviations (~60%, <10min, fwiw), fragments,
  mid-message self-corrections ("wait, actually"), thoughts that loop back.
- Structure must genuinely break: accomplishment → caveat → next steps is the
  template arc; add the element that doesn't fit, end with the unset-up
  question.
- Numerals with approximation markers, not spelled-out formality.
- This genre also accepts lowercase and emphatic punctuation; force-fitting
  prose polish here is the loudest tell of all.

## Cross-genre anchors

Wherever the genre allows specifics, pull them from the fact gate's S/K claims.
If the source material has no anchors at all (a common case for drafted text),
say so once in the output flag ("no specifics in source, add real numbers
before publishing") rather than decorating the text with invented ones.

### Series and multi-document work

A series (chapters, a docs set, release-note runs) fails differently from a
single text: every file can pass the per-file meter while the same phrases,
openings, and paragraph shapes recur across the set. Run the aggregate check
(`scripts/shape_stats.py --dir DIR`) for cross-document lexicon clusters, and
vary openings, anchors, and paragraph arcs from document to document so the
series does not read as one template stamped repeatedly.

## Academic papers

The register most people mean when they say "humanize this paper": the goal
is a competent human researcher's voice, not a blogger's.

- Claims, hedges, and citations are load-bearing. "may contribute" stays
  qualified; "we did not observe X" stays negative. The fact gate treats
  every hedge as an S claim. `facts_diff.py --academic SOURCE REWRITE`
  counts may/might/could and kin in both texts, reports per-term changes,
  and flags a hedge that turned into an assertion.
- Strip the machine register, not the scholarly register: "delve into",
  "comprehensive framework", "underscore the significance", stock
  "In recent years" openings, "Furthermore" chains. Keep "we", passive
  voice in methods where it is the field's convention, and terminology
  of art.
- Prefer the field's ordinary active phrasing for results and structure in
  abstracts: "we examined", "we discuss" over "This study examines" and
  "Implications are discussed" where the venue allows. Avoid semicolon
  chains between full clauses and stiff connectives ("comprises", "are
  among the study's limitations").
- Structural moves are safest: kill the "In this paper, we... The rest
  of this paper is organized as follows" boilerplate pair; merge the
  contribution list into prose where the venue allows; vary paragraph
  rhythm; let related-work paragraphs carry actual opinions ("Smith's
  bound is tight but their proof skips the measurability step").
- Anchors come from the paper itself: table numbers, equation references,
  section numbers, dataset names, exact baselines.
- Venue style wins over this skill everywhere they conflict (some venues
  want "we" everywhere, some nowhere; the paper's own convention is the
  card).

## Fiction and poetry

The same method, different targets. Voice cards carry more weight than
rules: build one from the author's own fiction (or the story's established
voice) before touching anything. What changes:

- Shape targets relax hard. Fiction lives on rhythm breaks that would be
  overshoot in prose; a paragraph of fragments is a device, not a tell.
- Dialogue gets a pass from the residue scan entirely. People trade
  "hope this helps"-class courtesies with each other all day.
- What still applies: distributional variety (don't let every paragraph
  march), concrete specifics, named feelings over embodied-atmosphere
  clichés ("her chest tightened" everywhere is a machine signature even
  here), and the fact gate for anything the story asserts about the world.
- The honest test: could this passage sit inside the author's published
  work without a reader blinking? That judgment needs a reader who knows
  the source; the meter's part is only catching uniformity.
- Protect the closers and the beat lines. Never merge, reword, or
  subordinate a story's final line, and never combine one-line paragraphs
  that are doing rhythm work: the staccato beat ("Then a crackle." /
  "A breath.") is a device, and smoothing it is the classic humanizer
  regression. If the meter passes and no structural bait exists, the
  correct edit count for a finished story is zero.

## Fiction: structural de-AI mode (explicit request only)

By default the story's plot, resolution, and arc are preserved; they are
the author's claims about their world. But when the user explicitly asks
for structural de-AI-ing ("this story still *reads* AI", "break the tidy
ending", "make it pass the StoryScope features"), re-plotting is in
scope: open the resolution, leave a thread unresolved, cut a stated
moral, break the single timeline with a flashback. The fact gate then
applies to names, world facts, dates, and dialogue, not to the plot
arc, which the user has explicitly released. Say once in the note after
the text (format: output contract) what structural changes were made, so
a reader attached to the original arc is not surprised.
