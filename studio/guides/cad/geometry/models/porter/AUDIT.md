# Porter

Start with [the original instructions](https://ev3lessons.com/RobotDesigns/instructions/Porter.pdf) by Young-jun Yi, Funers (JUNA Studio) and compare [page 16](../../../../lessons/ev3lessons/porter/16.webp) with the finished assembly. [EV3Lessons design catalogue](https://ev3lessons.com/en/RobotDesigns.html).

## Assembly from loose parts

The page numbers below count the cover as page 1. The diagrams link to the corresponding pages in the guide. Keep all cables disconnected during assembly.

| Section | Original diagrams | Placement |
| --- | --- | --- |
| 1 | [7](../../../../lessons/ev3lessons/porter/7.webp) | Begin here. The PDF places printed steps 1–6 after steps 7–30. Stand the large motor upright, socket up. Pin a black angle bracket to each side. Add the two long upper rails with blue pins at their tips. Fit a short crank to the red hub and add the lower link. |
| 2 | [3](../../../../lessons/ev3lessons/porter/3.webp), [4](../../../../lessons/ev3lessons/porter/4.webp) | Follow printed steps 7–16. Pin the two long thigh beams to the upper rail with pivots, add the transverse link and connect the crank. Fit the grey knee axles and yellow half bushes. Attach the two parallel shin beams and link their lower ends with the foot. |
| 3 | [4](../../../../lessons/ev3lessons/porter/4.webp), [5](../../../../lessons/ev3lessons/porter/5.webp) | Follow printed steps 17–23. Fit the bent black upper support and cross axle. Bring the front strut down to the long rail and push the first red handle onto its two projecting pins. Turn the assembly around and fit the opposite crank. |
| 4 | [6](../../../../lessons/ev3lessons/porter/6.webp) | Follow printed steps 24–30. The second leg is bent in the illustration. Attach each of the two parallel upper links to its corresponding lower one at the knee. Use the bushes to retain the axles and add the foot. |
| 5 | [8](../../../../lessons/ev3lessons/porter/8.webp) | Follow printed steps 31–36. Mount the infrared sensor on the short top links with its dark face forward. Complete the second side of the arch and press on the second red handle. |
| 6 | [9](../../../../lessons/ev3lessons/porter/9.webp), [10](../../../../lessons/ev3lessons/porter/10.webp) | Build the cart separately. Pin the black bent rails along the sides of the EV3 with the raised ends at the numbered ports. Use the grey sleeves, red joiners and axles to link both ends across the front. The upper tie uses a central 5L axle and a separate grey 3L axle at each end. Each stops short of the transverse hole in the red connector. |
| 7 | [11](../../../../lessons/ev3lessons/porter/11.webp) | Place four outer bearings and two inward-facing motor supports on the first black crossbeam. Insert two separate axles and red bushes before fitting the other beam. Check the exposed ends are equal. |
| 8 | [11](../../../../lessons/ev3lessons/porter/11.webp), [12](../../../../lessons/ev3lessons/porter/12.webp) | Fit the blue pins to the medium motor. Use the red mounting beams and centre angle piece to align the motor with the steering assembly. Mount beneath the EV3 with the connector towards the walker. |
| 9 | [13](../../../../lessons/ev3lessons/porter/13.webp) | Fit the narrow rollers to opposite sides of the red arm with tan axle pins. Extend two long black axles over the EV3 towards the walker using the red joiners. |
| 10 | [14](../../../../lessons/ev3lessons/porter/14.webp) | Join both red handles to the EV3 side rails. Align the tray supports at the marked joint in printed step 69. Seat the black axle ends in their connectors. |
| 11 | [14](../../../../lessons/ev3lessons/porter/14.webp), [15](../../../../lessons/ev3lessons/porter/15.webp) | Pair the tapered panels with the wide ends together, smooth sides out. Join the pairs around two grey 5 × 7 frames. Turn the tray over, fit the hinge connectors and attach it at the walker end before lowering it onto the rails. |
| 12 | [16](../../../../lessons/ev3lessons/porter/16.webp), [17](../../../../lessons/ev3lessons/porter/17.webp) | Fit the tyres to the two large wheels. Slide them onto the axle ends. The roller arm is shown in the upper position indicated by the arrow on page 16. Compare the side elevation on page 17. |

## Scope and reproduction

The 12 sections above cover 42 illustrated stages. The 222 placements show a walking pose. The cart is inclined by 15 degrees as estimated from the side elevation. Keep the infrared unit facing away from the motor socket. The hidden knee stops, arch overlap, head links, steering sleeve and tray pivots are inferred. In particular, the two 5L pivots are a proposed fit for the partly concealed supports on pages 14 and 15. Check the beam lengths and pin types against the original before loading the tray.

Count the parts from the illustrated trays. Do not assume that one [31313 Home kit](https://www.lego.com/cdn/product-assets/product.bi.core.pdf/6124045.pdf#page=47) supplies every item. The model calls for two red eleven-hole beams, four black thirteen-hole beams, six long bearing pins and two black 12L axles. The last pair is absent from the Home parts list. Check the tan studded axles, long tan pins, red end pieces and connector colours separately. No leads or programs from pages 17 and 18 are included.

Run `python -B assemble.py` with Python 3.11 or later in this folder to regenerate [model.ldr](model.ldr). The 1-based placement numbers in [steps.json](steps.json) refer to the editable geometry. The generator places each piece once in the listed order. A hole pitch is 20 LDraw units. The model references the official LDraw parts library.

With NumPy and the local LDraw archive, run `python -B check_fit.py path/to/ldraw-library.zip`. This checks the lowered tray and a 45-degree lift. The strict checker reports six contacts at the centres of the 87082 pins from printed steps 49 to 52. Each pin has a transverse bore. The additional test verifies the actual axial alignment and insertion span of the four bearings and two motor mounts before admitting those six pairs. It also checks both ends of the upper tie, the hidden tray supports and the moving crank links. No continuous motion, foot clearance, traction or loaded steering test has been performed.

Original design © 2020 EV3Lessons.com. Young-jun Yi, Funers (JUNA Studio). The reconstructed placements and captions are a Brick Studio adaptation under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
