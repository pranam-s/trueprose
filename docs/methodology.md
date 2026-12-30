# How trueprose works

## The one-sentence theory

AI text reads as AI because of three stacked layers: the chat-trained
"helpful assistant" register, statistically uniform shape, and surface
stock phrases, and nearly every existing tool fights only the third
layer, which is the shallowest.

## Design decisions and why

**Positive principles for drafting, deny-lists only for scanning.**
Instructing a model with negative examples ("don't use em dashes") does
nothing at draft time and even primes the banned pattern; describing what
good human writing *is* measurably beats ban lists. But a literal
countable scan after drafting catches things feel cannot. So the method
drafts from principles and gates with the lexicon.

**Re-derivation, not editing.** Single-pass word-level rewriting is the
one intervention proven to make detection worse. The skill closes the
input, extracts what each section says, and writes those sections again
as if telling a colleague. Treat your own prior output as foreign text,
or the rewrite silently keeps its rhythm.

**Mandatory two-cycle gate.** A single pass leaves 2-4 residual
rhetorical patterns; one audit loop gets it to 0-1. But loops past two
trade texture for polish and create the "second-draft humanizer voice", a
register of its own that both readers and detectors recognize. Two
cycles, then stop.

**Floors and ceilings.** Uniform rhythm is a machine tell; so is uniform
*variety*. Fragment-staccato everywhere, and shrinking texts to half
their length, are the same failure in disguise: a rewrite register of
its own. The skill enforces minimum spread *and* maximum fragmentation,
plus a shrinkage flag.

**The fact gate.** Humanizing tools routinely launder invented claims
and shrink texts by a third. Trueprose enumerates every checkable claim
before drafting, marks each (source-backed / general knowledge /
unsupported), and reconciles after. This is what separates naturalizing expression
from laundering content, and real anchors are also the documented blind
spot of modern detectors.

**Voice as a card, not a vibe.** Style matching works when it is
checkable: counted punctuation rates, sentence-length bands, opener
patterns. A card procedure makes any sample usable; presets cover the
no-sample case; the sample always wins over defaults.

**Chunking long documents.** Long single-pass rewrites revert mid-text,
leaving the back half in its original register. Chunked processing with
sliding context is the fix.

**Tiering.** Text that measures clean gets left alone. Rewriting clean
prose is how humanizing tools earn "reads worse than the original"
reviews; the benchmark record on clean inputs belongs to the tool that
changed the fewest words.

**A deterministic scrub for the character layer.** `scripts/scrub.py`
fixes what is corruption rather than style: zero-width and bidi
characters, variation selectors, non-breaking spaces, curly quotes, a BOM,
and tracking parameters on links. Fenced and inline code are preserved
verbatim, and dashes are untouched because dash use is a writing choice.

**Meter calibration.** The shape bands were fitted and validated on external human corpora (public
research datasets plus a provenance-stamped calibration set), not on
intuition; the repository's evaluation docs carry the measured
false-positive rates and the known gaps, and `references/detectors.md`
carries the signal map. The meter also prints a 0-100 composite: 100
minus 15 per hard failure and 3 per warning, floored at 0 and capped at 90
when shape checks are skipped. It summarizes the counts for dashboards;
PASS/FAIL stays the verdict, and the number is a QA indicator, not a
detector.

**Report-only and per-model signals.** `shape_stats.py` prints longest
sentence, sentence-length skew, and an optional `--target-words N` ratio in
a separate report block. Report items never enter warnings, the score, or
the strict exit code; a target deviation over 25% is flagged there as a
note, not a gate. When the source model is known, `--model claude|gpt|gemini`
scans that family's dated tell snapshot, warns at two or more hits per 300
words, and keeps the result separate from the style lexicon and from hard
failures.

## A note on self-measurement

Running `scripts/shape_stats.py` on this repository's own docs will flag
SKILL.md and `references/lexicon.md` for dashes, residue, and lexicon
hits: expected and correct. Both are specimen documents about tells, so
they quote banned phrases as scan-list examples; the meter cannot tell a
quoted tell from a live one. The meter grades deliverables. README and
the other reference files pass.

## Scope

Everything prose-shaped is in scope: docs, READMEs, emails, blogs, release
notes, commit messages, academic papers, essays, fiction, marketing.
Register adapts; the method does not moralize. Three things it genuinely
does not do: invent facts to sound specific (plausible framing only, real
anchors only from the source), guarantee detector scores (nobody can; the
scores swing monthly), and grade fiction by prose rules (fiction gets
voice cards and relaxed shape targets, because rhythm breaks are devices
there, not tells).
