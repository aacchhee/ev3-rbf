# Three-axis grabber

Original design and instructions by ev3-rbf contributors. [FLLCasts material 715](https://www.fllcasts.com/materials/715-antares-a-simple-lego-mindstorms-ev3-scorpion-robot) inspired the animal and its movement. This is an independent design with a different structure and a new assembly sequence. No affiliation or endorsement is implied. [FLLCasts terms](https://www.fllcasts.com/terms_of_use) apply to the linked material.

## Three different axes

The raised chassis uses six bent braces on four straight feet. Both rear braces on each side share a foot. The legs are stationary. A large motor turns one half of the white jaw pair about a vertical axis. The medium motor turns the long black finger upwards about the front-to-back shaft. A second large motor moves the paired tail beams around a transverse axis. A rigid neck supports the forward-facing ultrasonic unit.

This layout uses a tall stance, offset jaws and a forked tip. The two moving fingers start open. Allow room for three motor leads and one sensor lead. Keep all four clear of the pivots. The illustrated pose is unloaded. Permitted travel, cable bends, grip strength, tipping resistance and tail restraint remain untested.

The inspiration lists LEGO Education EV3 sets 45544 and 45560. [Parts](parts.md) counts each rigid placement in this design, including both sides. Flexible leads, batteries and stickers are omitted. [LDraw authors and licences](credits.json) cover the rendered part shapes.

From the models directory run `python -B fll-715/assemble.py SCRATCH` with the pinned LDraw archive in SCRATCH. Verify with `python -B check_fieldguide.py --replay SCRATCH fll-715`.

## Illustrated guide

Open [guide.qmd](guide.qmd) with Quarto or read [the illustrated sequence](BUILD.md). See the [kit comparison](kit.md) for counts and additional parts. From the parent directory run `python -B wildlife.py fll-715` after rebuilding the plates. Preview with `quarto preview fll-715/guide.qmd`.

## Assembly order

The pictures show the position of each part in the finished joint. Where a caption asks you to keep a layer loose, set the parts aside in the illustrated orientation. Press the sides together only at the step specified. Seat a collared pin in one layer before adding the next. Never force the stop ring through a hole. This sequence still needs a physical fit check.
