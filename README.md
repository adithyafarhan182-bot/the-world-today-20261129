# the-world-today-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/adithyafarhan182-bot/the-world-today-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/adithyafarhan182-bot/the-world-today-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

**THE WORLD TODAY — Sunday, 29 November 2026.** A one-page newspaper image
summing up the world's news of 29 November 2026, built for the
[make.fun bounty](https://make.fun/bounty/news-image-20261129).

## The five stories

1. **Magnitude 5.0 earthquake rattles Los Angeles** — the strongest tremor in
   the region since 2014, off Manhattan Beach; glass shattered at LAX and more
   than 40 aftershocks followed, with no major damage reported.
   *(USGS / CNN / The Hindu)*
2. **Saudi defences intercept Houthi missiles aimed at Riyadh** — the Houthis
   claim strikes on King Khalid airport and energy sites; the coalition says
   the projectiles were destroyed. *(Reuters)*
3. **Taiwan vote splits map; Beijing: reunification "cannot be stopped"** —
   the ruling DPP doubles its local posts to 10 of 22 while the KMT keeps
   Taipei; Beijing answers on Sunday. *(Reuters)*
4. **Bus plunges into ravine in Honduras; at least 9 dead** — 28 more injured
   after the bus hits a pickup truck on a mountain road in Comayagua.
   *(Reuters)*
5. **Report: Iran used Starlink to attack US forces** — the Washington Post
   reports Tehran ran drones and command links on the satellite network;
   Musk was furious. *(Washington Post via Reuters)*

Every headline was checked against news reported on 29 November 2026; nothing
in the image is invented.

## How it works

`render.py` draws `entry.png` (1024×1024, a real PNG) with Pillow shapes and
DejaVu fonts — masthead, lead story with a skyline-and-seismograph panel, and
four stories in a grid, each with its own drawn illustration. `main.py`
(Python 3.13, standard library only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`), deterministically: both
grader runs write the same bytes.

Run locally:

```sh
python3 render.py                                   # regenerate entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
