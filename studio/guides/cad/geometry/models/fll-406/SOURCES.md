# Drag car · long-frame variant

A straight-line gear experiment inspired by [FLLCasts material 406](https://www.fllcasts.com/materials/406-drag-car-lego-mindstorms-ev3-car). This is an original frame, drivetrain, part sequence and set of drawings. The large rear tyres and smaller front rollers give a common rolling plane. No steering mechanism is fitted.

## Fit checks

- In steps 1–5 the motor shaft and the through axle run in two white rails. Their centres are 16 mm apart. A 20-tooth driver turns a 12-tooth follower in the opposite direction. The predicted ratio is five rear-wheel turns per three motor turns, before losses. At the illustrated position the axle and its attached parts are indexed by half a follower tooth. Install the grey bushes on the side opposite the gears. The rim sockets grip the 12L axle. Check for end play without clamping the rails.
- Steps 6–10 add a removable splice. It leaves a clear space of approximately 33 mm between the motor and EV3 envelopes for plugging in the lead. The 5 × 7 cross frame keeps the long rails apart. Use the standard EV3 lid. Verify the battery and plug bend clearance separately.
- Steps 11–14 use the front discs **without rubber rings**. Their 12 mm rolling radii and the rear tyres’ 28 mm radii differ by exactly two hole pitches. The front axle sits two holes lower. The 34-pitch wheelbase is 272 mm. Fit the tan pin ends into the white arms before sliding on the yellow stops.

See the [counted inventory](parts.md), [kit comparison](kit.md) and [LDraw credits](credits.json). Allow one loose motor lead. The CAD omits flexible cables and batteries. Route the lead above the open gap, clear of the gears. These are static drawings. Gear friction, tyre slip, torque, frame stiffness, cable fit and load testing remain unverified.

## Rebuild

Use Python 3.11 or newer with NumPy, Node 22.15 or newer and a scratch directory containing the [pinned LDraw ZIP](../../../prepare.py). From this folder run the following commands, substituting the path for SCRATCH.

```sh
python -B assemble.py SCRATCH
python -B ../../check.py SCRATCH/ldraw-library.zip model.ldr
python -B ../check_fieldguide.py --replay SCRATCH fll-406
python -B fit.py
quarto render guide.qmd --to html
```

Inspiration credited to FLLCasts. Their original material and images remain with their authors. All plates here are rendered independently from LDraw geometry. Preserve the [part author notices and licences](credits.json).
