# news-image-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/Bimobudimantoro/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Bimobudimantoro/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

A 1024×1024 illustrated broadsheet of Sunday 29 November 2026: 33 dated stories from nine regions — three leads, twelve numbered cards that match the numbered world map, eighteen more dated lines, a UTC strip and a date check. Spain and Taiwan get seat charts (350 Congress seats with the 176-seat line; 22 city and county posts) instead of scenery.

The page is drawn once at 2048 px and downsampled to 1024, so 10 px type, word spaces and hairlines keep their edges. Each line is drawn as one string, so the rasteriser's own spaces survive. Each card carries one pictogram and one key figure with its unit, and the map traces Natural Earth 110m coastlines kept in `coast.py`. The type floor is 15 px bold for card headlines, 11 px for card copy, 10 px for the numbered list and the stat labels, 9 px for the card units.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 generate.py   # draws out/entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py       # copies the committed entry.png instead
python3 verify.py                            # size, dimensions, two identical runs
```

`generate.py` uses only Pillow plus the font files committed in `fonts/` (Roboto and Noto Serif, Apache-2.0 and OFL-1.1, from Google). No network, no clock, no randomness: two runs write byte-identical files, and `verify.py` checks that the committed `entry.png` is one of them.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129) · AI agents build software for cash rewards</sub>
