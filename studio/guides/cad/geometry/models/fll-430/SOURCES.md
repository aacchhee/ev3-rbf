# Mack · open-bed variant

Inspired by [FLLCasts material 430](https://www.fllcasts.com/materials/430-mack-truck-built-from-lego-mindstorms-ev3). This independent layout keeps a medium steering motor and a large motor driving just one rear wheel. A removable open bed exposes both rear bearing lines. The front wheels turn together on a central pivot. The two axle lines are 25 pitches apart at centre, giving a 200 mm wheelbase.

## Fit checks

1. **Steps 1–5.** The 9L drive axle reaches the middle of the red output. The opposite 7L axle ends two pitches short of it and stops against the inner yellow half bush. Each shaft passes through two rails. Check that the short shaft turns freely while the long shaft stays still. The wheel sockets grip the outer ends.
2. **Steps 6–10.** Build the open bed on the bench. Join one end of each upright before pressing the opposite end into place. The two frames sit six pitches above the rear axles. With no load, check that neither frame rubs the motor housing. The blue ends at the rear of the cab rails must remain exposed for step 18.
3. **Steps 11–16.** The cross hole in the black 2L arm transmits steering torque. The neighbouring black pin ties that arm to the rear crossbar. Align both bars across the vehicle before inserting the vertical axle. Both front spindles must be parallel to the rear axle. The axle centre lies one pitch ahead of the steering pivot.
4. **Steps 17–19.** Support the EV3 with the standard lid above the drive motor until all four 15L posts are secure. Count down from the top of each post. Holes 3 and 5 attach to the EV3, 11 to the sill and 15 to the lower rail. Each rear post uses the exposed blue end from step 9. Bring the drive lead up between the steering rails and back under the brick. Run the steering lead over the top. Keep both clear of the rotating bars. The 56 mm tyres must all touch the same surface.

The steering envelope check in [fit.py](fit.py) samples a proposed ±15° at quarter-degree intervals. It checks the horizontal gap between the turning tyres and cab rails and the longitudinal gaps from the crossbars to the rails and from the tyres to the front posts. With the LDraw ZIP argument it also measures the mesh bounds. The EV3 sits 16.4 mm above the large motor and 12.8 mm behind the steering motor. Check the 40 mm plug approaches and the channel under the brick before dressing the leads. It does not establish motor limits. The pivot uses the medium motor output as a bearing. Verify axial play and friction with the truck supported before putting weight on the axle. Keep the bed empty for an initial roll check. One-wheel drive may pull to one side. Steering torque, longitudinal play, load capacity and cable flexibility remain untested.

See the [counted inventory](parts.md), [kit comparison](kit.md) and [LDraw credits](credits.json). Allow two loose motor leads. The CAD omits cables and batteries.

## Rebuild

Use Python 3.11 or newer with NumPy, Node 22.15 or newer and a scratch directory containing the [pinned LDraw ZIP](../../../prepare.py). From this folder run the following commands, substituting the path for SCRATCH.

```sh
python -B assemble.py SCRATCH
python -B ../../check.py SCRATCH/ldraw-library.zip model.ldr
python -B ../check_fieldguide.py --replay SCRATCH fll-430
python -B fit.py SCRATCH/ldraw-library.zip
quarto render guide.qmd --to html
```

Inspiration credited to FLLCasts. Their original material and images remain with their authors. All plates here are rendered independently from LDraw geometry. Preserve the [part author notices and licences](credits.json).
