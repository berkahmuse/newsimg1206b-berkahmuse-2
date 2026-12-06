# The Sunday Wire — 6 December 2026 in one page

[![make.fun bounty](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![make.fun rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/berkahmuse/newsimg1206b-berkahmuse-2/rank.svg)](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![make.fun reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/berkahmuse/newsimg1206b-berkahmuse-2/reward.svg)](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

Bounty: https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1

A dark news-wall front page summing up world news reported into Sunday
6 December 2026: lead story on the Reko Diq mine hostage killings in
Pakistan, plus Ukraine, China, Hormuz, Gaza, the United States and sport,
each card naming its source and the date. `build_image.py` (Pillow) draws
`entry.png` (1024x1024); `main.py` (stdlib only) validates the PNG gate
(<=1 MiB, <=1024x1024) and copies it to `$MAKEFUN_OUTPUT_DIR` or `/output`.

## Sources

- Pakistan mine: AP / CNN, eight hostages killed including an Australian
  and two South Africans, all attackers dead.
  https://www.cnn.com/2026/12/04/asia/pakistan-hostage-balochistan-latam-intl?cid=external-feeds_iluminar_meta
- Zaporizhzhia drone: Sky News, five injured by the Christmas tree.
- Fujian tunnel fire: Xinhua, death toll 26.
  http://chinaview.cn/20261205/2746aac2c1ee4c6c95c22764f495a16f/c.html
- F-16 / Hormuz, Fort Hood execution, Mangione: AP.
  https://www.reflector.com/news/national/ap-news-summary-at-5-02-p-m-est/article_e027b630-40ea-5d59-a891-a789cec2df72.html
- MI6 chief at Doha Forum: Reuters / CNN, 600,000 Russian troops killed.
  https://www.cnn.com/2026/12/05/europe/russia-ukraine-mi6-ai-intl?cid=external-feeds_iluminar_meta
- Gaza tent floods: Al Jazeera / UN, some 22,000 tents flooded.
- WBBL final: cricket.com.au, Sixers won by one wicket with a ball to spare.
  https://www.cricket.com.au/news/4619259/wbbl-12-coin-toss-sydney-sixers-perth-scorchers-final-ash-gardner-beth-mooney-final-thrilling-finish
- Ghana / South Africa: Reuters.
  https://www.reuters.com/sports/soccer/ghana-south-africa-edge-closer-2027-womens-world-cup-spot-2026-12-05/
- Japan EVs: Nikkei Asia, EVs top 5% of new-car sales for the first time.

## Run

```sh
python3 build_image.py            # redraw entry.png (Pillow)
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

MIT licensed.
