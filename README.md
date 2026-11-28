# WORLD — 28 November 2026

[![make.fun bounty](https://img.shields.io/badge/make.fun-news--image--20261128-blue)](https://make.fun/bounty/news-image-20261128)

Entry for the make.fun bounty [news-image-20261128](https://make.fun/bounty/news-image-20261128)
— "Sum up 28 November's world news in one image".

## Design: MAGAZINE COVER + INDEX

A bold magazine-cover lead over a numbered index grid of all 40 stories
from Saturday 28 November 2026, across 8 regions:

- **Masthead** — "WORLD", Saturday 28 November 2026, 40 stories · 8 regions.
- **Hero cover line** — the day's lead: the blast beside an Afghan school
  in Asadabad, Kunar, that killed seven students and injured ~100.
- **"ALSO INSIDE" cover-line strip** — five more front-page teasers
  (drones over Ukraine, the missile aimed at Riyadh, Victoria's election
  upset, Taiwan's vote, the markets' best week in a year).
- **The Index** — all 40 CORE stories, numbered 01–40, each with its
  region colour tag, every story dated 28 November 2026.

## How it works

- `gen_image.py` — PIL renderer (never run by the grader) that draws
  `entry.png` deterministically: two runs produce byte-identical output.
- `main.py` — stdlib-only entry point. It copies the pre-rendered
  `entry.png` into `$MAKEFUN_OUTPUT_DIR` after verifying the PNG magic
  bytes, the exact 1024×1024 dimensions, the IEND trailer, and the
  ≤1 MiB size limit.
- `entry.png` — 1024×1024, ~155 KiB, all 40 stories legible.

## Reproduce

```sh
python3 gen_image.py          # renders entry.png (deterministic)
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

## Topics

news, world-news, infographic, magazine-cover, 28-november-2026, make-fun
