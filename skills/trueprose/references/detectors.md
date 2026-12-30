# How AI text detectors work, and what that means for writing

Contents: signal families · what prompt-level rewriting can and cannot move ·
what moves scores · known-weak and snake-oil practices · watermarks ·
detector scores in the real world · honest limits.

Background for the Gate and for interpreting any detector score. Written
December 2026; detector vendors retrain continuously, so treat specifics as a
snapshot; vendor documentation moves under it monthly.

## Signal families

1. **Perplexity / burstiness (statistical).** Machine text picks
   high-probability words in rhythmically uniform sentences. GPTZero's founding
   layer (retired for learned models in 2023, still the mental model), now
   superseded by document-embedding classifiers (GPTZero 5.0's 3-class
   AI/mixed/human).
2. **Discourse structure.** The newest and most durable signal family: lesson-
   stating, tidy arcs, unbroken causal chains, theme restatement. StoryScope
   (Russell et al. 2026) classified 61,608 short stories from five models and humans
   using structure alone at 93.2% F1, and professional span-level rewriting
   (a surface humanizer) moved detection just 1.6 points. This is why
   register-and-structure rewrites beat word-level tools on style.
3. **Trained classifiers.** RoBERTa/ELECTra-style models on human/AI corpora.
   Turnitin's AIW-2 scores sliding ~300-word windows with 1-sentence stride and
   flags a document only when >20% of sentences cross threshold (300-word
   minimum). Originality.ai trains its own language model from scratch (160GB
   pretrain) specifically to catch paraphrased input.
4. **Zero-shot geometry.** DetectGPT/Fast-DetectGPT measure probability
   curvature; Binoculars compares two models' cross-perplexity. It reports
   >90% detection at 0.01% FPR on raw model output (zero-shot, the strongest
   published single signal in that setting), but it is fragile to paraphrase
   and perturbation: in arXiv:2611.00359 it sat below chance on 2026-model
   drafts (AUROC 0.37-0.39) and reached only 0.65-0.69 on humanized text.
5. **Lexical fingerprints.** Frequency ratios of AI-marker phrases and
   vocabulary clusters (the "delve" class) against human/AI reference corpora.
6. **Watermarks.** Provider-embedded statistical biases in token choices.
   Deployed and vendor-confirmed: SynthID-Text (Gemini), Claude (Aug 2026),
   OpenAI (Oct 2026). Detectable only with the provider's key.
7. **Paraphrase-trained detectors.** Detectors fine-tuned on humanizer output;
   Originality's catch rate on paraphrased text is the reason word-level
   rewriting fails.

## What prompt-level rewriting can and cannot move

A prompt-only rewrite — an instruction-following chat model editing its own
or another model's text — changes how the text reads. It does not reliably
change how trained detectors classify it. The December 2026 evidence points
one way:

- **unbot** (https://github.com/aijacob/unbot): a launch post rewritten by an
  assistant until a 60-rule human-trait linter scored it 100/A still scored
  100% AI on ZeroGPT, as did lowercase, typo, synonym-swap, and chatty
  variants. Only a pre-RLHF base model moved the score, and only when every
  paragraph was reworded (15/16/41% human in three runs); keeping one or more
  paragraphs left it at 69-100%. One assistant-edited sentence in the
  base-model output re-flagged it.
- **slop-zero** (https://github.com/dante01yoon/slop-zero): rewriting fully
  AI-written English with local 4B-26B models moved pass rates from 5/39 to
  7/39, within chance; a larger model or direct targeting did not lower flags.
- **arXiv:2611.00359** ("Humanized but Still True?",
  https://arxiv.org/html/2611.00359): across 11 commercial humanizers,
  35-65% of eligible documents had at least one number, name, or quoted span
  altered. Humanizing raised Fast-DetectGPT and Binoculars AUROC from below
  chance to 0.65-0.69, while a general decision model still separated
  humanized text from the human originals at AUROC 0.864. Fact loss and
  evasion were not reliably correlated (Spearman rho = -0.46).
- **arXiv:2605.19516** ("Base Models Look Human To AI Detectors",
  https://arxiv.org/html/2605.19516): base (pre-RLHF) model rewrites scored
  96.7% / 98.8% human on GPTZero / Pangram where instruct-model rewrites
  scored 30.3% / 17.1%. The gap is the training tier, not the prompt.

What that means here: the method targets the human reader, and the fact gate
exists because commercial humanizers altered facts in 35-65% of documents.
Prompt-level rewriting is not a classifier bypass. A base-model or
fine-tuned tier is a different product, and even there the evidence is
partial and detector-dependent.

## What moves scores (what the evidence supports)

None of these is a guarantee, and no prompt-level edit removes a classifier
fingerprint on its own. They are the levers with published support, listed
with their scope.

- **Strip the assistant register.** It is what a human editor notices first,
  and the layer this skill fixes first. It changes how the text reads;
  trained classifiers may still flag an instruction-tuned rewrite (see
  above), so treat this as a style win, not a detector win.
- **Change the distribution, not the words.** Sentence restructuring, merging,
  splitting, reordering, re-deriving the prose. Paraphrase-style rewriting
  drops DetectGPT detection 70.3% → 4.6% (Krishna et al., DIPPER), while
  synonym-swap pipelines are caught at ~97% by paraphrase-trained detectors
  (RAID). Structural rewrite is the intervention with evidence behind it;
  word swaps are the detected one.
- **Iterate with evaluation.** Single-pass rewrites now measurably *increase*
  detection on strong detectors (Adversarial Paraphrasing, NeurIPS 2025:
  naive paraphrase hurts, detector-guided loops cut detection ~88%). The
  gate's two fix cycles are a text-quality control, not a detector-guided
  loop; external detector scoring, when available, is a separate measurement.
- **Raise genuine specificity.** Real anchors (numbers, names, versions) move
  the personal-specificity signal and are the main reason expert-edited text
  is the documented blind spot of modern detectors (Beemo benchmark).
- **Chunk long documents.** GhostCoT observed that long single-pass rewrites
  revert mid-text as the prompt's constraints fade, leaving the back half in
  its original register; chunked processing with sliding context keeps the
  whole document inside the human envelope. (Their "attention dilution" name
  for the mechanism is theirs; the reverting behavior is the reproducible
  part.)
- **Structural intervention over surface polish.** Structure alone detects AI
  text at 93.2% F1 (StoryScope), and professional line-level rewriting moved
  detection only 1.6 points. Lesson-stating, tidy arcs, and theme restatement
  are the durable fingerprints; removing them is the durable fix.
- **Context anchoring.** Replying with the asker's own framing included
  changed measured GPTZero outcomes from 100% flagged to ~1% in reported
  cases, and it costs no fidelity.

## Known-weak / snake-oil practices

- Homoglyph/Unicode tricks: defeated by Unicode normalization in some
  detectors while slipping past others (RAID measured Originality dropping
  85% → 9.3% detection on homoglyph text), which is exactly the problem:
  results depend on the victim detector's normalization pipeline, the tricks
  leave a visible tampering signal in the text, and they mangle search,
  copy-paste, and screen readers. Never.
- Banned-word lists alone: one signal among many; scrubbed text stays
  detectable on shape and register.
- One-shot paraphrase tools (the commercial humanizer tier): caught at 96.7%
  by paraphrase-trained scoring; measured 1.5–3.7% bypass rates for QuillBot
  and Grammarly humanizers on strict multi-detector panels (StealthGPT-Labs
  Nov 2026 setup); cheap-tier tools pass only lenient detectors while scoring
  0% on robust ones.
- Maximizing burstiness: overshoot is its own tell (rewrites hitting variance
  0.58 vs human 0.40 in that corpus flag as "humanizer voice").
  Bands are corpus-relative: our calibration corpus medians ~0.55, so
  read overshoot as "far outside the reference band", never as one
  absolute number. Ceilings matter as much as
  floors. Shortening everything ~30–50% is the same failure in disguise;
  the "second-draft humanizer" register.
- Detector-score chasing as a goal: catch rates swing wildly (one vendor moved
  53.8% → 11.4% → 89.8% on the same class of input within six months), and
  benchmarks published by humanizer vendors are self-crowning. Optimize for
  the reader; detector movement is not promised.

## Watermarks, specifically

Watermarks live in the provider's decoding, not the text's surface. A genuine
re-derivation by a different model (what Procedure B does) replaces the token
sequence entirely, which is why paraphrase-style attacks degrade watermark
detection; the research dispute is over how *quality-preserving* that erasure
is (origin traces survive naive editing in 100% of measured cases; the
"Sandcastles" result). Practical reading: rewriting your own or your vendor's
output through this skill changes the statistical channel the watermark lives
in, but quality-preserving, claim-faithful rewriting is exactly the hard part
the skill's fact gate and two-cycle limit exist to enforce.

## Detector scores in the real world

- **Polished human text is the false-positive class.** Detectors learn the
  boundary where fluent, uniform, carefully edited prose meets model output,
  so careful human writing sits closest to it. The documented false positives
  below — non-native essays, professional drafts — are not random noise; they
  are what the boundary punishes.
- False positives are structural, not edge cases: 61.3% average false-positive
  rate on non-native TOEFL essays across seven detectors (Stanford, 2023);
  9 of 30 detectors misclassified every human essay in a 2026 study; Turnitin
  measured 15% FPR in the Working Educators study's external sample, against
  Turnitin's claimed <1%; a student won a state-court case (Newby v.
  Adelphi, Jan 2026) after a 100% false accusation. Detectors agree on only
  ~8.3% of humanized outputs; mixed human/AI text is an unsolved regime.
- Consequence: never treat a detector score as proof of anything about a
  person. This skill reports scores, when asked, as the noisy signal they are.

## Honest limits

No prompt-side method guarantees a pass against any current or future
detector, and the 2026 evidence above says a prompt-only rewrite should not
be expected to move a trained classifier at all. The skill's promise is the
reader-facing one: text that survives careful human scrutiny, with every
claim intact. Nothing here is marketing for a bypass.
