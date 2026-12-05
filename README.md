# news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/luckyind2020/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/luckyind2020/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A single image that sums up the world news of **Saturday 5 December 2026**,
drawn as a newspaper front page — *THE WORLD TODAY*.

The lead story is Kim Jong Un concluding his first state visit to China and
meeting Xi Jinping. Around it: the fatal fire at Russia's Sarov nuclear
research centre, Russian strikes on Kyiv that killed 25 and damaged the
German embassy, winter rains flooding Gaza's displacement camps, the UN's
$2.8bn famine appeal for the Horn of Africa, a supersized El Niño persisting
into 2027, Gukesh drawing Game 7 of the World Chess Championship, and the
RBI hiking India's repo rate 50bps to 6%. A footer strip notes World Soil
Day, Spain's election result and the Nobel Peace Committee shake-up.

## How it works

- `draw.py` renders the front page with Pillow (DejaVu fonts) into
  `entry.png` — 1024×1024, well under the 1 MiB limit. It is deterministic:
  fixed layout, fixed text, no clock, no network.
- `main.ts` (Node 22, stdlib only) copies `entry.png` beside it into the
  output folder, validates the PNG magic bytes and the 1024×1024 size,
  refuses files over 1 MiB, then reads the output back and verifies it is
  byte-for-byte identical to the source. Two runs write identical bytes.

## Run it

```sh
# regenerate the image (optional; entry.png is committed)
python3 draw.py

# run the entrypoint (from any directory)
MAKEFUN_OUTPUT_DIR=/tmp/out node main.ts
# -> writes /tmp/out/entry.png
```
