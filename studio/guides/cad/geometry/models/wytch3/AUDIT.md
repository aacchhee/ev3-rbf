# Wytch3

Start with Ahmad Sahar’s [original description](https://ev3lessons.com/en/RobotDesigns.html), [picture](https://ev3lessons.com/RobotDesigns/images/wytch31.png) and [photographic manual](https://ev3lessons.com/RobotDesigns/instructions/wytch3.pdf). The PDF digest is `ba2137bacb9c2175d96fd33c7d7c3866c703059be8af0540e6a52951e897540a` (SHA-256). Inspect [the bare chassis](../../../../lessons/ev3lessons/wytch3/2.webp) and [finished robot](../../../../lessons/ev3lessons/wytch3/97.webp) before looking at our drawings.

[Review the full build](BUILD.md) · [See the complete pose](wytch3-reference.png) · [Inspect the standalone file](model.ldr)

## What to verify

The first photo already has a chassis. We inferred its assembly from [Philippe Hurbain’s TRACK3R](https://library.ldraw.org/omr/sets/1018) without the side covers or spinner. The [23-stage chassis](../tracked-base/chassis.ldr) is included in full. Check the EV3 orientation, housing variant, motor mount, track spacing, infrared sensor, cable clearances and red fasteners against page 2. The [conversion record](../track3r/AUDIT.md) gives the source digest and changes. Our order differs from the LEGO manual.

[The generator](assemble.py) adds the rider and broom in 15 groups. The 403 placements include 72 tread segments for two rubber belts. This is a **static study**. Hidden fasteners, axle engagement, panel layering and angles remain estimates. It has no physical fit or motion check. Use the originals for the elastic band and cable runs, which are omitted.

- [Photos 3–19](../../../../lessons/ev3lessons/wytch3/7.webp). Review the medium motor pulley, upper pair of pulleys, five blades, yellow half bushes and offset handle. Check the exposed axle ends and where the elastic band passes the supports.
- [Photos 20–39](../../../../lessons/ev3lessons/wytch3/36.webp). Check the rising rail, both L-shaped leg braces, bent beams, grey pivot axles and shoe connectors. The two links now terminate at EV3 side sockets. The generator solves a 160-unit centre distance from each socket to the upper ball. The actual choice of pivot holes needs confirmation.
- [Photos 40–61](../../../../lessons/ev3lessons/wytch3/60.webp). Check the short shoulder inserts, bent arms, grey hands, two layers of white panels, three equal red rails and central spacer. Confirm that the hands reach the handle without forcing the arm angle.
- [Photos 62–81](../../../../lessons/ev3lessons/wytch3/80.webp). Check the grey six-hole block, red cheek pieces and teeth, nose, rear eyes and hat pins. Compare [the separately reconstructed eye mount](../../../../lessons/cad-animals/AUDIT.md).
- [Photos 82–97](../../../../lessons/ev3lessons/wytch3/94.webp). Check the panel handedness, two T pieces, two L pieces and the V-shaped support. The brim outline, layering and pin locations are approximate. Confirm where the red fitting sits.

Original design and photographs by Ahmad Sahar, Tomafuwi Productions, © 2020 EV3Lessons.com. Adaptation and drawings by ev3-rbf contributors under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Retain the attribution for Philippe Hurbain’s adapted [chassis](../tracked-base/chassis.ldr) under [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/). [LDraw parts](https://library.ldraw.org/) retain their own authors and terms.
