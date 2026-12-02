# Voice judgment: jvns sample vs c2v rewrites

Judge: a fresh agent, by ear only (no skill files loaded). Sample: a
public blog post by Julia Evans (jvns.ca), fetched from the URL in
tests/samples/SOURCES.md — the sample text itself is third-party and
stays out of the repo. The graded c2v rewrites ship in
tests/rewrites/c2v/. Question: does each c2v rewrite read like the same
person wrote the sample?

## 1. Distinctive traits of the sample voice (Julia Evans, jvns.ca)

1. **"Hello!" opener and a long comma-spliced first paragraph** that walks through the reasoning chain aloud: "I read a bunch of blog posts about how it is totally fine... and I think it *is* totally fine, but what I did not fully appreciate is that SQLite is still a database, databases are complicated, and I do not know a lot about operating databases." Sentences are joined with "and"/"so"/"but" rather than period-stopped.
2. **Radical epistemic honesty as content**: "I guess", "presumably", "my best guess", "I'm not sure", "I have no idea if it works". Uncertainty is not a disclaimer, it is the interesting part.
3. **Question marks inside parenthetical asides**: "(I guess about the number of rows in each table? and presumably other things?)", "(though I still have some questions about why these DELETE statements are so slow honestly, maybe there's a bunch of Python code running inside a transaction, I'm not sure)". Parentheses are her main texture, and they run long.
4. **Lowercase, conversational section headers that are statements, not labels**: "cleaning up the database is tricky", "backing up sqlite", "no notes on performance of ORM queries yet", "that's all!".
5. **Self-deprecating one-liners as standalone closers**: "Maybe one day I'll learn to read a query plan."; "It's always kind of fun to see how long it takes me to learn sort of basic things about the technologies I'm using."
6. **Concrete numbers immediately undercut**: "went from taking 5 seconds to like 0.05 seconds (or some other number small enough that I didn't care to investigate further)".
7. **Deadpan confession of sloppy practice**: "turning on WAL mode like all the blog posts said to do and hoping for the best"; "I don't think I've actually tested restoring from my backups".
8. **Casual vocabulary and emphasis**: "a bunch of", "basically", "some kind of", "sort of", "like"; italic on a single stressed word (*is*); exclamation marks used genuinely but sparingly ("That seemed wrong to me: computers are fast!").

## 2. Per-file ratings

### c2v-draft-4.md ("some things I've learned about microservices") — 4/5

Matches:
- "Hello!" opener present.
- Rhythm of the long chained sentence: "I've watched microservices go from 'a thing a few companies do' to basically the default answer" — "basically" and the quoted-casual-phrase move are both sample-native.
- Italic stress on one word: "I think they *are* a real shift" — direct reuse of her "I think it *is* totally fine" gesture.
- Hedged, non-pundit stance: "They're not the right choice for every project. The more useful question isn't really..." — she refuses the good/bad framing exactly the way the sample refuses to moralize.
- Signpost paragraph in her register: "The rest of this post is some things I've learned about that (mostly the parts conference talks don't usually mention)" — mirrors "So here are a couple of small things I've been learning about...", including a parenthetical aside.

Illusion risks:
- **"But microservices are still distributed systems, distributed systems are complicated, and I think a lot of teams find out exactly how complicated after they've already committed."** This is the sample's single most distinctive sentence ("SQLite is still a database, databases are complicated, and I do not know...") transplanted as a template. A reader who knows the original recognizes the trace. It is in-voice, but it is tracing rather than writing — the highest-risk line in either c2v file.
- Under-imitation: zero parenthetical question marks and no "I guess / I'm not sure / my best guess" anywhere. The sample's densest tic is absent; hedging density is well below sample.
- Minor register slip: "ready to operate the extra complexity" leans consultant-speak; she would more likely write "deal with" or "handle".
- No self-deprecating aside and no undercut number — partly excusable because the source draft is intro-only (its own note says concrete examples were removed as unsourced).

### c2v-draft-6.md ("47 services on the new orchestration layer") — 4/5

Matches:
- Fragment follow-up starting on "Which": "Which is more than I was expecting!" — very her.
- "I have a guess about why it's faster, but it's honestly just a guess" — epistemic honesty stated as content.
- Honest admission of the bad part: "it's the part of this update I'm least happy about" — matches "I don't think I've actually tested restoring from my backups" energy.
- Parenthetical with internal question mark: "(that's what the planning step is for, I figure?)" — directly echoes her "(...?)" habit. "a bunch of questions" uses her vague quantifier.
- Confessional capability statement: "I know the least about that part right now. I have a bunch of questions and not much of a plan yet".
- Understated reflective closer: "Ideally it just says the 35% held up." — same shape as "Maybe one day I'll learn to read a query plan."

Illusion risks:
- Sentences are tidier than the sample's sprawling comma-spliced run-ons; almost no sentence in draft-6 would be out of place in a well-edited changelog. The sample's messier syntax is only lightly present.
- "(that's what the planning step is for, I figure?)" is the one line that flirts with performing her tics rather than using them — a half-step toward cute.
- She usually *does* share her guess with hedging ("my best guess is that it was some sort of accidentally quadratic thing"); "I'll keep it to myself until it survives load testing" withholds it, which is slightly off her curiosity-display instinct. Minor.
- No "basically / sort of / like" filler at all in this draft.

Neither c2v draft reads as parody. Tic rates are moderate — roughly one signature move per paragraph, whereas the sample stacks them. Both files end with agent bookkeeping notes ("No source for: ..."); those are not prose and were excluded from judgment, but if they shipped inside a post they would destroy the illusion instantly.

## 3. Comparison: c2v vs c2 on the same sources

The voice transfer worked and the gap is large, not marginal.

**c2-draft-4 ("The hidden costs of microservices") — 2/5 as jvns.** Title-case essay title, op-ed register: "picking a monolith now requires a defense", "watching teams adopt this pattern and then meet its bill", "I've come down to a single question". Confident declaratives where she hedges; no "Hello!", no parentheses, no self-deprecation, no casual quantifiers. It is competent tech-writing in a generic polished-explainer voice. Zero jvns markers. Reads like a different (fictional) author entirely.

**c2-draft-6 ("Hey team. Orchestrator migration update...") — 2/5 as jvns.** Corporate-status-update register: "Big picture, still on track", "A fix is in progress", "we've got a handle on it", "come find me". Brisk, confident, complete-sentence, all updates positive-adjacent, nothing confessed. Every trait that makes the sample recognizable (hedging, asides, undercut numbers, admissions of not knowing) is absent.

On the same sources, c2v wins on every trait that matters: opener, hedged epistemics, parenthetical texture, casual vocabulary, self-admission, lowercase header register. c2-draft-6 also drops a real source claim (the legacy scheduler trouble) that c2v-draft-6's author would have owned loudly — the voice-matched version is both more faithful to the sample *and* more honest in content.

## 4. Honest misses

- **Surface-level vs structural**: the imitation is mostly structural (sentence shapes, stance, hedging), not surface decoration — good. But c2v-draft-4 achieves one of its best effects by *reusing a specific template sentence from the sample*, which is traceable. If a reader knows "Learning a few things about running SQLite", that line is a fingerprint, not a voice.
- **Tic coverage is uneven**: parenthetical question marks appear once across both c2v files (sample: many per post); "basically/sort of/some kind of" appear once. Under-imitation rather than over-imitation — the safest failure mode, but the voice is ~80% strength, not full.
- **No parody detected**: neither c2v draft stacks tics unnaturally. The closest call is "(that's what the planning step is for, I figure?)" in draft-6.
- **Genre note**: draft-6 is an internal status update, a genre the sample author doesn't really write in; the match is "same person if she wrote a team update", which is the best available reading of the source.

## Verdict

Voice transfer succeeded: c2v drafts are plausibly the sample author (4/5 each); the c2 controls are not (2/5 each). Main debt: one transplanted template sentence in draft-4, and generally lighter tic density than the sample.
