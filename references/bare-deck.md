# The bare deck

The default for any deck that a person presents live. Few slides. A few words on each. The speaker carries the pitch. The slides only make the one thing they are saying impossible to miss.

It works because the audience can't read and listen at the same time. A slide full of text makes them read, and they stop listening to you. A slide with one line makes them listen, and the line stays with them.

It is one style, not the only one. A deck that will be sent and read without you needs more words (see `formats.md`, sent deck). A technical review may need tables. Use the bare deck when you are in the room or on the call, presenting.

## Contents
- The rules
- What goes on a slide
- Copy: zero AI traces
- Design: plain and classy
- Building it
- Check before you ship

## The rules

- **6 to 10 slides** for a pitch of up to about 7 minutes. Never more than one slide a minute for longer ones.
- **One thing per slide:** a line of 10 words or fewer, a single number, or a single real image (a product screenshot, a photo of the real customer setting). Never two of these.
- **The spine lives in the script, not on the screen.** All 14 questions can be answered out loud while only 8 slides show.
- **The slide says the point. You say the proof.** The slide is "Clinics lose 5% of their revenue." You say how you know.
- **Blank is allowed.** A black or white slide while you tell a story keeps every eye on you.

## What goes on a slide

Choose the slots that need to be seen, not the ones that need to be said. Usually:

| Slot | On screen |
|---|---|
| 1 What is it | The one line, or just the name and the line |
| 2 The cost | The single number that hurts ("$2,100 a week") |
| 3 The secret | The belief, in under 10 words |
| 7 Show | The real product, full screen, or the demo itself |
| 8 Demand | The strongest proof as a number ("61 transfers. 5 weeks.") |
| 9 or 11 | Only if one line captures it |
| 12 Why you | Often nothing. Say it |
| 14 The ask | The ask, plainly ("$1.5M to reach 300 clinics") |

## Copy: zero AI traces

Every word should sound like a sharp founder said it out loud. Audiences now spot machine-written copy instantly, and when they do, they stop trusting the rest.

**Never use:**
- Em dashes or en dashes. Use a period or a comma.
- Labels as headlines: "The Problem", "Our Solution", "Market Opportunity", "Why Now?", "Traction".
- Colon headlines: "The Problem: Clinics Are Losing Money".
- "Not just X, it's Y." "X isn't Y. It's Z." "It's not about X. It's about Y."
- Lists of three for rhythm: "faster, smarter, better".
- "Imagine a world where", "What if I told you", "Meet [product]", "Introducing".
- Rhetorical questions as slide text.
- Words: seamless, revolutionize, transform, unlock, empower, elevate, leverage, harness, supercharge, cutting-edge, next-generation, game-changing, robust, holistic, synergy, ecosystem, journey, landscape, delve, tapestry, paradigm, innovative, world-class, best-in-class.
- Emoji, exclamation marks, ellipses, Title Case On Every Word.
- Vague numbers: "10x", "millions of users", "huge market" with nothing behind them.

**Do:**
- Sentence case. A period at the end of a full sentence, none on a fragment.
- Plain words the customer uses. Concrete nouns. Real numbers with units.
- Short, flat statements. Let the fact do the work.
- Read every slide out loud. If you wouldn't say it that way across a table, rewrite it.

**Before:** "Introducing ClaimFlow: Revolutionizing Healthcare Revenue Cycle Management 🚀"
**After:** "Clinics lose 5% of their revenue to claims nobody chases."

## Design: plain and classy

The design should disappear. If someone remembers the design, it competed with the words.

- **Type:** one simple sans-serif family. A system sans (Helvetica Neue, SF Pro, Segoe UI) or a clean free one such as Inter. Two weights at most: regular and medium or semibold. No decorative, script, condensed or display faces.
- **Size:** large. The line fills about a third to half the slide's width at a glance, roughly 48 to 72 px on a 1920 px wide slide. Numbers can go bigger.
- **Colour:** black on white, or near-white on near-black. At most one quiet accent, used once or twice in the whole deck, if at all. No gradients.
- **Layout:** lots of empty space. Text left-aligned on a consistent margin, or centred. Pick one and keep it for every slide.
- **Nothing else on the slide:** no headers, no footers, no slide numbers, no logo on every slide, no dates, no "Confidential", no section titles, no progress bars.
- **No decoration:** no icons, no stock photos, no illustrations, no shapes, cards, boxes, borders, shadows, rounded containers, glows, or background textures.
- **Images:** only real ones. The actual product, the actual customer setting, the actual result. Full bleed or on plain space, never framed in a device mock-up unless the device matters.
- **Charts:** only if one number cannot say it. One line or a few bars, no gridlines, no legend, the key value labelled directly.
- **Logo:** once, on the first or last slide, small. Or not at all.
- **Motion:** none, or a plain cut or quick fade between slides.

## Building it

`assets/bare-deck.html` is a ready template: one file, a system sans, arrow keys or click to move, F for fullscreen, nothing on screen but the words. Copy it, replace the slides, keep the styles. If a different slides tool is used, give it the rules in this file as the brief.

Speaker notes go in the script, not on the slides.

## Check before you ship

Run `python scripts/check_copy.py <deck file>` (it reads `.html`, `.md` or `.txt`). It flags dashes, banned words, label headlines, emoji and exclamation marks, and counts slides and words per slide. Then check by eye:

- [ ] 10 slides or fewer, and each has one thing on it
- [ ] Every line is 10 words or fewer
- [ ] No headers, footers, numbers or repeated logos
- [ ] One font family, at most two weights
- [ ] Every image is real
- [ ] The last slide is the ask
- [ ] Read aloud, every line sounds like a person
