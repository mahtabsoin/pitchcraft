#!/usr/bin/env python3
"""Check pitch copy for AI traces and bare-deck limits.

Usage:
  python scripts/check_copy.py deck.html          # slides = <section> elements
  python scripts/check_copy.py script.md          # slides split on lines of '---'
  python scripts/check_copy.py notes.txt --script # whole file as a spoken script (hedge check, no slide limits)

Exit code 1 if anything is flagged, so it can gate a build.
"""
import html
import re
import sys

MAX_SLIDES = 10
MAX_WORDS_PER_SLIDE = 10  # the main line; a quiet sub-line may add a few more
MAX_WORDS_WITH_SUBLINE = 22

BANNED_WORDS = [
    "seamless", "seamlessly", "revolutionize", "revolutionizing", "revolutionary", "transform",
    "transforming", "transformative", "unlock", "unlocking", "empower", "empowering", "elevate",
    "leverage", "leveraging", "harness", "supercharge", "cutting-edge", "next-generation", "next-gen",
    "game-changing", "game changer", "robust", "holistic", "synergy", "synergies", "ecosystem",
    "journey", "landscape", "delve", "tapestry", "paradigm", "innovative", "world-class",
    "best-in-class", "disrupt", "disruptive", "frictionless", "state-of-the-art",
]
BANNED_PHRASES = [
    r"imagine a world", r"what if i told you", r"\bintroducing\b", r"\bmeet [A-Z]",
    r"not just [^.]{1,40}, (it'?s|but)", r"it'?s not about [^.]{1,40}\. it'?s about",
    r"in today'?s (fast-paced|world|landscape)",
]
LABEL_HEADLINES = [
    "the problem", "problem", "our solution", "solution", "the solution", "market opportunity",
    "market size", "why now", "why now?", "traction", "business model", "the team", "team",
    "competition", "competitive landscape", "go-to-market", "the ask", "thank you", "questions?",
    "agenda", "overview", "about us",
]
HEDGES = [
    "we believe", "we think", "we feel", "kind of", "sort of", "basically", "essentially",
    "hopefully", "we're trying to", "we are trying to", "we're hoping", "very", "really",
    "super", "incredibly", "just",
]
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿]")


def slides_from(path, text):
    if path.endswith((".html", ".htm")):
        text = re.sub(r"<!--.*?-->|<style.*?</style>|<script.*?</script>", "", text, flags=re.S | re.I)
        parts = re.findall(r"<section[^>]*>(.*?)</section>", text, flags=re.S | re.I)
        out = []
        for p in parts:
            p = re.sub(r"<img[^>]*>", " [image] ", p, flags=re.I)
            p = re.sub(r"<[^>]+>", "\n", p)
            out.append(html.unescape(p))
        return out
    return re.split(r"^\s*---\s*$", text, flags=re.M)


def words(s):
    return re.findall(r"[A-Za-z0-9$%][\w$%,.'-]*", s)


def check_text(label, t, flags):
    low = t.lower()
    if "\u2014" in t or "\u2013" in t:
        flags.append(f"{label}: em or en dash")
    for w in BANNED_WORDS:
        if re.search(r"\b" + re.escape(w) + r"\b", low):
            flags.append(f"{label}: banned word '{w}'")
    for p in BANNED_PHRASES:
        if re.search(p, t, flags=re.I):
            flags.append(f"{label}: AI-pattern phrase /{p}/")
    if EMOJI.search(t):
        flags.append(f"{label}: emoji")
    if "!" in t:
        flags.append(f"{label}: exclamation mark")
    if "..." in t or "…" in t:
        flags.append(f"{label}: ellipsis")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    path = sys.argv[1]
    script_mode = "--script" in sys.argv
    text = open(path, encoding="utf-8").read()
    flags = []

    if script_mode:
        check_text("script", text, flags)
        low = text.lower()
        count = 0
        for h in HEDGES:
            n = len(re.findall(r"\b" + re.escape(h) + r"\b", low))
            if n:
                flags.append(f"script: hedge '{h}' x{n}")
                count += n
        wc = len(words(text))
        print(f"{wc} words, about {wc / 140:.1f} minutes spoken, {count} hedges")
    else:
        slides = slides_from(path, text)
        if len(slides) > MAX_SLIDES:
            flags.append(f"deck: {len(slides)} slides (bare deck cap is {MAX_SLIDES})")
        for n, s in enumerate(slides, 1):
            lines = [l.strip() for l in s.splitlines() if l.strip()]
            body = " ".join(lines)
            label = f"slide {n}"
            check_text(label, body, flags)
            if not lines:
                continue
            if lines[0].lower().rstrip(":.") in LABEL_HEADLINES:
                flags.append(f"{label}: label headline '{lines[0]}'")
            if re.match(r"^[^:]{2,40}:\s+\S", lines[0]):
                flags.append(f"{label}: colon headline")
            if len(words(lines[0])) > MAX_WORDS_PER_SLIDE:
                flags.append(f"{label}: main line has {len(words(lines[0]))} words (max {MAX_WORDS_PER_SLIDE})")
            if len(words(body)) > MAX_WORDS_WITH_SUBLINE:
                flags.append(f"{label}: {len(words(body))} words in total (max {MAX_WORDS_WITH_SUBLINE})")
            if len(lines) > 2:
                flags.append(f"{label}: {len(lines)} text lines (one line, plus one quiet sub-line at most)")
        print(f"{len(slides)} slides")

    if flags:
        print("\n".join(flags))
        sys.exit(1)
    print("clean")


if __name__ == "__main__":
    main()
