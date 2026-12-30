# Evaluation

Results below are from the December 2026 evaluations. Protocol first, so
anyone can reproduce it.

## External fact-audit (December 2026)

We ran a published fact checker, `zwang-devv/humanizer-fact-audit` (commit
`b92fc42`), on our own rewrite pairs. It extracts numbers and dates, person
and organization names, and quoted spans of three or more words from the
source, then reports how many survive in the rewrite.

| Pair set | Units | Kept | Altered |
|---|---|---|---|
| Six corpus pairs (source vs final-build rewrites) | 23 | 23 | 0 |
| Sealed set, trueprose arm (8 fresh drafts) | 96 | 96 | 0 |
| Sealed set, plain-prompt arm | 96 | 95 | 1 |

The checker measures retention only; it cannot see added or invented claims,
which the corpus fidelity audits cover. Environment, commands, sealed pairs,
and raw results ship in `tests/fact-audit/`.

## Why blind judging is primary

Three reasons, in descending importance: (1) the deliverable's goal is a human
reader who cannot tell, so a human judge is the direct test; (2) expert
human majorities measurably outperform commercial detectors (1/300
misclassification, ACL 2025); (3) detector scores swing month to month and
vendor benchmarks are self-crowning. Free detectors are used as a secondary
signal only, reported with that caveat.

## Protocol

1. **Drafts.** Six AI-typical drafts across genres (README, cold email,
   release notes, blog intro, docs page, project update), generated fresh,
   each with a claim inventory (the fact gate's S/K/G list) recorded before
   rewriting.
2. **Conditions.** The same drafts go to fresh agents with no shared context:
   - **C0 baseline**: "rewrite this so it sounds human" (no skill)
   - **C1 seed**: the blader/humanizer skill, alone
   - **C2 trueprose**: this skill, alone
3. **Blind judges.** Independent fresh agents see de-identified pairs and rank
   which reads as human-written; a separate agent audits claim fidelity
   against each draft's recorded inventory (any lost or invented claim = a
   fidelity failure, regardless of style).
4. **Measurement.** `scripts/shape_stats.py` on every condition's output
   (shape floors/ceilings, lexicon hits). Judges' rankings, fidelity audit,
   and meter results are reported per genre.
5. **Secondary (best-effort).** Outputs run through freely accessible
   detectors with no login; scores reported as a noisy snapshot.
6. **Self-test.** The skill applied by its own author-model to one draft,
   reported separately (author cannot be blind to their own skill).

## Acceptance bar for release

- C2 beats C0 and C1 in blind ranking on a majority of drafts
- Zero fidelity failures in C2 (no lost/invented claims; facts_diff clean
  or every reported line explained)
- C2 meter: shape floors pass, no overshoot flags, lexicon hits trending to
  zero across cycles
- Residual tells found by judges on C2 <= C1 on every draft
- False-positive regression: the meter stays clean on verifiably human
  texts (calibration corpus; the provenance list and measured
  statistics ship in tests/samples/SOURCES.md and meter-results — the
  sample texts themselves are third-party and stay out of the repo).

**External dataset validation (December 2026, tests/bench/):** Human
texts from research corpora the meter never saw: 32 M4 human (reddit,
Wikipedia, arXiv), 14 Beemo expert-edited entries in the shipped JSON (toloka/beemo,
arXiv:2411.04032; a 15th phantom manifest record was removed),
3 live arXiv abstracts+intros run separately (not in the shipped JSON),
plus 20 M4 GPT-3.5 AI texts. After two
evidence-based fixes (digit-adjacent en dashes are joins, not rhetoric;
uniformity hard-failures require the compound flat-spread + low-CV
signature), the false-positive rate on shipped human text is 4/46
entries (8.7%): one is a dash-budget failure (Wikipedia) and three are
low-CV uniform short-form entries (one M4 Reddit, two Beemo); a
separate run over three live arXiv texts produced zero failures. AI flag rate on this corpus: 2/20; the honest conclusion,
matching the StoryScope finding, is that surface statistics alone do not
separate modern AI prose; the meter is a QA gate for deliverables, not a
detector. The separating statistic in our data is sentence-length CV
(AI median 0.265 vs human 0.44); it stays a warning rather than a hard
rule because enough human texts sit below the AI median that failing
them would be worse than missing machines. Per-file results ship in
tests/bench/meter-results.json (repo-relative IDs; the datasets are
public research corpora named above, fetched from their public sources;
the 3 live arXiv texts from the validation run are not in the shipped JSON).

## Results: December 2026 blind wave

Corpus: six AI-typical drafts (README, cold email, release notes, blog
intro, docs page, Slack update), each with a recorded claim inventory.
Rewriters were fresh agents with no shared context: C0 baseline ("rewrite
this so it sounds human"), C1 the seed humanizer skill, C2 trueprose.
Outputs were anonymized (A/B/C, rotated per draft) before judging; judges
had no access to the mapping or to each other.

**Blind ranking (3 judges, 18 first-place votes; wave 2, earlier build):**

| Condition | 1st places | Notes |
|---|---|---|
| C2 trueprose | **14 / 18** | ballot recount over the shipped judge files |
| C1 seed humanizer | 3 / 18 | strongest on convention-heavy reference texts |
| C0 baseline | 1 / 18 | reads as "the original, washed" |

Judge commentary on C2's residual failures: about one retained source
stock phrase per draft ("I've been following MergeStack's growth");
fixed in the release by extending re-derivation to the source's own stock
phrases. No candidate degraded below its original anywhere; C0 came
closest ("did you actually rewrite this?").

**Meter (false-positive regression + treatment):** the meter passes the 14 calibration samples on the fixed build
(maintainer-reported; per-sample record withheld, historical table in
`tests/samples/meter-results.md`). On the corpus: C2 passes 6/6 (four with
judgment warnings), C0 passes 4/6, C1 3/6, matching the published finding
that surface-only humanizers leave or worsen statistical shape.

**Fidelity (claim audit against recorded inventories):** 14/18 clean
across the three scored conditions (C0 5/6, C1 5/6, C2 4/6); these Wave-2
figures are maintainer-reported (hand-checked against
`tests/corpus/claims.md`; no separate Wave-2 audit report ships). C2's two
failures are minor (an invented "for a while"; a team/I attribution shift),
both now covered by explicit gate guidance added in the release. Every
figure stayed attached to its noun across the scored files; no negation
flips except one C0 hedge violation
("could save up to 15 hours" → "teams save up to 15 hours", asserted as
fact). Voice mode (C2V) had the weakest claim adherence on fresh writes,
which is why Procedure A now reconciles user-supplied facts like source
claims.

**Voice transfer (separate judge, sample-based mode):** C2V outputs
rated 4/5 same-author plausibility against 2/5 for the same sources
rewritten without the sample. Misses: a near-verbatim lift of the
sample's signature sentence structure (fixed by the transplant warning
in the release) and ~80% tic strength.

**Detectors (secondary signal, free tier only):** Sapling on the README
draft: raw 95.6% AI → C0 95.2% → C1 91.4% → C2 92.5%. Two honest
readings: short texts (~120-150 words) sit in the noisy regime for
statistical detectors, and single-detector scores on humanized text
agree across vendors ~8% of the time in the literature. The
human-judged ranking and the detector ranking disagree (J1/J2 prefer C2
over C1 while Sapling scores C1 lower), which is the documented
decoupling of detector scores from quality, which is why the acceptance bar
is human-judged. QuillBot detector/paraphraser/humanizer, ZeroGPT, and
Pangram were attempted and are login/gated for anonymous use.

**Acceptance bar (Wave-2 earlier build; see Wave 5 for the release build):**
human-ranking majority: met (14/18 in Wave 2). Meter floors: met.
FP regression: met on the calibration corpus. Fidelity: partially met:
C2's two minor failures exceed the zero-failure bar; guidance fixed in
the release build. Residual tells ≤ C1: met on judges'
counts.

## Where the failures clustered (all conditions)

The judges independently named three failure modes, which we consider
the real state of the art as of December 2026: **filler humanization**
(sprinkling "basically/honestly" and folksy openers), **structural
conservatism** (rewording sentences while keeping the source's skeleton,
so stock phrases and tidy arcs survive), and **uniform competence**
(even paragraph weighting, the antithesis reflex). The convincing
rewrites, across conditions, all added concrete, lived-in specifics
the source lacked. Trueprose's edge is structural re-derivation and the
fact gate, which is precisely what kills the second and enables the
third without inventing facts.

## Final fidelity verification (wave 4)

After the blind wave, two fidelity failure classes the audit found
(invented mechanism links between true claims; hedge strengthening) were
named in the gate, and the full corpus was re-run by a fresh writer with
the final skill, then audited independently: **6/6 clean, zero
failures**: no lost claims, no invented links, no hedge flips, all
figures attached, end notes honest. `facts_diff` reported 28 lines
across six pairs; hand-judgment found zero true positives (headings,
reflow, tokenization). Bar met.

## Wave 5: final build, blind ranking (December 2026)

The release version re-ranked against the same fixed reference
conditions (seed humanizer, no-skill baseline) by three fresh blind
judges, fresh anonymization:

| Draft | J1 | J2 | J3 |
|---|---|---|---|
| 1 README | baseline | baseline | seed |
| 2 email | trueprose | trueprose | seed |
| 3 release notes | baseline | baseline | seed |
| 4 blog | trueprose | seed | trueprose |
| 5 docs | seed | trueprose | trueprose |
| 6 Slack | trueprose | trueprose | trueprose |

**Firsts: trueprose 9/18, seed 5/18, baseline 4/18.** No candidate
degraded below its original in any ballot. Two of the three judges (J1,
J2) flagged the seed's factual mutations: an invented "generates
migrations from the diff" mechanism in draft 1, and a hardened hedge in
draft 2 ("could potentially save" → "save up to 15 hours"); J3, who
ranked the seed first on draft 1, did not flag either. These are the
exact classes this release's gate was rebuilt to prevent, verified clean
in the wave-4 fidelity audit.

Known residual weakness: draft-1's rewrite compresses with one
doubled-clause tell, flagged by all three judges. Judge variance is ±1 per
ballot (the byte-identical story scored 3, 4, and 5 across judge
instances in the benchmark replication, identical content, different
judge draws).

## Wave 6 and Wave 7: improvement loop on the weak drafts

The three drafts trueprose lost (README, release notes, docs) were
re-run after targeted gate fixes (anti-thinning rule; redundant-
restatement tell added to the lexicon; formal-register sharpening).
Wave 6, with a fresh writer and three fresh blind judges: trueprose took
the README on every ballot and the release notes on two of three, for
**5/9 firsts across the three** (README 3, release notes 2, docs 0), with
one real defect (end notes written as plain text instead of HTML comments;
fixed mechanically and the output contract updated).

Wave 7 re-ranked the post-fix build with two further gate refinements
(connector licensing for folded sentences; hedge-modal preservation):
**seed 6/9 firsts, trueprose 2/9, baseline 1/9.** The decisive finding:
on fact-thin sources the seed skill invents confident, domain-plausible
detail — an unclaimed "generates migrations from the diff" mechanism —
and it still reads well: one judge called the seed's rewrite "like a dev
writing a README fast," and another who explicitly flagged the invented
capability as a fact risk still ranked it first, "like an engineer with
20 minutes before standup." Model judges reward confident specificity
even when it is fabricated. This skill's fact gate forbids that by
design, so on thin sources its output is accurate but sparser. Two
trueprose artifacts were real and fixed: an awkward hedge rewording
("can eat serious productivity") and a title-case scanner false positive
across newlines.

## Why 9 and not 14 (final build vs the earlier iteration)

The earlier build won 14/18 by rewriting aggressively. The final build
added constraints that cost ranking points, plus one genuine weakness the
judges exposed:

1. **Over-stripping.** The strict fact gate removes all puffery-class
   material, and on two drafts that removed so much that what remained
   read thin (whitespace-split word counts: draft-1's body is 45 words
   against 163 in the source, 28%; draft-3's is 58 against 189, 31%; with
   the end notes, 50% and 60%). Two judges
   ranked the *baseline's* richer (if sloppier) versions above ours on
   those drafts. Cutting puffery is correct; leaving a stub behind is
   not. Fix applied: when heavy cutting leaves a section stub-like, the
   remaining claims get rebuilt into fuller flowing sentences instead.
2. **A tell our lexicon lacked: redundant restatement.** "It diffs your
   schemas and shows you the differences between environments" says the
   same thing twice in one clause — flagged by all three judges. Now in
   the lexicon.
3. **Judge-pool variance.** Ballots move ±1 between judge draws: the
   byte-identical story scored 3, 4, and 5 across three judge instances,
   and the baseline took first on two drafts from one judge while
   scoring zero firsts on those drafts elsewhere. The 14/18 vs 9/18 gap
   is larger than pure noise, but noise is a real part of it.
4. **Conservative edit budget.** Named-edit discipline means fewer bold
   transformations, and on saturated-slop inputs judges reward visible
   transformation. We keep the discipline: boldness that breaks claims
   is the failure mode this skill exists to prevent.

Docs page (draft-5) split: the seed skill took one ballot and trueprose
took two. The seed's plain, number-first handling of formal reference
prose beat our fuller treatment on that ballot. That register difference is now sharpened in
`references/genres.md`.

## Awesome-list benchmark protocol (self-run, December 2026)

We replicated the awesome-humanizer-skills maintainers' end-to-end test
exactly: their verbatim runner prompt (no-questions sandbox), their two
English test texts (an AI-register agent-security post with a
lesson-stating closer; a 600-word ghost story with a tidy ending), their
mechanical scorer (25-tell list, em-dash counts, fixed fact regexes), and
their judge rubric (six StoryScope structure booleans on original and
rewrite, layer, meaning_kept, reads_human 1-5), judged by fresh
JSON-only agents. Source: the harness at
github.com/zhuyansen/agent-skills-hub (ops/slop-runs), maintained by the
awesome-humanizer-skills list (github.com/zhuyansen/awesome-humanizer-skills).
The Chinese post is skipped honestly: the skill is English-only, and the
maintainers' own convention permits language skips.

| Measure | post_en | story_en | Benchmark context |
|---|---|---|---|
| AI tells (25-word list) | 1 → **0** | 0 → 0 | 12/15 tested skills cleared dashes |
| Em dashes | 6 → **0** | 2 → 2 (within budget) | |
| Facts | **3/3** | **6/6** | no tested tool ever lost a fact |
| reads_human | **4/5** | **3/5** | ≥4.0 = podium (5 of 36 skills); 3.5 = top tier (11/36) |
| Structure flags flipped | 0 | 0 | **0 of 36 tested skills** flipped any |

The structure-flag result is the finding of record. Flipping
`stated_theme` on the post requires deleting the author's thesis close;
flipping `tidy_ending` on the story requires re-plotting the resolution.
Both change what the text asserts, which our fact gate forbids by
default. The maintainers' rubric permits plot changes for fiction, so
trueprose ships an explicit opt-in (genres.md, "Fiction: structural
de-AI mode"): when the user releases the arc, re-plotting is in scope.
With defaults held, this skill's honest position on their leaderboard is
podium-tier reads_human with zero structure flips and perfect fact
preservation, the same tier as the record-holder on their primary
column, without ever touching a fact. Full run artifacts:
tests/selfeval/ (inputs, three runs, mirrored scorer; judge verdict
files are withheld - see Reproducing).

## Reproducing

Any harness that installs the skill can run the protocol: generate or reuse
drafts, run each condition with a fresh agent, double-blind the pairs, and
score with the meter and facts_diff. Report faithfully, including
unfavorable results. The shipped artifacts of this wave (drafts, condition rewrites, judge
reports, and the c3/c4 fidelity audits) are in the repository under
`tests/` for independent verification. Withheld: the anonymized Wave-2 and
W5-W7 letter sets and mapping keys (the Wave 2 candidates ship as `c0/`,
`c1/`, `c2/`; the Wave 5 candidates as `c0/`, `c1/`, `c4/`; W6/W7 rewrites
are withheld), selfeval judge verdict files, and the calibration sample
texts (third-party). Wave 5 first-place
totals above were recounted from the shipped ballots against the shipped
Wave 5 candidate texts; W6/W7 totals are maintainer-reported.
