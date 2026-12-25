# EV3 Quadcopter Controller

Start with [the original instructions](https://ev3lessons.com/RobotDesigns/instructions/Controller.pdf) by Sanjay and Arvind Seshan and compare [the cover](../../../../../lessons/ev3lessons/quadcopter/controller/1.webp) with the finished assembly. [EV3Lessons design catalogue](https://ev3lessons.com/en/RobotDesigns.html).

## Assembly from loose parts

The page numbers below count the cover as page 1. The diagrams link to the corresponding pages in the guide. Keep all cables disconnected during assembly.

| Stage | Original diagrams | Placement |
| --- | --- | --- |
| 1 | [2](../../../../../lessons/ev3lessons/quadcopter/controller/2.webp), [3](../../../../../lessons/ev3lessons/quadcopter/controller/3.webp), [4](../../../../../lessons/ev3lessons/quadcopter/controller/4.webp) | Use a separate EV3, display up. On the speaker side, fasten a bent 3 × 7 beam at the numbered end and a straight 11-hole post by the lettered end. Join the bent tip to an 11-hole slope using a black pin at its elbow and a blue axle pin through its tip. |
| 2 | [5](../../../../../lessons/ev3lessons/quadcopter/controller/5.webp), [6](../../../../../lessons/ev3lessons/quadcopter/controller/6.webp) | Set the two four-pin corners on the long crossbar, pointing inwards. Clip one to the lower end of the slope. Build the second slope and bent brace as a mirror image and secure them to the other end. |
| 3 | [7](../../../../../lessons/ev3lessons/quadcopter/controller/7.webp), [8](../../../../../lessons/ev3lessons/quadcopter/controller/8.webp), [9](../../../../../lessons/ev3lessons/quadcopter/controller/9.webp) | With the medium motor hub upwards, slide the remaining post between its mounting cheeks. Insert a black pin near the hub and the long blue pin below. Press the motor against the EV3 on the side opposite the speaker. |
| 4 | [10](../../../../../lessons/ev3lessons/quadcopter/controller/10.webp), [11](../../../../../lessons/ev3lessons/quadcopter/controller/11.webp) | Fit a 3L axle in the motor output. Connect two dark three-hole cross blocks end to end using the second 3L axle, with the free end away from the hub. |
| 5 | [12](../../../../../lessons/ev3lessons/quadcopter/controller/12.webp), [13](../../../../../lessons/ev3lessons/quadcopter/controller/13.webp) | Set the 5 × 11 frame beside the speaker with its long rail along the brick. Insert two 3L pins and slide on the inner red and green three-hole beams. Let each overhang by one hole. |
| 6 | [14](../../../../../lessons/ev3lessons/quadcopter/controller/14.webp), [15](../../../../../lessons/ev3lessons/quadcopter/controller/15.webp), [16](../../../../../lessons/ev3lessons/quadcopter/controller/16.webp), [17](../../../../../lessons/ev3lessons/quadcopter/controller/17.webp), [18](../../../../../lessons/ev3lessons/quadcopter/controller/18.webp), [19](../../../../../lessons/ev3lessons/quadcopter/controller/19.webp) | Place each inverted touch sensor between two beams of the same colour, button towards the centre. Join the outer holes with a blue pin, slide a 5L axle through the sensor mount and fit a red stop pin through the frame. |
| 7 | [20](../../../../../lessons/ev3lessons/quadcopter/controller/20.webp) | Slide a 5L axle through the centre of the frame, with a bush on either side of the central pin joint. Push a round sleeve onto each projecting pin. |
| 8 | [21](../../../../../lessons/ev3lessons/quadcopter/controller/21.webp), [22](../../../../../lessons/ev3lessons/quadcopter/controller/22.webp) | Fit the axle end of a blue pin through two dark discs. Push its round end into the upper sleeve. Move the lever gently to each touch sensor by hand. |

## Scope and reproduction

This is the separate controller, built without the aircraft. PDF page 5 shows the two pegs in the lower sloping beam and the other two pegs in the long crossbar. The corrected corners follow those two axes and the crossbar follows their transverse pegs. Pages 10 and 11 show the 3L axle seated in the motor's output. Its exact depth is inferred from a one-stud engagement in the measured hub bore. Page 20 shows the 5L lever axle passing through the grey transverse eye and its two bushes. The checker approximates the double pin by a line across its hollow eye, so the sole named exception covers that pair. The 51 placements pass the checker with zero faults. Cable routing, dynamic clearance and switch travel still require physical verification.

Run `python assemble.py` in this folder with Python 3.10 or later to regenerate [model.ldr](model.ldr) and check the page and viewpoint for each stage against [steps.json](steps.json). A hole pitch is 20 LDraw units. The first group starts the build and each subsequent `0 STEP` adds parts to it. Use the LDraw parts library for display. The model contains placements, not part geometry.

Original design © 2020 EV3Lessons.com. Sanjay and Arvind Seshan. The reconstructed placements and captions are a Brick Studio adaptation under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
