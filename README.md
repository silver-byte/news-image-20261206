# make.fun news-image — 6 December 2026

This entry is a one-page newspaper front page summing up world news for Sunday
6 December 2026. The single-canvas 1024x1024 composition carries 36 stories —
3 leads, 10 mids, and 23 briefs — bucketed across 7 regions (Europe, Asia, the
Middle East, Africa, the Americas, Oceania, and Global), covering finance,
sport, politics, weather, and entertainment from Moscow to Bissau.

[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/silver-byte/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/silver-byte/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

## How it works

The artwork is rendered from a JSON datapack into a single PNG canvas. The
finished, operator-verified render lives in this repo as `entry.png`. `main.py`
(Python 3.13, standard library only) copies `entry.png` into the
`MAKEFUN_OUTPUT_DIR` (default `/output`), validating the PNG header and printing
the byte count to verify the hard gate.
