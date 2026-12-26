# Elephant with a lifting trunk

The ev3-rbf contributors designed this standing model. [FLLCasts material 674](https://www.fllcasts.com/materials/674-elephant-lego-mindstorms-ev3-robot-that-looks-like-an-elephant) points to LEGO Education's [walking elephant](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltf801f707490913e5/5f8803d74376310c19e3372a/ev3-model-expansion-set-elephant.pdf). Our model uses four stationary frames with bare rims for feet, a fixed ultrasonic head and a single large motor. The two white tusks move with the scoop. The motor and sensor leads run to A and 4.

## Assembly checks

- After step 4 look through both upper corners of each leg. The two pins on each front leg extend outwards to carry the ears. The rear pins end flush.
- In steps 7–10 mount the head on the same four hangers as the motor. Keep the sensor lead and rear motor plug clear of the motor hub. Insert the sensor plug before closing the upper deck.
- At step 11 check the two pins around the centre axle on each red hub face. In step 12 the short white tips turn upwards. Keep the rear cross of each tusk empty. The pins pass through round holes 2 and 4. These joints turn as one unit.
- Rest the four rims on a flat surface. Set the trunk horizontal and leave it empty. The drive has no homing switch. Travel limits, cable bend, stability and lifting capacity need a physical test.

## Parts and files

The [118 rigid placements](parts.md) include the EV3 with its standard cover. Add two EV3 leads. Compare colours and quantities with the 45544 Education Core and 45560 Expansion sets before building. This design can require additional elements.

Run `python -B fll-674/assemble.py SCRATCH` from the models directory with the pinned `ldraw-library.zip` in SCRATCH. See the [editable placement file](assemble.py), [flat LDraw model](model.ldr) and [LDraw credits and licences](credits.json).

## Illustrated guide

Open [guide.qmd](guide.qmd) with Quarto or read [the illustrated sequence](BUILD.md). See the [kit comparison](kit.md) for counts and additional parts. From the parent directory run `python -B wildlife.py fll-674` after rebuilding the plates. Preview with `quarto preview fll-674/guide.qmd`.

## Assembly order

The pictures show the position of each part in the finished joint. Where a caption asks you to keep a layer loose, set the parts aside in the illustrated orientation. Press the sides together only at the step specified. Seat a collared pin in one layer before adding the next. Never force the stop ring through a hole. This sequence still needs a physical fit check.
