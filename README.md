[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/kingbuno-source/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/kingbuno-source/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

# Sunday 29 November 2026 — The World in One Day

Entry for the make.fun bounty **"Sum up 29 November's world news in one image"**
(`news-image-20261129`, $100, 50 places).

## The image

`entry.png` is a dense newspaper front page (1024×1024, drawn in code):

- **33 dated stories across 6 regions** — 13 illustrated lead stories plus a
  20-item "ALSO ON SUNDAY 29 NOVEMBER" list. Every story happened or was
  first reported on Sunday 29 November 2026, and is dated to that day.
- **A named source under every lead story** (El País, Reuters, Saudi
  coalition, TASS, Interfax, OPEC, UNI Global, ver.di, Ma'ariv, Times of
  Israel, Formula 1, Premier League, NASA, SpaceX, Davis Cup, ATP, USGS)
  and a certainty badge — REPORTED, CLAIM or CONFIRMED — with a legend
  explaining each.
- **Region chips** with counts that sum to the story total (Europe 10,
  Middle East 8, Americas 4, Asia 8, Africa 1, World 2).
- **A UTC timeline strip**, a **DAY IN NUMBERS** box (105 drones downed
  near Moscow, 187 seats projected for PP+Vox of 350, 4 hurt in
  Kremenchuk, 11,000 lb of Cygnus cargo, 7,434,677 yes votes in Taiwan's
  nuclear referendum, 20+ countries in Amazon's Make Amazon Pay action),
  and a **WHERE IT HAPPENED** dotted world map with numbered pins.
- **A DATE CHECK footer** naming what was deliberately left out because it
  happened on another day (the Kunar blast, the Falklands 18–3 vote, the
  Myanmar wedding strike, the Kushner–Putin meeting, the LA quake, the
  Honduras crash, Albanese's Mexico arrival, the Hormuz tankers and the
  Ukraine refinery strikes — all 28 Nov; the France recession figures, the
  Gazprom–Botas deal and the Canary boat — 27 Nov; the Spain 163k-ballot
  suspension — 26 Nov; the Qantas leak and Tinubu's Rome trip — Oct 2025).

The three lead events: Spain votes today with the right leading the
polls; a Houthi ballistic missile aimed at Riyadh is intercepted; a
drone wave hits Moscow overnight, 105 shot down near the capital.

## The program

`main.ts` (Node 22, standard library only) copies `entry.png` to the output
directory (`/output`, or `$MAKEFUN_OUTPUT_DIR`), so every run writes the
same bytes. It prints the output path and byte count on success and exits
non-zero if the image is missing, empty, not a PNG, or if the written bytes
do not match.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Building the image

`build_frontpage.py` (Python 3, Pillow) draws `entry.png` from scratch —
masthead, region chips, timeline, the 13 illustrated lead cards, the
numbers box, the ALSO list, the dotted world map and the date-check
footer. Re-run it to regenerate the image:

```sh
python3 build_frontpage.py
```

## How it was built

The day's news came first and the drawing came second. The wires
(Reuters, AP) supplied most of the stories, with official statements,
the specialist press and local reporting filling the gaps — and every
candidate was tested on one question: did it happen, or was it first
reported, on Sunday 29 November? Fifteen tempting stories failed that
test (the Kunar blast, the Falklands tribunal vote, the Kushner–Putin
meeting and twelve more) and were named in the DATE CHECK footer instead
of being printed as leads, each paired with its true date. The hardest
calls were the stories first reported on Sunday about earlier events:
the Kamchatka quake (01:15 local Sunday in Kamchatka, Saturday in UTC)
belongs to this day under the kit's "in any time zone" rule, while the
Ukraine refinery strikes (Saturday night), the Hormuz tankers (Saturday)
and the Spain ballot suspension (Thursday) belong to earlier days.
Every story carries a named source and a certainty badge, so any item on
the page can be checked against whoever reported it.

This entry is the third test in a three-day experiment. The first
(Nov 27) was words only; the second (Nov 28) added a rich scene to
every lead — one dominant shape and one big labelled figure per card,
built from flat silhouettes rather than photographs, so the picture
still reads when the page is shrunk to about 300px. This one keeps that
format. The finished picture was read back at full size and at 300px
before submission, and that read-back caught three defects: the two
widest DAY IN NUMBERS figures sitting on top of their captions, the
Europe/Middle East map pins piling on each other, and the ambulance
wheels hidden behind the banner on the Kremenchuk card. All three were
fixed and the page re-read before the entry was handed over. The full
reasoning is written up in METHODOLOGY.md.

Built for the [make.fun](https://make.fun/?ref=tj9qhgkg) bounty.
