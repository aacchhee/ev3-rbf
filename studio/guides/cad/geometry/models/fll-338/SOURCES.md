# EasyBotEV3 338 · reinforced classroom variant

The [public EasyBotEV3 preview](https://www.fllcasts.com/materials/338-easybotev3-simplest) by FLLCasts shows the EV3 above two separate large motors, grey angles over white double bends and paired narrow tail rollers. The original exercise discusses [weak mountings and wheel retention](https://www.fllcasts.com/tutorials/347-ev3-phi-correcting-common-problems-in-lego-mindstorms-robot-constructions) and [invites a repair](https://www.fllcasts.com/tutorials/348-ev3phi-task-for-fixing-the-easybot-robot-construction). This is one proposed repair. Its 12 steps and all hidden connections were designed here from loose parts. No private build steps were used.

## Fit and changes

- The red hubs define the origin in depth and height. LDraw units are 0.4 mm, with 20 units per hole pitch. The two motor centre lines are at ±140. At each side an upper grey angle holds two motor-tab holes 40 units apart. The white double bend connects the EV3 to a separated aft mounting point on the inner motor tab.
- Two white angles per side close the lower path. The long blue pins span three 1L layers. A full outer 7L rail reaches the rear support at depth −340. The tan 3749 pins turn independently in round holes, with the axle ends held by a pulley and half-bush. Fixed-axis rollers still scrub a little sideways in a pivot turn.
- The drive axle passes through 3L of motor hub and a full spacer before the wheel. Each wheel receives an outer bush. The tyre radius is nominally 70 units. The 30-unit tail radius plus the 40-unit drop gives the same nominal rolling plane. Both wheels are directly driven, so one motor turn gives one wheel turn.
- The [generator](assemble.py) records all 49 rigid placements and side-specific close-ups. Mirrored parts hidden by the controller in the full view are shown on the near side in the detail view. This rover is independent of the other EasyBot teaching models.

The centre of rim 56908 has a cross bore at the inward face and a round recess at the outward face. The flanged 3713 bush is wider than the recess. Put it against the outer lip, one stud outwards from the wheel centre. On the 7L axle the order is 3L of hub, a 1L spacer, the 2L centre of the rim and a 1L outer stop.

## Recreate the model and the offline guide

Use Python with NumPy and Pillow, Node, Quarto and the pinned `ldraw-library.zip` checked by `studio/guides/cad/prepare.py`. From the repository root, with the archive in `build`, run

```text
python -B studio/guides/cad/geometry/models/fll-338/assemble.py build
python -B studio/guides/cad/geometry/models/check_fieldguide.py fll-338 --replay build
python -B studio/guides/cad/geometry/check.py build/ldraw-library.zip studio/guides/cad/geometry/models/fll-338/model.ldr
python -B studio/guides/cad/geometry/models/rover_manual.py build fll-338 --render
```

Open `build/rover-manuals/fll-338/guide.html` offline. The generated [Quarto source](guide.qmd) uses the adjacent loose-part images and stage plates. Select EN, NB, RU or DE. The arrows move between inventory, steps and test. Tap a view to magnify it. The readable [step guide](BUILD.md), [parts table](parts.md), [step and camera record](steps.json) and [individual placements](transforms.json) use the same part order as the editable [LDraw model](model.ldr).

The [LEGO Education 45544 survey](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltd9e811d9ff83b385/5f8801d5887a311d8fa19812/45544_element_survey.pdf?locale=en-us) covers the hardware. Page 1 lists axles, pins and bushes, page 2 the beams, page 3 the connectors, page 4 the running gear and page 5 the EV3, motors and leads. Count each complete EV3 or motor once. Fit two 35 cm leads between B and the left motor and C and the right motor when facing the driven end. The flexible leads and internal battery pack are outside the rigid placement count. Keep cables above the chassis and clear of the rotating parts.

These are independent CAD illustrations from [LDraw.org](https://library.ldraw.org/) parts, with assembly highlighting. See [authors, file-level licence notices and links](credits.json) for the CC BY 2.0 and 4.0 attributions. Verification is digital. Try the free-running and low-speed checks in the guide before classroom use. Assembly force, grip, drivetrain load and turning on a particular surface require a physical build.
