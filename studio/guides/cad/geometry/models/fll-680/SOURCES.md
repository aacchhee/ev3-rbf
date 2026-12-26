# Mantis with geared pincers

The ev3-rbf contributors designed this two-wheel robot after looking at [FLLCasts material 680](https://www.fllcasts.com/materials/680-mantissa-a-lego-mindstorms-ev3-mantis-robot) and the [head and pincer module](https://www.fllcasts.com/materials/972-mantis-head-and-pincers-from-lego-mindstorms-ev3). Our version carries a medium motor upright between two mast rails. Two equal 16-tooth gears swing the feelers sideways. A pair of skids supports the rear.

## Assembly checks

- Set the 11L rails inside the drive motors, with both wheel shafts pointing out. Keep the rear sockets accessible while installing the skids. The nominal wheel radius is 70 LDraw units. The unloaded skid ends sit 69 units below the axle. Expect a slight tilt on a hard surface.
- For steps 8–12 face the front tie with the two rear motor sockets pointing away from you. The left 6L axle reaches up to the motor, while the right 5L axle carries a bush. Mesh the gears before inserting the motor. The right finger sits slightly farther out to align the teeth. Keep the two bent ends pointing away from each other.
- Connect the motor lead before fitting the sensor. Route A to the pincer motor, B and C to the wheel motors and 4 to the ultrasonic sensor. Keep the leads out of the gears.
- The drawing shows one pose. Check that the mast stays upright and the arms clear each other without load. Travel limits, cable bends, stability and gripping force remain untested.

## Parts and files

The [112 rigid placements](parts.md) include the standard EV3, three motor units and a sensor. Add four EV3 leads. Compare colours and quantities with the 45544 Education Core and 45560 Expansion sets. Additional parts may be needed.

Run `python -B fll-680/assemble.py SCRATCH` from the models directory with the pinned `ldraw-library.zip` in SCRATCH. See the [editable placement file](assemble.py), [flat LDraw model](model.ldr) and [LDraw credits and licences](credits.json).

## Illustrated guide

Open [guide.qmd](guide.qmd) with Quarto or read [the illustrated sequence](BUILD.md). See the [kit comparison](kit.md) for counts and additional parts. From the parent directory run `python -B wildlife.py fll-680` after rebuilding the plates. Preview with `quarto preview fll-680/guide.qmd`.

## Mast alignment

Connect the motor cable before seating the mast. Prepare the mounting blocks loose. Slide the two red brackets between the rails with the short arms forward. Two black pins below the transverse axle fix the head angle. Check their position before connecting the head cable.

## Assembly order

The pictures show the position of each part in the finished joint. Where a caption asks you to keep a layer loose, set the parts aside in the illustrated orientation. Press the sides together only at the step specified. Seat a collared pin in one layer before adding the next. Never force the stop ring through a hole. This sequence still needs a physical fit check.
