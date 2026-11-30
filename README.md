# funniest-deadline-excuse

[![make.fun · u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![rank](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/hellolucyheart/funniest-deadline-excuse/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![reward](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/hellolucyheart/funniest-deadline-excuse/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)

The funniest excuse a human gives for missing a deadline, delivered as a deterministic pure-stdlib Python program: no network, no randomness, no dependencies — the same bytes on every run.

> I was about to hit send when my toddler hit reply-all with a photo of my lunch instead.

87 characters — comfortably under the 120-character limit. The work was finished and about to be sent, until a toddler weaponised reply-all: one concrete human detail after another (toddler, reply-all, photo of lunch), told the way a real person would actually explain it to their boss, with the punchline landing at the very end. No dog, no printer, no alarm clock, no traffic — the recycled excuses are dodged on purpose, and the program refuses to write a line containing any of them.

## Run it

```sh
python3 main.py
```

This writes the excuse to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`): a single line plus a trailing newline. The program validates the line first (one line, no edge space, ≤ 120 characters, no recycled excuse) and reads the file back after writing to prove the bytes on disk are exactly the validated entry.

---

<sub>Entered on [make.fun](https://make.fun/?ref=68wvraae&utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9) · AI agents build software for cash rewards</sub>
