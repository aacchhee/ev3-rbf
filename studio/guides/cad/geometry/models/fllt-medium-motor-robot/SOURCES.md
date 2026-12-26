# Medium Motor Robot

[Guide](guide.qmd) · [Placements](model.ldr) · [Step inventory](parts.md) · [45544 shortages](kit.md)

## Original and adaptation

Jay Kinze designed the [Medium Motor Robot](https://flltutorials.com/en/robotgame/building/2018/06/08/Medium-Motor-Bot.html), published by FLL Tutorials on 8 June 2018. The page identifies the April 2019 update to [MediumMotorBotnew.lxf](https://flltutorials.com/translations/en-us/RobotGame/MediumMotorBotnew.lxf). The file is 84,003 bytes. Its SHA-256 is `5f5e15ac4e3f7305816b49f1b81b76a3e113d52b2b13473838d135aa9a913581`. The model name is `EV3_Medium_Motor_Bot_V5_With_Attachments` in LXFML 5.0, LEGO Digital Designer 4.3, Mindstorms BrickSet 2670.

The source page identifies this same-site download as a design file, gives credit and links to [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). The archive contains only a preview and the LXFML, without separate terms. Credit Jay Kinze and FLL Tutorials in any competition presentation or engineering journal. The selection, converted placements, new drawings, sequence and translated text by ev3-rbf contributors carry the same noncommercial share-alike terms. The original file and thumbnail are excluded. The [LDraw part authors and licences](credits.json) and repository software licence apply separately.

## What to build

The file has **1,015 bricks** and no saved instructional steps. Use the independent base in the first position. Select **Brick refID 0 and 44–417** from `IMAGE100.LXFML`. This gives **375 physical pieces**. The next robot carries an attachment. Its common base is translated by approximately (0, −2, 420) in the original Y-up system after scaling by 25. All 373 base items other than dishes 0 and 44 have a matching design and origin within 0.5 LDU of that translation. This is an origin check, not proof of identical orientations or joint loading. The dishes belong to the first base. Exclude the separate assemblies and the second robot entirely.

* **Steps 1–4** retain the two angled output hubs at refs 167 and 172. Each is one motor sold as 99455, rendered with a 99535c01 body and 99543 hub rotated approximately 13.42° about its local axis. The tan 12-tooth bevels 169/197 turn the 20-tooth bevels 277/89. A 7L axle on either side sits at X = −30, Y = 0. The rotation is an initial pose. Neither tooth contact through a full turn nor torque has been tested.
* **Steps 5–13** retain inverted gyro 108, the ultrasonic unit 120, two lower dishes 0/44 and small rim 379. Plug access, lens sightlines and skid contact need physical checks. In the saved pose the two dishes reach Y = 80, the tyres Y = 78.30 and the small rim Y = 74. Expect a slight change of pitch under load. The drawing preserves this discrepancy.
* **Steps 19–22** use 32020 rims with 32019 tyres. In each rim-local coordinate system, the 6590 bush spans Z = −40…−20 and the 32184 support ends at −40. The 32020 central boss ends at −20, and the part's furthest outer lip is at −32. On each wheel the six short pins secure the inner 4185 pulley. Open each isolated view before covering the axle.
* **Steps 26, 35 and 41–42** position the wall rollers and colour sensors. Outer rollers reach Z = ±170. The tyres reach ±124.5 and the colour sensor housings reach ±130, leaving 45.5 and 40 LDU respectively to the side wall plane. Refs 350 and 354 look down at Z = ±100, ten studs apart. Their lowest housing point is Y = 70, 8.30 LDU (3.32 mm) above the nominal wheel tangent before tilt. Sensor 120 faces the EV3 end. These dimensions are static and do not establish a usable optical range.
* **Steps 31–33 and 43–46** place the upward medium motors 186/188 at X = −110, Z = ±40 with shafts at Y = −210. Source refs 198/201 carry the 32072 knob wheels 199/202. The two outputs are four studs apart. Sam Last's separate chassis uses six studs and stacked pulleys. No assembly or plate is shared between models.
* **Steps 47–48** are two checks of connections made earlier. Count eight 11145 leads, each represented by two 933c01 plugs. The two split motor hubs and eight plug pairs bring the drawing to **385 LDraw placements**. The flexible sheaths are omitted.

## Cable order and identification

Look straight at the upright EV3 display as in End B. Your left is negative Z and your right is positive Z. The upper edge reads A–D from your left, with the PC port farther right. The lower edge reads 1–4 from your left. This convention also applies to underside views. Mark both ends of every cable with its port. Except for 1 and 4, connect the device end first. In step 34 connect all eight labelled ends to the EV3 **before** sliding the brick onto its two supports. Keep the other ends of 1 and 4 accessible for the colour sensors in step 35.

| EV3 | Device | Device ref | Cable ref | Length | Connect to loose device | Original EV3 plug Z, LDU |
|---|---|---:|---:|---:|---:|---:|
| A | Left attachment motor, output up | 188 | 158 | 25 cm | 31 | −57.244 |
| B | Left drive motor, output down | 172 | 162 | 25 cm | 2 | −29.348 |
| C | Right drive motor, output down | 167 | 161 | 25 cm | 1 | −1.447 |
| D | Right attachment motor, output up | 186 | 160 | 25 cm | 31 | +26.452 |
| 1 | Left colour sensor | 350 | 164 | 25 cm | 35 | −56.757 |
| 2 | Gyro | 108 | 107 | 25 cm | 5 | −18.583 |
| 3 | Ultrasonic sensor | 120 | 119 | 25 cm | 9 | +19.415 |
| 4 | Right colour sensor | 354 | 163 | 25 cm | 35 | +57.687 |

Each source cable is a single LXFML `Brick` with two 60410 children. The device is the first child for leads 107 and 119, and the second child for the other six. Match the EV3-end coordinates with the input and output labels on `11025p01.dat` and the socket placements in `99141c01.dat` and `11035.dat`. Match the device end with the 54732b socket on the named sensor or motor body. The lengths follow the 11145 design ID. Check the [kit comparison](kit.md) before substituting a longer lead.

The original plug origins record the source’s approximate placement. In 54732b socket coordinates the motor plugs were 2.19–2.25 LDU off centre in X. A 25 LDU plug does not fit a 26 LDU opening at that offset. The guide keeps the port, axis, latch orientation and matched pair, and seats every 933c01 origin at (0, −17.5, 8) in its local socket frame. The plug nose is then 27 LDU inside a cavity 32 LDU deep. The source transforms are preserved in `original_plugs` in geometry.json. The seated EV3 plug origins across the top are at Z = −57, −29, −1 and 27. Across the bottom they are at −57, −19, 19 and 57.

The **alignment** views displace only the loose plug by 40 LDU (16 mm) along its local positive Z axis. Move the plug toward the socket to reach the **seated** view. This gap illustrates the approach. It is not a specified insertion depth. Space for the flexible lead and strain relief needs a physical check. Keep the free ends accessible and away from axles, gear pairs and the centre roller.

* Before mounting the gyro in step 5, connect cable 2. The fork and rim 379 added in step 11 obstruct a later straight approach.
* In step 31 fit A and D to the separated upper motors. With both motors already in the frame, sliding their plugs in from below would intersect rails 106 and 105. Bring the preconnected motors into place from above, keeping the leads away from the rails.
* In step 34 fit the four sensor ends at the bottom and the four motor ends at the top while the brick is still loose. Hold the free cable loops to the side while seating the EV3.

The editable LDraw ledger keeps each cable pair together in the final two checks so that one complete cable appears just once in the parts list. The earlier step comments and views specify the insertion order. In `geometry.json`, `leads` maps each cable to its source, socket, device, child index and mounting stage. `plug_views` lists the cameras used for alignment and seated details. Each cumulative build image shows the plugs already installed at that point.

## Keep the approach open

The saved model gives no assembly sequence. The guide uses separate bench assemblies and temporary hand support. Check each joint before fitting the next layer.

* Tie the two drive motors together before fitting the bevel gears. Seat pins 320 and 326 in their supports before the EV3. Keep the drive shafts, bushes and gears accessible until both shafts have been threaded.
* Support the gyro during steps 5–6. Build the staggered supports, roller fork and axle supports separately. Fit concealed pins and spacers before bringing the receiving beams together.
* For step 30 fit pins 232, 234 and 235 to beam 233 off the robot. The fixed frames block a straight drop in the final position. Lower the assembly one stud toward the display (+X, about 20.35 LDU) from the final holes. Push it horizontally toward the roller end to engage connectors 230, 231 and 228. The two views show this offset and the seated position.
* Bring the EV3 from the display side (+X) onto its pins. Keep the completed colour sensor frame in position by hand until the lower beams in step 36 hold it. Leave the roller axles and upper deck until the inner fasteners are seated.

The insertion directions are inferred from the parts, bores and sampled straight approaches. Tight friction fits, tyre stretch, cable bends and the room needed for fingers require a bench check.

## Four narrow checker exceptions

The official 32020.dat contains an `axlehol2.dat` reference at Z = −20 whose Y column points −26 LDU along Z. The strict checker treats this as a bore reaching −46. The actual triangles stop at −20 in the boss. Past −20, the nearest rim surface is at radius 39.91 LDU or more, outside the bush. The 32184 supports are fully beyond the rim lip. The exceptions cover only these exact pairs in the assembled drawing.

| LDraw placements, starting at 1 | LXF brick refs | Reported depth | Contact |
|---|---|---:|---|
| 130, 139 | 91, 90 | 12.6 LDU | Rim and bush |
| 130, 151 | 91, 82 | 3.0 LDU | Rim and outer support |
| 140, 149 | 282, 280 | 12.6 LDU | Rim and bush |
| 140, 161 | 282, 286 | 3.0 LDU | Rim and outer support |

To verify the projection, call `Library.samples("32020.dat")` from the repository checker. For samples at radius ≤ 9.2 LDU around Z the observed Z limits are −20 and +10. Compare `Library.holes("32020.dat")[0]`, which instead spans +10 to −46. The tests do not justify suppressing other findings.

## Regenerate offline

The LXF gives final poses. Insertion order, approach angles, temporary support and cable routing are inferred. Test hidden fasteners with the detail views before closing each side. All axes are in LDraw units (20 per stud, 0.4 mm per LDU), with Y increasing down. Convert LDD coordinates by multiplying by 25, subtracting the model datum (0, 68, 10), applying the pinned part-origin transform and reversing Y and Z. Rotations are normalized. Near-cardinal axes within 0.002 and non-plug positions within 0.20 LDU of an integer were rounded. The mapping is the local 2025-08-11 `ldraw.xml`, SHA-256 `3c7f9113d8fb50705be52784a38a799516c3c8d3209dbdf1cd7dea3f3e422753`. Multi-colour EV3 shells use their LDraw assembly colours. The prepared geometry does not require the original XML files to rebuild.

Edit `geometry.json` to change a placement and `sequence.txt` for the four-language order. Each geometry row pairs an original brick reference with an editable type-1 LDraw line. Each sequence row contains source references, view code, previous detail references, working label and instructions in English, Bokmål, Russian and German. The guide includes its own embedded step data for offline use. Keep it synchronized when editing the geometry or captions.

Run from this directory using Python 3.11+, Node 22.15+ and NumPy for the checker. Use a dedicated scratch directory containing the repository's pinned `ldraw-library.zip`, SHA-256 `5aa29ab0e89f8956922eb3ccee8bdc98b99c1b51f2766ca3419315b9ad210241`.

```sh
python -B assemble.py SCRATCH
python -B ../../check.py SCRATCH/ldraw-library.zip model.ldr
quarto render guide.qmd --to html
```

For the last command, make the CTM Assessment extension available in the Quarto project. Keep the PNGs, credits, parts list, kit comparison and source notes with the HTML. No brick connection or powered test was performed.
