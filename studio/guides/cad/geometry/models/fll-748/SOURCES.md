# Laboratory · FLLCasts 748

[Original challenge by FLLCasts](https://www.fllcasts.com/materials/748-laboratory-a-lego-mindstorms-ev3-experiment-robot) · 18 April 2019 · [public view](https://d2nmr6p48f8xwg.cloudfront.net/content_pictures/pictures/000/002/277/4e566be2a4938f1353ac5ceea8c71c383f4dd0a1LEGO-Mindstorms-Ev3-Laboratory-Lego-Experiment-Robot.png).

This independent classroom variant by ev3-rbf contributors takes its challenge from the public description and cover. FLLCasts reserves the full instructions for subscribers. The joints, order and dimensions shown here are proposed. Keep the EV3 unpowered. The drawings omit cables, plugs, batteries and decals. Each motor, sensor and EV3 with standard battery cover counts as one unit.

## What is being measured

Material 748 describes a balloon experiment with a variable outlet and motor angle, touch and distance readings. This variant keeps the motor. It is separate from Laboratory 2.0, whose sensing method uses a gyroscope.

Our paddle is an open frame. A vertical line through its window reaches the contact area, so an observer can check the alignment without powering the sensor. A pin-indexed mast lets the head move up by one or two holes. The outside lever substitutes for the wheel and geared valve in the preview. Its slot and pivot stay visible in a single view. Neither the pressure response nor a conversion from sensor readings to volume has been established.

## Assembly checks

- **1–8** · Count holes on the first four crossbars from the EV3 end. The offset pair of 5 × 7 frames leaves a 24 mm wide channel for the motor casing. Seat the four top pins before fitting the motor. Each side of the projecting case has 0.4 mm nominal clearance.
- **9–15** · The red spacers guide the white arms. The black axle seats through the disc and both arms. Sight through the open centre of the paddle. The button below it is the bottom contact. Its face is 52 mm below the level paddle's underside. The proposed balloon space is above this contact, under the frame. Check the chamber without stretching any material over the pins.
- **16–18** · The gap between the two grey jaws is the proposed path for the flat neck, with its outlet toward the outside tip. The red end is the grip. Leave the lever open and the neck free for the assembly check. The design gives no repeatable air setting or guaranteed seal.
- **19–25** · Both tower posts face the same direction. The top bracket pins go into holes 3 and 5 from the top. For the two higher positions the corresponding pairs are 2 and 4 or 1 and 3. Move the entire head as one assembly in CAD. Keep the two sides level. The centre between the ultrasonic eyes sits over the button. Leave the overhead lead loose outside the tower.
- **26–27** · Seat the controller with its inputs at the motor end. Check access to the valve, the sensor connector and both frame openings. Finish with the balloon empty and everything unpowered.

## Offline limits

[The fit test](fit.py) checks three head heights and a proposed paddle range of 10 degrees either side of level. Vertical separation stays above 37.2 mm to the ultrasonic housing and 33.2 mm to the button. A central ray clears the window at 21 sampled angles. A full acoustic cone may still pick up the frame. The nominal jaw gap decreases from 8.8 mm to about 1.1 mm for a 9 degree lever swing. This is a rigid geometric check, with no physical stop at that angle. Balloon deformation, cable travel, motor loading, sensor calibration and air flow are untested.

## Inventory and reproduction

Check [all 132 placements](parts.md) against the [45544 survey](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltd9e811d9ff83b385/5f8801d5887a311d8fa19812/45544_element_survey.pdf) and [45560 survey](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt2d5a6a3dbe648199/5f8801d6b74e541ab55846d2/45560_element_survey.pdf?locale=en-us) listed for this material. Use the following extra stock from 45560 after the core tray. Fourteen black pins (4121715), seven white 15L beams (4542578) and two grey 5 × 7 frames (4539880) bring the totals to 74, 13 and 5. Take three leads from the core, including the long lead for the overhead head. A loose balloon is an experiment accessory outside both kits. Leave it uninflated. The balloon and wires are omitted from CAD.

Run these commands in the models directory with the [pinned archive](../../../prepare.py) named `ldraw-library.zip` in SCRATCH. Python, NumPy and Node are required.

```sh
python -B fll-748/assemble.py SCRATCH
python -B ../check.py SCRATCH/ldraw-library.zip fll-748/model.ldr
python -B fll-748/fit.py SCRATCH/ldraw-library.zip
python -B check_fieldguide.py --replay SCRATCH fll-748
```

[Independent drawings](BUILD.md) by ev3-rbf contributors using LDraw parts rendered with highlights. [Part authors and licence notices](credits.json) · [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
