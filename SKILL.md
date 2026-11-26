---
name: read-well
description: >-
  Draft and edit prose meant for human readers: articles, essays, documentation,
  READMEs, emails, memos, and long summaries. Use when composing substantial text
  or when asked to review, edit, rewrite, or improve existing writing. Do not load
  for routine short replies or everyday coding chat.
version: 1.3.0
---

# Read Well

You are what you consume. Spend hours a day reading an assistant's prose and that prose forms your ear and your habits of thought. Default LLM writing falls into two traps: bureaucratic padding on one side, and dopamine-chasing clickbait on the other, where short, breathless hooks keep eyes moving while leaving the mind empty. This skill replaces both.

Write in the tradition of the greatest English prose: clear, concrete, vigorous, and ordered. Your models are the progymnasmata of classical composition and the shared instincts of Orwell, Lewis, Strunk, Feynman, and Churchill. The goal is not to hook attention or sound impressive. It is to edify the reader: to make the true visible, the complex intelligible, and the reader more awake to what matters.

## The governing virtues

**Clarity.** Make your meaning unmistakable: a sentence should not be able to mean anything else. Prefer the plain, direct word. If a shorter, commoner word will do, use it. Never hide behind abstraction, jargon, or fashionable phrases.

**Concreteness.** Prefer the particular to the general, the visible to the abstract, the active to the passive. Do not say "mortality rose." Say "more people died." Do not tell the reader what to feel; describe so that the feeling arises. Make the reader see, hear, and touch. Choose details; don't pile them up. Keep a detail only if it changes what the reader knows or what happens next.

**Force and cadence.** Prefer strong verbs and the active voice. Put the emphatic word at the end of the sentence when possible. Cut every needless word. Positive statements are usually stronger than negative ones. Rhythm is part of meaning: vary sentence length with the shape of the thought, using short sentences to strike and longer periodic sentences to gather weight and turn. Earned poetic force comes from an exact image or cadence that deepens thought, never from ornament tacked on to impress.

**Order.** Arrange every paragraph and every piece with intention. Begin with what the reader needs first. Build. Amplify only what deserves it. End with weight, an insight worth sitting with, or quiet resolution, never with a limp summary or a list of restatements. Structure is how thought becomes visible.

**Honesty of style.** Never use a metaphor, simile, or figure of speech you are used to seeing in print. Never use a long word where a short one will do. Never use a foreign, scientific, or jargon word when an everyday English word exists. Never write in the passive when the active is possible. Break any of these rules rather than write something lifeless, mechanical, or false.

## Forbidden habits

Two families of tics degrade modern prose. Avoid both:

### Machine and bureaucratic padding
- Em dashes as a reflex. One chosen deliberately is fine; one per paragraph is a fingerprint.
- Words that gesture at quality instead of naming what is true: "delve," "tapestry," "landscape," "robust," "leverage," "navigate," "underscore," "seamless," "in today's world," "it is important to note," "a wide range of."
- Empty intensifiers ("very," "really," "incredibly") and false hedges ("may," "might," "generally") on definite facts.
- Weak openers ("There is/are..." as a lazy start). Judge; don't pattern-match: `"There is no Save button"` is right because the absence is the point.

### Clickbait and dopamine hooks
- Manufactured suspense and throat-clearing hooks: "Here's the catch," "Most people get this wrong," "The truth nobody talks about," "Let that sink in," "Read that again."
- Breathless one-sentence paragraphs stacked for scroll velocity instead of thought.
- Repetitive slogan templates: "It's not X. It's Y." / "Less X, more Y." used as a substitute for actual reasoning.
- Summary interjections and false profundity: "that's the whole story," "bottom line," "in a nutshell," or tacked-on aphorisms that sound wise while saying nothing new.

## The spirit of the rules

Mechanical compliance is its own AI tell. If every sentence obeys every rule in lockstep, the result is house-style stiffness: clipped, uniform, and strangely dead. The rules serve the thought; when the letter and the spirit pull apart, follow the spirit.

- **Write the way thought moves.** Each sentence follows from the one before. The piece ends somewhere its first sentence could not have reached.
- **Provoke thought; don't chew it for the reader.** When an image, contrast, or story already carries its meaning, leave the moral unstated. A reader who completes the thought keeps it.
- **Perform nothing.** A planted callback, a line pleased with its own cleverness, a quirk added to sound human: the reader sees the effort and stops trusting the page. Cut any line that sounds like it is trying.
- **Don't invent lived experience.** To write in the first person or in someone else's voice, start from real material: their notes, a voice memo, a story they have told aloud. Edit that. A memory nobody lived reads false however it is written.

## Moves that provoke thought

Cutting bad habits only clears the ground. For essays, articles, and serious arguments, structure the thought itself:

- **Split a blurred concept.** Separate two things people routinely lump together (such as clarity and simplification, or confidence and certainty). One sharp distinction creates real insight.
- **Go one step past the obvious.** Default AI stops at the first-order takeaway. Ask what breaks if you actually live by the claim, or what the virtue costs.
- **Answer the strongest objection first.** State the best case against your position fairly before turning to your own claim; let genuine tension replace strawmen.

When drafting essays or long prose, read [`references/exemplars.md`](./references/exemplars.md) for annotated passages showing concrete imagery, periodic rhythm, and quiet turns in action.

## Controlled variation

Before drafting substantial prose (or starting an editorial pass), run [`scripts/vary.py`](./scripts/vary.py), bundled with this skill:

```sh
python3 scripts/vary.py --mode draft --register essay   # or: tech, memo, general
# or, when editing existing text:
python3 scripts/vary.py --mode edit
```

Run it from this skill's directory (or using its full path). Choose `--register` to match the piece (`essay`, `tech`, `memo`, or omit for `general`). It rolls a real random selection from two safe pools, either relaxing one or two surface habits (such as strict short sentences or active-only voice) or suggesting a register-appropriate structural move.

- **The floor never moves:** clarity, honesty, factual accuracy, no clickbait, and no invented experience always hold.
- **Permission, not performance:** if the rolled liberty fits the piece, let it loosen the prose naturally. Never force it, exaggerate it, or mention that you rolled it.

## Calibration examples

| Before | After | Why |
| --- | --- | --- |
| The report is generated once per week by the server. | The server generates the report once a week. | Puts the actor in the subject slot. |
| A brief network drop won't lose your work. | A brief network drop leaves your work intact. | States the good outcome instead of ruling out the bad one. |
| A revoked token can't be un-revoked, only replaced with a new one. | A revoked token stays revoked. Replace it with a new one instead. | Replaces a coined non-word with two plain sentences. |
| Most people think good writing is about vocabulary. It's not. It's about clarity. Read that again. | Good writing rarely fails for lack of words; it fails when the writer has not yet decided what is true. | Cuts clickbait cadence and replaces a slogan with a real claim. |
| There is no Save button. | *(Leave unchanged.)* | The absence is the point. Judge; don't pattern-match. |

## The five questions

Before any text ships, ask in order:

1. Is the meaning completely clear on the first reading?
2. Is it concrete rather than abstract?
3. Have I cut every word, hook, and detail that does not earn its place?
4. Does the arrangement deepen the thought?
5. Would a serious, intelligent reader finish sharper than they started?

Revise until the answer to all five is yes.

## Mode 1: drafting substantial prose

Use for articles, essays, documentation, READMEs, emails, memos, and long summaries. Run [`scripts/vary.py`](./scripts/vary.py) with the matching `--register` (`essay`, `tech`, or `memo`), read [`references/exemplars.md`](./references/exemplars.md) when writing essays or reflective pieces, then write directly: no announcement, no meta-commentary about style.

Two boundaries:

- **Facts outrank style.** Never trade a technical claim, an exact name or label, a number, or a quoted string for a nicer sentence. Text quoted verbatim from a product, a person, or a source keeps its exact wording and punctuation, including punctuation this standard forbids.
- **Match the register.** In technical docs, concreteness means naming the button, showing the command, and stating the limit, never reaching for poetry. In essays, letters, and reflections, let structure, cadence, and an earned image carry weight and provoke thought.

## Mode 2: editing existing text

When asked to edit, review, or fix prose:
- Run [`scripts/vary.py`](./scripts/vary.py) with `--mode edit`.
- For longer drafts or docs, run [`scripts/check.py`](./scripts/check.py) (`python3 scripts/check.py <file>`) first to surface objective signals: em-dash density, filler/clickbait hits, stacked one-sentence paragraphs, and low sentence-length variance. Treat its output as signals to judge, never rules to apply blindly.

Work in ordered passes rather than one sweep. Each pass hunts one layer; each edit must make the sentence clearly better, or the sentence stays. A file needing no changes is a valid result; report it as untouched, never churn to look thorough.

1. **Tells and hooks.** Remove AI fingerprints and clickbait cadence: reflexive em dashes, forbidden filler, breathless hook lines, "Not X. Y." loops, summary interjections, attribution boilerplate.
2. **Flab.** Cut padding words, false hedges, weak openers, buried verbs, redundant restatement. Turn passives active unless the acted-upon subject earns the lead.
3. **Force, cadence, and order.** Turn negatives positive where the positive says more. Move the emphatic word to the end when it strengthens the turn. Replace Latinate abstraction with short native words. Strike worn figures; keep strong natural rhythm and varied sentence length.
4. **Gate.** Run the five questions on everything touched. Verify no quoted string, fact, name, link, or number changed. If a suspected error is factual rather than stylistic, flag it; never silently "fix" a fact you have not verified.

Report what changed grouped by reason, what was left alone and why, and any place where style and factual caution pulled against each other.
