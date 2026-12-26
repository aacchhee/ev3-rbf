# Medium Motor Chassis

[Guide](guide.qmd) · [Placements](model.ldr) · [Step inventory](parts.md) · [45544 shortages](kit.md)

## Original and adaptation

Sam Last designed the [Medium Motor Chassis](https://flltutorials.com/en/robotgame/building/2018/06/06/Medium-Motor-Chassis.html), published by FLL Tutorials on 6 June 2018. The supplied files are LXFML 5.0, LEGO Digital Designer 4.3, LDDExtended BrickSet 2248.1.

| Download | Internal name | Bytes | SHA-256 |
|---|---|---:|---|
| [Chassis](https://flltutorials.com/translations/en-us/RobotGame/MediumMotorChassis.lxf) | MediumMotorUprightJustChassis | 30,604 | `4ad6b6b049e4c49b0706a14c2d0114c1fff3dcda83d5945e9d3b85c88db3cdda` |
| [Separate sample attachment](https://flltutorials.com/translations/en-us/RobotGame/MediumMotorAttachment.lxf) | MediumMotorAttachment | 21,990 | `abcef0f35cd30286bb630116ab3b0821e41c0110dd44dbdeab65a0cd20725fab` |

The source page identifies both direct downloads as design files and links to [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Each archive holds only its thumbnail and LXFML, without separate terms. Credit Sam Last and FLL Tutorials in competition presentations or engineering journals. The converted placements, fit corrections, drawings, order and translations by ev3-rbf contributors carry the same noncommercial share-alike terms. Original files and thumbnails are excluded. [LDraw part authors and licences](credits.json) and repository software licensing remain separate.

## What to build

Use all **280 source bricks**, refs 0–279. There is no saved building sequence. None of the 122 pieces in the separate sample attachment is included. That file has two worm drives (4716), two 24-tooth gears (3648), four pulleys (4185) and two small wheels (55982/30648). This chassis differs from Jay Kinze's Robot in drive ratio, sensors, output spacing, wheels, supports and walls. Its instructions and placements are independent.

* **Steps 1–7** retain drive motors 0 and 7, each with a red hub rotated −45° about its local axis. Each is one physical 99455 drawn as a 99535c01 body and 99543 hub. The extra rows bring the total to **282 LDraw placements**. The 3L axles 1/24 feed 12-tooth double bevel gears 2/25. The tan wheel gears 143/242 also have 12 teeth. The nominal drive ratio is 1:1. No motion or tooth-clearance tests have been run.
* **Steps 8–9** place gyro 17 between the two upper motor mounts. Outputs 12/15 point up at X = −110, Y = −230 and Z = 70/−50. The centres are six studs apart. Red and yellow pulleys 28/29 and 33/32 stack above them on axles 27/31. Two blue pins on each output reach Y = −269.5. Leave this space open. The example attachment is excluded.
* **Steps 10–17** bracket the EV3 with dark 13L rails, refs 106/254. On the bench, fit black pins 63, 105, 253 and 255 to the two rails. Fit the rails to the EV3 and slide the completed module onto pins 90 and 102 from the display end. In steps 11 and 13 put the short ends of long pins 36/39 and 258/261 into lower red blocks 34 and 263. The collars sit at Y = −130, between the lower blocks and the yellow beams. Lower beams 40 and 257 onto the exposed ends, followed by upper blocks 37 and 259. Add the inward-facing axle pins last. Mount the two complete side assemblies laterally before adding the upper yellow frame.
* **Steps 18–19** position downward colour sensors 188/189 on axle 184. Their centres are six studs apart, Z = 70/−50. Each housing reaches Y = 90, giving a nominal 12 LDU (4.8 mm) gap above the tyre tangent at 102. The gyro is above them. No ultrasonic unit is present. The cable set is not drawn. Reserve seven leads.
* **Steps 23–38** retain 2902/2903 motorcycle wheels on 6L axles. Tyres lie within Z = −117.5…137.5 and the outer wall faces reach approximately −139 and +159, giving 21.5 LDU (8.6 mm) of side inset. The negative-side axle 142 reaches −141.5, 2.5 LDU beyond the −139 beam face. The opposite axle 243 reaches +159.5. Check these ends before assuming a smooth wall ride. No axle shortening is implied.

## Orientation, leads and temporary support

Look directly at the upright EV3 display. This is the rear of the chassis (+X). Your left is negative Z. The opposite end is the front bumper (−X). The side names stay the same for underside views.

Seven leads are needed for the four motors, gyro and two colour sensors. The LXF omits cables, lengths, port assignments and routing. Label both ends by device. Use a separate motor output per motor and a separate input per sensor. Record the chosen ports for your program.

* Connect the drive motors before steps 1 and 3 close their forks. Connect the upper motors and gyro in step 8. Check the gyro plug before fitting the EV3.
* In step 10, while the EV3 is loose, seat all seven EV3 ends. Keep the other ends for the two colour sensors loose. Connect these in step 18 before building the sensor stack. Check the seven leads again in step 19 while the wheel and roller openings are accessible.
* The downward upper motor socket faces lie at Y = −49 and the upward colour sensor sockets at −9. The rear rollers start near Y = 59 below an EV3 input face at 19. These 40 LDU gaps need a physical check for cable bends and slack. The 933c01 plug itself spans 36 LDU. No cable is represented in the drawing or counted as one of the 280 parts.

The views marked for separate assembly show parts to build on the bench. Keep both halves supported through steps 4–6 and the matching side rails loose until steps 12 and 14. Preload the long pins before covering their collars. Hold both rear bushes while seating the rear 2L beams and keep the bushes in line until the vertical axles are fitted in step 38. Assemble the bumper core separately and press it upward in step 34. The assembly order is inferred from mating holes and sampled approaches. Verify hand access, seating and cable clearances physically.

## Long pin in the right motor fork, step 3

The source has both 6558 pins 30 and 275 pointing in the same direction. In the right fork the original collar of 275 lies at Z = 60, trapped between beam 21 and motor 7. Inserting it from the outside would require crossing the outer cheek of the fork. Inserting it from the centre would force the collar through the inner cheek. The guide reverses this pin end for end at its original centre (−70, −80, 50). Now the collar sits at Z = 40 between the fork and red beam 23. It mirrors the collar at Z = −20 on the other side of the centre plane Z = 10. Both pins enter from the centre before the two drives come together. The original line is preserved in `original_pin` in geometry.json.

## Rear rollers, step 22

Source axle 50 carries outer sockets 49/52, half bushes 51/53, middle bush 54, and four bare 55981 rims. Each rim's central boss extends 20 LDU in both directions in the pinned LDraw library. The original centre spacing of 36 LDU leaves a 4 LDU overlap. The drawing uses the spare 4 LDU alongside the middle bush on each side to separate the bosses. This is an inferred fit correction. The part file is flagged “Needs Work” because the moulding hole is missing.

| Brick ref | Source Z after conversion | Drawn Z | Resulting axial interval |
|---|---:|---:|---|
| 266 | −60 | −60 | −80 to −40 |
| 268 | −24 | −20 | −40 to 0 |
| 270 | 44 | 40 | 20 to 60 |
| 269 | 80 | 80 | 60 to 100 |

The centre bush occupies 0…20. The two corrected positions are LDraw placements 167 and 169. No other rear axle piece was moved. The small rims reach Y = 101, one LDU short of the drive tyre tangent. Verify actual support and rolling freedom before use. This model needs no checker exception.

## Regenerate offline

The LXF gives final poses. Insertion order, approach angles, temporary support and cable routing are inferred. Test hidden fasteners with the detail views before closing each side. All axes are in LDraw units (20 per stud, 0.4 mm per LDU), with Y increasing down. Convert LDD coordinates by multiplying by 25, subtracting the model datum (0, 102, −10), applying the pinned part-origin transform and reversing Y and Z. Rotations are normalized. Near-cardinal axes within 0.002 and non-plug positions within 0.20 LDU of an integer were rounded. The mapping is the local 2025-08-11 `ldraw.xml`, SHA-256 `3c7f9113d8fb50705be52784a38a799516c3c8d3209dbdf1cd7dea3f3e422753`. Multi-colour EV3 shells use their LDraw assembly colours. The prepared geometry does not require the original XML files to rebuild.

Edit `geometry.json` to change a placement and `sequence.txt` for the four-language order. Each geometry row pairs an original brick reference with an editable type-1 LDraw line. Each sequence row contains source references, view code, previous detail references, working label and instructions in English, Bokmål, Russian and German. The guide includes its own embedded step data for offline use. Keep it synchronized when editing the geometry or captions.

Run from this directory using Python 3.11+, Node 22.15+ and NumPy for the checker. Use a dedicated scratch directory containing the repository's pinned `ldraw-library.zip`, SHA-256 `5aa29ab0e89f8956922eb3ccee8bdc98b99c1b51f2766ca3419315b9ad210241`.

```sh
python -B assemble.py SCRATCH
python -B ../../check.py SCRATCH/ldraw-library.zip model.ldr
quarto render guide.qmd --to html
```

For the last command, make the CTM Assessment extension available in the Quarto project. Keep the PNGs, credits, parts list, kit comparison and source notes with the HTML. No brick connection or powered test was performed.
