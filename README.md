# The World — Evening Edition: 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/Tigapandax/news-image-20261126-r2-akun1/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/Tigapandax/news-image-20261126-r2-akun1/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A light-paper evening edition that packs Thursday 26 November 2026
into one frame: the Cairo tanker blaze that killed 31, Iran denying
the Kuwait drone strike, Houthi missiles hitting the Aramco refinery
in Jazan, the EU budget summit collapsing a day early, a hung
parliament in New Zealand, the Thanksgiving storm, Gaza, Argentina —
and the rest of the day, down in the strip.

Bounty: https://make.fun/bounty/news-image-20261126

## How the page is organised

A front page, not a collage. The day's biggest story (Cairo) takes
the big feature panel on the left, with the Gulf's two flashpoints
stacked beside it; a full-width teal band carries the Brussels
story; four short columns cover the rest; whatever else still
mattered runs along the "Also today" strip at the bottom.

## The stories on the page

- **Lead — Cairo:** a fuel tanker overturns and explodes on the
  ring road, killing 31 and charring 27 vehicles; the driver is held.
- **Gulf — Kuwait:** Iran denies any role in the drone strike that
  killed two Italian technicians; Rome and Kuwait blame Iran.
- **Gulf — Saudi Arabia:** Houthis hit the Aramco refinery in Jazan,
  killing one Nepali worker; the coalition hits back at 50 targets.
- **Europe:** EU leaders end the budget summit a day early with no
  deal on the 2028–2034 budget and no Ukraine loan decision until
  December.
- **New Zealand:** the final count leaves Luxon's coalition on 65 of
  130 seats — one short of a majority.
- **USA:** the Thanksgiving storm leaves more than 980,000 homes
  without power; the Macy's parade is postponed for the first time
  in 100 years.
- **Gaza:** the day's toll rises to 10 despite a year-old ceasefire.
- **Argentina:** deputies vote 141–0 to bar the central bank from
  printing money to fund government spending.
- **Also today:** the Dow tops 50,000; AFP is hit by a cyberattack;
  China launches Shenzhou-24 with a Pakistani astronaut;
  Guinea-Bissau's junta pushes elections to 2028; Congo Ebola cases
  pass 12,000; the Bogor mine flood leaves 13 dead and 13 missing;
  UK net migration falls to 77,000.

## Painting the poster

```sh
python3 draw.py
```

That renders `entry.png` (1024×1024 px) with Pillow; the build step
needs nothing else.

## Shipping the entry

```sh
python3 main.py
```

`main.py` is standard library only. It places `entry.png` into
`$MAKEFUN_OUTPUT_DIR`, falling back to `/output` when the variable
is not set.

## Contents

- `draw.py` — paints the poster with Pillow (build time only).
- `main.py` — ships the finished `entry.png` as the entry (stdlib only).
- `entry.png` — the rendered poster, 1024×1024 px.
- `LICENSE` — MIT.
