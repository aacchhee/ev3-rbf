# Snow scout · independent EV3 adaptation

Inspired by [material 431](https://www.fllcasts.com/materials/431-polar-bear-lego-mindstorms-ev3-robot-that-looks-like-a-polar-bear) by FLLCasts. The mechanism, placement and sequence below are original design choices. Use this build as a separate design.

An original wheeled bear rover with two independently driven front wheels, two free rear wheels and a push-button muzzle. The side posts support the display and the open face frame carries two sensors. All four tyres have 70 LDU nominal radius. Check the head balance and leave slack for two drive and two sensor cables. No powered jaw or walking gait is used.

## Rebuild

From the directory above this one, use Python 3.11+, NumPy and Node 22.15+. SCRATCH must contain the pinned `ldraw-library.zip` from [prepare.py](../../../prepare.py).

```sh
python -B fll-431/assemble.py SCRATCH
python -B ../check.py SCRATCH/ldraw-library.zip fll-431/model.ldr
python -B check_fieldguide.py --replay SCRATCH fll-431
```

[Assembly](BUILD.md) · [Loose parts](parts.md) · [LDraw credits and notices](credits.json) · [LEGO Education surveys](https://education.lego.com/en-gb/product-resources/mindstorms-ev3/downloads/whats-in-the-box/). Compare against one 45544 and one 45560. Cables, batteries and stickers are outside the rigid count. The digital pose has no physical test.

## Illustrated guide

Open [guide.qmd](guide.qmd) with Quarto or read [the illustrated sequence](BUILD.md). See the [kit comparison](kit.md) for counts and additional parts. From the parent directory run `python -B wildlife.py fll-431` after rebuilding the plates. Preview with `quarto preview fll-431/guide.qmd`.
