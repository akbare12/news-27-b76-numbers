# Friday 27 November 2026 — The World in One Day

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/akbare12/news-27-b76-numbers/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/akbare12/news-27-b76-numbers/reward.svg)](https://make.fun/bounty/news-image-20261127)

A one-page newspaper front page summing up Friday 27 November 2026 in
38 stories across 7 regions — the biggest drone night of the war in Ukraine,
China's +4.2% stock surge, and New Zealand's hung 65–65 parliament.

## How it reads

- **Giant serif date** — "Friday 27 November 2026" dominates the page.
- **Numbers band (navy, above the heroes)** — 155 drones · 83 jet-powered ·
  65–65 · +4.2% · $97.71 · 2,000 Canary arrivals.
- **Three equal heroes** — 01: 155 drones hit Ukraine overnight (83
  jet-powered Shaheds, 110 shot down, 27 sites hit); 02: China stocks jump
  +4.2%, the biggest one-day surge in two years; 03: New Zealand hung 65–65,
  Opportunity (7) kingmaker — no bloc reaches 66 to govern.
- **12 illustrated cards (4×3)** — Hormuz oil, the failed EU summit, UK
  drones, Latvia, Yefremov, Crimea, the Thanksgiving storm, Nvidia chips,
  Ebola, the Mecca pact, Jazan (Thu 26 Nov) and Gaza (Thu 26 Nov).
- **ALSO** — 23 more briefs, bottom-left in two columns.
- **Dotted tan world map** (bottom-right) with numbered pins on the cities
  they label, plus a red-bordered **DATE CHECK**: stories left out on purpose
  (COP31 22 Nov, Macy's 25 Nov, Trump tariffs 25 Nov, Houthi Ras Tanura
  25 Nov, IRGC Hormuz claim 25–26 Nov, SpaceX Starmind 25 Nov) and what is
  not yet decided (EU summit 17–18 Dec, NZ government formation, COP31
  final vote).
- **HOW SURE legend** — OFFICIAL = authority, CONFIRMED = 2+ outlets,
  REPORTED = 1 outlet, CLAIM = one side, unverified. Every card carries its
  source and a C / R / O badge.
- **No clipped text** — every headline auto-fits its card (serif 10→9→8 as
  needed) and the DATE CHECK "NOT YET" line wraps to two lines, so no
  headline or list item runs past the right edge of the page.

## Files

- `entry.png` — the rendered front page (1024×1024, under 1 MiB).
- `gen.py` — renders `entry.png` with Pillow at build time.
- `main.py` — stdlib-only entrypoint: copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (direct `shutil.copyfile`, mode 0644).
  No temp files, no replace, no chmod of any directory.
- `gen.py` also asserts the page while rendering: the date title is the
  largest text, 6 numbers in the band, art on every card, a dotted/tan map
  (never a green schematic), pins on their labelled cities, 38 stories
  in 7 regions, and every headline / DATE CHECK item / footer line fits
  inside its box (no text runs past the page edge).

## Sources

AP, Reuters, AFP, RNZ, Kyiv Post, Brief Daily, OpenChronicle. Scenes are
drawn illustrations, not photographs. All facts are for 27 November 2026
unless labelled otherwise (Thu 26 Nov / 25 Nov).

## License

MIT — see `LICENSE`.
