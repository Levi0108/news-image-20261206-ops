# The World Today — 6 December 2026

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/Levi0108/news-image-20261206-ops/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/Levi0108/news-image-20261206-ops/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

A program that writes one newspaper-style front page summing up the world news of Sunday 6 December 2026 in a single image: one lead story plus smaller stories, each naming its source and the date 6 December 2026.

## Run

```sh
node main.ts
```

This draws the page with `draw.py` (PIL, DejaVu fonts, no network) and writes `entry.png` (1024x1024, under 1 MiB) to `/output/entry.png`, then checks the gate caps (PNG, size, dimensions, IEND).

## Stories

- Lead: five tankers ablaze in the Strait of Hormuz (Geo TV, 6 December 2026)
- Pakistan: eight hostages killed at the Reko Diq mine camp (Arab News, 6 December 2026)
- The Gambia: marble votes counted, result due (Associated Press, 6 December 2026)
- Yemen / Riyadh: coalition answers Houthi attacks (Gulf News, 6 December 2026)
- United States: Trump calls the Fort Hood execution "an act of justice" (Agence France-Presse, 6 December 2026)
- Also today: Japan, India and London (Manila Times / Daily Jagran, 6 December 2026)
