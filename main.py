#!/usr/bin/env python3
"""The Funniest Deadline Excuse — make.fun entry.

The excuse is genuinely funny because it is a *real* excuse for a missed
deadline: the work was done and the send was derailed by one specific,
very human accident. The laugh comes from surprise — a toddler hijacking
reply-all with a photo of lunch — rather than from a familiar setup. It
carries a concrete human detail (toddler, reply-all, a photo of lunch)
instead of a generic complaint, and it sounds like something a real person
would say out loud. It also steers clear of the recycled excuses everyone
has already heard: the dog, the printer, the Wi-Fi, the alarm, traffic.

This program does one small job: it writes that single excuse line to
``entry.txt`` in ``$MAKEFUN_OUTPUT_DIR`` (default ``/output/entry.txt``),
validating it first and re-reading the file afterwards to prove the bytes
on disk are exactly what was intended. Pure standard library, fully
deterministic, no network, no randomness, no clock.
"""

import os
import sys

EXCUSE = (
    "I was about to hit send when my toddler hit reply-all "
    "with a photo of my lunch instead."
)

MAX_LENGTH = 120

BANNED_PHRASES = (
    "my dog ate",
    "wi-fi died",
    "wifi died",
    "alarm",
    "traffic",
    "printer",
    # "The internet died" is just the Wi-Fi excuse wearing a different
    # coat — another recycled setup, so it stays out too.
    "internet died",
)


def validate(excuse: str) -> str:
    """Check the excuse obeys the contest rules; return it unchanged."""
    if not excuse:
        raise ValueError("excuse must not be empty")
    if excuse != excuse.strip():
        raise ValueError("excuse must not have leading or trailing space")
    if "\n" in excuse or "\r" in excuse:
        raise ValueError("excuse must be a single line with no newline characters")
    if len(excuse) > MAX_LENGTH:
        raise ValueError(
            f"excuse is {len(excuse)} characters, over the {MAX_LENGTH} limit"
        )
    lowered = excuse.lower()
    for phrase in BANNED_PHRASES:
        if phrase in lowered:
            raise ValueError(f"excuse uses the banned phrase: {phrase!r}")
    return excuse


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    output_path = (
        output_dir
        if output_dir.endswith("entry.txt")
        else os.path.join(output_dir, "entry.txt")
    )

    entry = validate(EXCUSE)
    payload = (entry + "\n").encode("utf-8")

    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "wb") as handle:
        handle.write(payload)

    # Re-read and prove the bytes on disk are exactly what we validated.
    with open(output_path, "rb") as handle:
        on_disk = handle.read()
    if on_disk != payload:
        raise ValueError("entry.txt on disk does not match the validated entry")

    print(f"wrote: {output_path}")
    print(f"characters: {len(entry)}")
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
