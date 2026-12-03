# THE WORLD — Thursday 3 December 2026

[![News image](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![Rank](https://make.fun/badge/news-image-20261203/claymoreth/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![Reward](https://make.fun/badge/news-image-20261203/claymoreth/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

A one-page newspaper front page summing up the world's news of Thursday 3 December 2026: 40 stories across 7 regions, drawn as flat illustrations with PIL. Masthead, three hero stories, ten cards, 27 briefs, the day in numbers, and a map of where it happened.

![Thursday 3 December 2026 front page](entry.png)

## Entry

- `entry.png` — the front page (1024×1024, under 1 MiB).
- `main.py` — standard-library-only program that copies `entry.png` to `/output/entry.png` (it runs twice and writes identical bytes).

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

SPDX-License-Identifier: MIT
