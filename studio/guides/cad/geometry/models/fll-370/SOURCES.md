# 3 Minute Robot 370 · classroom variant with a caster

The [public 3 Minute Robot preview](https://www.fllcasts.com/materials/370-3-minute-lego-robot) by FLLCasts establishes the upper EV3, stacked white L beams, separate motors, tyred wheels and rear crossmember. This independent version has 14 stages. The name identifies the inspiration. Allow additional time for the underside ties, bearings and checks. Hidden pin paths, axle lengths, bracing and the following build order are design choices made from loose parts. No private build steps were used.

## Fit and changes

- Each pair of white L beams joins the EV3 to the two outer holes of the upper motor tab. Three black pins connect the overlapping vertical arms. The 15L crossmember attaches to two holes on each motor at the opposite end.
- The crossmember now shares a four-peg connector with a grey 7L beam pinned to the EV3 underside. This loaded bridge gives each motor a second support independent of its upper mount. The socket faces down and the captured steel ball rolls in any direction.
- Each 7L axle passes through the red hub. A grey spacer moves the tyre clear of the body and a second grey bush retains it outside. The motor drives the wheel directly. One turn of either hub turns its wheel once.
- An LDraw unit is 0.4 mm. The [generator](assemble.py) pitches all 44 placements together as a rigid body. The ball centre starts 260 units behind and 20 units below the wheel axis. The nominal rolling radii are 70 and 22.5 units. The final pitch puts the two wheels and ball on a single plane.

The centre of rim 56908 has a cross bore at the inward face and a round recess at the outward face. The flanged 3713 bush is wider than the recess. Put it against the outer lip, one stud outwards from the wheel centre. On the 7L axle the order is 3L of hub, a 1L spacer, the 2L centre of the rim and a 1L outer stop.

## Recreate the model and the offline guide

Use Python with NumPy and Pillow, Node, Quarto and the pinned `ldraw-library.zip` checked by `studio/guides/cad/prepare.py`. From the repository root, with the archive in `build`, run

```text
python -B studio/guides/cad/geometry/models/fll-370/assemble.py build
python -B studio/guides/cad/geometry/models/check_fieldguide.py fll-370 --replay build
python -B studio/guides/cad/geometry/check.py build/ldraw-library.zip studio/guides/cad/geometry/models/fll-370/model.ldr
python -B studio/guides/cad/geometry/models/rover_manual.py build fll-370 --render
```

Open `build/rover-manuals/fll-370/guide.html` offline. The generated [Quarto source](guide.qmd) uses the adjacent loose-part images and stage plates. Select EN, NB, RU or DE. The arrows move between inventory, steps and test. Tap a view to magnify it. The readable [step guide](BUILD.md), [parts table](parts.md), [step and camera record](steps.json) and [individual placements](transforms.json) use the same part order as the editable [LDraw model](model.ldr).

The [LEGO Education 45544 survey](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltd9e811d9ff83b385/5f8801d5887a311d8fa19812/45544_element_survey.pdf?locale=en-us) covers the hardware. Page 1 lists axles, pins and bushes, page 2 the beams, page 3 the connectors, page 4 the running gear and page 5 the EV3, motors and leads. Count each complete EV3 or motor once. Fit two 35 cm leads between B and the left motor and C and the right motor when facing the driven end. The flexible leads and internal battery pack are outside the rigid placement count. Keep cables above the chassis and clear of the rotating parts.

These are independent CAD illustrations from [LDraw.org](https://library.ldraw.org/) parts, with assembly highlighting. See [authors, file-level licence notices and links](credits.json) for the CC BY 2.0 and 4.0 attributions. Verification is digital. Try the free-running and low-speed checks in the guide before classroom use. Assembly force, grip, drivetrain load and turning on a particular surface require a physical build.
