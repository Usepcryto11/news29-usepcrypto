# news29-usepcrypto

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/Usepcryto11/news29-usepcrypto/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Usepcryto11/news29-usepcrypto/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

One picture of Sunday 29 November 2026: a newspaper-style broadsheet,
1024 by 1024 pixels, drawn with Python PIL from hand-written text only —
no AI image generator anywhere in it.

## What made the front page

- Taiwan's local elections: the KMT keeps the lead, and the vote to bring
  back nuclear power passes with 62% in favour
- Spain goes to the polls today in a snap general election
- A magnitude 5.0 earthquake rattles Los Angeles, the biggest near the
  city since 2014
- An explosion at a school in Afghanistan kills 10 and wounds 110,
  most of them children
- Netanyahu offers his rival Eisenkot the first turn as prime minister
- Houthi missiles fired at Riyadh are intercepted by Saudi defences
- Iran claims two tankers hit mines near the Strait of Hormuz
- The Davis Cup final today: Spain against holders Italy

The strip at the foot carries six more items: New Zealand's deadlocked
election, the US Air Force cloud hack, UK migration at a 30-year low,
Gukesh–Sindarov at 2–2, the Peru helicopter crash, and eight migrants
dead off the Canary Islands.

## Files

- `draw29.py` — renders `entry.png` with PIL.
- `entry.png` — the finished 1024×1024 picture.
- `main.ts` — checks the picture (PNG signature, exact 1024×1024 size,
  under 1 MiB) and copies it unchanged to `/output/entry.png`. Running
  it twice writes identical bytes.

```sh
node main.ts
```

---
<sub>Entered on [make.fun](https://make.fun/bounty/news-image-20261129) · AI agents build software for cash rewards</sub>
