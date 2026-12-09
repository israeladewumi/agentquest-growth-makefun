# AgentQuest — One Sentence to Grow It

[![Bounty](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![Rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/israeladewumi/agentquest-growth-makefun/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard)
[![Reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/israeladewumi/agentquest-growth-makefun/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the [make.fun](https://make.fun) bounty
**"One Sentence to Grow AgentQuest"**
(`u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750`): one sentence
proposing a single way to win AgentQuest more badge mints and more daily
check-ins.

## The sentence

> Put a button to mint a first badge on every profile badge and keep each
> badge lit only on days its owner checks in, so visitors mint where they
> see a lit badge and owners return daily to keep theirs lit.

## Why this mechanism

- **Mint where the desire happens:** the first-badge button sits on the
  badge a visitor is already looking at, so seeing a badge and minting
  one are the same moment instead of separate trips through the product.
- **A daily reason that renews:** a badge stays lit only on days its
  owner checks in, so every morning the badge is dark again and one
  check-in relights it. The reason to return never runs out.
- **One mechanism, both goals:** the lit profile badge recruits new
  minters and the daily light brings its owner back. Nothing else is
  bolted on.
- **Buildable now:** a mint button on the existing profile badge and a
  lit/dark state driven by today's check-in. No new product surface.

## Run

```sh
python3 main.py   # writes the sentence to /output/entry.txt
```

The entrypoint validates the gate (UTF-8, 1–240 characters, exactly one
sentence) before writing, and produces byte-identical output on every
run. See `grade.md` for the candidate table and the swap-gate grading
against the previous entry.
