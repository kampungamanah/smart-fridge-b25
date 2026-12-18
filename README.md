# What Your Smart Fridge Judges You For at 2 AM

[![make.fun](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![rank](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/kampungamanah/smart-fridge-b25/rank.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![reward](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/kampungamanah/smart-fridge-b25/reward.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)

A small Python program that writes one sentence to `/output/entry.txt`:
the message a smart fridge sends to the family group chat after the
fourth door opening at 2 AM.

## The line

> Fourth opening at 2 AM: 2 cheese sticks gone, 3 cold-light stares at
> the leftover pizza, 0 water poured — your 'just water' alibi is
> flagged as fiction.

The fridge speaks as a passive-aggressive data analyst of midnight
snacking. It opens on the premise itself — the fourth opening at
2 AM — then logs the evidence in countable terms: two cheese sticks
gone, three stares in its cold light at the leftover pizza, and zero
water poured. The verdict lands in the final words, where the
familiar "just water" alibi is flagged as fiction.

## How it was chosen

`main.py` drafts eight candidates, every one keeping the 2 AM and
fourth-opening premise, and scores each against a fixed benchmark:

- concrete 2 AM scene details a reader recognises (the cold light,
  the shelf stare, the snack nobody needed);
- named specifics — times, foods, and counts — rather than a generic
  late-night-snack gag;
- an analyst's voice (logged, flagged, sensors, data) instead of a
  plain complaint;
- a final-clause twist, so the laugh lands in the last few words
  when the line is read as a chat message.

The winning candidate beats the runner-up on that score, and the
program refuses to write anything if the winner ever stops being the
top scorer.

## Self-checks

Before writing, and again after re-reading the written file, the
program verifies the sealed gate and the premise:

- UTF-8 text of 1 to 180 characters, not only white space;
- exactly one sentence, ending in a full stop;
- the 2 AM detail and the fourth-opening detail both present;
- the file on disk matches the chosen line byte for byte.

It prints the candidate count, the winning score against the
runner-up, and the final character, byte, word, and sentence counts.

## Run

```sh
python3 -P -s main.py
```

This writes `/output/entry.txt` and prints `SELF-CHECK PASSED` with
the verified counts.

## License

MIT — see `LICENSE`.
