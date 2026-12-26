# EV3 Candy Machine · sources and reproduction

© 2017 EV3 Robots and More (PDF p. 116). [Original design](https://ev3robotsandmore-en.jimdofree.com/ev3-projects/lego-mindstorms-ev3-sweet-machine/) · [designer’s downloads](https://drive.google.com/drive/folders/1QvJ0ChH8ikv5yqpxeKKUPg3nuRfspc58) · [licence and use notes](https://ev3robotsandmore-en.jimdofree.com/home/). The design, placement data, new drawings, translations and adapted instructions are distributed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Commercial use requires separate permission. Project software retains its existing licence. No original PDFs, author photos, executable projects, LDraw meshes or conversion tables are bundled.

The project includes the designer’s copyright credit. LEGO and MINDSTORMS are trademarks of the LEGO Group, which does not sponsor, authorize or endorse this work. [LDraw](https://library.ldraw.org/) is a trademark of James Jessiman. [Part authors, file hashes and licence notices](credits.json) accompany every rendering. See [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Source revisions

- [EV3_Suessigkeiten-Automat.pdf](https://drive.google.com/file/d/11kX4u4uAZl0J-KIR5eKQCMxwcQzpzmLM/view) · Tue, 15 Dec 2020 19:38:57 GMT · SHA-256 b4263642cc4eec078c18b6b9701b6027df97beaf3b21cc5a15895d56d5ac4045
- [Suessigkeiten_Automat.ldr](https://drive.google.com/file/d/1Qt8cVe6_KMSGVG80E2BpBmcZT2mstPEd/view) · Sat, 22 Sep 2018 17:47:38 GMT · SHA-256 06f9ebf7965bced94ca190a3919b9a61e4a1324dea432785620ec077c9dfde32
- [archive Süßigkeiten-Automat.lxf](https://drive.google.com/file/d/1t5DBjM5EdaIfHj2q8CIMKL-2UVRPZkM7/view) · Fri, 27 Apr 2018 14:04:52 GMT · SHA-256 c693683dbb6ba74c2047ff0658cb506eca50552303545a56ace05c5f8ed328aa
- [Suessigkeiten_Automat.mpd](https://drive.google.com/file/d/1wy4q-LMF9SzTzr3VtAFwtBXCMbaI4p-K/view) · Sat, 22 Sep 2018 17:47:37 GMT · SHA-256 8a5685ccdb664560a008ca7b2373b09f34f4fb962ae2d883a7f049f2d0e304b0

## Geometry and checks

One stud is 20 LDraw units. The page numbers include the cover. No video frames or inferred mirrored placements were used.

The designer’s MPD supplies the nested build sequence and part colours. Before adjustment the 312 placements agreed with the companion LDR to within 0.001 LDraw unit in position. The parts panels on PDF pp. 113–114 also give 312 physical parts. One large motor 95658 is drawn as case 99550c01 and hub 99617c01 so that the hub can turn independently. Both refer to the same MPD line. The inventory counts them once. There are 313 LDraw references and three additional leads from the LXF. The colour sensor uses the longer 35 cm lead. The touch sensor and motor each use a 25 cm lead. Follow p. 115 for colour on input 4, touch on input 1 and the motor on output D.

## Mechanism and inferred adjustments

Placement numbers below are one-based references in transforms.json. The original MPD ordinal after the motor is one less. Source line numbers remain in geometry.json, with the full instance path for repeated blocks.

- On pp. 7–12 the 7L axle 18 carries a pair of 5L cheeks and three red bushes. Black pin 24 is fitted through the transverse eyes of 23 and 25 before the second cheek closes. The two eyes are turned about their original stems and pin 24 is seated on their common bore. The two stem centres are 20 LDraw units apart. The 7L axle 52 on p. 19 secures the other end of the motor support.
- The fixed guide on pp. 23–45 carries two red blocks on 5L axle 101 between T-beams 90 and 106. Its stationary red bushes 110 and 120 are beside the moving end bushes 124 and 132. In the depicted position the matching bush centres are about one stud apart. These are the inferred travel stops on that side. The pair of moving 9L beams 125 and 131 rides in the channel between the lower beam stack and the red blocks. Keep all four bushes clear of the channel. To avoid trapping the slider behind the stops, stages 25–31 mount the open guide, place the slider from above and only then seat both crank arms sideways. Stages 32–40 close the red bridge and install both stops. PDF references follow the parts in this reordered sequence.
- The crank on pp. 46–51 turns on the large motor. Hub 27 is clocked by 4.999301° about its shaft to line up both pairs of black pins 121–122 and 139–140. A tan frictionless pin 129 joins the slider and 5L connecting beam 130. On the other end, shaft 133 passes through the beam between two pairs of yellow half bushes. The two bent arms 138 and 141 join that shaft to the hub. The 5L cross axle 123 at the nose has one centre bush with one outer bush on each side. The guide shows this single pose, without asserting a working stroke.
- The fixed tower on pp. 52–65 receives its two side supports on pp. 66–85. Axles 156 and 157 extend out from the upper frame. They carry the red end blocks and two yellow half bushes per side. Lower 8L stop axles 203 and 226 go in from the outside. Leave the two long projecting 8L axles 183 and 206 unobstructed for the release assembly.
- On pp. 86–95 the two 8L transverse axles 230 and 239 carry the lower ends of the bent release arms. Slide the red-and-black stops 232–234 and 241–243 along those axles until their side holes line up with axles 183 and 206. Their inferred adjustments are −0.999839 and −1.000183 LDraw units along the respective local axes. Both release halves slide onto the projecting axles together. The black links on the red 11L arms click over the two ball pins in frame 151. Each link spans five studs from socket centre to socket centre. To seat both sockets, arms 253 and 256 turn about their actual pivots by −1.102494° and −0.760876° respectively. No part is stretched.
- The coin entry is built separately on pp. 96–106. At p. 107 align pin 2 with the frame, axle pin 5 with the hollow stop bush of pin 265, and the 9L axle 276 with the two holes in the base. The EV3 and touch assembly follow on pp. 108–112. Each lead is counted once. As an inferred assembly aid, connect the motor end at guide stage 7, the colour end at stage 82 and the touch end at stage 87 while the sockets are exposed. Finish the other ends according to p. 115. No flexible cable geometry is supplied.

## Pin sequence and axle alignment

At stage 17 (PDF p. 23), count from the end of beam 67 that meets blue pin 68. Position 3 takes black pin 69 between beam 67 and the 5L beam 72. The 5L projects two holes past this end. Lay beam 73 end to end with 72. Fit the long ends of the blue pins through both layers at positions 1, 4 and 6. This leaves their collars outside the middle beams. Black pin 74 at position 2 joins 72 to the closing beam 75. The open view shows all four projecting ends before 75 goes on. On p. 97, fit both 2L beams 270 and 269 to the long end of pin 268 while loose. Lower them together inside frame 259 and then seat the short end. The first view shows the two beams separated along the pin for clarity.

The following small changes to the published pose are inferred from the mating holes. The original parts, lengths and connection points are retained.

- Pages 47–49. The centres at 129 and 133 were 79.232 LDU apart. Moving the slider 0.885 LDU along its guide and turning link 130 by −0.354° about pin 129 gives the 80 LDU span of the 5L beam.
- Pages 84–85. Axle 226 moves by approximately (+0.392, −0.822, +0.0002) LDU to centre it between the end holes of 170 and 212. The largest remaining centre offset along this shaft is 0.155 LDU at beam 182.
- Pages 96–106. Axles 263 and 273 move with their red blocks by about 0.750 LDU to follow the holes in the two sets of three beams. The upright and attached sensor assembly turn by −0.537° around pin 296 to seat them on 9L axle 276. Its original seat and cross angle in the base stay fixed. Connector 305 and studded axle 306 slide about 0.750 LDU along axle 304 to centre 306 in both red blocks. These small adjustments are built into the drawings.

These are nominal CAD seats. Fine sections through the part meshes retain small areas of contact, including at the lower support axle and the crank link. They do not establish operating clearance.

## Scoped geometry checks

The project checker models pin cores as solids, including some holes in the body. Three placement pairs in the project's joint-exceptions.json are specific to this model. Pin 24 passes through the open eyes of 23 and 25 on p. 8 with centreline offsets below 0.001 LDraw unit. At 5 and 265 on pp. 2 and 96–107, the axle end enters the hollow stop bush along local X from −30 to −10 LDraw units. The two eyes and this stop bush were also checked against the actual LDraw triangles. No swept motion, load test or powered cycle was performed.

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
