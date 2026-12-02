# Red-team: scoring, proof and the hard questions

## Scoring each slot

Score every slot the format uses, 0 to 3. Be strict. A 3 is rare.

| Score | Meaning |
|---|---|
| 0 | Missing, or so vague it says nothing |
| 1 | A claim with no proof, or generic enough to fit any company |
| 2 | Specific and partly proven: real numbers or names, but a gap the audience will find |
| 3 | Specific, proven and memorable. The audience could repeat it and would believe it |

Give every score a one-line reason. Do not average the scores into a single grade: one 0 in a heavy slot sinks a pitch that is 3s everywhere else. Instead, report where belief breaks: the first slot, read in order, that would make this audience stop believing.

## Sharpness check (presented pitches)

Run alongside the scorecard for any deck or script that will be presented. `scripts/check_copy.py` covers the countable parts.

- **Slides:** how many, and is there one thing on each? Over 10 for a pitch under 7 minutes is too many.
- **Words on screen:** any line over 10 words, any slide with more than a line and one quiet sub-line.
- **AI traces:** dashes, banned words, label or colon headlines, "not just X, it's Y", emoji, exclamation marks. Any one of these is a fix.
- **Hedges:** count per minute of script. Zero is the target.
- **The open:** does the first sentence matter, or is it a greeting?
- **The landing lines:** is there one line per section worth remembering?
- **The close:** is the last sentence the ask?
- **Design:** headers, footers, slide numbers, repeated logos, icons, stock images, more than one font family. Any one of these is a fix.

## The evidence ladder

Proof of demand, strongest first. Lead with the highest rung you have. Never describe a lower rung in the language of a higher one: an LOI is not a contract, a pilot is not a customer, an interview is not demand.

1. **Money paid.** Revenue, a paid pilot, a prepayment, a renewal. Strongest when growing and when it came without a personal favour.
2. **A binding commitment.** A signed contract or an LOI with a price, a start date and a scope.
3. **Repeated use.** People coming back weekly, with retention over time.
4. **A costly commitment.** A customer giving real time, data, access, or an introduction to their buyer. An unpaid pilot with success criteria and an end date.
5. **Unprompted pull.** Inbound requests, referrals nobody asked for, a waitlist that converts.
6. **Stated intent.** Interviews, surveys, "we would buy this". Useful for insight, weak as proof.

At idea stage, rungs 4 to 6 are fair. Say so plainly, and say what you will have by when.

## Kill questions by slot

The questions a skeptical audience asks. Use the ones that fit the audience and the pitch's weakest slots.

**1 What is it**
- So what exactly do you sell?
- Is this a product, a service, or a feature someone else will add?

**2 Customer and cost**
- Who specifically pays, and from which budget?
- How do you know the cost is that high?
- Is this a painkiller or a vitamin?

**3 What you know**
- Who else believes this? If nobody, why are you right?
- How did you learn this?

**4 Today's way**
- Why hasn't [incumbent] solved this?
- What if they launch this next quarter?
- Why would a customer switch?

**5 Why now, how big**
- Why didn't this work five years ago?
- Walk me through the market size math.
- Is the beachhead big enough to matter?

**6 Future state**
- What has to be true for this to happen?
- Is this the company, or a feature of a bigger one?

**7 Show**
- Is this live or a mock-up?
- What breaks today?
- What does it do with messy, real data?

**8 Demand**
- How many paid, and how much?
- Who is the most enthusiastic customer, and why?
- Why did the ones who said no say no?
- What is your retention?

**9 Wedge and growth**
- Why this wedge first?
- How do you get the next 100 customers, and what does each cost?
- Isn't the wedge too small?

**10 Economics**
- What does it cost you to serve one customer, including model and people costs?
- What is your payback period?
- How does pricing hold when competitors arrive?

**11 Compounding and defensibility**
- What stops a big AI lab or an incumbent from doing this?
- What do you have at 1,000 customers that a new entrant cannot buy?
- What is your net revenue retention?

**12 Why you**
- What is the team missing, and how will you fill it?
- Who is full-time? Who has done this before?
- What happens if a founder leaves?

**13 Why them**
- Why us and not [another fund, program, vendor]?
- What do you expect from us after we say yes?

**14 Ask**
- What milestones does this money reach, exactly?
- Who else is in? Who is leading?
- What happens if you raise half?
- For a pilot: what result makes it a yes, and who decides?

## Building the hard-question list

1. Choose the persona: the toughest realistic person in this room. A partner who has seen 50 companies like this, a procurement lead, a judge with five minutes.
2. Take the kill questions for the two or three weakest slots, plus any the audience always asks (see `audiences.md`).
3. Add questions specific to this pitch: the claim that sounds too good, the competitor they will name, the number that looks odd.
4. Rank by likelihood × damage. Keep the top ten.
5. For each, draft a strong answer from the founder's real facts: lead with a direct answer in one sentence, then the proof. If the answer needs a fact they do not have, write `[GAP: ...]` and say what would close it.

A strong answer is direct ("No, and here's why that's fine..."), short, and backed by a fact. A weak answer is defensive, long, or changes the subject.

## Rehearsal

When the founder wants to practise:
- Ask one question at a time, in character. Do not soften it.
- After each answer, step out of character. Score it 0 to 3, name the one thing to change, and give a tighter version in their voice.
- Mix in follow-ups the way a real audience does: "But why...", "How do you know...", interruptions.
- At the end, list the two answers that most need work.
