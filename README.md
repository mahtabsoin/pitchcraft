# Pitchcraft

An agent skill that builds, sharpens and stress-tests a pitch, for any audience and any length.

Ask an AI to help with a pitch and you usually get polish: smoother sentences, bigger adjectives, a market size from a report. That is not what loses pitches. Pitches lose because nobody can repeat what the thing is, because they claim instead of prove, and because they end without an ask.

Pitchcraft works on substance. It sets the room first (who is listening, what you want from them, how long you have), then takes you through 14 questions. Each answer earns the belief the next one needs. It pushes back on vague answers, scores every part, finds where the audience stops believing, plays the toughest person in the room, and cuts the pitch to any length. It never invents a fact. If something is missing, it marks the gap and asks.

## The spine

| Section | # | Question |
|---|---|---|
| Insight | 1 | What is it? |
| | 2 | Who's the customer, and what does the problem cost them? |
| | 3 | What do you know that others don't? |
| | 4 | What do they do today, and why does it fail? |
| | 5 | Why now, and how big? |
| Vision | 6 | What's the desired future state? |
| | 7 | Show, don't tell. |
| Demand | 8 | Where's the demand? |
| Business | 9 | What's the wedge, and how does it grow into the whole business? |
| | 10 | What are the economics? |
| | 11 | How does it compound, and why can't it be copied? |
| Team | 12 | Is this the business you were meant to build? |
| | 13 | Why build this with [them]? |
| Ask | 14 | What do you need, and what does it unlock? |

[them] is whoever you are pitching: an investor, an accelerator, a buyer, judges.

The spine is the thinking, not the slide count. A 30-second pitch uses five slots. A written application may use all 14.

## What it does

- **Build:** from notes or an idea to a full Pitch Spine, asking only for what is missing, one section at a time.
- **Review:** score an existing deck, script or application, find the first point where belief breaks, and give the top three fixes in your voice.
- **Red-team:** the ten hardest questions this audience will ask, ranked, with answers built from your real facts. Or rehearse them one at a time.
- **Cut:** a one-liner, 30 seconds, 3 minutes, 10 minutes, a written application, a cold email.

It adapts to the room: pre-seed and later investors, accelerators, enterprise buyers, competition judges, partners, co-founders and internal leadership each weigh the spine differently.

## Install

**Claude Code:** copy this folder into `~/.claude/skills/pitchcraft` (all projects) or `.claude/skills/pitchcraft` in a repo.

**Claude apps:** zip this folder and upload it as a skill.

**Other agents (Codex, Gemini CLI, Cursor and more):** add `SKILL.md` and the `references/` files to the agent's instructions, such as `AGENTS.md` or `GEMINI.md`.

## Use it

- "Help me pitch this to a seed investor. I have 5 minutes."
- "Review my accelerator application before I submit."
- "I'm meeting the VP of Operations at a logistics company on Thursday. What will she ask me?"
- "Cut my pitch to 30 seconds."
- "Red-team my deck as a skeptical Series A partner."

Pair it with a deck tool for the slides. Pitchcraft hands off a beat sheet: one idea per slide, with the headline, what is on screen and what is said. [Stagecraft](https://github.com/mahtabsoin/stagecraft) turns that into a cinematic one-file deck.

## Files

```
SKILL.md                    the workflow, the spine, the output, the guardrails
references/questions.md     each question: the bar, weak tells, probes, before and after
references/audiences.md     how each audience weighs the spine, and what the ask looks like
references/formats.md       which slots fit each length and format
references/red-team.md      scoring, the evidence ladder, kill questions, rehearsal
references/examples.md      one made-up pitch taken from weak to strong
evals/prompts.md            test prompts and what a passing answer looks like
```

## Test it

`evals/prompts.md` has prompts to run with and without the skill. Read the answers side by side. If you can't tell which one used the skill, it isn't working.

## License

MIT
