# Twin-link knuckle walker

Original design and instructions by ev3-rbf contributors. [FLLCasts material 647](https://www.fllcasts.com/materials/647-gorillabot-a-lego-mindstorms-ev3-gorilla-robot) inspired the animal and its movement. This is an independent design with a different structure and a new assembly sequence. No affiliation or endorsement is implied. [FLLCasts terms](https://www.fllcasts.com/terms_of_use) apply to the linked material.

## Resting position

Two large motors form the forearms. The new design uses laminated shoulder rails, paired 11L links and two 7L crank followers on each arm. Keep the motor free until the inner links are hung. Align all three supports before closing the outer links. The two arms mirror each other across the EV3. The lower crank holes point down together. The generator solves the spacing of the transverse pivots and levels the rear supports with the runners.

The ultrasonic head uses a fixed bar above the eyes. Check the sightline and leave room for the sensor lead. Two motor cables and one sensor cable are needed. Route them clear of the links. The twin wheels sit above the ground. They are decorative.

The drawing shows one unloaded pose. Gait, crank phasing, full travel, load capacity and rear leg restraint remain unverified. Support the body when checking the pivot positions.

The inspiration lists LEGO Education EV3 sets 45544 and 45560. [Parts](parts.md) counts each rigid placement in this design, including both sides. Flexible leads, batteries and stickers are omitted. [LDraw authors and licences](credits.json) cover the rendered part shapes.

From the models directory run `python -B fll-647/assemble.py SCRATCH` with the pinned LDraw archive in SCRATCH. Verify with `python -B check_fieldguide.py --replay SCRATCH fll-647`.

## Illustrated guide

Open [guide.qmd](guide.qmd) with Quarto or read [the illustrated sequence](BUILD.md). See the [kit comparison](kit.md) for counts and additional parts. From the parent directory run `python -B wildlife.py fll-647` after rebuilding the plates. Preview with `quarto preview fll-647/guide.qmd`.

## Assembly order

The pictures show the position of each part in the finished joint. Where a caption asks you to keep a layer loose, set the parts aside in the illustrated orientation. Press the sides together only at the step specified. Seat a collared pin in one layer before adding the next. Never force the stop ring through a hole. This sequence still needs a physical fit check.
