# LuuMa EV3 · JK Brickworks 5981 and 5982

[Build from loose parts](BUILD.md) · [Editable model](model.ldr) · [Inventory](INVENTORY.md) · [Reproduction](../CLASSROOM.md)

Jason Allemann designed the [original machine](https://jkbrickworks.com/luuma-ev3/). Compare his [demonstration](https://www.youtube.com/watch?v=6xCd55oSgO4), [uncovered mechanism](https://jkbrickworks.com/jkbw/wp-content/uploads/2014/01/luumaEV3Core.jpg) and [exterior](https://www.flickr.com/photos/truedimensions/9823859194). The machine has a mobile chassis, a retractable switch and a hidden arm under the large opening.

* 5981 is the [core](https://bricksafe.com/files/JKBrickworks/instructions/5981luuma.pdf) and has a separate [parts list](https://jkbrickworks.com/lego/customs/5981/5981luumaparts.htm). Check pp. 4–8 for the toggle, pp. 9–23 for the wheels and motors, pp. 24–31 for the sensor support and pp. 32–36 for the final links and cabling.
* 5982 is the [enclosure](https://bricksafe.com/files/JKBrickworks/instructions/5982luumaFrame.pdf) with its own [parts list](https://jkbrickworks.com/lego/customs/5982/5982luumaFrameparts.htm). Check pp. 3–9 for the support blocks, pp. 10–13 for the hatch, pp. 14–26 for the fixed roof and pp. 27–36 for the walls.

The original manuals and design are © 2013 Jason Allemann. Follow the links to consult them and their use terms. These drawings, proposed assembly order and captions are an independent study. No source page, video, program or third-party CAD asset is bundled. [LDraw part terms](https://library.ldraw.org/documentation/licenses-and-legal/legal-information) apply separately.

## Original video checkpoints

* **Steps 13–15, 19–25 and 30** — [00:00](https://www.youtube.com/watch?v=6xCd55oSgO4&t=0s) shows the red lever in a slot through the black top and a separate opening near one end. At [00:42](https://www.youtube.com/watch?v=6xCd55oSgO4&t=42s) the hand is above the lever with the cover closed.
* **Steps 1–5, 16–18 and 30** — [01:25](https://www.youtube.com/watch?v=6xCd55oSgO4&t=85s) and [01:39](https://www.youtube.com/watch?v=6xCd55oSgO4&t=99s) show the underside. Compare the four tyres, red parallel rails, grey cross supports and light-coloured motors.
* **Steps 3–5, 8–11 and 17–18** — [01:54](https://www.youtube.com/watch?v=6xCd55oSgO4&t=114s) shows the exposed chassis with a grey sensor head at one end, cable loops, a yellow wheel bush and the rails. The cover stands separately. The frame does not establish every axle depth or hinge offset.
* **Steps 25–30** — [02:03](https://www.youtube.com/watch?v=6xCd55oSgO4&t=123s) and [02:08](https://www.youtube.com/watch?v=6xCd55oSgO4&t=128s) show the closed case again. Compare the final outline and check that the lever remains accessible.

## Fit and evidence

* **Observed** — four tyres on separate axles. Two large motors drive the arm and switch mechanism. A medium motor drives the wheels. The enclosure sits over a separately assembled core. Its hatch and switch move independently.
* **Reconstructed** — a 38 × 22 shell with nine brick courses, a 16 × 8 hatch, 176 square tiles and two smaller openings. The wheel centres are 12 pitches apart on each rail. The switch is drawn at 14 degrees. The wall bonds, pin depths, roof joints, lower edge clearance and sensor alignment are inferred. The nominal wheel stack has a half-stud of end float. Keep the spokes outside and the inner bush against the hub. This study raises the shell two plates to clear the controller and adds four short ties around the upper corners. Build the core first and check the cover separately.
* **Unresolved** — the plate layout and hinge links are a proposed alternate arrangement. Check the hinge under the roof and all four side supports before lowering it. Expect adjustments at the switch carriage, link pins, motor lugs, upper IR mount, tyre bushes, brick bracket and lid. A static pose and coarse volume checks cannot establish that these joints seat or that the mechanism clears the roof in motion. No physical assembly, calibration or drive test has been performed.
* **Inventory** — the two lists count 216 and 580 items including five leads and one core placeholder. This study uses 746 rigid references. Use the generated inventory for these drawings. It requires extra 3701 (3), 3023 (3), 3021 (3), 3022 (2), 3832 (2), 4519 (1), 32556 (1) and 3710 (1) versus the combined original lists. The AA housing 95646 stands in for 95646c01. Several original fasteners, spacers and reinforcing plates are unused. The black enclosure needs additional parts beyond a Home 31313 box.

## Cables

With power off, connect B to the large switch motor, C to the large arm motor, D to the medium wheel motor, 3 to IR and 4 to colour. Use four 25 cm leads and one 35 cm lead, kept clear of the arms, tyres and hatch. These flexible leads are described in the steps and omitted from the CAD. The existing catalogue profile uses a different set of ports and sensors. No program or port settings are changed here.

From this folder run `python -B assemble.py`, then from its parent run `python -B classroom.py luuma --render <library-folder>` and `python -B classroom.py luuma --check`. The library folder contains the pinned ZIP.
