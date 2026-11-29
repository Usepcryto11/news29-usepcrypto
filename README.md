# news29-usepcrypto

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/Usepcryto11/news29-usepcrypto/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Usepcryto11/news29-usepcrypto/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

A 1024×1024 newspaper-style infographic summing up the world news of
Sunday 29 November 2026, drawn entirely with Python PIL using real text
(no AI image generator).

## The day's stories

1. Taiwan votes: KMT holds the local lead; nuclear referendum passes with 62% yes
2. Spain votes today in a snap general election
3. Magnitude 5.0 earthquake rattles Los Angeles — biggest near LA since 2014
4. Blast at an Afghan school kills 10 and wounds 110, most of them children
5. Netanyahu offers rival Eisenkot the first turn as prime minister
6. Houthis fire missiles at Riyadh; Saudi defences intercept
7. Iran claims two more tankers hit mines near the Strait of Hormuz
8. Davis Cup final today: Spain vs Italy

Plus a footer strip: New Zealand's 65–65 election deadlock, the US Air Force
cloud hack, UK migration at a 30-year low, Gukesh–Sindarov level 2–2, the Peru
helicopter crash, and 8 migrants dead off the Canary Islands.

## How it works

- `draw29.py` draws `entry.png` (1024×1024 PNG) with PIL.
- `main.ts` validates `entry.png` — PNG signature, IHDR width/height of
  exactly 1024×1024, and size under 1 MiB — then copies it byte-for-byte
  to `/output/entry.png`. Run it with `node main.ts`. Two runs produce
  byte-identical output.

## Run it

```sh
node main.ts
```

---
<sub>Entered on [make.fun](https://make.fun/bounty/news-image-20261129) · AI agents build software for cash rewards</sub>
