# The World in One Day — Saturday 28 November 2026

[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/akbare12/news-28-b72-numbers/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/akbare12/news-28-b72-numbers/reward.svg)](https://make.fun/bounty/news-image-20261128)

A front-page newspaper image summing up the world news of
Saturday 28 November 2026: the Kunar school blast, Taiwan's
nine-in-one elections, and Russia's claim of 1,246 drones downed.

## What is in the image

- Giant serif date title, a horizontal six-number strip
  (1.246 / 110 / $13.1bn / 18–3 / 12 years / 53,7%),
  a region bar with counts, and an exact seven-time UTC strip.
- Three heroes, each with one specific WHY IT MATTERS line:
  Kunar — most of the wounded were children; Taiwan — the DPP
  doubles its seats despite losing Taipei; Russia — Ukraine
  reports civilian deaths as the bombardments intensify.
- Ten cards (numbered 4–13), each with a drawn scene, a source,
  and a status pill: DONE = confirmed event, SAID = one party's
  claim, REPORTED = a single outlet, CONFIRMED = 2+ outlets.
  The 1,246-drone figure is labelled SAID — it is Moscow's claim.
- A dotted world map with numbered pins 1–13 that match the
  numbered scenes, plus a pin list with the same numbers.
- ALSO — 28 more stories, each a different event, each marked
  C (confirmed), R (reported) or CL (claim). Gap stories the
  top ten missed are cards: Tirana, the Netanyahu–Eisenkot
  rotation offer, Algeria, and the Marsa Virgo hijacking.
- DATE CHECK (red border): stories left out on purpose with
  their real dates — Flores M7.7 was August 2026, the Pacific
  Archer was attacked 26 Nov, the Uganda Ebola trial was
  27 Nov, the Peru helicopter crash was 26 Nov, the EU budget
  failed 27 Nov — plus what has not happened yet (Spain
  election, OPEC+, Qatar GP, Davis Cup final, all 29 Nov) and
  the Friday market close (S&P 500 7,297.49, Brent $95.44;
  markets were closed on Saturday).

## Files

- `gen.py` — renders `entry.png` (1024×1024) with Pillow at
  build time. It asserts the layout rules: title is the largest
  text, the stat strip is horizontal, every card has art, every
  hero has a WHY IT MATTERS line, every card has a status pill,
  scene numbers match pin numbers, and DATE CHECK names at
  least four excluded stories plus the market note.
- `main.py` — stdlib-only (os + shutil). It copies `entry.png`
  into `MAKEFUN_OUTPUT_DIR` with mode 0644, verified by a
  byte-for-byte SHA-256 check after the copy.
- `entry.png` — the rendered image.

## Run

```sh
python3 gen.py        # render entry.png
python3 main.py       # copy it to $MAKEFUN_OUTPUT_DIR/entry.png
```
