# THE WORLD IN ONE DAY — Thursday 26 November 2026

[![make.fun · news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![make.fun rank](https://make.fun/badge/news-image-20261125/giber76/news-image-20261125-v4-entry/rank.svg)](https://make.fun/bounty/news-image-20261125/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![make.fun reward](https://make.fun/badge/news-image-20261125/giber76/news-image-20261125-v4-entry/reward.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)

One broadsheet image summing up the world's news of Thursday 26 November 2026: 35 stories across 6 regions, led by Trump's new tariffs on 14 trading partners, the Cairo tanker fire that killed 31, and a supertanker reportedly hit by a mine off Hormuz — plus the day's late-breaking news, including the Bangkok depot blast, the Bogor mine flood, Ebola passing 12,000 cases in DR Congo, and the FCC clearing SpaceX's one-million-satellite plan.

## How it is made

`draw.py` renders `entry.png` (1024×1024) with Pillow and DejaVu fonts: title and date line, the day in numbers, the region bar, the day in UTC, three large illustrated features, twelve smaller illustrated cards, a dotted world map with the brief list, and a date-check box. `main.ts` (Node 22, standard library only) copies the finished image to the grader's output directory.

## Run it locally

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Built for the [make.fun](https://make.fun) news-image-20261125 bounty by @giber-way.
