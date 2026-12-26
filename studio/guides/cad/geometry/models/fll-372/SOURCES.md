# Six-foot gear crawler

Inspired by [material 372](https://www.fllcasts.com/materials/372-anty-lego-mindstorms-robot-that-behaves-like-an-ant) by FLLCasts. The mechanism, placement and sequence below are original design choices. Use this build as a separate design.

A six-foot crawler with two stationary skids and two driven pairs. Use two motor leads and one sensor lead. Three 40-tooth wheels on each side have 100 LDU pitch spacing. The centre drives both outer wheels in the same direction. A pair of equal 20 LDU eccentric offsets keeps each side link horizontal. Time the sides half a turn apart. Keep each pair level and check port access before installing the outside links. Additional 40-tooth gears are required.

A raised foot can pass a fixed skid laterally. Ground friction, tipping, cable slack and actual gait require a physical check. Leave both motors unpowered.

## Rebuild

From the directory above this one, use Python 3.11+, NumPy and Node 22.15+. SCRATCH must contain the pinned `ldraw-library.zip` from [prepare.py](../../../prepare.py).

```sh
python -B fll-372/assemble.py SCRATCH
python -B ../check.py SCRATCH/ldraw-library.zip fll-372/model.ldr
python -B check_fieldguide.py --replay SCRATCH fll-372
```

[Assembly](BUILD.md) · [Loose parts](parts.md) · [LDraw credits and notices](credits.json) · [LEGO Education surveys](https://education.lego.com/en-gb/product-resources/mindstorms-ev3/downloads/whats-in-the-box/). Compare against one 45544 and one 45560. Cables, batteries and stickers are outside the rigid count. The digital pose has no physical test.

## Illustrated guide

Open [guide.qmd](guide.qmd) with Quarto or read [the illustrated sequence](BUILD.md). See the [kit comparison](kit.md) for counts and additional parts. From the parent directory run `python -B wildlife.py fll-372` after rebuilding the plates. Preview with `quarto preview fll-372/guide.qmd`.

## Assembly order

The pictures show the position of each part in the finished joint. Where a caption asks you to keep a layer loose, set the parts aside in the illustrated orientation. Press the sides together only at the step specified. Seat a collared pin in one layer before adding the next. Never force the stop ring through a hole. This sequence still needs a physical fit check.
