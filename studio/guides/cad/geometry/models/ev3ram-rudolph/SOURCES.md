# Rudolph the Reindeer · sources and reproduction

© 2016 EV3 Robots and More. [Original design](https://ev3robotsandmore-en.jimdofree.com/ev3-projects/lego-mindstorms-ev3-rudolpf-the-rendeer/) · [designer’s downloads](https://drive.google.com/drive/folders/1beQmLxgxOadkXWvSbrVGv7WLOmiidR4X) · [licence and use notes](https://ev3robotsandmore-en.jimdofree.com/home/). The design, placement data, new drawings, translations and adapted instructions are distributed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Commercial use requires separate permission. Project software retains its existing licence. No original PDFs, author photos, executable projects, LDraw meshes or conversion tables are bundled.

The project includes the designer’s copyright credit. LEGO and MINDSTORMS are trademarks of the LEGO Group, which does not sponsor, authorize or endorse this work. [LDraw](https://library.ldraw.org/) is a trademark of James Jessiman. [Part authors, file hashes and licence notices](credits.json) accompany every rendering. See [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Source revisions

- [archive Rudolpf.lxf](https://drive.google.com/file/d/1DNiSX4FVg8So1so16PzalF7UfriZtPrY/view) · Fri, 27 Apr 2018 14:04:13 GMT · SHA-256 102c9b69ce98e32b3d02f33464b29f0f3caff12b037b52d21c59811dd4c8bbeb
- [rudolf Anleitung.pdf](https://drive.google.com/file/d/1OL_6tHd4zPkrshaUJfqPKbSpBSVDgv3_/view) · Fri, 27 Apr 2018 14:04:19 GMT · SHA-256 bb35b9bb36399a65c7ab130262e8ca2dbc5d1ad0ba7beb9cd3f7fa56bedeb585

## Geometry and checks

One stud is 20 LDraw units. The page numbers include the cover. No video frames or inferred mirrored placements were used.

The conversion uses the project ldraw.xml file with SHA-256 3c7f9113d8fb50705be52784a38a799516c3c8d3209dbdf1cd7dea3f3e422753. The linked LXFML 5.0 file (BrickSet 1564.2) supplies the positions, part colours and nested step order. The PDF credits Malte. The first item on p. 2 is the handheld remote. Keep it aside. The head uses a medium motor on pp. 18–20, a touch sensor on p. 37 and two tan bevel gears on pp. 38–39, followed by the two antlers and their mounting on p. 47. Compare the teeth and shafts before closing the head. The EV3 brick and white body panels on pp. 48–61 sit above the open support frame on pp. 62–83. The IR sensor faces out. The two diagonal 9L braces at p. 80 reach the paired large motors. Their pulleys, rubber rings and stop axles appear on pp. 84–87. The upper pivot closes on p. 93. Join the two units on p. 94 and check the full pose on p. 95.

The LXF material numbers 138, 199 and 5 map to LDraw dark tan 28, dark grey 72 and tan 19 respectively. No deliberate part or colour substitutions were introduced. The stock comparison uses the 31313 element list. It identifies two 6589 bevel gears against one supplied. The 228-piece total on the PDF cover includes the handset and five cables. Their endpoint records and source pages are in geometry.json. No rigid cable connectors or flexible cable geometry were added. The 35 cm lead starts at the medium motor on p. 21 and reaches the EV3 on p. 58. The touch sensor on p. 37 reaches the outer input on p. 53. The two 25 cm leads inserted at opposite outer motor ports on pp. 57 and 58 reach the large motors on p. 93. The remaining 25 cm lead on p. 60 reaches the IR sensor on p. 78. Compare the ports with the display above the arrow keys. Spatial assignments are inferred from the original endpoint positions and the PDF drawings. The stage tray counts each cable once at first insertion.

Inferred pose adjustment. On the published pose, pins 210 and 213 miss the far bores in braces 193 and 194 by approximately 1.26 LDU. The adaptation rotates the attached head and both front motor groups together about hinge 222/223 by approximately one degree. Each 9L brace turns about its existing upper pin (192 or 195) until the bore centres span 160 LDU. Residual error is below 0.003 LDU. This preserves rigid geometry and all head mounts. The original cable records remain unchanged.

## Assembly order and inferred adjustments

The placement numbers refer to transforms.json, starting at one. Each drawing uses the position of the finished part, including when the builder must hold it until the next stage. The guide reorders individual pieces from the digital sequence to keep collars accessible. The PDF list at each stage follows the pieces. The red head beams are four studs apart until the two side beams join them. The sensor fork is separate until axle 72 passes through beam 64, gear 71 and block 63 into bush 78. Join each pair of white side panels before pressing it onto its EV3 pins. The head and EV3 share cables at p. 61. They mount independently on p. 94.

The original CAD seats 3L pins 186, 189, 192 and 195 with the collar between the inside beam and frame 196. That order would trap the collars inside the closed fork. In this inferred assembly each of those four pins is turned end for end about the same centre. The longer ends enter from outside through the frame into red beams 169 and 170 at stage 45 and hanging braces 193 and 194 at stage 46. The four exposed short ends fit 15L beams 188 and 191 at stages 53 and 54. Each side rail then covers nine tips. This changes neither the part counts nor the hole locations.

The source rounds the IR support angles independently. The two 11L beams now span the exact 8 by 6 stud triangles from their lower pins to the frame. In LDraw units each rises from Y = −90, Z = 110 to Y = −250, Z = −10. Sensor 171 and its two fasteners use the corresponding holes at (−186, 38) and (−202, 26) in that plane. This reduces the larger upper-pin offset from 0.39 to below 0.01 LDraw unit and aligns the grey axle with the middle sensor bore.

On pp. 87–93 the two black pins 210 and 213 go into the brace ends before the motors. Slip each vertical 5L beam into the motor fork before inserting red stop pins 211 and 215. Connect the motor leads before seating the head. The only inner yellow half bush on the pulley axles belongs on axle 204.

The guide starts with loose parts. A highlighted complete subassembly is mounted once. Its pieces were counted in its own stages. Close-ups omit other pieces. All fit checks are static. Motion, cable routing, friction and physical operation have not been verified.

## Reproduce offline

Use Python 3.11 or newer with NumPy, Node 22.15 or newer and the project-pinned LDraw archive. Run these commands in the model folder. CAD is the parent studio/guides/cad directory. Supply the original CAD listed above for the first command, or use the included placement ledger for the drawings. Use a separate scratch directory for the generated mesh.

    python rebuild.py ORIGINAL.lxf . --ldmap ldraw.xml
    python render.py . LIBRARY.zip CAD SCRATCH
    python fasteners.py . LIBRARY.zip CAD SCRATCH
    python guide.py
    python ../../check.py LIBRARY.zip model.ldr
    quarto render guide.qmd --to html

Use the website’s CTM Assessment extension for the Quarto step. Keep the generated HTML beside the local pictures. In geometry.json each step is [module, local step, submodel line path, additions]. Each addition is [LDraw ID, colour, position and row-major matrix, source line or LXF reference]. In steps.json the array rowNumbers is one-based, while add and join use zero-based indices.
