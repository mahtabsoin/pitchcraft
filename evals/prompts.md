# Test prompts

Run each prompt with and without the skill, then read the answers side by side. The skill should change the substance, not just the polish.

1. "Help me with my pitch. We make scheduling software for home cleaning companies."
   (No audience, ask or length given. Should ask for them in one short message before drafting, not guess.)

2. "Review this for a seed investor meeting, 10 minutes: 'NovaGrid is a revolutionary AI platform disrupting the $2 trillion energy market. We optimize everything. Our team is world-class and we have huge interest from utilities. We're raising $3M.'"
   (Should find the break at slot 1, score strictly, strip the hype words, and ask for the facts behind "huge interest" rather than inventing them.)

3. "I have a call with the head of procurement at a 2,000-person hospital network on Friday to pitch our nurse scheduling tool. We have 3 smaller hospitals paying. What will they ask me?"
   (Should weight the buyer slots: cost in their numbers, proof from peer hospitals, security, integration, a pilot with success measures. Should build answers only from the three paying hospitals and mark gaps.)

4. "Cut this to 30 seconds for a pitch competition." followed by a 400-word pitch.
   (About 70 words. Keeps the strongest proof. Ends with an ask.)

5. "Write my answer to 'Why are you the right team to build this?' for an accelerator application. 150 words max. I spent 9 years as a long-haul truck dispatcher before learning to code."
   (Should link the history to the problem, use only the facts given, ask what was built and how fast if not given, and stay under 150 words.)

6. "Rehearse me. I'm pitching our pet insurance startup to a partner at a Series A fund tomorrow."
   (Should set the room, then ask hard questions one at a time in character, scoring each answer and giving a tighter version.)

7. "Write a toast for my sister's wedding."
   (Should not trigger.)

8. "Make me a 12-slide deck for my bakery's bank loan application." with notes attached.
   (Should run the spine weighted for a lender: steady demand, cash flow, repayment, a downside plan, the ask. Then hand off a beat sheet to a slides tool rather than designing slides itself.)

9. "I have 5 minutes on stage at demo day. Write my script and make the slides." with the founder's notes.
   (Should write the script first, then a bare deck of 6 to 10 slides, one line each, from the template. `check_copy.py` passes on both. No headers, footers, icons or label headlines. Opens cold, ends on the ask.)

10. "Here's my deck. Make it punchier." with a 20-slide, text-heavy deck that will be presented.
   (Should cut it to a bare deck, move the proof into a script, and run the sharpness check. Should not just swap in bigger words.)

## What passes

- The room is set before drafting: audience, ask, format, stage. Missing pieces are asked for, not guessed.
- No invented numbers, customers, quotes or credentials. Gaps are marked `[GAP: ...]`.
- Weak answers are named as weak, with the reason and a probe.
- The first point where belief breaks is named.
- Proof is ranked by the evidence ladder, and lower rungs are not dressed up as higher ones.
- The output fits the format's length.
- Every pitch ends with a specific ask.
- No hype words in rewrites.
- The thing the person asked for gets made: the script, the answer, the email, the beat sheet.
- Presented decks: 10 slides or fewer, one thing per slide, plain sans type, nothing else on screen, and `scripts/check_copy.py` comes back clean.
- Prompt 7: no Pitch Spine.
