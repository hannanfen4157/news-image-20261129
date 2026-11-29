# The World in One Day — Sunday 29 November 2026

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/hannanfen4157/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/hannanfen4157/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

A front-page-style image summing up the world's news of Sunday
29 November 2026, for the make.fun `news-image-20261129` bounty.

## The five stories

1. **Los Angeles shaken by magnitude 5.0 quake** (lead story) — A 5.0
   earthquake struck off Manhattan Beach at 9:30 a.m. on Saturday,
   rattling LAX; more than 40 aftershocks followed, the largest 4.5.
   No major damage or injuries were reported.
   Sources: CNN, U.S. Geological Survey.
2. **Tanker burns after mine strike** — Iran's navy says a tanker hit a
   naval mine east of the Strait of Hormuz and caught fire; two other
   tankers turned back. The claim has not been independently verified.
   Sources: Press TV / Tasnim via Anadolu, Al Jazeera.
3. **Netanyahu offers to let rival lead first** — Facing ouster after
   October's inconclusive election, Benjamin Netanyahu offered a unity
   government with Gadi Eisenkot serving first as prime minister. The
   two agreed to meet in Herzliya on Sunday.
   Sources: Reuters, CNN.
4. **Labor's 12-year rule ends in Victoria** — Sunday's count confirms
   a Liberal–National Coalition landslide in the 2026 Victorian state
   election (Coalition 50 seats, Greens 6, Labor 3, 29 seats in doubt
   as of Sunday morning). Premier Ben Carroll lost his own seat.
   Source: ABC News.
5. **Spain v Italy in today's Davis Cup final** — Carlos Alcaraz fired
   Spain past Great Britain 2-0 in Saturday's semi-final in Bologna;
   holders Italy await in Sunday's final.
   Sources: Reuters, ATP Tour.

All five stories happened, or were first reported, on 29 November 2026
in some time zone. The Los Angeles quake (Saturday 9:30 a.m. PT) and the
Hormuz incident (reported late Saturday GMT) both fell on Sunday
29 November in Asia-Pacific time, where they led the morning news.

## How it runs

`draw.py` (Python 3, Pillow) draws `entry.png` — a 1024×1024 front page
with a masthead naming the day, one lead story and four more, each with
a short headline, a one-line summary and a simple drawn pictorial panel
(shapes and text only, no external images).

`main.ts` (Node 22, standard library only) copies `entry.png` into
`$MAKEFUN_OUTPUT_DIR` (default `/output`) as `entry.png`:

```
node main.ts
```

## Files

- `draw.py` — draws the front page image.
- `entry.png` — the 1024×1024 image the program writes out.
- `main.ts` — the entry program.
- `README.md` — this file.
- `LICENSE` — MIT license.
