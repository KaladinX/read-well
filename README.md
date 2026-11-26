# Read Well

**The standard, readable and copy-pasteable: [kaladinx.github.io/read-well](https://kaladinx.github.io/read-well/)**

A writing standard for LLMs. Spend hours a day reading a model's prose and that prose is forming yours; default AI style dulls your ear with bureaucratic padding on one side and dopamine-chasing clickbait hooks on the other. This repo replaces both with the old standard: clear, concrete, vigorous, ordered English in the tradition of the progymnasmata and of Orwell, Lewis, Strunk, and Feynman. The goal is writing that edifies the reader and provokes real thought.

You are what you consume; read well.

## Three ways to use it

The standard splits cleanly between **everyday voice** (always on) and **deliberate drafting or editing** (on demand, with controlled variation).

### 1. As an always-on agent rule (everyday voice)

Paste [`prompts/rule.md`](./prompts/rule.md) into `CLAUDE.md`, `AGENTS.md`, or `GEMINI.md`. Because it stays around ~350 tokens (~210 words), it shapes normal replies, explanations, and summaries without burning a skill load on routine turns.

### 2. As an Agent Skill (drafting, editing, and controlled variation)

For Claude Code, Antigravity, claude.ai, and other tools that support [Agent Skills](https://agentskills.io). [`SKILL.md`](./SKILL.md) handles substantial writing (articles, essays, docs, READMEs, emails) and a four-pass editing workflow: tells and hooks, then flab, then force/cadence/order, gated by five questions.

It also bundles three zero-dependency tools and a reference library:

- [`scripts/vary.py`](./scripts/vary.py): a register-aware randomizer (`--register essay|tech|memo`) that prevents mechanical rule-compliance, the second-order AI tell where every sentence obeys the checklist in lockstep. Before drafting or editing, it rolls either a relaxed surface habit or a structural move while keeping the core floor (clarity, honesty, facts, no clickbait) fixed.
- [`scripts/check.py`](./scripts/check.py): a diagnostic scanner for drafts and docs that reports em-dash density, filler/clickbait hits, stacked one-sentence paragraphs, and sentence-length variance without auto-editing.
- [`references/exemplars.md`](./references/exemplars.md): annotated public-domain passages (King James Ecclesiastes, Bacon, Hazlitt, Lincoln) plus a technical example showing structure, cadence, and earned imagery in action.
- [`evals/prompts.md`](./evals/prompts.md): six test prompts and a scoring rubric to benchmark models with and without the standard.
- [`scripts/sync_site.py`](./scripts/sync_site.py): keeps [`index.html`](./index.html) in sync with `prompts/*.md` (`--check` for verification).

```sh
git clone https://github.com/KaladinX/read-well

# Claude Code (global)
mkdir -p ~/.claude/skills
cp -r read-well ~/.claude/skills/read-well

# Project-local (Claude Code or Antigravity)
cp -r read-well your-repo/.claude/skills/read-well
# or: cp -r read-well your-repo/.agents/skills/read-well
```

Try the helper scripts directly:

```sh
python3 scripts/vary.py --mode draft --register essay
python3 scripts/vary.py --list
python3 scripts/check.py README.md
python3 scripts/sync_site.py --check
```

### 3. As a prompt (web chat LLMs)

Paste into any model's system prompt or custom instructions:

- [`prompts/system-prompt.md`](./prompts/system-prompt.md): the full standard.
- [`prompts/short.md`](./prompts/short.md): compressed for tight character limits (~1,350 characters).

## What it looks like

| Before | After |
| --- | --- |
| The report is generated once per week by the server. | The server generates the report once a week. |
| A brief network drop won't lose your work. | A brief network drop leaves your work intact. |
| A revoked token can't be un-revoked, only replaced with a new one. | A revoked token stays revoked. Replace it with a new one instead. |
| Most people think good writing is about vocabulary. It's not. It's about clarity. Read that again. | Good writing rarely fails for lack of words; it fails when the writer has not yet decided what is true. |

The standard also knows what to keep. `"There is no Save button"` is a correct sentence: the absence is the point. Judge; don't pattern-match.

## License

MIT. Use it, copy it, adapt it.
