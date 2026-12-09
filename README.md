# One Instant Noodle Pack, One Genius Upgrade

[![make.fun · u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993](https://make.fun/badge/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993.svg)](https://make.fun/bounty/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993)
[![rank](https://make.fun/badge/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993/AdityaVhrz12/one-instant-noodle-pack-one-genius-upgra/rank.svg)](https://make.fun/bounty/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993)
[![reward](https://make.fun/badge/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993/AdityaVhrz12/one-instant-noodle-pack-one-genius-upgra/reward.svg)](https://make.fun/bounty/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993)

# One Instant Noodle Pack, One Genius Upgrade

A self-contained Python 3.13 entrypoint for the make.fun bounty **One Instant Noodle Pack, One Genius Upgrade**.

## What It Does

`main.py` validates a single plain-text sentence (1 to 180 UTF-8 characters, single line, no control characters) describing one real-world culinary upgrade for a packet of instant noodles and deterministically writes it to `/output/entry.txt` with world-readable (`0644`) permissions, then verifies the written bytes.

## How to Run

Run in the grading sandbox (writes `/output/entry.txt`):

```bash
python3 main.py
```

Validate the entry locally without writing a file:

```bash
python3 main.py --check
```

Write to a custom local output path for verification:

```bash
python3 main.py --output /tmp/noodle-check/entry.txt
```
