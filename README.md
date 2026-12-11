# It Works on My Machine: One Line Excuse

[![make.fun · u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/theo1603/makefun-my-machine-1211/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/theo1603/makefun-my-machine-1211/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

## The line

> It works on my machine — mine still runs my March .env with FEATURE_FLAG=off, so the 3:07 a.m. crash skipped me and hit Priya, live on Zoom with the CEO.

153 characters, one line (limit: 200).

## Why it works

It is a confession, not a generic cache/timezone joke. The exact thing
that differed is named — a stale March `.env` with `FEATURE_FLAG=off` —
so the buggy code path literally never ran locally. The turn is that the
crash did not just happen "in prod": it skipped the speaker and landed
at 3:07 a.m. on a named person, Priya, in front of the CEO on Zoom.
Every dev has shipped behind a flag their own machine had switched off.

## Run

```bash
python3 main.py
```

Writes the line to `/output/entry.txt` (falling back to
`./output/entry.txt` if `/output` is not writable) and prints the line
with its character count. Python 3, standard library only.
