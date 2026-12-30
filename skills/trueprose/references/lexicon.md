# Tell lexicon — 2026-12

Contents: assistant-register (§1) · staging/emphasis (§2) · rhythm and
punctuation (§3) · inflation/authority (§4) · formatting (§5) · residue
(§6) · wordiness and variation (§7) · live lexicon December 2026 (§8) ·
measured usage rates · durable vs per-model tells · updating this lexicon ·
do-not-fix list.

Scan lists for the Gate. Drafting happens from the Principles in SKILL.md; these
lists are read only against a finished draft, hit by hit, with written counts.
A hit is a pattern, not a sin: single occurrences in isolation are weak signals
(people use dashes and triads on purpose). What flags text as AI is *density* —
roughly five or more of these per 300 words, or any cluster of three in one
passage, with nothing writer-specific anywhere in the piece.

Every list is dated. Models change their verbal habits with every major release,
and detector vendors retrain monthly; see "Updating this lexicon" at the end.

## 1. Assistant-register tells (highest value)

The chat-trained voice. Removing this moves detector scores more than everything
below combined.

- Offered framing: "Here's how I'd think about it", "Let me walk you through",
  "Let's dive in", "Here's what you need to know", "Quick note:"
- Balanced-tradeoff dodge: "On one hand X, on the other hand Y", "It depends" as
  a conclusion, symmetric pros/cons where the real tradeoff is lopsided
- Unrequested enumeration of options the reader didn't ask for
- Pedagogical scaffolding: defining terms the audience knows, recapping shared
  context, "simply put", "in other words" re-explanations
- Appended caveats on every claim; "important to note", "worth mentioning",
  "keep in mind that"
- Acknowledgment with substance ("Good catch, that breaks the fallback")
  is human; bare praise with none is §6 residue
- Closing recaps; "I hope this helps", "Let me know if", "Would you like me to..."
- Polite disagreement: "While I understand the appeal of X, I would suggest..."
- Knowledge-cutoff disclaimers: "As of my last update", "based on available
  information"
- Helpfulness performance instead of answer: summary-then-detail-then-summary
- Leftover hype compounds that survive light editing: "game-changer",
  "next level", "cutting-edge", "paradigm shift"
- Formulaic lesson setups: "So what's the lesson?", "Bottom line:", "The
  takeaway is simple", "Here's the thing"
- Template frames and their paraphrases: "In today's fast-paced world",
  "In an increasingly digital age/era/landscape", "Even in a fast-paced
  world", "In an era where..." — a reworded frame is still the frame;
  delete it and start with the fact
- Cover-letter boilerplate: "I would be honored", "I am confident my
  background fits", "aligns seamlessly with your mission", "I have long
  admired your cutting-edge research"

## 2. Staging and emphasis tells

Sentence signals importance instead of adding content.

- Negation pivots: "not just X, but Y", "not X — it's Y", "it's not about X,
  it's about Y", "X, not Y", split forms ("This does not mean X. It means Y."),
  clipped tails ("..., no guessing"). Also poetic variants ("isn't proof you
  failed, it's proof you showed up"). Measured ~3x human rate (Pangram).
  Keep the contrast only when the negative half corrects a belief the reader
  actually holds AND both halves carry real information.
- Arguing with no one: "This isn't mainly about X", "I'm not saying Y",
  "Don't get me wrong", "A tempting approach would be", "You might think...
  but". The text defends against an objection nobody made, usually a leftover
  from an earlier draft. Cut the defense; keep any real claim it holds.
- One-line closers restating the previous sentence: "That is the real win.",
  "Read that again.", "The message was clear:"
- Row-of-fragments emphasis: "No aesthetic prior. No nostalgia." (one fragment
  is texture; three in a row is a drumroll)
- Aphorism endings — last line reads as quotable standalone wisdom
- Deep-sounding dressing: "the real question is", "at its core", "what really
  matters", "X is not a tool but a mirror", "the language of", "the currency of"
- Staged candor: "Honestly?", "Look,", "Here's the thing", "Real talk"
- Announced patterns: "The pattern I see:", "The key insight:", "The hard part is"
- "Turns out" pivots; "What I didn't expect was" setups

## 3. Rhythm and punctuation tells

- Em dashes as universal connector: measured 7–10x human rate in chat models;
  contested as a solo signal (native dash-heavy stylists exist), but text full
  of them is not human-typical. Max one per 300 words.
- Semicolons linking independent clauses in non-academic prose
- Forced triads: measured ~4x human rate (Pangram); includes three parallel
  examples and three-beat sentences with identical grammar
- Repeated sentence openings across 2+ consecutive sentences
- Uniform sentence length (see shape floors in SKILL.md); also uniform paragraph
  length and identical paragraph arcs (short opener, long closer) throughout
- Perfect connective tissue: "Furthermore", "Moreover", "Additionally" as
  openers; "It is clear that"; "This highlights"; "As previously mentioned"
- Copula avoidance: "serves as", "stands as", "boasts", "features", "offers"
  where "is/has" is natural. >10% drop in human "is/are" usage post-2023.
- Stacked qualifiers: "could potentially", "might arguably", "in some cases it may"

## 4. Inflation and authority tells

- Significance inflation: "marks a pivotal moment", "stands as a testament",
  "underscores its importance", "evolving landscape", "indelible mark",
  "setting the stage for", stock "Challenges and Future Outlook" sections
- Unnamed authority: "experts argue", "observers note", "industry reports",
  "critics have suggested" — name the source or cut the claim
- Prestige lists: "featured in X, Y, and Z outlets" as a stand-in for substance
- Vague connection: "associated with", "linked to", "in connection with" where
  the actual relationship is nameable
- Shallow participles: "highlighting", "underscoring", "showcasing",
  "symbolizing", "reflecting" bolted onto plain facts
- Sales register: "nestled in", "breathtaking", "must-visit", "rich heritage",
  "vibrant", "renowned for"
- Verb inflation: "utilize", "leverage", "facilitate", "streamline",
  "in order to", "due to the fact that", "has the ability to"

## 5. Formatting tells

- Bold-label bullets ("**Cost:** it saves money") — measured ~12x human rate
  when formatting is decorative rather than functional
- Emoji or arrow decoration on headings and list items
- Title Case On Every Heading; horizontal rules between every section
- Documents that open with a top-level heading restating their own title,
  or a first paragraph that restates the heading above it
- Numbered structure for non-enumerable content; "In conclusion" sections

## 6. Residue tells

Chat mechanics left in a document. Zero tolerance — these are near-certain
machine markers (found in 94/10k machine docs, 0/10k human docs, Pangram):

- "Of course!", "Certainly!", "Great question!", "I hope this helps"
- "Would you like me to...", "Want me to...", "Should I continue?"
- Self-description of process: "I've rewritten this to...", "generated from",
  "compiled from sources"
- Placeholders addressed to the operator: "TODO: add tone here", "[insert anecdote]"

## 7. Wordiness and variation tells

Wrapper phrases that carry one word of meaning (replace with the one word):

| Verbose (scan for) | Concise (write) |
|---|---|
| due to the fact that | because |
| in the event that | if |
| has the ability/capacity to | can |
| make a decision / an assumption | decide / assume |
| for the purpose of | to / for |
| with regard to / in terms of | about / for |
| prior to / subsequent to | before / after |
| in light of the fact that | since |
| it is important to note that | (delete; assert directly) |

Synonym cycling: the same referent renamed every sentence ("the protagonist /
the main character / the central figure"; "the company / the firm / the
organization"). Pick the canonical noun and vary with a pronoun instead.
Related: redundant restatement inside one clause ("It diffs your schemas
and shows you the differences between environments" — both halves say
"diffs"). Say the thing once; the echo is the tell. Also the wider
elegant-variation habit: the thesaurus instinct is machine-typical;
humans repeat the word when the word is right.

Crammed fact chains: several discrete fields (case id, date, cause, owner,
amount) packed into one sentence with parentheses or relative clauses
("case 4471 (opened 3 May) was closed (by Billing) because..."). A human
splits them into sentences or a short labeled list, one field per line
("Find the case details below: case id 4471; opened 3 May"), in the source's
order: what changed, then why; the reference stays with its first mention.
Parentheses carry an aside, never data.

## 8. Live lexicon — December 2026

Model-fresh vocabulary habits, most reported since mid-2026 and absent from
older lists. These age fastest; treat every release of this file as a snapshot.

- Nouns/metaphors: load-bearing, substrate, surface(s), planes (data/management),
  slices, scaffolding, seams, fabric, tapestry, landscape, bedrock, cornerstone,
  under the hood
- Judgment phrases: honest take, genuine, root cause, the real fix, exact(ly)
  (as intensifier), fair point, worth flagging, sanity check, load-bearing X,
  "the shape of"
- Process verbs: land (a change), spiral, ladder up, double down, thread the
  needle, square the circle, move the needle
- Hedged essay voice: "largely", "fundamentally", "to be fair", "that said",
  "the trick is", "the catch is"
- Fake first-person experience: inventing "when I tried this" anecdotes (also
  an integrity failure — see fact gate)
- Word-of-the-day fixation: one unusual word repeated far beyond natural rate
  in a single document

Classics that still fire for some models (older but still overproduced; the
per-model data below retires delve and tapestry): robust, comprehensive,
pivotal, crucial, multifaceted, nuanced, intricate, foster, garner,
testament, showcase, underscore, interplay, vibrant, meticulous, myriad,
plethora, realm, leverage (verb), utilize, streamline, align with.

Some entries here are ordinary English in the right context ("root cause" in
a postmortem, "sanity check" between engineers, "let me know if" in an
email sign-off). The lexicon is a density instrument, not a ban list: hits
are judged by cluster (five per 300 words, or three in a passage), and a
lone hit the writer clearly meant can stay. Chat residue in section 6 is
the one zero-tolerance class.

## Measured usage rates (for calibration, not for drafting)

| Signal | Machine vs human rate |
|---|---|
| "not just X, but Y" | ~3x |
| forced triads | ~4x |
| em dashes | ~7–10x (chat models; contested solo) |
| decorative markdown | ~12x |
| chatbot residue | 94/10k vs 0/10k |
| "delve into" (legacy; see per-model note) | ~12x or higher |
| copula avoidance | >10% drop in "is/are" |
| LLM-processed PubMed abstracts | ≥13.5% (2024) |
| tells as clusters (≥5/300w) | consensus threshold |

Sources: published detection research and community corpora; measurement notes live in the repository's docs.

## Durable vs per-model tells

Per-model evidence (Graphite "AI Tells", 9 models, 67,520 tell×model rows,
via etodanik/deslop, Dec 2026; https://graphite.io/five-percent/research/ai-tells)
splits this file in two. Family-specific words turn over fast: 55-72% of a
family's tells differ between its two latest releases. Treat the list below
as a durable core plus a dated snapshot, and run a per-model check on the
family that wrote the text, or that you are.

- **Durable core (sign-stable across model releases):** participial tails
  (-ing clauses), nominalizations and importance flags, tradeoff dodges,
  triads, word length, sentence-length shape (longest sentence, SD, skew),
  request-relative length, and wh-question headings. Weight these first.
- **Fragile / per-model snapshot:** the em dash habit, "delve"-class words,
  and MTLD (direction reversed: model text now scores higher), plus the §8
  live lexicon. Opus 5 sits at the human em dash rate while GPT-6 Astra and
  Gemini 3.1 sit far below it, and "delve"/"tapestry" no longer separate
  model from human text in that data. Check the family in play before
  treating any of these as a tell, and never chase zero on them.

### Per-model snapshot (December 2026)

Warning-grade only: `shape_stats.py --model claude|gpt|gemini` scans the
matching row and warns at 2 or more hits per 300 words through its own
`model_hits` warning. It never fails the gate and is never mixed into the
style lexicon. Counts are the filtered list embedded in the script: frames
dropped, multi-word phrases at 10x+ human rate, bare words at 15x+ with
human rate under 5%, from the latest model in the Graphite corpus. Treat hits
as prompts to read the sentence again, not as a ban list.

| Model (snapshot) | Tells (top ~20) | Counts |
|---|---|---|
| Claude (Opus 5) | rather than, genuinely, practical, genuine, rather than a, quietly, a genuine, is straightforward, the result is, the practical, result is, far more, is genuinely, enormously, a practical, precisely, result is a, matters more, matters more than, that combination | 73 terms (57 phrases, 16 words) |
| GPT (6 Astra) | rather than, practical, not simply, broader, a practical, distinction, is not simply, not automatically, straightforward, a useful, together these, treating, that distinction, central to, starting point, rather than a, dependable, depends on, manageable, matters because | 92 terms (75 phrases, 17 words) |
| Gemini (3.1 Pro) | incredibly, massive, furthermore, a highly, a massive, whether you are, deeply, navigating, heavily, ensures that, is incredibly, profound, understanding the, the ultimate, the exact, is highly, furthermore the, heavily on, and highly, ensuring that | 86 terms (71 phrases, 15 words) |

Sources: Graphite "AI Tells" and the per-family tables in etodanik/deslop
(https://github.com/etodanik/deslop), as reported in the repository's
research notes.

## Updating this lexicon

This file decays with every model release. Maintainers re-harvest it:

1. Generate 20+ fresh samples from the current top models across registers
   (docs, email, blog, Slack) on prompts the models see often.
2. List every word/phrase appearing in 3+ samples that a pre-2026 human corpus
   rarely uses; diff against this file.
3. Drop entries that faded (models abandon habits too — "delve" declined as
   models were patched against it; Gemini 3 dropped the dash habit).
4. Bump the date in the heading, note changes in CHANGELOG, cite the corpus in
   the repository's changelog notes.
5. For every kept entry, count hits per 10,000 words in a dated human corpus
   and in fresh model output; record both ratios, and prune an entry once its
   machine rate falls to human parity. Reputation is not a frequency signal.

Never add a word on anecdote alone; require a frequency signal. Tiers:
**measured** (a rate against a human corpus — the table above), **observed**
(seen across many samples, no count), **anecdotal** (community report only).
Tag entries when you add or revise them; anecdotal entries get pruned first.
Over-listing harms: every unnecessary ban removes a tool a human writer
would use, and scrubbed-clean text has its own flatness.

## Do-not-fix list

Entries that look like tells in isolation but are legitimate in context.
The gate must not touch these:

- "robust" and technical terms of art in their home domains (robust
  statistics, robust control); same for "sandbox", "shadow"
- Ordinal headings and numbered steps in procedural docs, where the
  numbering is load-bearing
- Rhetorical questions a human writer would actually ask
- Metaphors that earn their place; aptness is human judgment, not a
  pattern match
- Salutations, sign-offs, and "let me know" in genuine correspondence
- Quoted material: never rewrite what someone else said
- Domain jargon used correctly for the audience, even when rare
