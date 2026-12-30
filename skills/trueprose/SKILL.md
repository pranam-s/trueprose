---
name: trueprose
description: >
  Use when the user asks to humanize text, make writing sound human or natural,
  remove AI tells or slop, fix robotic or ChatGPT-sounding prose, rewrite text
  so it reads as human-written to a careful reader, or write new docs,
  READMEs, emails, blogs, academic papers, essays, fiction, release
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
  version: "1.1.0"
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
reports, anything third-person and information-dense). Conservative mode:
fix register, rhythm, and tells; no opinion, asides, or first person; no
forced fragments. Plain is allowed. A Wikipedia article never "keeps coming
back to" anything.

**Voice** (blogs, essays, project updates, Slack messages, anything already
first-person or opinionated). Free mode: everything below applies, plus
stance, contractions, asides, and small irregularities.

Unclear? Treat it as factual. When in doubt choose the drier option: warmth
is a register, applied only when the genre or a sample asks for it, never a
default. Performed warmth is one of the most recognizable model habits.

## What actually makes text read as machine

Three layers, deepest first. Fix them in this order.

1. **Register.** Models are trained to be helpful, and it shows: balanced
   framing, offered options, defined terms the reader knows, caveats on
   every claim, a summary at the end. Detectors key on this assistant
   fingerprint first; strip it and most of the score goes with it.
2. **Structure.** Model prose states its lesson, restates the thesis at every
   section end, ties everything to one point, and closes tidy. Structure alone
   classifies AI short fiction at 93.2% F1 in the largest study of this
   question (StoryScope, 2026); professional line-editing barely moves it.
   Humans digress, leave threads open, name real things, and say what they
   felt in plain words.
3. **Surface.** Stock phrases, decorative formatting, staged emphasis, chat
   residue. Loud but shallow. Fix these last.

Word swaps are worse than nothing when they are the whole method: rewording
while keeping the shape raises detection rates. Inside a re-derived
paragraph, lexical fixes are ordinary editing; substitution is the fatality.

## Principles to draft by

Principles 1-9 are the voice-mode defaults. Factual mode keeps 1, 3, 4, 5,
7, 9 and relaxes the rest: state tradeoffs plainly without taking a side,
end on the last fact rather than opening a thread; voice mode also covers
marketing copy that performs.

Write as a specific person, with a stake in the subject, for one reader who
mostly shares your context.

1. Lead with the thing itself: the fact, the number, the ask. No frame before
   it, no preview of the piece, no staged reveal. A reworded stock frame is
   still a frame ("Even in a fast-paced world" fails like "In today's
   fast-paced world"): delete it, don't paraphrase it.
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
   reader will scan, prose for everything else. Discrete fields (id, date,
   cause, owner) belong in separate sentences or a short labeled list, one
   per line, in the source's order, not stacked in a parenthetical chain;
   a narrative keeps its order (what changed, then why); parentheses carry
   asides, never facts. No decoration on every item.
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

Two cautions. Contrast: keep a "not X but Y" only when the negative half
corrects something the reader actually believes and both halves carry
weight. Convergence: pick one or two structural moves per piece and vary
them; uniform quirkiness is its own fingerprint. Humans are scattered.

## The fact gate

Before writing, list every checkable claim in the material and mark each one:

- **S**: stated in the source or supplied by the user. Quote it verbatim in
  your inventory. These survive the rewrite unchanged in meaning.
- **K**: verifiable general knowledge (how HTTP works, what year PostgreSQL
  17 shipped). Keep them; add nothing beyond them.
- **G**: content-free puffery or a claim the rewrite would add without
  support. Cut, hedge down to what the source shows, or list in the note.

In reshaping the draft is the source: every checkable claim it states
(number, quote, name, testable assertion) is S and survives, however
promotional; cut the adjectives, keep the claim. A template frame often
shares its sentence with a claim: cut the frame words and restate the
claim ("goes beyond age checks"; a scope like "works for small and large
teams"; an opening trend sentence). Cutting G-class source puffery is
allowed; a claim the rewrite adds without support is not. Capability terms
in a hype list ("fast, friendly, and CI-ready") are claims too: keep them
or state them plainly ("ready for CI"); a quote keeps the claim and
attribution it had — don't invent a label ("tagline", "slogan") or recast
'helps you "X"' as 'its tagline is "X"'. A reported belief ("many adults
assume X is a game-changer") is S whole: cut only a template frame, keep
the attribution and the word inside. Absolutes, quantifiers, and frequency
words (entirely, only, exactly, often) stay.

The gate cuts both ways: a rewrite at 70% of the input with no puffery
explanation has deleted content; one invented statistic outweighs every
stylistic gain. Keep code, commands, URLs, tables, and citations identical.

Reconciliation is where rewrites silently fail; check these classes by
name: attribution flipped (X claimed it, the rewrite implies you did), the
last hedge deleted — or strengthened ("may indicate a need" must not
become "is usually a sign that you should"), criticism inverted into
praise, a figure detached from its noun, rankings and "first/last/before
X" dropped, a negation dropped ("not supported" became "supported"),
placeholders carried through as content, a new doubt or verdict the source
never stated, an invented link between two true claims (the source says it
diffs and has a migration engine; that does not add up to "generates
migrations from the diff" — a mechanism the source never states is a G),
and sharpening ("logged" did not become "logs what changed and when").
On hedges, what survives is epistemic strength, not wording: "can
significantly impact" may not become "slows teams down"; "may indicate a
need to upgrade" may become "may still point to an upgrade", and often
should, since copying a bureaucratic sentence verbatim keeps the machine
register you were hired to remove. Never trade a possibility for a fact
or a fact for a possibility. Quoted phrases, taglines, slogans, and
quoted titles survive verbatim; plain descriptive headings may still be
sentence-cased; heading numbers count; "not just another X" keeps its
meaning. A contribution verb ("helped cut", "is linked to") may not
become direct causation ("cut"), and a removed "not just X" pivot that
carried meaning must leave that meaning stated ("X alone isn't enough");
"as much as" or "as well as" flattens it. Dropping it loses the claim,
not just the cliché.
When the text "could have been written by anyone", the gap is missing
specifics: ask three or five targeted questions instead of inventing
anchors. `scripts/facts_diff.py SOURCE REWRITE` lists numbers, names,
URLs, versions, quotes that appeared, vanished, or changed — a net, not a
proof; judge each line. `--academic` counts hedges and flags one that
became an assertion (could → will). `--claims` counts negations, modals,
approximations, absolutes, and reports each class whose total or word mix
moved (may → will, an added always).

Every account balances: list what you cut, kept, and flagged; a cut with
no note entry is a lost claim, and a note must not misreport what it cut.

Beware strip-then-stub. Heavy puffery removal can leave a section at half
its length, all telegraphic stubs: one fact per line, no flow. Readers
rank a richer (if sloppier) text above a stripped stub. When cuts shrink a
passage far, rebuild the surviving claims into flowing sentences; the
connector must be licensed by the source ("and" is free; "so" only if the
source states the consequence — an invented "so X no longer happens" is
fabricated even when both facts are real). Don't cut connectives, drop a
sentence that still carries a claim, or leave jumps; thinness is its own
tell. Keep the cuts cut, and what survives full and connected.

## Shape

"The meter" means `scripts/shape_stats.py`: PASS covers the mechanical
checks always, plus shape checks when the text is long enough (80+ words,
six sentences). On a short text PASS means "mechanically clean," not
rhythm. The 0-100 score (100 minus 15 per failure, 3 per warning) is QA only.

Work from counts, never feel. The writer is the worst judge of its own
rhythm. Calibrated on 14 verifiably human samples (engineer blogs, READMEs,
changelogs, mailing-list posts, December 2026): sentence-length CV 0.43-
1.23, median ~0.55; fragment rates 0.0-1.3 per 150 words; humans trip
almost any local pattern, including three same-length sentences in a row.
The machine signature is whole-text uniformity, and staccato without contrast.

Hard failures, any register, over ~80 words and six sentences. A single
flat measure appears in human writing too, so a hard failure requires the
machine signature — flat spread *and* low variety (sentence-length CV
under 0.35):

- Range: longest minus shortest under 15 words while CV sits under 0.35
  (below 0.35 CV with a wider range is a warning: some human prose is
  uniformly mid-length).
- Mid-band: over 70% of sentences in the 10-20 word band while CV < 0.35.
- Staccato without contrast: fragment rate over 2 per 150 prose words with
  range under 15. Punchy is fine with long sentences as counterweight;
  flat and choppy together is the humanizer-voice tell.
- Anything the gate's mechanical scan hard-fails: dash budget, chat
  residue, lexicon clusters of 5+ per 300 words.

Soft targets are meter warnings, not gate requirements: aim for them; when
one fires it can be named as an edit reason (it counts against the edit
budget). A text may ship with soft-target warnings when fixing costs more.

- Range of 20+ words; below that, add one bigger contrast
- About one sentence of six words or fewer per 150 words (the meter warns
  at zero or under ~1/150 and above 2/150 without long contrast). Clipped
  staccato without contrast is the tell: merge shorts, or give them a long
  counterweight.
- Fewer than half of sentences in the 10-20 word band
- Fewer than four consecutive sentences within five words of the same
  length (count by hand; the meter does not warn on this one)
- Varied paragraph arcs; not every paragraph opening short and closing
  long

Formal and reference registers drop the fragment targets and keep the
range and mid-band checks; pass `--register formal` for papers, abstracts,
docs, and formal correspondence. Docs can be plain, not metronomic. A
shape-only failure on naturally reading text gets in-place variation.

Length bounds work in both directions, and they measure content, not
puffery. Under 1.25x the input on reshapes, always. Shrinkage is a
failure only when S/K claims went missing: if a text lands far under its
input because the cuts are all G-class and itemized in the note, the
shorter text is correct — that is what cutting padding means. The failure
to watch for is a short text with unaccounted content loss.

`scripts/shape_stats.py` computes all of this; run `uv run
scripts/shape_stats.py FILE` or plain python3, or list sentence counts by hand.

## Which procedure

Fresh text: A. Existing text: B, after the tiering check at step 0. Audit
only: review mode.

**Review mode.** When the ask is "is this AI?", "why does this read off", or
"check this", change nothing. Run the gate against the text as delivered and
report by audit number with the quoted line: "3 register: paragraph two
slides from memo to blog." Findings only; a rewrite after is a new ask.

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

0. Measure first, twice. Run the meter on the input in the text's register.
   Tiers (ignore the short-text "shape checks skipped" warning):
   - Clean pass (no failures, no warnings beyond that notice): the no-touch
     floor. With no structural bait, make zero edits; a clean text that
     comes back rearranged is a regression. Zero-tolerance mechanical hits
     found by hand (curly quotes against house style, invisible characters,
     chat residue) are always fixed, outside the edit budget.
   - PASS with warnings: targeted edits fix the flagged item in place and
     leave unflagged sentences alone. Splitting or merging sentences or
     paragraphs is fine when it improves flow and loses nothing: every
     fact, name, number, quote, and hedge survives; nothing is added.
   - FAIL: the full re-derivation, unless the only failure is a shape
     measure on text that reads naturally, which gets small in-place
     variation (split or merge two sentences). In this tier padding-shape
     triage picks the strategy: puffery-dominant text is rebuilt from the
     extracted facts; claim-dense text is edited in place, with only
     register and rhythm around its sentences changed.
   Then check the structural baits the meter cannot see: a closing
   paragraph that states the lesson, an ending that resolves everything,
   one tidy line of argument. Clean stats and structural machine-shape are
   independent; a text can pass the meter and still end like a language
   model. If either bait is present, that section gets the structural
   treatment regardless.
1. Read the whole input. If it's a reply in a thread, keep the other
   person's framing in view; the reply should answer what they actually
   said, with their context assumed, not re-explained.
2. Fact gate: build the claim inventory, including what the text asserts
   without support.
3. Re-derive. Close the input, extract what each section says, and write
   those sections again as if telling a colleague. The source's own stock
   phrases get re-derived too: "the source said it that way" is not a
   reason to keep "gold standard", "world-class", or "may indicate a
   need to" — tells are tells wherever they came from. If your edit log
   reads as a list of word substitutions, you did an edit, not a
   re-derivation; start over. Treat text you wrote earlier in this
   session as foreign, or the rewrite will quietly keep its rhythm.
   Flow is part of the deliverable: keep the draft's spine. Reorder only
   when the new order is obviously coherent: no stranded sentence, no opening
   material pushed late. If it reads jumpy or stiff, rebuild in original order.

   Wording floor: keep source phrasing that is already plain and natural
   ("retained a median of 71%", "are discussed"). Add no words,
   appositives, or qualifiers it lacked. Splitting or merging sentences is
   fine when flow improves and meaning survives; a dash aside carries
   meaning, so don't detach it as a fragment. Don't cram three source
   sentences into one run-on; don't split a multi-sentence source
   paragraph into one-sentence stubs (keep the ones the source already
   had); don't park a trailing clause as a standalone closer ("though..."
   stays attached). Never front a modifier for variety ("At the median, X"
   for "X kept a median"); ask a request plainly ("Would you be open to
   reviewing", not "I'm writing to ask whether you'd review"). Then
   compare every changed sentence with the source: if it is not clearly
   better (a wrong collocation, a dropped hedge, a looser claim), restore
   the source wording. An edit that sounds stiffer or choppier than the
   source is a regression.
4. Long inputs, over ~800 words: work in 300-500 word chunks at paragraph
   boundaries. Carry the finished chunk's last ~150 words and the next
   chunk's first ~50 as context so the seams hold. Note each chunk's final
   sentence before moving on.
5. Run the gate.
6. Reconcile: diff every S claim against the output. Verify no G slipped in.
7. Deliver per the output contract.

## The gate

Run each audit separately, in order, against the finished text;
aspect-by-aspect checking catches far more than one pass. Write the counts
down ("dashes: 0"). An uncounted check is a skipped check, and the model
that wrote the draft is auditing it, so "looks clean" proves nothing.

Edit budget: every edit names the check that failed. "Cut this closer
because audit 0 flagged a stated lesson" is an edit; "this sentence
flows better rearranged" is not, and it gets reverted. On a clean pass
the budget is zero; a warning can name an edit, a whim cannot.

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
house style, invisible characters, homoglyphs, zero-width spaces, leftover
chat markup, utm links. The meter catches only some of these; audit the
rest by hand. When a hit is quoted material, a work title, tagline, slogan,
a genuine sign-off ("let me know"), or listed in `references/lexicon.md`'s
do-not-fix section, keep it and record it under report-only.

*Density-judged (fix clusters, keep lone intended hits):* dashes (meter
warns up to two in a short text, hard-fails above; hold to one per 300
words or the sample's rate), semicolons outside lists and formal registers,
bold-label bullets, emoji
decoration, title-case headings, parenthetical fact chains, and lexicon
hits from `references/lexicon.md` (a cluster is five or more per 300
words, or three in one passage). If the source model is known, `shape_stats.py
--model <claude|gpt|gemini>` adds its tell list as warnings. Check
displacement too: stripping dashes must not fill the text with semicolons.

*Report-only:* anything you judged and kept on purpose. Say so in one
line after the text.

On reshapes you actually re-derived, run the anti-paraphrase check:
`scripts/overlap.py SOURCE REWRITE`. If 50% or more of the rewrite's 6-word
runs come from the source, you light-edited — re-derive the structure
instead of swapping words. Skip it on a no-touch output or a few targeted
edits: sharing the source's words is the point there.

*Code boundaries.* `shape_stats.py` skips fenced and inline code. When code
is not fenced (plain-text or Google Docs exports), it also skips lines a
conservative heuristic reads as code: JS/TS statements, JSX tag lines,
HTML entities in markup, `=>`/`===`/`!==`, balanced-brace code; `--fences-only`
turns that off. It errs toward prose but is not a parser: check excluded
lines on mixed documents and record any prose misread as code under
report-only. To override, wrap prose in `<!-- prose:start -->` and
`<!-- prose:end -->`; when any marker exists, only lines inside count.

#### 2. Shape

Check the counts against the shape section, at the register
the text is in.

#### 3. Register coherence

Within any paragraph, the register must hold. A piece may shift register
between sections when its genre does (a README can be crisp in the install
section, warmer in its intro); it never drifts mid-paragraph.

#### 4. Fidelity

Every S claim present and unchanged in meaning. No G
claims added. Code, commands, URLs, tables, citations byte-identical.
Length inside the bounds.

#### 5. Fresh-context check

Read only the finished output. Open the file again or paste it into a
scratch buffer; do not reread the source or your notes. As a stranger,
answer four questions in writing: would you call this machine-made, and
why; what lesson does it state; what would you cut; is any sentence stiff,
jumpy, or stranded? A clean re-read is the whole test. Do not assume
subagents are available and do not wait for one; if your answers repeat
the draft's own framing, you read memory rather than the page: go again cold.

#### 6. Voice

If a voice card exists, check the output against it: counted
punctuation rates, opener patterns, pet phrases at roughly the card's rate.
Then read the text once at speaking speed. Anything you wouldn't say to a
colleague gets rewritten, not patched.

Then stop. Two fix cycles maximum. Past that, edits trade texture for
polish and the text slides back toward the register you removed. If it
still fails at that point, redraft per Procedure B step 3 instead of patching.

One last look before delivering, for machine artifacts: invisible
characters, zero-width spaces, homoglyphs, stray markup, tracking links.
This layer has near-zero false positives: scan it mechanically.
`scripts/scrub.py FILE` lists fixes and `--write` applies them (skip it
when curly quotes are house style); fenced and inline code stay untouched.

## Output contract

Return the text only: no preamble, changelog, offers, or mention that this
skill ran. Material findings go in one note, three optional parts:

1. gaps: "No source for: X" — specifics the text needed but nobody supplied
2. removals: "Unsupported claims removed: Y" — G-class cuts only (adjectives,
   slogans, content-free claims; checkable claims inside hype sentences
   are S and stay), itemized
3. report-only: "Kept on purpose: Z" — hits judged and kept (dash in a
   sample's style, a corrective contrast, quoted material)

In file deliverables wrap the note in HTML comments so it never renders;
in chat, one plain paragraph after the text. If the user asks how it was
changed, answer in conversation afterward.

## Files

Open a reference only when its condition comes up:

| When | Open |
|---|---|
| You need tell patterns, measured word rates, or the do-not-fix list | `references/lexicon.md` |
| The user supplied a writing sample, or you need a voice preset | `references/voice.md` |
| You need register guidance for the text's genre | `references/genres.md` |
| A detector score is cited or disputed, or you are deciding whether chasing one is worth it | `references/detectors.md` |
| You need shape counts, the gate's numbers, the QA score, or per-model tell warnings (`--model claude|gpt|gemini`) | `scripts/shape_stats.py` |
| You are working on a series of documents and need the cross-document lexicon cluster check | `scripts/shape_stats.py --dir DIR` |
| You need an anti-paraphrase check on a reshape (share of the rewrite's 6-word runs that come from the source) | `scripts/overlap.py` |
| You need a mechanized source-vs-rewrite claim check (optional `--academic` for hedge/citation audit, `--claims` for the claim-class audit) | `scripts/facts_diff.py` |
| You need deterministic character cleanup (curly quotes, invisible characters, tracking links) | `scripts/scrub.py` |

Series work: for a set of documents, run `shape_stats.py --dir DIR` for
cross-document repetition (a phrase that passes per file can still land in
a quarter of the files), and vary openings, anchors, and paragraph arcs.

## Honest limits

English only, for now. It works on anything you own or have the rights to:
docs, READMEs, emails, blogs, academic papers, fiction, marketing, anything
prose. It won't fabricate facts to sound specific, and makes no promises
about detector scores, which change monthly. Fiction and poetry follow the
same method with different targets: a voice card does the heavy lifting,
structure bends to the story, and the gate drops the dialogue residue scan.
Academic rewriting keeps claims intact in meaning, hedges in strength, and
citations byte-identical; it treats the paper's own hedging as load-bearing,
not weakness to scrub.
