---
name: trueprose
description: >
  Use when the user asks to humanize text, make writing sound human or natural,
  remove AI tells or slop, fix robotic or ChatGPT-sounding prose, rewrite text
  so AI detectors and human readers can't tell it was machine-written, or write
  new docs, READMEs, emails, blogs, academic papers, essays, fiction, release
  notes, or reports that shouldn't read as AI. Also use when asked to "make
  this not sound like AI", "tighten this up", "make this
  sound like me" (ask for a sample if none is given), or to diagnose why a
  piece of writing sounds machine-made, even if the user never says
  "humanize". Rewrites structure and register, not just words; preserves
  every fact; never invents specifics. Do NOT use for translating text,
  editing code, pure fact-checking, or non-English text.
license: MIT
compatibility: Scripts need Python 3.8+ or uv; every check degrades gracefully to manual counting if scripts cannot run.
metadata:
  version: "1.0.2"
  author: pranam-s
  source: https://github.com/pranam-s/trueprose
---

# TrueProse

Make English read like a person wrote it. Two jobs, one method: write new text
that starts human, and reshape existing text until a careful reader finds
nothing machine-made in it.

One rule outranks everything else here.

**Sound human, stay true.** The rewrite may touch every sentence. It may not
touch a single fact. Numbers, names, versions, dates, quotes, and the claims
they support all survive intact. If the human voice wants a detail nobody gave
you, leave the gap visible rather than filling it with something plausible.

## Start here: what kind of text is this

Classify before you write. The two classes get different treatment, and most
bad humanizing happens when they get mixed.

**Factual** (docs, reference, technical guides, release notes, business
reports, anything third-person and information-dense). Conservative mode. Fix
register, rhythm, and tells. Do not add opinion, asides, or first person; do
not force fragments. Factual prose is allowed to be plain. A Wikipedia article
never "keeps coming back to" anything.

**Voice** (blogs, essays, project updates, Slack messages, anything already
first-person or opinionated). Free mode. Everything below applies, plus you
may add stance, contractions, asides, and small human irregularities.

Unclear? Treat it as factual. Injecting a persona into an API reference is
worse than leaving a blog a touch stiff.

When in doubt, choose the drier option. Warmth is a register, applied only
when the genre or a voice sample asks for it, never a default: performed
warmth is one of the most recognizable model habits.

## What actually makes text read as machine

Three layers, deepest first. Fix them in this order.

1. **Register.** Language models are trained to be helpful, and the training
   shows: balanced framing, offered options, defined terms the reader knows,
   caveats on every claim, a summary at the end. Detectors key on this
   assistant fingerprint before anything else. Strip it and most of the score
   goes with it.
2. **Structure.** Model prose states its lesson, restates the thesis at every
   section end, ties everything to one point, and closes tidy. Structure alone
   classifies AI text at 93.2% F1 in the largest study of this question
   (StoryScope, 2026), and professional line-editing barely moves that number.
   Humans digress, leave threads open, name real things, and say what they
   felt in plain words.
3. **Surface.** Stock phrases, decorative formatting, staged emphasis, chat
   residue. Loud but shallow. Fix these last.

Word swaps are worse than nothing when they are the whole method: rewording
sentences while keeping their shape raises detection rates. Inside a
re-derived paragraph, lexical fixes are ordinary editing; the fatality is
substitution used instead of restructuring.

## Principles to draft by

Principles 1-9 are the voice-mode defaults. Factual mode keeps 1, 3, 4, 5,
7, 9 and relaxes the rest: state tradeoffs plainly without taking a side
(2), and end on the last fact rather than opening a thread (8). Voice
mode also handles marketing copy that argues or performs; factual mode
covers anything whose job is to inform.

Write as a specific person, with a stake in the subject, for one reader who
mostly shares your context.

1. Lead with the thing itself: the fact, the number, the ask. No frame before
   it, no preview of the piece, no staged reveal.
2. Take a position and state tradeoffs as lopsided, because real ones are.
   The reader can disagree with you.
3. Ground every abstraction in what the material actually contains: numbers,
   names, versions, dates, commands, concrete cases. When a section has no
   anchors, leave it clean and note the gap at the end (see the gate). Gaps
   are information. Invented anchors are lies. And placement matters as
   much as presence: a bolted-on fact sentence (the date, the stat, the
   recap line standing alone) scores as machine writing even when the
   fact is real. Fold anchors into the sentence that needs them, or leave
   them out.
4. Break the meter. Put a four-word sentence against a twenty-five-word one.
   Let one paragraph run long and the next land in two short sentences.
5. Earn structure. Lists for genuinely enumerable things, headings where a
   reader will scan, prose for everything else. No decoration on every item.
6. Name feelings plainly when the text has them ("this part worried me").
   Keep physical, atmospheric emotion for the one moment that earns it. The
   inversion of old writing advice: embodied detail everywhere is now a
   machine signature, plain speech is not.
7. Name real things. "Deep Work" instead of "a popular productivity book",
   the version number instead of "recently", the price, the city, the person.
8. Let one thing stay open. A tangent that only half-connects, a question
   raised and left alone, an example left uninterpreted. Trust the reader.
9. End where the content ends. No summary of what was just said, no
   quotable last line.

Two cautions on applying these. First, contrast: keep a "not X but Y" only
when the negative half corrects something the reader actually believes, and
both halves carry weight. Second, convergence: these moves stop working when
every paragraph gets all of them. Pick one or two structural moves per piece
and vary them across pieces. Uniform quirkiness is its own fingerprint;
humans are scattered, and the scattering is the signal.

## The fact gate

Before writing, list every checkable claim in the material and mark each one:

- **S**: stated in the source or supplied by the user. Quote it verbatim in
  your inventory. These survive the rewrite unchanged in meaning.
- **K**: verifiable general knowledge (how HTTP works, what year PostgreSQL
  17 shipped). Keep them; add nothing beyond them.
- **G**: asserted by nothing. Cut, hedge down to what the source shows, or
  list in the end note.

The gate cuts both ways. Nothing gets lost: a rewrite that returns 70% of
the input with no puffery explanation has deleted content, which is the
classic humanizer failure. Nothing gets added: one invented statistic or
fabricated anecdote outweighs every stylistic improvement. Keep code,
commands, URLs, tables, and citations byte-identical.

Reconciliation is where rewrites silently fail, so check the known failure
classes by name: attribution flipped (X claimed it, the rewrite implies you
did), the last hedge deleted — or strengthened ("may indicate a need" must
not become "is usually a sign that you should"), criticism inverted into
praise, a figure detached from the noun it belonged to, rankings and
"first/last/before X" dropped, a negation dropped ("not supported" became
"supported"), placeholders carried through as if they were content, any
new doubt or verdict the source never stated, an invented link between two
true claims (the source says it diffs and has a migration engine; that
does not add up to "generates migrations from the diff" — a mechanism or
sequence the source never states is a G), and sharpening (a vague source
verb stayed vague: "logged" did not become "logs what changed and when").
One nuance on hedges: what must survive is the epistemic strength, not
the wording — but the modal itself survives in meaning too. "Can
significantly impact" may not become "slows teams down" (possibility
asserted as fact); "may indicate a need to upgrade" may become "may
still point to an upgrade", and often should, because copying a
bureaucratic sentence verbatim just preserves the machine register you
were hired to remove. Reword freely; never trade a possibility for a
fact or a fact for a possibility.
When the text "could have been written by anyone", the gap is missing
specifics: ask the user three or five targeted questions instead of
inventing anchors. `scripts/facts_diff.py SOURCE REWRITE` extracts
numbers, names, URLs, versions, and quotes from both texts and lists what
appeared, vanished, or changed — a net, not a proof; judge each line it
reports. `--academic` adds the hedge audit: per-term counts for
may/might/could and kin, and a flag when a hedge became an assertion
(could → will). `--claims` adds the claim-class audit — negations, modals,
approximations, absolutes — and reports every class whose total or word mix
moved (may → will, an added always).

Every account balances. List what you cut, what you kept, and what you
flagged; a cut with no entry in the end note is a lost claim. Verify each
disclosed cut against the text before noting it — a note that says
something was removed when its substance survives is worse than no note,
because it teaches the reader to trust a lie.

Beware strip-then-stub. Heavy puffery removal can leave a section at half
its length, all telegraphic stubs: one fact per line, no flow. That reads
as machine-processed, and readers consistently rank a richer (if
sloppier) text above a stripped stub. So when cuts shrink a passage far
below its share of the input, rebuild the surviving claims into full
flowing sentences — with one hard limit: the connector must be licensed
by the source. Join facts with "and" freely; join them with "so" or a
consequence clause only if the source states that consequence. An
invented "so X no longer happens" is a fabricated claim even when both
facts on either side are real, and it is exactly the kind of addition a
confident rewrite never notices making. The cuts stay cut; what survives
stops sounding like a list without growing claims the source never made.

## Shape

"The meter" throughout this skill means `scripts/shape_stats.py`: its PASS
verdict covers the mechanical checks always, plus the shape checks when
the text is long enough (80+ words and six sentences). On a short text,
PASS means "mechanically clean"; it does not vouch for rhythm. The 0-100
score summarizes the same counts (100 minus 15 per failure, 3 per
warning); read the verdict first, and the score as a QA indicator, never as
a detector.

Work from counts, never feel. The writer of a draft is the worst judge of
its rhythm. This section is calibrated against a 14-sample corpus of
verifiably human writing (engineer blogs, hand-written READMEs, changelogs,
mailing-list posts, December 2026). Measured: human sentence-length CV runs
0.43-1.23, median around 0.55; fragment rates run 0.0-1.3 per 150 words;
humans trip almost any local pattern you can name, including three
same-length sentences in a row. The machine signature is not any local
pattern. It is whole-text uniformity, and staccato without contrast.

Hard failures, any register, text over ~80 words and six sentences. The
compound-signature principle: a single flat measure appears in human
writing too, so a hard failure requires the machine signature — flat
spread *and* low overall variety (sentence-length CV under 0.35):

- Range: longest sentence minus shortest under 15 words while CV sits
  under 0.35. (Below 0.35 CV with a wider range is a warning, not a
  failure: some human prose is uniformly mid-length.)
- Mid-band: more than 70% of sentences in the 10-20 word band while CV
  sits under 0.35.
- Staccato without contrast: fragment rate over 2 per 150 prose words
  while the range also sits under 15. Punchy is fine when the long
  sentences are there as counterweight; flat and choppy together is the
  humanizer-voice signature.
- Anything the gate's mechanical scan hard-fails: dash budget, chat
  residue, lexicon clusters of 5+ per 300 words.

Soft targets are meter warnings, not gate requirements: aim for them, and
when a soft-target warning fires you may name it as the reason for an
edit (that counts against the edit budget like any other named fix). A
text may ship with soft-target warnings when ringing them would cost more
than it buys.

- Range of 20+ words; below that, add one bigger contrast
- One sentence of six words or fewer per 150 words
- Fewer than half of sentences in the 10-20 word band
- Fewer than four consecutive sentences within five words of the same
  length
- Varied paragraph arcs; not every paragraph opening short and closing
  long

Formal and reference registers drop the fragment targets entirely and
keep the range and mid-band checks. Docs get to be plain; they just may
not be metronomic.

Length bounds work in both directions, and they measure content, not
puffery. Under 1.25x the input on reshapes, always. Shrinkage is a
failure only when S/K claims went missing: if a text lands far under its
input because the cuts are all G-class and itemized in the note, the
shorter text is correct — that is what cutting padding means. The failure
to watch for is a short text with unaccounted content loss.

`scripts/shape_stats.py` computes all of this, register-aware via
`--register formal`. Run it with `uv run scripts/shape_stats.py FILE` or
plain python3. Without it, write out every sentence's word count in a list
and check that list.

## Which procedure

Fresh text: A. Existing text: B, after the tiering check at step 0. Audit
only: review mode.

**Review mode.** When the ask is "is this AI?", "why does this read off", or
"check this", change nothing. Run the gate against the text as delivered and
report by audit number with the quoted line: "3 register: paragraph two slides
from memo to blog." Findings only. If the user wants a rewrite after reading
them, that is a new ask and Procedure B starts.

## Procedure A: fresh text

1. Classify the content (factual or voice). Pick genre guidance from
   `references/genres.md` and a voice: a preset, or a voice card from
   `references/voice.md` if a sample exists.
2. Run the fact gate on your source material. Build the claim inventory.
   Facts the user supplies for a fresh write are S claims: reconcile
   against them exactly as in Procedure B — nothing dropped, no sequence
   reordered, no invented specifics, however good they would sound. If
   you are running non-interactively (a sandbox, a batch, a script), skip
   the asking path entirely: deliver with the gap note instead.
3. Draft at full length, from the principles, in one pass. Don't consult the
   lexicon yet; drafting from a ban list reproduces what it bans.
4. Run the gate, below.
5. Deliver per the output contract.

## Procedure B: reshape existing text

0. Measure first, twice. Run the meter on the input: clean statistics get
   the lightest touch, light tells get targeted edits, everything else
   gets the full re-derivation below (rewriting clean prose is how
   humanizers earn "reads worse than the original" reviews). Then check
   the structural baits the meter cannot see: a closing paragraph that
   states the lesson, an ending that resolves everything, a single tidy
   line of argument. Statistical cleanliness and structural machine-shape
   are independent; a text can pass the meter and still end like a
   language model. If either bait is present, that section gets the
   structural treatment regardless of the meter.

   The no-touch floor is hard: if the meter passes and no structural
   bait is present, the only permitted edits are mechanical-scan
   deletions (residue, curly quotes, invisible characters). No paragraph
   merges, no sentence splits, no synonym swaps, no clause
   subordination, no "improvements" of any other kind. A clean text that
   comes back rearranged is a regression, and readers can feel the
   difference even when they can't name it.

   Padding-shape triage decides the edit strategy below the no-touch floor.
   Heavy padding — puffery-dominant, few checkable claims — gets rebuilt
   from the extracted facts: cut the padding, write the surviving claims as
   new sentences. Claim-dense text gets edited in place: its sentences carry
   load, so only the register and rhythm around them change.
1. Read the whole input. If it's a reply in a thread, keep the other
   person's framing in view; the reply should answer what they actually
   said, with their context assumed, not re-explained.
2. Fact gate: build the claim inventory, including what the text asserts
   without support.
3. Re-derive. Close the input, extract what each section says, and write
   those sections again as if telling a colleague. The source's own stock
   phrases get re-derived too: "the source said it that way" is not a
   reason to keep "gold standard", "game-changer", or "may indicate a
   need to" — tells are tells wherever they came from. If your edit log
   reads as a list of word substitutions, you did an edit, not a
   re-derivation; start over. Treat text you wrote earlier in this
   session as foreign, or the rewrite will quietly keep its rhythm.
4. Long inputs, over ~800 words: work in 300-500 word chunks at paragraph
   boundaries. Carry the finished chunk's last ~150 words and the next
   chunk's first ~50 as context so the seams hold. Note each chunk's final
   sentence before moving on.
5. Run the gate.
6. Reconcile: diff every S claim against the output. Verify no G slipped in.
7. Deliver per the output contract.

## The gate

Run each audit separately, in order, against the finished text. Aspect-by-
aspect checking catches far more than one pass over the whole. Write the
counts down ("dashes: 0"). An uncounted check is a skipped check, and the
model that wrote the draft is the one auditing it, so "looks clean" proves
nothing.

Edit budget: every edit names the check that failed. "Cut this closer
because audit 0 flagged a stated lesson" is an edit; "this sentence
flows better rearranged" is not, and it gets reverted. On a text that
passed the meter, that budget is zero.

#### 0. Skeleton

Voice and fiction only; for factual text this is a warning, not a gate. Four
checks, answered yes or no: does it state its lesson, resolve every thread,
restate the theme, and run one track with nothing left open? Four yeses is the
machine arc; one or two is ordinary human shape. Name the line that carries
each yes.

#### 1. Mechanical scan

Three tiers, each judged differently.

*Zero tolerance (fix every hit):* chat residue ("I hope this helps",
"Certainly!", offers to continue, cutoff disclaimers), curly quotes unless
house style, invisible characters, homoglyphs, zero-width spaces,
leftover chat markup, utm parameters on links. The meter flags a few
residue phrases bluntly; when a hit is quoted material, a genuine
sign-off to a human ("let me know"), or listed in the do-not-fix section
of `references/lexicon.md`, keep it and record it under report-only.

*Density-judged (fix clusters, keep lone intended hits):* dashes (the
meter warns up to two in a short text and hard-fails above that; aim for
zero), semicolons outside lists and formal registers, bold-label
bullets, emoji decoration, title-cased headings, and lexicon hits from
`references/lexicon.md`. A cluster is five or more per 300 words, or
three in one passage. Also check displacement: stripping dashes must not
have filled the text with semicolons instead.

*Report-only:* anything you judged and kept on purpose. Say so in one
line after the text.

On reshapes, run the anti-paraphrase check as part of this audit:
`scripts/overlap.py SOURCE REWRITE`. If 50% or more of the rewrite's
6-word runs come from the source, you light-edited — re-derive the
structure instead of swapping words.

*Code boundaries.* `shape_stats.py` skips fenced and inline code. When code
is not fenced (plain-text or Google Docs exports), it also skips lines a
conservative heuristic reads as code: JS/TS statements, JSX tag lines,
HTML entities in markup, `=>`/`===`/`!==`, balanced-brace code; `--fences-only`
turns that off. The heuristic errs toward prose but is not a parser: when
the meter reports excluded lines on a mixed document, check them, and record
any prose it misread as code under report-only. To override it, wrap prose
in `<!-- prose:start -->` and `<!-- prose:end -->`; when any marker exists,
only lines inside marked blocks count.

#### 2. Shape

Check the counts against the shape section, at the register
the text is in.

#### 3. Register coherence

Within any paragraph, the register must hold. A
piece may shift register between sections when its genre does (a README can
be crisp in the install section and warmer in its intro); it may not drift
mid-paragraph.

#### 4. Fidelity

Every S claim present and unchanged in meaning. No G
claims added. Code, commands, URLs, tables, citations byte-identical.
Length inside the bounds.

#### 5. Fresh-context check

Read only the finished output. Open the file again or paste it into a scratch
buffer; do not reread the source or your notes. As a stranger, answer three
questions in writing: would you call this machine-made, and why; what lesson
does it state; what would you cut? A clean re-read of the output is the whole
test. Do not assume subagents are available and do not wait for one; if your
answers repeat the draft's own framing, you read your memory rather than the
page, so do it again cold.

#### 6. Voice

If a voice card exists, check the output against it: counted
punctuation rates, opener patterns, pet phrases at roughly the card's rate.
Then read the text once at speaking speed. Anything you wouldn't say to a
colleague gets rewritten, not patched.

Then stop. Two fix cycles maximum. Past that, edits trade texture for
polish and the text slides back toward the register you removed. If it
still fails at that point, redraft per Procedure B step 3 instead of patching.

One last look before delivering, for machine artifacts: invisible
characters, zero-width spaces, homoglyphs, stray markup from the drafting
tool, tracking parameters on links. This layer has near-zero false
positives, so scan it mechanically. `scripts/scrub.py FILE` lists the fixes
and `--write` applies them; fenced and inline code stay untouched.

## Output contract

Return the text, nothing around it. No preamble, no changelog, no offers to
iterate, no mention that this skill ran. Material findings go in one note,
formatted as three optional parts:

1. gaps: "No source for: X" — specifics the text needed but nobody supplied
2. removals: "Unsupported claims removed: Y" — G-class cuts, itemized
3. report-only: "Kept on purpose: Z" — hits judged and kept (dash in a
   sample's style, a corrective contrast, quoted material)

In file deliverables wrap the note in HTML comments so it never renders;
in chat, one plain paragraph after the text. Nothing else goes outside the
text; if the user asks how it was changed, answer in conversation
afterward.

## Files

Open a reference only when its condition comes up:

| When | Open |
|---|---|
| You need tell patterns, measured word rates, or the do-not-fix list | `references/lexicon.md` |
| The user supplied a writing sample, or you need a voice preset | `references/voice.md` |
| You need register guidance for the text's genre | `references/genres.md` |
| A detector score is cited or disputed, or you are deciding whether chasing one is worth it | `references/detectors.md` |
| You need shape counts, the gate's numbers, or the QA score | `scripts/shape_stats.py` |
| You are working on a series of documents and need the cross-document lexicon cluster check | `scripts/shape_stats.py --dir DIR` |
| You need an anti-paraphrase check on a reshape (share of the rewrite's 6-word runs that come from the source) | `scripts/overlap.py` |
| You need a mechanized source-vs-rewrite claim check (optional `--academic` for hedge/citation audit, `--claims` for the claim-class audit) | `scripts/facts_diff.py` |
| You need deterministic character cleanup (curly quotes, invisible characters, tracking links) | `scripts/scrub.py` |

Series work: when writing or reshaping a set of documents, run the aggregate
check (`scripts/shape_stats.py --dir DIR`) for cross-document repetition — a
phrase that passes per file can still land in a quarter of the files — and
vary openings, anchors, and paragraph arcs across documents.

## Honest limits

English only, for now. It works on anything you own or control the rights
to: docs, READMEs, emails, blogs, academic papers, fiction, marketing,
anything prose. It won't fabricate facts to sound specific, and it makes
no promises about detector scores, which change monthly. Fiction and
poetry follow the same method with different targets: a voice card does
the heavy lifting, structure rules bend to the story, and the gate drops
the residue scan that dialogue would constantly trip. Academic rewriting
keeps claims, hedges, and citations byte-identical and treats the paper's
own hedging as load-bearing, not as weakness to scrub.
