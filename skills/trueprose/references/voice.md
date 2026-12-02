# Voice: cloning a writing style

Contents: extraction procedure · voice card template · presets · drift
check · learning the card from edits · limits.

A voice card is a short, checkable description of how a specific person writes,
extracted from samples they actually wrote. With a card, drafting and reshaping
match the person instead of this skill's defaults. Without one, use a preset.

Consent rule: build cards only for writing the user owns or is authorized to
match. A card captures style, not identity; it is never used to fake a real
person's authorship of content they didn't write.

## Extraction procedure

Read 1–3 samples (500+ words total works best; more is better). For each
dimension, write what you observe with counts, not impressions:

1. **Sentence shape.** Typical length band and spread (write the word-counts of
   15 consecutive sentences). Fragment habit? Run-on habit? Longest typical
   sentence?
2. **Vocabulary register.** Concrete/plain vs abstract/latinate. Domain jargon
   used casually or explained? Contractions? "Thing/stuff" or precise nouns?
3. **Punctuation fingerprint.** Dash rate (per 300 words), semicolons, colons,
   parentheses, ellipses, exclamation marks, comma-splice tolerance. Count,
   don't guess.
4. **Paragraph behavior.** Usual length, one-idea or multi-idea, how paragraphs
   open (subject, time marker, conjunction, scene).
5. **Openings and endings.** Does the writer start mid-thought, with context,
   with a number, with a story? How do pieces end: abruptly, on a plan, on a
   joke, on a summary?
6. **Pet phrases and tics.** Recurring openers, fillers ("honestly",
   "basically", "look"), intensifiers, habitual asides, signature jokes,
   abbreviation habits, em-dash tolerance, ALL-CAPS emphasis, emoji in prose.
7. **Stance and temperature.** How opinionated? How certain? Self-correcting
   mid-text? Irony/sarcasm markers? Anger/enthusiasm expression?
8. **Structure appetite.** Headings and lists: used freely, sparingly, never?
   Bold emphasis? Links inline or stacked?

Distill into 5-10 specific, testable statements. Weak: "casual, friendly."
Strong: "contractions always; fragments in conclusions; never opens with a
thesis; dashes 1-2 per 300 words; ends sections on a concrete next step."

Measure what you can, not just what you notice: count contraction rate,
em-dash rate per 300 words, first/second/third-person sentence share,
average sentence length and its CV, paragraph-length spread. For each
card dimension record the target band and what overshoot looks like
("dashes 1-2/300w: zero dashes reads stiffer than this writer; five reads
affected"). Where the sample shows a habit the writer never does ("never
opens with a thesis", "never uses semicolons"), record it as a negative
constraint; those are as distinctive as the positive ones.

## Voice card template

```
# Voice: <name>  (from N samples, total ~W words)
Sentence: band A–B words, spread low/high; fragments in <where>; max run-on style
Vocabulary: <plain/technical/mixed>; jargon <casual/explained>; contractions <always/never>
Punctuation: dashes ~N/300w; semicolons ~never/sometimes; parens <rate>; ellipses <habit>
Paragraphs: <length>; open with <pattern>
Openers: <pattern>; Endings: <pattern>
Tics: <list, with rates>
Stance: <opinionated/measured>; certainty <high/mixed>; humor <dry/playful/none>
Structure: headings <freely/sparingly/never>; lists <when/how>; bold <habit>
Overrides: <sample habits that conflict with this skill's defaults; the sample wins>
```

The `Overrides` line is mandatory: where the sample contradicts this skill's
defaults (the writer uses dashes freely, loves semicolons, writes in Title
Case), the sample's rate wins and the Gate scans against the card's rate, not
against zero. When a sample habit collides with a rule this skill treats as
zero-tolerance (chat residue, fabricated specifics), never resolve it
silently: name the collision, ask once, and record the answer in the card as
a ruling.

## Presets

When there is no sample, pick the preset nearest the job and adjust freely:

- **engineer.** Plain, direct, technically concrete; short sentences for
  definitive claims; tradeoffs stated bluntly; real tool names and numbers;
  contractions; humor dry and rare.
- **senior-dev-terse.** Fragments welcome; code-adjacent vocabulary; no
  throat-clearing; assumptions stated once and trusted; reads like good commit
  discussion.
- **friendly-blogger.** First person, contractions, asides in parentheses,
  scene-first openings, one deliberate digression, ends on a small concrete
  note; humor allowed.
- **docs-author.** Neutral, plain-language, present tense, second person for
  instructions ("run `uv sync`"), no marketing adjectives, structure functional
  only; the one register where texture is minimal and that is correct.
- **academic-adjacent.** Measured hedging where genuinely uncertain, nominal
  phrasing moderate (not inflated), citations named, no contractions, longer
  sentences permitted but still varied; never sales register.
- **ops-memo.** The ask in sentence one; numbers and deadlines explicit;
  short paragraphs; options stated with a recommendation, not a menu.

## Drift check

After drafting with a card, verify the output against the card line by line:
punctuation rates from counts, opener pattern from the first paragraph of each
section, tic presence at roughly the card's rate (present at exactly zero rate
is as wrong as doubled rate). The output should be indistinguishable in style
from a real sample by the same author; that is the acceptance test, and a
second reader who knows the author's work is the best judge.

One trap to avoid: transplant habits, not structures. Copying the sample's
signature sentence construction nearly verbatim ("X is still Y, Y is
complicated, and I do not know a lot about Z") reads as a lift to anyone who
knows the original post. Use the card's rates and vocabulary; build your own
sentences underneath them.

In long sessions, drift is the enemy: re-read the card every few turns and
re-check the counts, because voice converges back toward the model default
as context fills. If you are producing several documents in one session,
also vary them against each other: same opening move, same paragraph arc,
or the same exclamation habit across pieces is a set-level fingerprint no
single-document check will catch.

## Learning the card from edits

If no samples exist but the user has been editing this assistant's drafts over
a session or repo history, the diffs are samples: extract the card from what
the user *changed* (what they cut, what they rewrote, which words they swap)
rather than from what they left alone. Two or three rounds of edits usually
yield a usable draft card; mark it as low-confidence and keep collecting.

## Limits

Cards describe observable habits, not thought. They cannot transfer judgment,
expertise, or memory; specifics still come only from the fact gate. A card
built from one short email will be thin; say so, and ask for more samples
rather than overfitting to quirks.
