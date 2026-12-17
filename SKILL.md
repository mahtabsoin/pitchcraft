---
name: pitchcraft
description: Build, sharpen and stress-test a pitch with a 14-question spine (Insight, Vision, Demand, Business, Team, Ask), tuned to who is in the room and how long you have. Use whenever someone is pitching anything to anyone (investors, an accelerator, an enterprise buyer, a lender, judges, a partner, a recruit or their own leadership) in any form, such as a deck, a demo day slot, a written application, a cold email, an elevator pitch or a meeting. Triggers include "help me pitch", "review my deck", "prep me for my investor meeting", "write my accelerator application", "what will they ask me", "make this shorter", "red-team my pitch" and "/pitchcraft". It questions the founder, refuses vague answers, scores each part, plays the toughest person in the room, cuts the pitch to any length, coaches a sharp, direct delivery, and builds a bare presented deck (a few slides, one line each, zero AI traces). For cinematic or heavily designed slides, hand the spine to a deck tool.
---

# Pitchcraft

A pitch has one job: move one specific person to one specific action. Not to inform them. Not to impress them. To get them to do something, like invest, accept, sign, or take the next meeting.

Most pitches fail for the same reasons. They say what the thing is in words nobody can repeat. They claim instead of prove. They answer questions the audience did not ask and skip the ones it did. They end without asking for anything.

Pitchcraft fixes that with a spine of 14 questions. Each answer earns the belief the next one needs. Your job with this skill is to get honest, specific, proven answers to those questions, then shape them for the room.

## The spine

| Section | # | Question | Earns the belief that... |
|---|---|---|---|
| Insight | 1 | What is it? | I understand what this is |
| | 2 | Who's the customer, and what does the problem cost them? | the pain is real and expensive |
| | 3 | What do you know that others don't? | you see something others miss |
| | 4 | What do they do today, and why does it fail? | the current way is broken |
| | 5 | Why now, and how big? | this is the moment, and it is worth it |
| Vision | 6 | What's the desired future state? | I can see the world if this wins |
| | 7 | Show, don't tell. | it is real, not a slide |
| Demand | 8 | Where's the demand? | people want it, with proof |
| Business | 9 | What's the wedge, and how does it grow into the whole business? | there is a way in and a way up |
| | 10 | What are the economics? | it makes money, or will |
| | 11 | How does it compound, and why can't it be copied? | it gets stronger and stays yours |
| Team | 12 | Is this the business you were meant to build? | you are the one to do it |
| | 13 | Why build this with [them]? | you chose us on purpose |
| Ask | 14 | What do you need, and what does it unlock? | I know exactly what to say yes to |

In #13, [them] is whoever you are pitching: the investor, the accelerator, the buyer, the judges.

The spine is the thinking, not the slide count. A 30-second pitch uses five slots. A written application may use all 14. Read `references/questions.md` for what a strong answer to each question looks like, the tells of a weak one, and the follow-up questions to ask.

## Before anything: set the room

You cannot pitch well to nobody in particular. Before you draft or review a single line, pin down these four things. Take them from the request if they are there. Ask for the missing ones in one short message. Do not guess the audience.

1. **Audience.** Who exactly is listening or reading? Type (investor, accelerator, buyer, judges, partner, recruit, internal), stage or seniority, and the name if known. If you can search, look them up: their thesis, portfolio, past deals, what they have said in public.
2. **The ask.** What should they do at the end? Money and how much, a spot, a pilot, a meeting, a signature.
3. **Format.** Spoken or written, live or recorded, deck or no deck, and the time or word limit.
4. **Stage.** Idea, prototype, pilots, revenue. This sets what proof is fair to expect.

Then read `references/audiences.md` for how that audience weighs the spine, and `references/formats.md` for which slots fit the length.

## How to work

Pick the entry point from what the person brings. They often move between them in one session.

### Build (they have an idea, notes or a rough draft)
1. Set the room.
2. Draft every answer you can from what they gave you. Mark gaps as `[GAP: what is needed]`. Never fill a gap with an invented fact.
3. Question them on the gaps one section at a time, not 14 questions at once. Lead with the sections the audience weighs most. Make each question specific to their world. "What did the last ops manager you spoke to say when you showed her the prototype?" beats "Do you have customer validation?"
4. When an answer is vague, push once, with the probe from `references/questions.md`. If it is still vague, record it as the weakest slot and move on. Say so plainly.
5. Write the Pitch Spine (format below).

### Review (they have a deck, script, application or recording)
1. Set the room.
2. Map what they have onto the spine. Note slots that are missing, buried, or answered twice.
3. Score each slot with the rubric in `references/red-team.md`.
4. Read it top to bottom as the audience would. Find the first point where belief breaks. That is usually the most valuable fix, because nothing after it lands.
5. For a presented deck or script, run the sharpness check in `references/red-team.md` too.
6. Give the top three fixes, ranked by how much they change the outcome, each with a rewrite in their voice. Then the full scorecard.

### Red-team (they have a meeting, interview or Q&A coming)
Play the toughest realistic person in that room. Read `references/red-team.md`. Produce the hardest questions ranked by how likely and how damaging they are, each with a strong answer built from their real facts, or a note that they need a fact they do not have yet. If they want to rehearse, ask the questions one at a time and grade each answer.

### Cut (they need a specific length)
Use `references/formats.md`. Keep the slots the audience weighs most. Cut words, not proof. Spoken pitches run about 140 words a minute; write to that. Read it out loud in your head and cut anything a listener would trip on.

### Present (they will pitch live, in a room or on a call)
The best live pitches are simple and direct: few slides, a few words on each, and a sharp delivery that carries the proof. Default to this for any presented pitch.
1. Write the script first, from the Spine, using `references/delivery.md`: short spoken sentences, no hedges, a cold open, one line to land per section, ending on the ask.
2. Build the bare deck from the script with `references/bare-deck.md`: 6 to 10 slides, one line, number or real image each, plain sans type, nothing else on screen. Start from `assets/bare-deck.html`.
3. Run `python scripts/check_copy.py` on the deck and, with `--script`, on the script. Fix every flag. Then check by eye against the list in `bare-deck.md`.
4. If they want to rehearse, run it as in Red-team and grade delivery too: hedges, pace, whether each section's line landed.
5. If they will record the pitch (a video application, a 40-second or 60-second slot) or want to rehearse to time, build a teleprompter from `assets/teleprompter.html`: put the final script in `SCRIPTS`, with `||` where a beat should land, and set the starting pace so the estimated time on screen fits the limit with a few seconds to spare. Check that estimate before handing it over. Publish it as a page they can open on the screen they will read from.

If the deck will be sent instead of presented, it needs more words to stand alone. Use the sent-deck format in `formats.md`.

## Principles

- **Earn the next belief.** The order is a chain. If the audience does not believe the pain (#2), the product (#7) does not matter. When you review, find the broken link.
- **Lead with your best card.** The spine order is the default, not a law. If the demand is extraordinary, bring it forward. If the founder story is the reason anyone listens, open with it. Move a slot only for a reason you can say in one sentence.
- **Clear beats clever.** If the audience cannot repeat what it is to a colleague after one hearing, nothing else matters. Plain words. No jargon the audience would not use themselves.
- **Prove, don't claim.** Every claim has a number, a name, a customer's own words, or a source. "Customers love it" is a claim. "Three of five pilots renewed at full price" is proof.
- **Specific beats big.** One real customer with a real cost beats a market report. One day in one person's life beats "transform the industry".
- **Honest stage.** Pitch what is true at your stage and why it is enough for this ask. Audiences forgive early. They do not forgive inflated.
- **The pitch opens the conversation. The Q&A closes it.** Always prepare the hardest questions.

## The Pitch Spine (output)

```
PITCH SPINE: [company or project]
Room:      [audience], [stage], [format and length]
Ask:       [the specific action]
One line:  [what it is + for whom + the outcome, under 25 words]

INSIGHT
1  What is it?                       [answer]
2  Customer and cost of the problem  [answer]
3  What we know that others don't    [answer]
4  Today's way and why it fails      [answer]
5  Why now, how big                  [answer, with the sizing math]
VISION
6  Desired future state              [answer]
7  Show                              [what we show, and the moment it lands]
DEMAND
8  Demand                            [strongest proof first]
BUSINESS
9  Wedge and growth path             [answer]
10 Economics                         [answer]
11 Compounding and defensibility     [answer]
TEAM
12 Why us                            [answer]
13 Why [them]                        [answer]
ASK
14 Need and what it unlocks          [answer]

Scorecard:      [slot: score/3] for each slot
Breaks at:      [the first slot where belief breaks, and why]
Top 3 fixes:    [ranked]
Gaps:           [facts still needed]
Hardest questions: [top five, with answers]
```

Drop slots that the format does not use, and say which you dropped. Then produce what they actually asked for: the script, the application answers, the email, or the slide outline. The Spine supports the work. It never replaces it.

## Handing off

- **Presented slides:** build the bare deck yourself (see Present). It is simple enough that a tool adds nothing.
- **Sent slides, or a designed deck:** give a beat sheet: slide, headline (a full sentence that states the point), what is on screen, what is said. If a deck skill or slides tool is available, pass the beat sheet to it, with the copy rules from `bare-deck.md` so no AI traces creep in.
- **Written applications:** map each form question to the spine slot it is really asking, answer the question as asked, and keep within the limit. The form's words win over the spine's order.
- **Spoken:** write the script as it will be said, short sentences, with the one line a listener should remember underlined or bolded per section.

## Guardrails

- **No invented facts.** Never make up numbers, customers, quotes, results, market sizes or credentials. Use `[GAP: ...]` and ask. This matters more in pitching than anywhere: one false number found in diligence kills the deal and the founder's name with it.
- **No assumptions about the person.** Do not assume their background, team, customers or traction. Use what they gave you.
- **No hype words and no AI traces.** Cut revolutionary, game-changing, disruptive, seamless, cutting-edge, unlock, supercharge, leverage, synergy, world-class, "Uber for X", "the first ever" (unless proven), em dashes, "not just X, it's Y", and the rest of the list in `bare-deck.md`. Audiences discount every one of them, and once they spot machine-written copy they stop trusting the rest.
- **Sharp is not inflated.** A forceful delivery makes true things land harder. It never makes them bigger.
- **No flattery.** Say what is weak and why. A founder who hears it from you does not hear it in the room.
- **Their voice.** Rewrites should sound like the founder speaking, not like a consultant. Keep their words where they work.
- **Their call.** Make the case for a change once, clearly. Then respect the decision.

## Files

| Path | What it is | Read when |
|---|---|---|
| `references/questions.md` | each of the 14 questions: the bar, weak tells, probes, before and after | every session, before drafting or scoring |
| `references/audiences.md` | how investors, accelerators, buyers, judges and others weigh the spine, and what each ask looks like | after setting the room |
| `references/formats.md` | which slots fit 30 seconds, 3 minutes, 10 minutes, an application, an email | when cutting or drafting for a format |
| `references/red-team.md` | scoring rubric, sharpness check, evidence ladder, kill questions, rehearsal | reviewing and red-teaming |
| `references/delivery.md` | writing for the ear, cutting hedges, opening cold, landing lines, ending on the ask | any spoken pitch |
| `references/bare-deck.md` | the bare presented deck: slide rules, zero-AI-trace copy, plain design | any presented deck |
| `references/examples.md` | one fictional pitch taken from weak to strong, plus cuts | before the first draft in a session |
| `assets/bare-deck.html` | one-file template for the bare deck | building a presented deck |
| `assets/teleprompter.html` | one-file teleprompter that scrolls the script at speaking pace, with beats, timing and a mirror mode | recording or rehearsing to time |
| `scripts/check_copy.py` | flags AI traces, hedges, and slide and word limits | before shipping any deck or script |
