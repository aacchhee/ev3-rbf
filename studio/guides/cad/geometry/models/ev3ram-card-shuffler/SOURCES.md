# EV3 Card Shuffler · sources and reproduction

© 2018 EV3 Robots and More. [Original design](https://ev3robotsandmore-en.jimdofree.com/ev3-projects/lego-mindstorms-ev3-card-shuffler/) · [designer’s downloads](https://drive.google.com/drive/folders/11aT6fqQiFdRVnSeg6qdIgNiy_HEAutqV) · [licence and use notes](https://ev3robotsandmore-en.jimdofree.com/home/). The design, placement data, new drawings, translations and adapted instructions are distributed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Commercial use requires separate permission. Project software retains its existing licence. No original PDFs, author photos, executable projects, LDraw meshes or conversion tables are bundled.

The project includes the designer’s copyright credit. LEGO and MINDSTORMS are trademarks of the LEGO Group, which does not sponsor, authorize or endorse this work. [LDraw](https://library.ldraw.org/) is a trademark of James Jessiman. [Part authors, file hashes and licence notices](credits.json) accompany every rendering. See [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Source revisions

- [Kartenmischer.ldr](https://drive.google.com/file/d/1cQY6zfZ0U631opaIrttMJuuSiokGD8Gm/view) · Sat, 29 Sep 2018 18:36:33 GMT · SHA-256 8a7a221a7fc75fcbfa2d23b40c70880c56a85f4c2711676df479481694b569b6
- [Kartenmischer.mpd](https://drive.google.com/file/d/1i__Gcn9D2pAqYYznVuUYCZIoDVN9Wp6t/view) · Sat, 29 Sep 2018 18:36:33 GMT · SHA-256 ebd748c53dbcf41fc6b27e8f7eba59196cf094c4f201317f4ee6caf665a1f503
- [EV3_Kartenmischer.pdf](https://drive.google.com/file/d/1o-I3dyU-IKArsZKdXm9Otcek2dOjCo6O/view) · Tue, 15 Dec 2020 19:36:39 GMT · SHA-256 45b7f07ef47b74a69aaf5ae7c3ad70e9d0d30010dee8131d9e13e018893a03f8
- [archive Kartenmischer.lxf](https://drive.google.com/file/d/1pUxUNj3tAxe1sN9g9e4hiQXgWDqFBJt7/view) · Fri, 27 Apr 2018 14:03:47 GMT · SHA-256 a5c0c663f9f79b361b2592b79781fd044b358aaea0f4f19db2b75b465c9eefcb

## Geometry and checks

The publisher’s MPD defines the geometry, colours and ordering. Nested transforms are multiplied in file order, including each repeated instance. The independent LDR expansion gives identical part and colour counts with under 0.001 LDraw unit of position difference. One stud is 20 LDraw units. The PDF page references use the cover as page 1. No video or inferred mirrored placements were used.

Build the left feed from PDF pp. 2–30 and the right feed from pp. 31–58. The end wall on p. 14 is marked ×2, mounted on pp. 15 and 43. The second instance uses the dedicated MPD child transform at line 474. The 6L shafts and rollers are on pp. 25–29 and 53–57. MPD lines 197, 345, 347–355 and 364, 520, 522–530 give the two independent drives. Both shafts run parallel to Z. Each shaft carries paired tyre centres 100 LDU apart at Z = −210 and −110. The shafts are at X = −210 and +150 with Y = −150, a separation of 360 LDU or 18 studs. These are centre distances, not a measured card gap.

The opposed trays face the central collection bed. Compare the open units before connecting the central beams on pp. 59–82. The touch sensor and axle supports are shown on pp. 83–87. The EV3 cradle goes on last, pp. 102–104. Page 105 lists the rigid parts, including 90 black friction pins and four tyre/rim pairs. Page 106 assigns ports A and D to motors without assigning sides, and input 4 to touch. The original LXF contains one each of 11145, 11146 and 11147 in its 263 brick records. Their positions are omitted from the MPD.

First pair and fasteners views on pp. 3 and 32 show the same-side 5L stack. In placement order, the first long pins 3–4 (91–92) engage the motor, 5 × 7 frame and inner beam 5 (93). Pins 6–7 (94–95) reverse direction through the inner and outer beams. The exposed ends take the two cross blocks in the next step. On pp. 15 and 43, pins 43–44 and 131–132 project down from the two end walls into frames 2 and 90.

On pp. 65–67 pins 186–187 and 5L axles 188–189 enter the supports. On pp. 82–83 hold bush 208 between supports 76 and 184 for axle 209. On pp. 85–87 the 8L stop axle passes from outside sensor 212 through its upper hole and supports 204, 194, 185, 164 with bush 213 between the final two supports. Its flange stays on the outside. Pages 96–101 show the three stop pins at each end and the blue axle pins through connectors 239 and 241 into beam 243.

On pp. 102–104 two different pairs of upright pins support the brick, each 12 studs apart. Pins 256–257 fit the EV3 to the separate 13L cradle first. Pins 259–260 go into the side of the EV3 housing only. The remaining two case holes fit tray pins 244–245, already installed in beam 243. The fastener view for the last joint omits the EV3 to expose both locations.

The guide starts with loose parts and groups short adjacent source steps. A highlighted complete subassembly is mounted once. Its pieces were counted in its own stages. Close-ups omit other pieces. All fit checks are static. Motion, cable routing, friction and physical operation have not been verified.

## Reproduce offline

Use Python 3.11 or newer with NumPy, Node 22.15 or newer and the project-pinned LDraw archive. Run these commands in the model folder. CAD is the parent studio/guides/cad directory. Supply the original MPD listed above for the first command, or use the included placement ledger for the drawings. Use a separate scratch directory for the generated mesh.

    python rebuild.py ORIGINAL.mpd .
    python render.py . LIBRARY.zip CAD SCRATCH
    python fasteners.py . LIBRARY.zip CAD SCRATCH
    python guide.py
    python ../../check.py LIBRARY.zip model.ldr
    quarto render guide.qmd --to html

Use the website’s CTM Assessment extension for the Quarto step. Keep the generated HTML beside the local pictures. In geometry.json each step is [module, local step, submodel line path, additions]. Each addition is [LDraw ID, colour, position and row-major matrix, source line]. In steps.json the array rowNumbers is one-based, while add and join use zero-based indices.
