[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/salikamarlisa3-cell/global-edition-news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/salikamarlisa3-cell/global-edition-news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# The World in One Day — Friday 27 November 2026

Entry for **[news-image-20261127](https://make.fun/bounty/news-image-20261127)** on make.fun. One page sums up the day: **57 verified
stories** (every one cited in [SOURCES.md](SOURCES.md)), 16 of them drawn
as flat scene panels and pinned on a schematic dot-matrix world map, a
UTC timeline, a by-the-numbers band of the day's own figures, a status
chip on every story (CONFIRMED / OFFICIAL / REPORTED / CLAIM / ONGOING),
and an itemised date check that names what was held out, with dates.

The day's signature stories lead the page: an Iranian drone strike in
Kuwait kills two Italian technicians, Trump unveils tariffs on 14
economies, the Macy's Thanksgiving parade is postponed by a nor'easter,
Congo's Ebola outbreak passes 12,000 cases, two tankers are hit by mines
near Hormuz (an IRGC claim, printed as CLAIM, not fact), and a Bogor
gold-mine flood leaves 13 dead and 13 trapped. All scenes are drawn, not
photographed — the poster says so on its face.

## How it is built

- `build_poster.py` authors the page as SVG from the story data and
  emits `poster.svg` (a build artifact — deliberately not committed, so
  generated lines never dilute the authored source).
- `generate.mjs` renders `poster.svg` to `entry.png` (1024×1024) with a
  local Chromium headless shell. No network, no external references.
- `main.ts` is the competition program: it only delivers `entry.png`
  byte-for-byte to the output directory and verifies the copy.

## Run

```
node generate.mjs   # rebuild entry.png from the story data
```
