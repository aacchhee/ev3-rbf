# EasyBot · FLLCasts material 3

[Build from loose parts](BUILD.md) · [Cover wheel set](model.ldr) · [45544 wheel option](WHEELS.md) · [Inventory](INVENTORY.md)

Use the [public material 3 page](https://www.fllcasts.com/materials/3-easybot-build-with-lego-mindstorms-ev3) and [its 1280 × 720 cover](https://d2nmr6p48f8xwg.cloudfront.net/content_pictures/pictures/000/001/480/c210604cbbf9926de314dab0a8cad5daca7a9d7aLego-Mindstorms-EV3-Easy-Bot-Robot-V2-Fllcasts.png). The cover filename contains “V2”. The material 3 page itself identifies the image, EV3 Education 45544 and the two front wheels. All three linked course episodes refer back to this specific material. No geometry from 263, 337 or 338 or subscriber steps was used.

## What the evidence establishes

- **Steps 1–5.** The EV3 ports, red stops, motor orientation and exposed lower pin match the cover. A perspective fit to 15 hole, stop and hub landmarks predicts the 55615 upper, corner and front centres within 4 pixels of the observed (715,328), (714,380) and (670,411). This supports the grey 55615 and 48989 combination. The concealed lower link to the 3×5 arm is inferred. Check the three visible holes and compare the loose inner tip before seating the motor.
- **Step 6.** The two black tyre widths in the projected cover are approximately 180 and 169 pixels. A cylindrical envelope for the 43.2 mm tyres projects to 183 and 174 pixels. The larger [45544 wheel set on p. 4](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltd9e811d9ff83b385/5f8801d5887a311d8fa19812/45544_element_survey.pdf#page=4) gives 237 and 225 pixels in the same camera. Use the smaller wheels for the pictured stance. They require two extra rims and tyres beyond 45544. Use the separate step 6 for a stock set. Axle length and collar placement are proposed for positive retention.
- **Steps 7–9.** [Episode 126](https://www.fllcasts.com/tutorials/126-back-to-basics-course-introducing-lego-mindstorms-ev3-nxt-robots-part1) identifies a metal third wheel. [Episode 129](https://www.fllcasts.com/tutorials/129-ev3-basics-course-build-a-robot-tasks-part2) describes a loose beam and moving motors, then asks builders to stiffen the structure. The proposed 13L brace joins both motors to a common, pinned 7L support. Each motor has three non-collinear attachment centres. The two eyes locate the ball socket 13 pitches behind the drive axle. This is an independent answer to the stiffness task. A straight rear underside photo of material 3 is still needed to identify the original beam, eye arrangement and caster offset.
- **Step 10.** [Episode 130](https://www.fllcasts.com/tutorials/130-ev3-basics-course-motors-control-and-program-from-the-brick-part3) uses outputs A and D. This project's profile uses B and C. Choose the matching pair with power off. Leads and logos are omitted from the CAD.

## Offline checks

From the models directory run `python -B fll-3/assemble.py`, `python -B classroom.py fll-3 --render PATH_TO_BUILD`, `python -B fll-3/wheels.py PATH_TO_BUILD`, `python -B classroom.py fll-3 --check` and `python -B fll-3/check_fit.py`. See [reproduction](../CLASSROOM.md).

The fit check transforms pin and hole centres into world coordinates, compares axes and checks the shared chassis across both files. Each wheel's full circular sweep has at least 13 LDraw units of axial clearance to the narrow part of the motor with the cover wheels, or 5 with the larger wheels. The wider motor body is at least 111 units behind the axle. The rear ball protrudes 12.5 units past the socket lip. Solving for the common ground tangent gives 1.87° nose down on small wheels or 1.66° nose up on large wheels.

For the support triangle, take the EV3 origin in the CAD as reference. If the centre of mass lies within ±40 units in X and Z, and Y from −20 through 180, its vertical projection is inside the triangle for either configuration, with at least 36 units of lateral reserve. This conditional calculation cannot establish actual mass distribution, deflection, tyre compression or pin friction. Before driving, press lightly over the rear support, roll and turn by hand and watch for beam twist or cable contact. No hardware test was performed.

FLLCasts / Axles Soft Ltd retain rights to their source materials. The public preview and transcripts are external references. [LDraw terms](https://library.ldraw.org/documentation/licenses-and-legal/legal-information) apply to parts.

## Transverse pin joints

The proposed 48989 pegs seat coaxially in the two transverse eyes of 87082. The flagged line represents the bounding stem axis across the empty eye. The original public preview does not show this joint. Compare the [redrawn close-up](../../../../lessons/cad-tracked/fll-3-joint.png). It uses only LDraw placements 29, 35, 36, 37 from this file, from camera `[1, -0.25, 1]`. The exceptions apply only to the two named pairs. The inferred geometry has not been checked against subscriber pages.
