# Porter

Start with [the original instructions](https://ev3lessons.com/RobotDesigns/instructions/Porter.pdf) by Young-jun Yi, Funers (JUNA Studio) and compare [the cover](../../../../lessons/ev3lessons/porter/1.webp) with the finished assembly. [EV3Lessons design catalogue](https://ev3lessons.com/en/RobotDesigns.html).

## Assembly from loose parts

The page numbers below count the cover as page 1. The diagrams link to the corresponding pages in the guide. Keep all cables disconnected during assembly.

| Stage | Original diagrams | Placement |
| --- | --- | --- |
| 1 | [7](../../../../lessons/ev3lessons/porter/7.webp) | Begin here. The PDF places printed steps 1–6 after steps 7–30. Stand the large motor upright, socket up. Pin a black angle bracket to each side. Add the two long upper rails with blue pins at their tips. Fit a short crank to the red hub and add the lower link. |
| 2 | [3](../../../../lessons/ev3lessons/porter/3.webp), [4](../../../../lessons/ev3lessons/porter/4.webp) | Follow printed steps 7–16. Pin the two long thigh beams to the upper rail with pivots, add the transverse link and connect the crank. Fit the grey knee axles and yellow half bushes. Attach the two parallel shin beams and link their lower ends with the foot. |
| 3 | [4](../../../../lessons/ev3lessons/porter/4.webp), [5](../../../../lessons/ev3lessons/porter/5.webp) | Follow printed steps 17–23. Fit the bent black upper support and cross axle. Bring the front strut down to the long rail and push the first red handle onto its two projecting pins. Turn the assembly around and fit the opposite crank. |
| 4 | [6](../../../../lessons/ev3lessons/porter/6.webp) | Follow printed steps 24–30. The second leg is bent in the illustration. Attach each of the two parallel upper links to its corresponding lower one at the knee. Use the bushes to retain the axles and add the foot. |
| 5 | [8](../../../../lessons/ev3lessons/porter/8.webp) | Follow printed steps 31–36. Mount the infrared sensor on the short top links with its dark face forward. Complete the second side of the arch and press on the second red handle. |
| 6 | [9](../../../../lessons/ev3lessons/porter/9.webp), [10](../../../../lessons/ev3lessons/porter/10.webp) | Build the cart separately. Pin the black bent rails along the sides of the EV3 with the raised ends at the numbered ports. Use the grey sleeves, red joiners and axles to link both ends across the front. The black and red upper ties sit above the lower crossbar. |
| 7 | [11](../../../../lessons/ev3lessons/porter/11.webp) | Place four axle supports on the first black crossbeam. Insert two separate axles and red bushes before fitting the other beam. Check the exposed ends are equal. |
| 8 | [11](../../../../lessons/ev3lessons/porter/11.webp), [12](../../../../lessons/ev3lessons/porter/12.webp) | Fit the blue pins to the medium motor. Use the red mounting beams and centre angle piece to align the motor with the steering assembly. Mount beneath the EV3 with the connector towards the walker. |
| 9 | [13](../../../../lessons/ev3lessons/porter/13.webp) | Fit the single narrow roller to the front red arm using the tan pin. Extend two long black axles over the EV3 towards the walker using the red joiners. |
| 10 | [14](../../../../lessons/ev3lessons/porter/14.webp) | Join both red handles to the EV3 side rails. Align the tray supports at the marked joint in printed step 69. Seat the black axle ends in their connectors. |
| 11 | [14](../../../../lessons/ev3lessons/porter/14.webp), [15](../../../../lessons/ev3lessons/porter/15.webp) | Pair the tapered panels with the wide ends together, smooth sides out. Join the pairs around two grey 5 × 7 frames. Turn the tray over, fit the hinge connectors and attach it at the walker end before lowering it onto the rails. |
| 12 | [16](../../../../lessons/ev3lessons/porter/16.webp), [17](../../../../lessons/ev3lessons/porter/17.webp) | Fit the tyres to the two large wheels. Slide them onto the axle ends. The small roller is shown in the upper position indicated by the arrow on page 16. Compare the side elevation on page 17. |

## Scope and reproduction

The original cover shows examples of carts. Use pages 16 and 17 for the finished robot. The 195 placements show a walking pose, with the cart inclined by 15 degrees as estimated from the side elevation. The hidden crank offsets, leg pins, head support, steering linkage, tray hinges and exact panel variants are inferred. This is a static reconstruction. Check axle travel, pivot clearances and grip alignment against the originals before assembling the moving joints. No cables, movement or program from pages 17–18 are included.

Run `python assemble.py` in this folder with Python 3.10 or later to regenerate [model.ldr](model.ldr) and check the page and viewpoint for each stage against [steps.json](steps.json). A hole pitch is 20 LDraw units. The first group starts the build and each subsequent `0 STEP` adds parts to it. Use the LDraw parts library for display. The model contains placements, not part geometry.

Original design © 2020 EV3Lessons.com. Young-jun Yi, Funers (JUNA Studio). The reconstructed placements and captions are a Brick Studio adaptation under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
