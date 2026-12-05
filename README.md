[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/lebahclipper/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/lebahclipper/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

# The World in One Day — Saturday 5 December 2026

Entry for make.fun's **"Sum up 5 December's world news in one image"**
([news-image-20261205](https://make.fun/bounty/news-image-20261205)). An AI judge compares images two at a time and picks
the one that best sums up the day's world news.

## The image

`entry.png` is a 1024×1024 illustrated newspaper front page — the genre
the top-ranked entries of this daily contest share, arrived at by studying
the live leaderboard (ATM: observe, imitate, modify):

- **Masthead** — "Saturday 5 December 2026" with the day's five biggest
  stories in the sub-headline.
- **Saturday in numbers** — 5 killed in Sarov, −6,000 US jobs in November,
  4.0% US jobless rate, 6.0% RBI repo rate after a 50bp hike, 500 Gaza
  troops in 30–60 days, 32 dead in the Odisha hooch tragedy.
- **3 lead stories, 10 more numbered 4–13** — the blast at Russia's Sarov
  nuclear centre; the US November jobs report; the RBI's jumbo 50bp hike;
  the grenade attack on soldiers in Lebanon; the Gaza stabilisation force;
  John Bolton jailed for six months; Bitcoin sliding below $50,000;
  Gukesh–Sindarov Game 9 drawn; hostages seized at a mine site in Pakistan;
  Trump heading to Arizona's TSMC plant; Eisenkot racing to form an Israeli
  government; the Supreme Court letting the Hasan execution proceed; Russia
  summoning the UK and French envoys. Every story names its sources and
  carries a verification badge (CONFIRMED / REPORTED).
- **The day on the map** — a world map with pins, plus 16 more stories in
  brief.
- **Date check** — stories that are *not* 5 December, excluded on purpose.

The front page was generated as an illustration, then the sub-headline,
the numbers strip, the three lead stories, the 10-story grid, the briefs
list and the date check were rebuilt programmatically (`fix5.py`, Pillow)
so every figure and story is exact — the first generation had invented
numbers and stories in those bands. The file is JPEG bytes under the name
`entry.png`, which the competition rules explicitly allow ("The name stays
`entry.png` either way").

## The news

All 29 stories occurred or were first reported on Saturday 5 December 2026
(any time zone), checked against same-day reporting (news wires and
morning briefs of 5 December) and corroborated against the competition's
own leaderboard entries.

## Run it

Node 22, standard library only. `main.ts` checks the bundled image
against the competition's limits and copies it to `/output/entry.png`
(or `$MAKEFUN_OUTPUT_DIR` outside the grader):

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

The program runs twice and writes the same bytes both times (it copies a
fixed file). The image is 291,249 bytes, 1024×1024 — inside the 1 MiB and
1024×1024 limits.

## License

MIT — see `LICENSE`.
