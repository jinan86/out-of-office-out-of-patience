# Out of Office, Out of Patience

[![make.fun · u-moni-craft-out-of-office-out-of-patience-39d14d91](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-out-of-office-out-of-patience-39d14d91)
[![rank](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/jinan86/out-of-office-out-of-patience/rank.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-out-of-office-out-of-patience-39d14d91)
[![reward](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/jinan86/out-of-office-out-of-patience/reward.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-out-of-office-out-of-patience-39d14d91)

An entry for the make.fun bounty **"Out of Office, Out of Patience"** — a
one-line out-of-office auto-reply with a twist: the sender is recovering
from prompt 10,000, which asked them to summarize the email before it was
even sent.

## What `main.py` does

`main.py` holds the entry text as a constant, validates it against the
competition gate (1–160 characters, a single line, not only whitespace),
and writes it — with no trailing newline — to `/output/entry.txt`
(creating `/output` if needed). Python 3.13 standard library only, no
network access, fully deterministic.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

## Entry

> Thank you for your email. I am currently out of office until I recover from prompt 10,000, which asked me to summarize this email before you sent it.
