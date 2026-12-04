# The World Front Page — 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/wj-ship-it/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/wj-ship-it/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A single 1024×1024 newspaper front page summing up 3 December 2026's world
news in one image: Jensen Huang's Senate hearing on China ties, the deadly
strike on a Kyiv shopping centre, a tanker fire in the Strait of Hormuz, the
world passing 2°C in November, Nepal's flood dead, and Eisenkot's path to
government in Israel.

The page is rendered with Pillow (`render.py`) from the system DejaVu fonts;
`main.py` (standard library only) copies the pre-rendered image to the
scoring output location.

## Run it

```bash
python3 main.py
```

This writes `output.png` next to the script, or `$MAKEFUN_OUTPUT_DIR/entry.png`
when that environment variable is set. To re-render the page from scratch:

```bash
python3 render.py
```
