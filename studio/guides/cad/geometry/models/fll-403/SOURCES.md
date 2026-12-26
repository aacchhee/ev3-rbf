# Twin Deck · Boomer · 403

Original teaching variant by ev3-rbf contributors. The [FLLCasts material 403](https://www.fllcasts.com/materials/403-boomer-car-with-two-driving-large-motors-built-with-lego-mindstorms-ev3) supplies the teaching problem. Two separate large motors drive the rear wheels. A medium motor steers in the [creator’s program](https://www.fllcasts.com/programs/oty0en-ev3-g-myblock-for-moving-the-boomer). The dimensions, placements, assembly order, drawings and text here describe our own design. No source artwork or instruction pages are included.

## Why this arrangement

A removable deck spans separate motor towers. Each 7L shaft and its two retainers are accessible from its own side. There is no buried drive coupling. The front assembly pivots as a unit.

## Drive and steering checks

At steps 1–3 the centres are at x = ±80 LDU. The shafts occupy the intervals 50–190 and −190 to −50. A 100 LDU central space precludes coupling the outputs. Each rim faces out, with its hub gripped between bushes. Do not pull the frame up by a single wheel.

The two front wheels share an axle in three round bores. The steering shaft enters the rear cross of the central block. Centre it with both beams parallel to the rear axle. The proposed pivot has one module of offset. The wheels roll together and may scrub on high-grip surfaces. Do not infer a safe motor travel or a calibrated zero from the drawing.

Use three motor leads. The example program assigns steering to A and the two drives to B and C. Check the chosen side assignment separately. Route plugs before lowering the brick. Cable bends, motor torque, pin friction, steering stops, traction and weight under load remain untested. This is an offline design study.

## Rebuild

Use the ZIP pinned by [prepare.py](../../../prepare.py) in a scratch folder as ldraw-library.zip. From this directory run the following.

```sh
python -B assemble.py SCRATCH
python -B ../../check.py SCRATCH/ldraw-library.zip model.ldr
python -B ../check_fieldguide.py --replay SCRATCH fll-403
quarto render guide.qmd --to html
```

[Step and part list](BUILD.md) · [Kit comparison](kit.md) · [LDraw authors and licence notices](credits.json)

## Offline check

Run `python -B clearance.py SCRATCH/ldraw-library.zip`. The front wheel centres lie at ±90 LDU. A half bush centred at 115 LDU sits outside the 20 LDU rim sleeve. Check that the axle remains engaged without clamping the carrier. The steering test covers ±12 degrees, including the spaces between sampled angles. This range is a design target.
