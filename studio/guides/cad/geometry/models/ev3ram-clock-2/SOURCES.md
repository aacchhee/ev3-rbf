# EV3 Clock 2.0 · sources and reproduction

© 2017 EV3 Robots and More. [Original design](https://ev3robotsandmore-en.jimdofree.com/ev3-projects/lego-mindstorms-ev3-clock-2-0/) · [designer’s downloads](https://drive.google.com/drive/folders/15CisJVjHAOgaVHoS1y2GV59UUQdqwbWm) · [licence and use notes](https://ev3robotsandmore-en.jimdofree.com/home/). The design, placement data, new drawings, translations and adapted instructions are distributed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Commercial use requires separate permission. Project software retains its existing licence. No original PDFs, author photos, executable projects, LDraw meshes or conversion tables are bundled.

The project includes the designer’s copyright credit. LEGO and MINDSTORMS are trademarks of the LEGO Group, which does not sponsor, authorize or endorse this work. [LDraw](https://library.ldraw.org/) is a trademark of James Jessiman. [Part authors, file hashes and licence notices](credits.json) accompany every rendering. See [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Source revisions

- [EV3_Clock_2_0.pdf](https://drive.google.com/file/d/1-s0ouANuFKMPzV0ZWr9t-D_FqPCbVM3L/view) · Tue, 15 Dec 2020 19:41:37 GMT · SHA-256 13b4f5b915c22148c14d5243e91f490377f9799d6397f1fdda6c92aada871e1c
- [Clock_2_0.mpd](https://drive.google.com/file/d/1OpEmacCY7Az0dVwb5P-0wjLqdEPqcgbL/view) · Fri, 27 Apr 2018 14:01:43 GMT · SHA-256 55f550a5bb6e0e06e97fc500d448be7afb147bda669118071f0d348928237455
- [Clock_2_0.ldr](https://drive.google.com/file/d/1p_RFUVEcTssMfSKpXegz7dz7IjONzVXW/view) · Fri, 27 Apr 2018 14:01:44 GMT · SHA-256 b77ace64704f8611c2b03a6ff19a48077cec42102efd0dde64985e3bbe814e7d

## Geometry and checks

The publisher’s MPD defines the geometry, colours and ordering. Nested transforms are multiplied in file order, including each repeated instance. The independent LDR expansion gives identical part and colour counts with under 0.001 LDraw unit of position difference. One stud is 20 LDraw units. The PDF page references use the cover as page 1. No video or inferred mirrored placements were used.

PDF pp. 11–17 show the two worm shafts and the first 24-tooth gear. Pages 19–28 cover the front frame, 28-tooth turntable, 5L centre axle and second 24-tooth gear. The 20-tooth double-bevel gear is added on p. 29. The medium motor assembly and 12T / 20T bevel pair are on pp. 33–45. The large motor support is fitted on pp. 46–67. The stand, touch sensor and dial frame follow on pp. 72–86. The short black and long red indicators share a centre. Compare the turntable, through axle and retaining connectors before enclosing the mechanism.

Recorded correction. On pp. 26–27 the five-piece red indicator fits the axle. The source transform at MPD line 336 places its connector centre 1.0001 LDU above the axle in lines 295–300 and the gear in line 306. The adaptation translates the entire group, placements 78–82, by +1 LDU on Y with the original angle and lengths. The residual is less than 0.001 LDU. The correction is inferred from the mating geometry. The two identical rails on p. 77 are counted separately. The section named farbsensor contains a touch sensor. PDF p. 89 gives ports A, B and 1. Pages 87–88 list parts. The project’s supplemental diagram specifies 4652236 and 4652235. Inventory comparison also finds 10 red bushes against nine in 31313.

On PDF pp. 13–14 the author’s MPD line 120 locates the 7L shaft group about 0.71 LDU off centre. The keyed openings of the two red bushes on lines 125–126 also differ in rotation from the shaft. The adaptation seats placements 36–40 and 83 on X = −20, Y = −130 through the 5L beam 16 and the centre block 53. The 7L axle gives the common cross angle of approximately 24.6°. This is an inferred alignment of the original six parts. The first 24T gear remains behind beam 16, with one bush on the gear side and two on the front side. The 20T gear goes onto the exposed shaft at p. 29.

PDF pp. 18 and 25–30 use two perpendicular insertion directions. The guide defers the bent beam 51 on p. 18 until step 25. On the loose front frame, pins 74–77 enter from the sides before the front is joined to pins 49–50 and the shaft at step 24. Both bent supports can then slide in sideways. On pp. 85–86 fit pins 235–236 to the separate dial corners 195 and 194 before lowering the dial to frame 1. The CAD ledger retains the original order for reference. Follow the guide for assembly.

## Assembly access

On PDF pp. 7–8, pin 17 sits flush in the stacked beams. Pins 22 and 24 reach the 9L beam.

On PDF pp. 9–12 the two insertion directions are perpendicular. Keep the T beam (28, p. 10) off both black pins until step 9. Build the first worm assembly (29–35, p. 11) loose. Fit its blue pin 30 into frame 10 at the upper crossbar as on p. 12. Then slide the T beam along shaft 31 and onto both pins 26–27. This change is inferred from the bore directions. The original positions retain an offset of about 0.25 LDU between the worm assembly and the frame hole centres. Centre the pin and shaft in their holes during assembly.

On p. 28, gently turn the free worm to mesh with the rear 24T gear. The CAD angles are illustrative. On p. 29, turn the free black hand a quarter turn to clear the 20T gear. The step 25 alignment view pivots the toothed turntable half and hand together and shows the gear ahead of the shaft. Leave the hand where it meshes. Do not force it back to the angle in the overview.

Follow the separate five-part callout on PDF p. 40. Build placements 115–119 loose before lowering them together onto pin 110 and beam 114. Axle 117 needs the space above pin 110 during assembly. At step 51 the Fasteners view shows the five pins in the three red blocks before the bent beams cover them.

Steps 48–49 reverse the mounting order on PDF pp. 67–68 to allow straight insertion. First seat the EV3 on pins 101, 102 and 119. Then slide the large motor assembly 132–164 sideways over shaft 31. Pins 9 and 132 join the supports while pins 154, 163 and 164 enter the EV3. The two four-pin blocks go on last. These mounting directions are inferred from the CAD connections. The alignment and joining views isolate the relevant pieces and show their approach, with gaps for visibility.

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
