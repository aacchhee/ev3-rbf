# Easy Bot v3 412 · geared classroom variant

The [public Easy Bot v3 preview](https://www.fllcasts.com/materials/412-easy-bot-v3-simple-two-motors-ev3-mindstorms-robot-with-gears) by FLLCasts shows two mirrored side rails, large motors, a geared step-up and bare grey rims. This 45544 interpretation keeps those features. The mounting pins behind the grey blocks, cross brace, bearings, gear choice, output axle positions and retention system are independent design decisions. The 17 assembly steps start with loose parts. No private build sequence was used.

## Fit and changes

- Two white L beams link the EV3 to the bent connector blocks and upper motor tabs. Use the two grey right-angle four-peg blocks supplied as 4296059. The CAD uses 49130 for that envelope. The 15L bridge spans the opposite motor tabs under their cable sockets. The 7L tie links it to the EV3 underside through a four-peg block. Two spare pegs carry the ball socket.
- The two 15L rails on each side support both axles. A 5L spacer at one end and a long blue pin at the other maintain their spacing. Count from the motor cable end. The driver runs through hole 10 and the output through hole 12. The centres are two studs or 40 LDraw units apart. One unit is 0.4 mm.
- The survey lists 4514558 and 4514559. Use the dark grey 24-tooth and 8-tooth gears. The [CAD](assemble.py) uses 3648b and the reinforced 8-tooth profile 10928. These spur gears replace the larger preview pair to gain floor clearance. The follower begins half a tooth out of phase, at 22.5 degrees. The whole output axle, bushings and rim share this phase. One motor revolution gives three rim revolutions in the opposite direction. Start slowly and check direction with the wheels lifted.
- From the inboard end, each 7L driver passes through a half-bush, 3L motor hub, inner rail, gear, outer rail and outer half-bush. Each 9L output carries a full inner stop, inner rail, 8-tooth gear, outer rail, half-bush, full spacer, the 2L rim centre and full outer stop. Put the rim's cross bore inwards. The outer flange rests against the lip of the round recess.
- The 66 rigid placements are pitched together so the 54-unit radius rims and 22.5-unit radius steel ball touch one plane. Bare rims can slide on smooth floors. Verify traction and turn speed on a suitable mat.

The [gear check](check_gears.py) intersects actual LDraw facets at seven transverse offsets. It tests 151 positions across the repeating 15-degree driver interval, detects a deliberate tooth-on-tooth control in every slice, and checks floor clearance through a complete revolution. This sampled interference check does not measure friction, wear or traction.

## Recreate the model and the offline guide

Use Python with NumPy and Pillow, Node, Quarto and the pinned `ldraw-library.zip` checked by `studio/guides/cad/prepare.py`. From the repository root, with the archive in `build`, run

```text
python -B studio/guides/cad/geometry/models/fll-412/assemble.py build
python -B studio/guides/cad/geometry/models/check_fieldguide.py fll-412 --replay build
python -B studio/guides/cad/geometry/check.py build/ldraw-library.zip studio/guides/cad/geometry/models/fll-412/model.ldr
python -B studio/guides/cad/geometry/models/check_rover.py fll-412
python -B studio/guides/cad/geometry/models/fll-412/check_gears.py build/ldraw-library.zip
python -B studio/guides/cad/geometry/models/rover_manual.py build fll-412 --render
```

Open `build/rover-manuals/fll-412/guide.html` offline. The generated [Quarto source](guide.qmd) uses the adjacent loose-part images and stage plates. Select EN, NB, RU or DE. The arrows move between inventory, steps and test. Tap a view to magnify it. The readable [step guide](BUILD.md), [parts table](parts.md), [step and camera record](steps.json) and [individual placements](transforms.json) use the same part order as the editable [LDraw model](model.ldr).

The [LEGO Education 45544 survey](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltd9e811d9ff83b385/5f8801d5887a311d8fa19812/45544_element_survey.pdf?locale=en-us) covers the hardware. Page 1 lists axles, pins and bushes, page 2 the beams, page 3 the connectors, page 4 the running gear and page 5 the EV3, motors and leads. Count each complete EV3 or motor once. Fit two 35 cm leads between B and the left motor and C and the right motor when facing the driven end. The flexible leads and internal battery pack are outside the rigid placement count. Keep cables above the chassis and clear of the rotating parts.

These are independent CAD illustrations from [LDraw.org](https://library.ldraw.org/) parts, with assembly highlighting. See [authors, file-level licence notices and links](credits.json) for the CC BY 2.0 and 4.0 attributions. Verification is digital. Try the free-running and low-speed checks in the guide before classroom use. Assembly force, grip, drivetrain load and turning on a particular surface require a physical build.
