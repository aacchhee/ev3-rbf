# Robot Arm H25 · LEGO Education 45544

[LEGO instructions](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt1462fd6a67d57cc5/5f8801e9722f2a15c7ba2511/ev3-model-core-set-robot-arm-h25.pdf?locale=en-us) · [Cover picture](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt1462fd6a67d57cc5/5f8801e9722f2a15c7ba2511/ev3-model-core-set-robot-arm-h25.pdf?locale=en-us#page=1)

Manual SHA-256 `0dae4c7683606edede0ca7269e7c44324a68d711430b3c64bf021547b38de760`.

[Assembled with loads](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt1462fd6a67d57cc5/5f8801e9722f2a15c7ba2511/ev3-model-core-set-robot-arm-h25.pdf?locale=en-us#page=108) · [Open shoulder and detached gripper](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt1462fd6a67d57cc5/5f8801e9722f2a15c7ba2511/ev3-model-core-set-robot-arm-h25.pdf?locale=en-us#page=94) · [Turntable stop](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt1462fd6a67d57cc5/5f8801e9722f2a15c7ba2511/ev3-model-core-set-robot-arm-h25.pdf?locale=en-us#page=51)

[Build from loose parts](BUILD.md) · [LDraw](model.ldr) · [Overview](overview.png) · [Front](front.png) · [Back](back.png) · [Side](side.png) · [Four-language captions](assemblies.yml)

## What the drawing covers

LEGO Education’s 109-page H25 manual shows two loads, a rechargeable EV3 on white skids, geared base, touch stop, turntable, inclined lift, paired parallel links, colour sensor, motorised gripper and two side panels. [assemble.py](assemble.py) places these in 29 stages. Page references use PDF pages, two ahead of the printed step numbers. The gripper points towards negative Z. Each hole pitch is 20 LDraw units.

[Kuramapicka1’s comparison LXF](https://bricksafe.com/files/Kuramapicka1/mindstormev3-education/45544%20core%20robot%20arm.lxf) · [author’s notes under Kuramapika1](https://www.eurobricks.com/forum/forums/topic/41226-key-topic-official-lego-sets-made-in-ldd/page/198/). LEGO Digital Designer 4.3, LXFML 5.0, brick set 2670, SHA-256 `f2135ec1a46d596e3713f161b633d200089fd3495856ed08c2dc004bc74a6939`. No redistribution permission was identified. Only the official assembly drawings and library parts are needed to understand the reconstruction. The generator takes no fan files as input.

The 45544 core robot arm comparison has 272 top-level entries after excluding five leads. This file has 275 placements. The two large motors each use a housing and independently rotated red hub (`99550c01` and `99617c01`). The bearing uses two mating parts (`99009` and `99010`) and the EV3 with battery appears as one (`95646c01`). The illustrated 30 long pins divide into 28 blue friction pins and two tan pivots. The model also distinguishes the eight smooth grey pins at the red links from short black friction pins. The comparison uses other identifiers for these pin families, axle pins, bushes and electrical assemblies. Grouping the two motors and the bearing gives 272 items. Matching counts do not verify joint positions.

## Assembly checks

- **Steps 1–10, pp. 3–32.** Keep the two loads separate. Seat the feet before joining the frames. The 12- and 36-tooth gears run on vertical axes three pitches apart. Check that the switch moves freely and the white pointer approaches the red button as in the inset on p. 51. The selected pose offsets the pointer by 30° and the small pinion by half a tooth (15°). The local part meshes give a separating plane with about 9.11 LDU of clearance between pointer and switch in this pose. Both loads stand stud up with the lower rims on the same floor as the eight red feet. Check switch depth, full actuation and concealed frame pins during assembly.
- **Steps 11–18, pp. 33–63.** The four short pins on p. 33 go in before the turntable closes. Check the horizontal deck, angled black braces, axle stops and clearance for the lower leads. The chosen 3:4 slope brings both pin holes on each bent liftarm into line with the T supports. The generator verifies those four centres. The 7L axle runs through the motor lugs eight hole intervals behind the hub. Confirm the red stops seat without pressing on that axle. The short red arms rise above the hub. Three friction pins and one axle pin per cheek meet the elbow and brace holes. Check the bush positions and pin depths on the kit.
- **Steps 19–21 and 26–28, pp. 64–72 and 94–104.** The 8- and 40-tooth gear centres are three pitches apart. Both pinions, their shaft and the motor hub turn 22.5° from the tooth-on-tooth position. Count the four-hole overlap on the lower double beams and two-hole overlap above. The upper and lower rails have the same reach. The tan pivots are shown at installation so they appear with the wrist. Fit them through holes 1 and 4 from the top before closing the opposite rails. Check both gears pick up together and neither cheek catches the red elbows.
- **Steps 22–25, pp. 73–93.** Inspect the bevel mesh before closing the second triangle. The flat back of the tan bevel seats against the triangle, one pitch from the shaft intersection. Its origin is 17 LDU from that intersection and its 45° rotation gives a half-tooth offset from the other 12-tooth gear. Inspect both motor bracket pins. Keep the long pins in the two round holes and insert the short blue axle pins through the bottom cross holes. The open pose turns both 24-tooth wheels 45° to align opposing crank holes horizontally. Each red link has two pitches between end pins. The generator solves the finger angle from this length and checks all four distances. The open fingertip hole centres are 7.124 pitches apart. At 1° crank intervals, the opposing finger meshes project onto separate X ranges through 66°, with 2.29 LDU left at that sample. At 67° those projections overlap. Do not use this projection as a motor limit. Inspect the inward bends and stop before forcing the fingers together.
- **Step 29, pp. 105–109.** Fit the black panels with clearance at both ends. Check B and the colour lead can swing with the platform. The five flexible leads and stickers are omitted from the model. Route two 25 cm leads to C and input 1, two 35 cm leads to B and input 3, and the 50 cm lead to A as shown in the build. The two pins in each panel pass through the first pair of holes on the long edge and the corresponding cross block. Each rail stays inside the lateral plane of the panel as it pivots about X. Mesh projections give at least 4.94 LDU to the 8T and 40T gear cylinders. Verify actual play and cable loops.

[The offline fit check](check_fit.py) reads the exported assembly and pinned library. It checks the visible pose, linkage lengths, selected pin centres and the projections above. The longest direct socket distances at 1° intervals over ±10° lift and ±30° yaw are 251.3 mm for A, 157.0 mm for B, 75.4 mm for C, 112.5 mm for input 1 and 240.9 mm for input 3. The calculation uses approximate socket centres. It does not trace cables around parts or allow for plugs and bends. The sampled angles describe the calculation only.

These are static checks. No physical build, powered motion, continuous collision test or load test has been performed. Check hidden pins against the linked drawings before pressing the remaining beams into place.

## Rebuild offline

Use Python 3.11 or later and Node.js 22.15 or later. Save the [official LDraw archive](https://library.ldraw.org/library/updates/complete.zip) as `build/ldraw-library.zip` at the repository root. [prepare.py](../../../prepare.py) verifies its SHA-256. Run these commands in this folder, offline.

```sh
python -B assemble.py
python -B check_fit.py
python -B assemble.py --render
```

The first command regenerates the flat LDraw model, illustrated Markdown and Quarto chapter data in English, Norwegian Bokmål, Russian and German. The last resolves all subfiles and redraws the PNGs. [LDraw authors and terms](https://library.ldraw.org/documentation/licenses-and-legal/legal-information) apply to the referenced parts. The design is by LEGO. The drawings and captions were prepared independently by ev3-rbf contributors.
