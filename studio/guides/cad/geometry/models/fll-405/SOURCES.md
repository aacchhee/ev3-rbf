# Open Differential · Francesco · 405

Original teaching variant by ev3-rbf contributors. The [FLLCasts material 405](https://www.fllcasts.com/materials/405-francesco-simple-lego-ev3-car-with-differential-rear-wheel-drive) supplies the teaching problem. A medium motor drives the rear differential. The large motor steers. Material 861 is a different version. The dimensions, placements, assembly order, drawings and text here describe our own design. No source artwork or instruction pages are included.

## Why this arrangement

The carrier sits in a removable two-frame cage with open front and rear inspection paths. The input can be pulled out of the frame without dismantling the steering. The drive ratio and pivot beam are design choices.

## Drive and steering checks

Steps 1–6 use a 28-tooth carrier, three 12-tooth internal bevels and a 20-tooth double bevel input. The proposed ideal ratio is 20/28 = 5/7 carrier turns per motor turn. The mean of the two wheel speeds equals the carrier speed. With the carrier held, equal and opposite wheel rotations are expected. Inspect bevel phasing, axle tips, side play and gear contact before applying load.

The two front wheels share an axle in three round bores. The steering shaft enters the rear cross of the central block. Centre it with both beams parallel to the rear axle. The proposed pivot has one module of offset. The wheels roll together and may scrub on high-grip surfaces. Do not infer a safe motor travel or a calibrated zero from the drawing.

Use separate motor leads. Keep the input shaft and the carrier window visible when routing the rear lead. Route plugs before lowering the brick. Cable bends, motor torque, pin friction, steering stops, traction and weight under load remain untested. This is an offline design study.

## Rebuild

Use the ZIP pinned by [prepare.py](../../../prepare.py) in a scratch folder as ldraw-library.zip. From this directory run the following.

```sh
python -B assemble.py SCRATCH
python -B ../../check.py SCRATCH/ldraw-library.zip model.ldr
python -B ../check_fieldguide.py --replay SCRATCH fll-405
quarto render guide.qmd --to html
```

[Step and part list](BUILD.md) · [Kit comparison](kit.md) · [LDraw authors and licence notices](credits.json)

## Offline check

Run `python -B clearance.py SCRATCH/ldraw-library.zip`. The front wheel centres lie at ±90 LDU. A half bush centred at 115 LDU sits outside the 20 LDU rim sleeve. Check that the axle remains engaged without clamping the carrier. The steering test covers ±12 degrees, including the spaces between sampled angles. This range is a design target.

The two diagonal braces triangulate the rear uprights. The 7L steering mount shafts have upper stops and captive spacers between the fork cheeks. Fit the centre stops before closing the split controller support. Index the input and the inner bevel by hand until the teeth mesh. Check for free movement before fitting the controller. Static phasing is not a load test.

The standard 62821 and 32269 tooth meshes at a 9-degree input offset show residual contact up to about 0.88 LDU (0.35 mm) in sampled sections. Gear faces in this library are approximate. Check free hand rotation through a full cycle before fitting the motor.
