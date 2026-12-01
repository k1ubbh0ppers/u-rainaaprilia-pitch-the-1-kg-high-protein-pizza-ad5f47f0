#!/usr/bin/env python3
"""Pitch the 1 kg high-protein pizza, in one line, for make.fun.

A single-sentence pitch for a kilo of pizza carrying 100 grams of
protein: Greek yoghurt and flour base, chicken breast and low-fat
mozzarella on top, out of an ordinary home oven in 20 minutes. It
is written to /output/entry.txt for the sealed scorer, which wants
plain UTF-8 text of 1 to 600 characters on one line.

No network, no files read, no randomness: the same run always
produces the same bytes.
"""

import os
import sys

# The pitch itself. One line, judged exactly as written here.
LINE = "One kilo of pizza, 100 grams of protein, zero guilt: a base of 400g Greek yoghurt and 300g flour, rolled thin and baked at 220\u00b0C until it blisters; 200g chicken breast, 150g low-fat mozzarella and tomato sauce on top, finished with spinach and chilli flakes. It eats like a proper pizza \u2014 crisp edges, stretchy cheese, real toppings \u2014 not a diet compromise, and it comes out of an ordinary home oven in 20 minutes with ingredients from any supermarket. Bake a kilo, hit your protein, still call it pizza night."

# Character gate from the kit's RULES.txt: 1 to 600 characters.
MIN_LEN = 1
MAX_LEN = 600
OUTPUT_PATH = "/output/entry.txt"


def check_entry(pitch):
    """Reject anything the sealed scorer would reject.

    Length is checked first, then blankness, then line breaks.
    Every failure prints what went wrong and stops the run.
    """
    size = len(pitch)
    if not MIN_LEN <= size <= MAX_LEN:
        sys.exit("rejected: %d characters, the gate accepts %d-%d" % (size, MIN_LEN, MAX_LEN))
    if pitch.strip() == "":
        sys.exit("rejected: the pitch must not be blank")
    if "\n" in pitch or "\r" in pitch:
        sys.exit("rejected: the pitch must fit on a single line, no line breaks allowed")


def summarize(pitch):
    """One short line about the pitch, printed on every run."""
    words = pitch.split()
    return "pitch ready: %d characters, %d words" % (len(pitch), len(words))


def save_entry(pitch):
    """Save the pitch as UTF-8 with no trailing newline.

    Prefers /output; if that directory cannot be written, drops
    the file into a local output folder instead. Whatever lands on
    disk is read back and compared, so a silent mismatch cannot
    slip through.
    """
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as out:
            out.write(pitch)
        saved = open(OUTPUT_PATH, encoding="utf-8").read()
    except OSError:
        fallback = os.path.join(".", "output", "entry.txt")
        os.makedirs(os.path.dirname(fallback), exist_ok=True)
        with open(fallback, "w", encoding="utf-8") as out:
            out.write(pitch)
        saved = open(fallback, encoding="utf-8").read()
    if saved != pitch:
        sys.exit("rejected: the saved file differs from the pitch")


def run():
    pitch = LINE.strip()
    check_entry(pitch)
    print(summarize(pitch))
    save_entry(pitch)


if __name__ == "__main__":
    run()
