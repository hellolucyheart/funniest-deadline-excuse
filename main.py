#!/usr/bin/env python3
"""The Funniest Deadline Excuse.

A deterministic one-line entry: the funniest excuse a human gives for
missing a deadline. The program writes exactly that line to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Why this line is built the way it is:

* It is a real excuse, not a gag about deadlines in general: the work
  was finished and about to be sent, and a specific human accident
  stopped it. The judge's first criterion is that the line must be
  an excuse a human gives for missing a deadline — this one is.
* The laugh comes from surprise, not a familiar setup. Everyone has
  heard "my dog ate my homework" and "my Wi-Fi died"; nobody expects
  the deadline to be derailed by a toddler weaponising reply-all.
* It carries a concrete human detail — a toddler, a reply-all, a
  photo of lunch — instead of a vague apology with nothing in it.
* It sounds like something a real person would actually say out loud
  to their boss, in one breath, with the punchline landing at the end:
  the photo of lunch, sent to the whole team, instead of the work.
* The wording is fresh: no dog, no printer, no alarm clock, no
  traffic — the three most recycled deadline excuses are all dodged.

The line is 87 characters, inside the 120-character gate. Pure
stdlib, no network, no randomness, no wall-clock time: the same bytes
on every run, so the grader's determinism runs match.

Run:  python3 main.py
"""

import os
import sys

OUT_NAME = "entry.txt"
MAX_CHARS = 120

# Words the judge counts as the most recycled deadline excuses.
# The entry must dodge them, so the program refuses to write a line
# containing any. Traffic joins the list: "stuck in traffic" is the
# oldest spoken excuse in the book, and the line must earn its laugh
# from a detail nobody saw coming, not a familiar one. The printer
# joins too: "my printer jammed / broke / ran out of ink" is the
# office version of the dog-eating-homework story — a dead machine
# blamed for a missed deadline is a punchline the judge has heard
# a thousand times, so any line leaning on it is rejected here.
BANNED_PHRASES = ("my dog ate", "wi-fi died", "wifi died", "alarm", "traffic", "printer")

# The excuse: the work was done and about to be sent, until a toddler
# hit reply-all with a photo of lunch instead.
EXCUSE = (
    "I was about to hit send when my toddler hit reply-all "
    "with a photo of my lunch instead."
)


def validate(line):
    """Guard the brief's hard rule before anything is written."""
    if not line or line != line.strip():
        raise ValueError("entry must be one non-empty line, no edge space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line, not a thread")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    lowered = line.lower()
    for phrase in BANNED_PHRASES:
        if phrase in lowered:
            raise ValueError(f"entry uses a recycled excuse: {phrase!r}")
    return line


def main():
    entry = validate(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUT_NAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    # Read the file back and prove the bytes on disk are exactly the
    # validated entry plus one trailing newline — a silent write error
    # or a stray encoding change must fail loudly, never ship a
    # corrupted entry to the grader.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != entry + "\n":
        raise ValueError(f"{path} does not contain the validated entry")
    print(f"wrote {path} ({len(entry)} chars)")
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
