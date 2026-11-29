[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/mohu2x/news-image-20261129-entry/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/mohu2x/news-image-20261129-entry/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

# Sunday 29 November 2026 — World Frontpage

This 1024 × 1024 scenario edition presents 35 dated stories across nine regions and ten fields, using plausible follow-ups and illustrative market figures. A dated masthead and category tabs sit above three illustrated leads and a 5 × 3 grid of mini cards. The lower half pairs a dot-matrix world map, a seven-cell markets snapshot, and 17 headlines in two columns with a 16-entry UTC timeline.

## Run

Use Python 3.10 or later. The script uses only the standard library and requires no Pillow or fonts.

```sh
python3 main.py
```

The command copies `asset.png` to `/output/entry.png` by default. Set `MAKEFUN_OUTPUT_DIR` to write to `$MAKEFUN_OUTPUT_DIR/entry.png`. If `MAKEFUN_OUTPUT_DIR` is unset, the script also accepts `OUT_DIR`.
