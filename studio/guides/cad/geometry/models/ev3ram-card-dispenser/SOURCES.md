# EV3 Card Dispenser · sources and reproduction

© 2018 EV3 Robots and More. [Original design](https://ev3robotsandmore-en.jimdofree.com/ev3-projects/lego-mindstorms-ev3-card-dispenser/) · [designer’s downloads](https://drive.google.com/drive/folders/1foHjALyNa2Sdtv4x8GiutvG6caFJ4Pey) · [licence and use notes](https://ev3robotsandmore-en.jimdofree.com/home/). The design, placement data, new drawings, translations and adapted instructions are distributed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Commercial use requires separate permission. Project software retains its existing licence. No original PDFs, author photos, executable projects, LDraw meshes or conversion tables are bundled.

The project includes the designer’s copyright credit. LEGO and MINDSTORMS are trademarks of the LEGO Group, which does not sponsor, authorize or endorse this work. [LDraw](https://library.ldraw.org/) is a trademark of James Jessiman. [Part authors, file hashes and licence notices](credits.json) accompany every rendering. See [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Source revisions

- [Kartenausteiler.mpd](https://drive.google.com/file/d/1bGlJBOfUCp48-OKktw3Y5AlWvy0fucBO/view) · Sun, 23 Sep 2018 20:33:04 GMT · SHA-256 e903f72d26bd988dac1c2b0d1ebbef979105bfe927e12d9d0e4a70028b4a1da2
- [Kartenausteiler.ldr](https://drive.google.com/file/d/1byiRO22FCVgmvtuuSgCE5NfmpDm-VFKv/view) · Sun, 23 Sep 2018 20:33:03 GMT · SHA-256 0d3d24046676834e97c139768249251a79a0570d2a827bc5a91a717a2b008ccf
- [archive Kartenausteiler.lxf](https://drive.google.com/file/d/1Sl6OYyVqn9VOHQ4HfgHu8UdxV1FFqZNf/view) · Fri, 27 Apr 2018 14:03:40 GMT · SHA-256 5ce493ec2f28c3ed0653c92cce24042d78fbd5681154006b7daf5400b2c785cd
- [EV3_Kartenausteiler.pdf](https://drive.google.com/file/d/1X1X0Iv16BuZfNTBjpUWYFu8wUppigLiO/view) · Tue, 15 Dec 2020 19:37:28 GMT · SHA-256 8b7bc209793d15a1959348555054d942bb4610d0a16a17d719f6dfa57b44fa22

## Geometry and checks

One stud is 20 LDraw units. The page numbers include the cover. No video frames or inferred mirrored placements were used.

The author’s MPD defines the order, colours and positions. The publisher LDR gives the same 314 original rigid parts with under 0.001 LDraw unit of variation in position. Each nested instance uses its own transform. The 8L stop axle at line 432 goes into the lower motor on PDF p. 13. Its vertical axis passes through X = −230, Z = 10. The top drive on p. 28 is separate. Its horizontal 6L shaft and tyre centres on pp. 98–102 run along X at Y = −332.025, Z = 70. The tyres centre at X = −280 and −180, five studs apart. Retain them with the two yellow half bushes.

The paired white blades of the exit on pp. 31–40 are at X = −335, −325 and −135, −125. Each inner tip points down and the outer tip points up toward the outlet. Their orientations differ by 135° on each side. The inside blade centre planes are 190 LDU apart. Nominal 0.5-stud thickness leaves nine studs between their inner faces. The side guides including the teeth on pp. 41–48 sit at X = −350 and −110. These static transverse dimensions do not establish a card thickness limit. Fit the open chute on p. 49 before enclosing the feed. The colour sensor on p. 83 looks into the magazine. Page 104 assigns colour to input 1, touch to 2 and motors to C and D without specifying sides. The LXF records two 25 cm leads, one 35 cm and one 50 cm.

## Centre bore and source inventories

The MPD places a black 2780 at line 509 (PDF p. 61, inset 6). Its collar would be trapped when the 3L beam closes over the grey block in inset 7. It would then block shaft 61 on p. 103. Leave this bore empty throughout. At stage 49 hold block 203 and the 3L beam 204 in line by hand while fitting sleeves 205 and 206. The omitted source position is retained in geometry.json under meta.omittedAnchorPin. This is an inferred assembly correction.

The designer’s LXF has no 2780 in this bore. Its grey block and 3L beam are centred at (−230, −112.026, 10) and (−230, −132.026, 10). The LXF has 88 matching black pins plus one elsewhere, reference 316 near (−360, −364.025, −28). Both source inventories count 318 items when the four leads are included. The guide uses 313 rigid parts including 88 black pins, plus four leads, for 317 installed items. The separate LXF pin is outside the MPD assembly sequence.

## Sequences checked at the joints

The placement numbers below refer to rows of transforms.json, starting at one. The short end of each long blue pin goes into the part on the collar side. At stages 11–13 the stop on axle 61 faces down. After lowering the motor, insert axle 67 from above through its motor lug, the two half bushes and beam 40. On pp. 23–25, pins 81 and 82 take the top and bottom holes of the EV3 side column nearest the motor ports. Fit spacer 83 before the touch sensor.

On p. 49 the upper motor and chute are aligned by hand. Stage 41 uses pin 167 through frame 101 into beam 91 before attaching rail 170, and stage 42 uses pin 171 into beam 96 before rail 174. On pp. 54 and 56, both pairs of blue cross ends project sideways out of the rails. On p. 65, pins 219 and 220 on beam 218 enter blocks 89 and 97 and frame 101, while pins 216 and 217 enter connectors 102 and 109. The four sockets facing the coupling form a single row. Each 13L rail has one socket on its inside and one on its outside. The open view at stage 47 shows their positions before the bars go on.

Counting from the end at X = −310, holes 1, 3, 7 and 9 of the end crossbar 228 receive the blue axle pins. Their cross ends meet the sockets at Z = −150 in this order.

| Hole | Axle pin | Red block | Face | Rail | X (LDU) |
|---:|---:|---:|---|---:|---:|
| 1 | 235 | 186 | Outside | 170 | −310 |
| 3 | 232 | 190 | Inside | 170 | −270 |
| 7 | 233 | 187 | Inside | 174 | −190 |
| 9 | 234 | 180 | Outside | 174 | −150 |

The alignment view at stage 53 separates crossbar 228 from the sockets. Black pins 230 and 231 on crossbar 229 fit the other two red blocks 185 and 179.

Build the rear wall on p. 91 from the bottom up. The numbered views at stage 66 use a fixed camera and mark the holes containing the new pair of pins. Count from either end of each 9L beam.

| Beam | Pins | Holes | Next connection |
|---|---|---|---|
| Bottom 288 | 289 and 290 | 4 and 6 | Middle beam 291 |
| Middle 291 | 292 and 293 | 2 and 8 | Top beam 294 |
| Top 294 | 295 and 296 | 3 and 7 | Panels on p. 92 |

Holes 3 and 7 of beam 288 must stay open underneath. When the wall is lowered on p. 93, those holes take the two upright pins 286 and 287 from stage 65. The alignment view at stage 68 shows the gap before seating.

On p. 103 the motor receives projecting ends 195 and 196 as shaft 61 passes through the centre of 203, 204, 207, 208 and 218. Placement 88, a red stop pin, sits in panel 87 beside the EV3, clear of the shaft. Page 104 specifies one port per sensor and only a pair of letters for the motors. The LXF links one 25 cm lead to the lower motor, the other 25 cm lead to the touch sensor, the 35 cm lead to the colour sensor and the 50 cm lead to the upper motor. The guide follows the printed input assignments.

The guide starts with loose parts and groups short adjacent source steps. A highlighted complete subassembly is mounted once. Its pieces were counted in its own stages. Close-ups omit other pieces. All fit checks are static. Motion, cable routing, friction and physical operation have not been verified.

## Reproduce offline

Use Python 3.11 or newer with NumPy, Node 22.15 or newer and the project-pinned LDraw archive. Run these commands in the model folder. CAD is the parent studio/guides/cad directory. Supply the original CAD listed above for the first command, or use the included placement ledger for the drawings. Use a separate scratch directory for the generated mesh.

    python rebuild.py ORIGINAL.mpd .
    python render.py . LIBRARY.zip CAD SCRATCH
    python fasteners.py . LIBRARY.zip CAD SCRATCH
    python guide.py
    python ../../check.py LIBRARY.zip model.ldr
    quarto render guide.qmd --to html

Use the website’s CTM Assessment extension for the Quarto step. Keep the generated HTML beside the local pictures. In geometry.json each step is [module, local step, submodel line path, additions]. Each addition is [LDraw ID, colour, position and row-major matrix, source line or LXF reference]. In steps.json the array rowNumbers is one-based, while add and join use zero-based indices.
