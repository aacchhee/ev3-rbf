# Bevel-wing walking bird

Original design and instructions by ev3-rbf contributors. [FLLCasts material 646](https://www.fllcasts.com/materials/646-alice-the-rooster-robot-built-with-lego-mindstorms-ev3) inspired the animal and its movement. This is an independent design with a different structure and a new assembly sequence. No affiliation or endorsement is implied. [FLLCasts terms](https://www.fllcasts.com/terms_of_use) apply to the linked material.

## Ankle geometry

Each foot uses two parallel 15L runners. The front pair of 11L links pivot on a motor rib. The rear pair of 5L links pivot on offset rotor holes. With both heels down, the pivots on each runner are eight holes apart by centre distance. The generator solves for the common resting plane. The motor axes run left to right.

## Wing drive

The head motor turns a pair of 12-tooth bevel gears. One transverse axle drives both wings together. The new upright posts and rigid drive replace any need for a flexible wing linkage. Keep all three leads away from the ankle links and off the gears.

The geometry represents a supported pose. Gear engagement under load, safe wing travel, balance, gait and wiring clearances still need physical checks. Do not assume a full revolution is clear.

The inspiration lists LEGO Education EV3 sets 45544 and 45560. [Parts](parts.md) counts each rigid placement in this design, including both sides. Flexible leads, batteries and stickers are omitted. [LDraw authors and licences](credits.json) cover the rendered part shapes.

From the models directory run `python -B fll-646/assemble.py SCRATCH` with the pinned LDraw archive in SCRATCH. Verify with `python -B check_fieldguide.py --replay SCRATCH fll-646`.

## Illustrated guide

Open [guide.qmd](guide.qmd) with Quarto or read [the illustrated sequence](BUILD.md). See the [kit comparison](kit.md) for counts and additional parts. From the parent directory run `python -B wildlife.py fll-646` after rebuilding the plates. Preview with `quarto preview fll-646/guide.qmd`.

## Assembly order

The pictures show the position of each part in the finished joint. Where a caption asks you to keep a layer loose, set the parts aside in the illustrated orientation. Press the sides together only at the step specified. Seat a collared pin in one layer before adding the next. Never force the stop ring through a hole. This sequence still needs a physical fit check.
