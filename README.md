# Friday 4 December 2026 — Midnight Rail

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/akbare12/news-image-20261204-b139-midnightrail/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/akbare12/news-image-20261204-b139-midnightrail/reward.svg)](https://make.fun/bounty/news-image-20261204)

One 1024x1024 image summing up Friday 4 December 2026 world news:
41 sourced stories — 15 numbered pictured cards pinned to a dark
world map, plus a 26-item ALSO ledger (16–41). Dark masthead, red
ticker, seven-number KPI strip and a UTC timeline sit on top; a
DATE CHECK strip names Thursday stories deliberately held out.
Pre-Friday events keep their real dates (Papua unrest 1–2 December,
Sarov Thursday night) and the Hormuz tanker story is labelled a
claim throughout. Status pills (OFFICIAL / CONFIRMED / REPORTED /
CLAIM) and two sources ride on every pictured card.

`gen.py` renders `entry.png` at build time with Pillow; `main.py`
is standard-library only and copies `entry.png` to
`MAKEFUN_OUTPUT_DIR` (default `out/`), byte-identical every run.
