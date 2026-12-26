# Through Shaft · Small Boomer · 404

Original teaching variant by ev3-rbf contributors. The [FLLCasts material 404](https://www.fllcasts.com/materials/404-small-boomer-lego-mindstorms-car-with-two-wheel-drive-with-one-large-motor) supplies the teaching problem. One large motor drives both rear wheels. The front uses a medium steering motor. The dimensions, placements, assembly order, drawings and text here describe our own design. No source artwork or instruction pages are included.

## Why this arrangement

The hub itself carries a removable common 12L shaft. The two equal stacks of two bushes give a simple gauge for checking left and right wheel position before enclosure. The pivoting front beam avoids an inaccessible rack.

## Drive and steering checks

At steps 1–3 the motor output is centred at (0,0,0) along X. Nominal faces at ±30 LDU are 60 LDU apart. They are the faces of a single output, not separate added bearing blocks. A 240 LDU axle projects 90 LDU beyond each face. Nominal wheel centres are ±90 LDU. The coupled rear wheels must scrub on curves. Verify shaft flex under load.

The two front wheels share an axle in three round bores. The steering shaft enters the rear cross of the central block. Centre it with both beams parallel to the rear axle. The proposed pivot has one module of offset. The wheels roll together and may scrub on high-grip surfaces. Do not infer a safe motor travel or a calibrated zero from the drawing.

Use two leads, one to each motor. Assign the output ports in your own program. Route plugs before lowering the brick. Cable bends, motor torque, pin friction, steering stops, traction and weight under load remain untested. This is an offline design study.

## Rebuild

Use the ZIP pinned by [prepare.py](../../../prepare.py) in a scratch folder as ldraw-library.zip. From this directory run the following.

```sh
python -B assemble.py SCRATCH
python -B ../../check.py SCRATCH/ldraw-library.zip model.ldr
python -B ../check_fieldguide.py --replay SCRATCH fll-404
quarto render guide.qmd --to html
```

[Step and part list](BUILD.md) · [Kit comparison](kit.md) · [LDraw authors and licence notices](credits.json)

## Offline check

Run `python -B clearance.py SCRATCH/ldraw-library.zip`. The front wheel centres lie at ±90 LDU. A half bush centred at 115 LDU sits outside the 20 LDU rim sleeve. Check that the axle remains engaged without clamping the carrier. The steering test covers ±12 degrees, including the spaces between sampled angles. This range is a design target.
