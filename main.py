#!/usr/bin/env python3
"""One Word for Your Wi-Fi Speed Right Now — make.fun entry.

Writes one word for the Wi-Fi speed plus a punchy note of at most
eight words / 100 characters, all inside 180 characters, to
/output/entry.txt (falling back to entry.txt beside this file).
Final entry: 45 chars total, note 6 words / 33 chars.
Stdlib only, no network.
"""

import os

# Final after pairwise polish: same fossil punch, two words fewer,
# colon turns the note into a deadpan measurement readout.
# Editor pass: "Geological" sets the timescale, the fossil-per-hour
# rate quantifies the crawl without spending extra words.
ENTRY = "Geological. Loading bar: one fossil per hour."


def check_gate(text):
    """Assert the brief caps: 1 word + note <=8 words, <=100 chars,
    total 1-180 chars, English plain text."""
    assert 1 <= len(text) <= 180, len(text)
    assert text.strip(), "entry must not be only white space"
    word, _, note = text.partition(" ")
    assert word and " " not in word, word
    assert word.rstrip(".").isalpha(), "first token must be one word"
    assert note, "a note must follow the one word"
    assert 1 <= len(note.split()) <= 8, note
    assert len(note) <= 100, len(note)
    text.encode("utf-8")  # must be UTF-8 encodable


def main():
    check_gate(ENTRY)
    fallback = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "entry.txt"
    )
    path = "/output/entry.txt" if os.path.isdir("/output") else fallback
    try:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        with open(fallback, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    note = ENTRY.partition(" ")[2]
    print(ENTRY)
    print(f"chars={len(ENTRY)} note_words={len(note.split())} "
          f"note_chars={len(note)}")


if __name__ == "__main__":
    main()
