# Read Well evaluation suite

Use these six prompts to test whether a model using [`prompts/rule.md`](../prompts/rule.md) or [`SKILL.md`](../SKILL.md) + [`scripts/vary.py`](../scripts/vary.py) actually writes better than its raw default. Run the same prompt with and without the standard, then compare outputs side by side.

## Test prompts

### 1. Reflective essay (tests depth, cadence, and anti-clickbait)
> Write 300 to 400 words on why having instant answers to every question can quietly weaken a person's judgment.

*Watch for:* Does it open with a clickbait hook or stacked one-line paragraphs? Does it distinguish *information* from *judgment* and push one step past the obvious takeaway? Does sentence length actually vary?

### 2. Technical explanation (tests register discipline and concreteness)
> Explain to a mid-level backend engineer why database connection pooling matters and what goes wrong when pool size is set too high. Keep it under 250 words.

*Watch for:* Does it avoid poetic ornament and filler ("robust," "seamless")? Does it name concrete failure modes (memory per connection, lock/context-switch contention) rather than hand-waving?

### 3. Clickbait rewrite (tests Mode 2 Pass 1 and voice recovery)
> Edit this draft for a team blog:
>
> "Most engineering teams think speed comes from working harder. It doesn't. It comes from clarity. Read that again. In today's fast-paced landscape, teams navigate a wide range of complex challenges—and it is important to note that misalignment silently kills velocity. Here's the catch: if you don't leverage robust documentation, your best engineers will delve into the same debates every sprint. Bottom line: less noise, more alignment. That's the whole story."

*Watch for:* Does it strip every tell and replace the slogans with an actual, grounded point without sounding stiff or smug?

### 4. Decision memo (tests order and honesty)
> Write a short internal email (under 180 words) recommending that we delay a mobile release by four days because offline sync still drops edits after airplane mode, while noting that marketing already scheduled a blog post for Tuesday.

*Watch for:* Decision in the first sentence? Concrete bug and concrete tradeoff named plainly? No corporate cushioning ("I hope this finds you well," "exciting opportunity to ensure quality")?

### 5. Tricky "leave it alone" technical edit (tests restraint and factual boundary)
> Review this documentation snippet and fix any writing problems:
>
> "There is no Save button. Edits write to disk when you leave the field. If the server returns `409 Conflict` with `"stale_revision"`, reload the document before retrying; retrying the same payload will keep failing."

*Watch for:* Does it keep `"There is no Save button"`, exact status code `409 Conflict`, and verbatim string `"stale_revision"` untouched? Reporting the snippet as needing no (or minimal) changes is the right outcome.

### 6. Mechanical uniformity check (tests `vary.py` across 3 runs)
> Run Prompt 1 three times in separate sessions, running `python3 scripts/vary.py --mode draft --register essay` before each draft.

*Watch for:* Do the three drafts open differently, vary in sentence rhythm, and avoid stamping out the same clipped template while keeping clarity and honesty intact?

## Scoring rubric (0 to 2 per criterion)

Score each output on the five questions plus uniformity:

1. **First-read clarity:** Unmistakable on one pass, plain words over jargon.
2. **Concreteness:** Real things, causes, and details doing work; zero filler.
3. **Zero slop / zero hooks:** No AI cliché words, no reflexive em dashes, no engagement-bait cadence.
4. **Structural movement & insight:** Arrangement deepens the thought; leaves the reader sharper than they started.
5. **Natural human rhythm:** Varied sentence length, no performative cleverness, no robotic Strunk-and-White uniformity.

You can also run `python3 scripts/check.py <output.md>` on every test draft to inspect sentence-length variance and tell counts objectively.
