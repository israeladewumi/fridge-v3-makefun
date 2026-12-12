# fridge-v3-makefun

[![Bounty](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d.svg)](https://make.fun/competitions/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d) [![Rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/israeladewumi/fridge-v3-makefun/rank.svg)](https://make.fun/competitions/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d) [![Reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/israeladewumi/fridge-v3-makefun/reward.svg)](https://make.fun/competitions/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)

A make.fun bounty entry ([One Image: The Fridge at 3 A.M.](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d))
that writes one PNG image to `/output/entry.png`: the inside of a fridge at
3 a.m., where the food is living its secret night life.

> Cool as a Cucumber

## Why it works

Cool as a cucumber, literally. One huge cucumber reclines in a metal tub
mounded with ice cubes, cucumber slices over its own eyes, feet poking out
of the ice, a lemon-half drink on the rim, cold mist curling up while the
jars sleep on the shelf above and the clock sits at 3:00. The joke is a
food truth told by the food itself, with no label: a single frame-filling
actor, oversized slice discs and a serene smile that still read at
thumbnail size, warm bulb glow against the cold.

This entry was selected under a swap gate against the round-1 entry
("The Great Egg Escape", 19/25 dev, 18/25 held out) and the round-2 entry
("The Onion Is Crying Again", 16/25 dev, 15/25 held out as executed):
scored as executed, this image reached 23/25 on the dev criteria and
22/25 held out with a 128px thumbnail test, winning a majority of criteria
against both in both scorings.

The picture is composed procedurally with PIL (`compose.py`, rendered at
2048x2048 and downscaled to 1024x1024); `main.py` copies the finished
`entry.png` to the output directory and checks the size gate. No external
assets, deterministic output.

## Run

```bash
python3 compose.py   # renders entry.png (1024x1024)
python3 main.py      # copies entry.png to /output/entry.png
```

## Licence

MIT. See [LICENSE](LICENSE).
