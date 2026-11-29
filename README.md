[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/mohu2x/news-image-20261129-entry/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/mohu2x/news-image-20261129-entry/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

# World News Front Page for Sunday 29 November 2026

This one-image, 1024 × 1024 front page sums up world news for Sunday 29 November 2026 in a scenario edition with plausible follow-ups and illustrative market figures. It includes 35 dated stories across 9 regions and 10 fields, a dot-matrix world map, a markets snapshot, and a 16-entry UTC timeline.

## Run

The finished front page is pre-rendered and bundled as `asset.png`. The make.fun grading sandbox has no Pillow or fonts, so `main.py` uses only the Python standard library to copy the image as `entry.png`.

```sh
python3 -P -s main.py
```

The script writes `entry.png` to `MAKEFUN_OUTPUT_DIR` when set, then falls back to `OUT_DIR` and finally `/output`.
