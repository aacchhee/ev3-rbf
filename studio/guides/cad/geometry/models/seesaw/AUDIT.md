# Seesaw

Start with [the original instructions](https://ev3lessons.com/RobotDesigns/instructions/Seesaw.pdf) by Young-jun Yi, Funers (JUNA Studio) and compare [the cover](../../../../lessons/ev3lessons/seesaw/1.webp) with the finished assembly. [EV3Lessons design catalogue](https://ev3lessons.com/en/RobotDesigns.html).

## Assembly from loose parts

The page numbers below count the cover as page 1. The diagrams link to the corresponding pages in the guide. Keep all cables disconnected during assembly.

| Stage | Original diagrams | Placement |
| --- | --- | --- |
| 1 | [2](../../../../lessons/ev3lessons/seesaw/2.webp), [3](../../../../lessons/ev3lessons/seesaw/3.webp) | Hold a large motor upright with the cable socket up. Fit the bent side stays and a white double-bent beam behind the hub. Extend forwards with a straight white 15-hole beam. Pin two grey nine-hole uprights beside the motor. |
| 2 | [4](../../../../lessons/ev3lessons/seesaw/4.webp), [5](../../../../lessons/ev3lessons/seesaw/5.webp) | Build two pairs of seven-hole links from the hub and motor uprights. Turn the hub to align its adjacent round hole with the second hole of the lower link. Insert the blue long pin with its long end through the link. Connect the free ends with seven-hole vertical links. Cap each knee with a three-hole beam and add two L-shaped 3 × 5 beams per foot, toes pointing towards the centre. |
| 3 | [6](../../../../lessons/ev3lessons/seesaw/6.webp), [7](../../../../lessons/ev3lessons/seesaw/7.webp) | Stand two L-shaped brackets astride the white rail. Thread the grey 5L axle through their upper holes. Push on the two red axle joiners and add the bent forearms and long upper arms. Check both arms reach the grips. |
| 4 | [8](../../../../lessons/ev3lessons/seesaw/8.webp) | Repeat stages 1–3 from loose parts with a second large motor. Rotate the whole second unit half a turn about the vertical axis, with both white rails on the same line and the riders facing each other. |
| 5 | [9](../../../../lessons/ev3lessons/seesaw/9.webp) | Join the white beams with another 15-hole beam. Use the blue pins to sandwich each splice between two grey five-hole beams. Leave the middle hole of the main beam clear. |
| 6 | [10](../../../../lessons/ev3lessons/seesaw/10.webp) | Push the transverse axles through the splices. Add the four short black angle connectors. Insert long pins pointing upwards and fit one seven-hole crossbar over each pair. |
| 7 | [11](../../../../lessons/ev3lessons/seesaw/11.webp) | Lower the EV3 onto the crossbars, display up. Check the sockets remain accessible on both ends. |
| 8 | [12](../../../../lessons/ev3lessons/seesaw/12.webp) | Separately, put two opposed white double-bent beams on a 15-hole rail, rising on opposite sides of the centre. Pin outer rails on each side with short spacers towards the ends. |
| 9 | [13](../../../../lessons/ev3lessons/seesaw/13.webp) | Fit a rectangular 5 × 11 frame on each side of the white rails and keep the top support holes aligned. |
| 10 | [14](../../../../lessons/ev3lessons/seesaw/14.webp), [15](../../../../lessons/ev3lessons/seesaw/15.webp) | Support both ends while lowering the beam between the uprights. Insert the 5L pivot axle through both uprights and the middle hole of the beam. Secure the ends with bushes. |

## Scope and reproduction

The 184 CAD placements show the seesaw level. Each motor is counted once in the parts list. Its fixed casing and red rotor are separate CAD components so the rotor can follow the angle of the lower link. Page 4 shows the blue pin through the adjacent hub hole and the second hole of the link. The side view on page 8 guides the resting angle and the two pin axes. Both mirrored rotors and pins now follow that geometry. The full model passes the checker with zero faults or exceptions. The exact resting angle and the spacers between the leg layers remain inferred. The original cover specifies 45544 plus 45560. Cables and the optional program on page 16 are omitted. Verify free movement on a physical build.

Run `python assemble.py` in this folder with Python 3.10 or later to regenerate [model.ldr](model.ldr) and check the page and viewpoint for each stage against [steps.json](steps.json). A hole pitch is 20 LDraw units. The first group starts the build and each subsequent `0 STEP` adds parts to it. Use the LDraw parts library for display. The model contains placements, not part geometry.

Original design © 2020 EV3Lessons.com. Young-jun Yi, Funers (JUNA Studio). The reconstructed placements and captions are a Brick Studio adaptation under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
