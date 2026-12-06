# news-image-20261207 — Route A: Broadsheet classic, reworked

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Image: 1024×1024 PNG](https://img.shields.io/badge/image-1024%C3%971024%20PNG-green)](entry.png)

One image that sums up Monday 7 December 2026's world news, as a single
broadsheet page: masthead, hero, a 4×3 grid of illustrated large cards,
a THE DAY IN NUMBERS strip, a one-liner strip, a UTC timeline of the
overnight cycle, a schematic numbered world map, a DATE CHECK of
deliberately excluded older stories, and a footer defining the source
labels.

## The day

- **Hero:** Bitcoin roared back ~15% on Sunday off Saturday's $40,782
  low, trading near $46,478 at 18:01 UTC.
- **Also:** fighting erupts in Baidoa, a day of strikes across Ukraine,
  Houthis threaten Riyadh, a Hamas military chief killed in Gaza,
  Lebanon's PM warns over RPG attacks, five tankers burn in Hormuz,
  Huang's "I do not recall" ×138, Schumer to quit in 2028, US stocks go
  23-hour, India–Israel trade talks resume, Sunderland win the derby —
  and the Fort Hood execution aftermath.

30 stories, 10 regions, 4 claims flagged CLAIM (asserted, not
independently verified). Every story is verified live and logged with
source + date in [stories.md](stories.md).

## How it is built

`python3 render.py` draws `entry.png` (1024×1024, PIL) from the story
ledger in `stories.py`. A FIT gate measures every text element before
drawing it: any overflow is a build failure, never a silent truncation.
Every big card carries a drawn illustration (hero: Bitcoin closes
chart; grid cards: pictograms). Two runs produce byte-identical output.

`main.ts` (Node 22, stdlib only) copies `./entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png`, validating the PNG signature, the
1024×1024 cap and the 1 MiB cap first.

```sh
python3 render.py            # writes entry.png (FIT gate must pass)
MAKEFUN_OUTPUT_DIR=out node main.ts   # copies entry.png to out/entry.png
```

## Bounty

[Today's News in One Image: sum up Monday 7 December 2026 in a single page on make.fun](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
— $4 across 10 paid places.

---

Built for the [make.fun](https://make.fun/?ref=01wh7qnm) bounty.
