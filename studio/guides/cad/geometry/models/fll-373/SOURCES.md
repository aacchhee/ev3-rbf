# Rocking ice bird

Inspired by [FLLCasts material 373](https://www.fllcasts.com/materials/373-penguin-lego-mindstorms-robot). Independent classroom design by ev3-rbf contributors. This bird rocks on two rigid ankle splints. A single off-axis pin would let the foot swing freely. The added centre axle and lower pin constrain it to the rotor. Keep the flippers away from the splints. The long toe bars widen the support near the front. All 13-hole rails, toe bars and heel angles start on the same level. The motors sit behind the display.

Two motor leads and one sensor lead are separate. Check that the head cable cannot pull the neck down. The illustrated neutral position is for assembly. Free walking, balance and the safe range of powered rocking are unverified.

## Rebuild

From the directory above this one, use Python 3.11+, NumPy and Node 22.15+. SCRATCH must contain the pinned `ldraw-library.zip` from [prepare.py](../../../prepare.py).

```sh
python -B fll-373/assemble.py SCRATCH
python -B ../check.py SCRATCH/ldraw-library.zip fll-373/model.ldr
python -B check_fieldguide.py --replay SCRATCH fll-373
```

[Assembly](BUILD.md) · [Loose parts](parts.md) · [LDraw credits and notices](credits.json) · [LEGO Education surveys](https://education.lego.com/en-gb/product-resources/mindstorms-ev3/downloads/whats-in-the-box/). Compare against one 45544 and one 45560. Cables, batteries and stickers are outside the rigid count. The digital pose has no physical test.

## Illustrated guide

Open [guide.qmd](guide.qmd) with Quarto or read [the illustrated sequence](BUILD.md). See the [kit comparison](kit.md) for counts and additional parts. From the parent directory run `python -B wildlife.py fll-373` after rebuilding the plates. Preview with `quarto preview fll-373/guide.qmd`.

## Assembly order

The pictures show the position of each part in the finished joint. Where a caption asks you to keep a layer loose, set the parts aside in the illustrated orientation. Press the sides together only at the step specified. Seat a collared pin in one layer before adding the next. Never force the stop ring through a hole. This sequence still needs a physical fit check.
