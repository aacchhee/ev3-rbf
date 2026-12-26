# Wide Track Caster · source and fit

Inspired by FLLCasts material 265. Our detachable cradle traps the socket between two 9L beams. Its long blue pins project different lengths at the socket and at the motor mounts. Check them before lowering the drive pair. These are independent construction choices. The linked reference identifies the inspiration.


[FLLCasts #265](https://www.fllcasts.com/materials/265-five-minute-bot), 18 March 2017 · [cover](https://d2nmr6p48f8xwg.cloudfront.net/content_pictures/pictures/000/001/924/6b45b0a8c97aaf97f5c3245d78023438bc81edf5Lego-Mindstorms-Ev3-Five-Minute-Bot-Robot-Fllcasts-With-Cables.png) · [tutorial 386, transcript](https://www.fllcasts.com/tutorials/386-ev3-phi-build-fiveminutebot). Accessed 2026-12-25. Original design by FLLCasts. The drawings and assembly order here are an independent reconstruction. The full numbered instructions require a subscription. The material and tutorial remain with their publisher.

* **1–6 and 10** follow the visible staggered beams, two blue side ends, dark front pin, upper motor lug and EV3 display at the drive end. The inner white bends, seating depth and hidden pins are proposed. Compare both sides before pushing in the motors.
* **7–9 and 11** use a proposed lower cradle. Tutorial 386 identifies the steel ball and the [teacher’s notes for 387](https://www.fllcasts.com/tutorials/387-ev3-phi-teacher-notes-about-building-the-fiveminutebot) place it at the back. The mounting holes and pin depths are hidden. The back and underside views show one way to attach it. Check that the white bends clear the battery and the cup holds the ball without clamping it.
* **12–13** match the visible grey rims, tyres and B/C leads. Use two EV3 leads in addition to the [rigid pieces](parts.md). Route the loops outside the display and away from both tyres. The cross bore is on the inboard half of each rim. The axle ends inside the outward-facing round tube. The cables and their clearance are not modelled.

The proposed track is 165.6 mm centre to centre. The ball sits seven holes behind the drive axis before pitching. Tilting the assembly about 3.1° puts both nominal 28 mm tyre radii and the 9 mm ball radius on one plane. Confirm free rolling and three points of contact before use. If turns vary with floor conditions, FLLCasts suggests moving the caster farther back to put more load on the tyres. This would be a separate change requiring a new cradle and a fresh height check. There is one caster in this build.

Parts matched to the [LEGO Education 45544 element survey, pp. 1–5](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltd9e811d9ff83b385/5f8801d5887a311d8fa19812/45544_element_survey.pdf). Count one EV3 unit with battery installed. For an offline rebuild, run `python -B assemble.py PATH_TO_LIBRARY_FOLDER` here using the pinned archive in [prepare.py](../../../prepare.py). [LDraw credits and licences](credits.json) cover the referenced library geometry.

## Transverse pin joints

In step 7 the blue pins pass through the cup lugs from back to front. One module projects on each side of each lug for the two 9L beams. In step 9 the other two blue pins run across the robot. Each long end spans one white foot and the centre hole of a grey double pin (87082). The short end projects one module outwards for the lower motor tab in step 10.

The proposed pin is coaxial with the transverse eye of 87082. The flagged line represents the bounding stem axis across the empty eye. The original public preview does not show this joint. Compare the [redrawn close-up](../../../../lessons/cad-tracked/fll-265-joint.png). It uses only LDraw placements 21, 22, 25, 26 from this file, from camera `[1, -0.8, 0.7]`. The exceptions apply only to the two named pairs. The inferred geometry has not been checked against subscriber pages.
