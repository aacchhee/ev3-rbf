# Six-legged rocker

An original ev3-rbf design inspired by the six-legged sideways walker in [FLLCasts material 746](https://www.fllcasts.com/materials/746-sebastian-a-crab-robot-built-with-lego-mindstorms-ev3). Here one medium motor drives both shafts through a row of three 40-tooth gears. Six eccentrics move the knee assemblies. Each 5L brace fixes the angle of its own knee. This version has no claw mechanism or independent electronic correction between leg groups.

## Assembly checks

- Hold A–D towards you for both sides. The centre hangers face the input end. The outer hangers face towards the middle of the frame. The front and rear cranks use the upper inside holes. The centre cranks use the opposite holes.
- Steps 7–10 show the drive with the EV3 removed. Slide the centre crank gears onto the shafts **as you thread the shafts through the hangers**. Leave the connector between the middle and front stations. Slide the front crank gears on from the open ends. Check all six crank pins before adding the white rods.
- Count the knee pivots at holes 1 and 6 in each 15L cheek. The outer brace joins two points four intervals from the knee. This makes a rigid triangle. Align both toes towards the centre without turning the model around.
- Route a flexible motor lead from the input end to A above the chassis. Check the crank paths without loading the feet. The drawing sets an initial stance. Floor traction, foot timing, motor torque and actual sideways travel remain untested.

## Parts and files

The [225 rigid placements](parts.md) count all six leg groups and the EV3 with its standard cover. Add one flexible lead. Check the 45544 Education Core and 45560 Expansion surveys, particularly the repeated beams, smooth pins, gears and foot angles. Additional parts may be needed.

Run `python -B fll-746/assemble.py SCRATCH` from the models directory with the pinned `ldraw-library.zip` in SCRATCH. See the [editable placement file](assemble.py), [flat LDraw model](model.ldr) and [LDraw credits and licences](credits.json).

## Illustrated guide

Open [guide.qmd](guide.qmd) with Quarto or read [the illustrated sequence](BUILD.md). See the [kit comparison](kit.md) for counts and additional parts. From the parent directory run `python -B wildlife.py fll-746` after rebuilding the plates. Preview with `quarto preview fll-746/guide.qmd`.

## Shaft support and timing

At each of the six stations, fit the second block and inner black pin to stop the L hanger rotating around the tan pivot. Start both middle 24T gears before coupling the axles. With A–D towards you, fit the right feet first. The single grey foot angle belongs on the left bank at the near end.

## Assembly order

The pictures show the position of each part in the finished joint. Where a caption asks you to keep a layer loose, set the parts aside in the illustrated orientation. Press the sides together only at the step specified. Seat a collared pin in one layer before adding the next. Never force the stop ring through a hole. This sequence still needs a physical fit check.
