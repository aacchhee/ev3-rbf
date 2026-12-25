# KRAZ3 · reconstruction notes

Design by Marc-André Bazergui for MINDSTORMS EV3 Home 31313. The [LEGO booklet](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_KRAZ3.pdf) credits Philippe “Philo” Hurbain for the building instructions. The 124-page file dated 23 October 2013 was read from the cover through the handset. The file digest appears in [BUILD.md](BUILD.md). Page references count PDF pages from one. Printed step numbers restart within modules.

The [drawing sequence](BUILD.md) goes from loose parts to two distinct assemblies. The robot is complete at PDF page 120, printed step 32. Pages 121–124 build the separate infrared beacon cradle and horns. In the LDraw file the beacon sits beside the tracks so the controls can be seen. Its position relative to the robot is arbitrary. The two drive hub centres define the X axis and the display faces +Z. For source changes, edit [assemble.py](assemble.py) in stud pitches, then [regenerate](../BONUS.md) with the model ID `kraz3`.

## What to compare

| PDF | Direct evidence | Reconstruction and fit check |
| --- | --- | --- |
| 2–13 | Medium motor between upright drives. Lower red blocks on the tan shafts. | Fit each upper latch loosely until the rear frame is in. Confirm the three sockets remain accessible. |
| 14–45 | Opposite triangular track units with two black rims and an upper idler each. | Both sides use one placement routine. Each belt is drawn with 24 straight and 12 curved library references, **one rubber belt** in the kit. The rounded corners approximate tension. Check rim depths, upper bush and tread centring against pages 20–28 and 36–44. |
| 46–58 | Long lower tie and rear frame with a seven-hole cap. | Cross ties, latch rotation and hidden pin depths inferred. Fit the 15-hole beam between both sides before seating the red pins. Check that both tracks remain parallel. |
| 59–77 | Twin side shafts, central bevel drive and transverse crank above the medium motor. | The two 20T double bevels flank the vertical shaft at ±1.5 studs. Axial bevel seating and tooth clocking are approximate. Check engagement and rotate by hand before closing the fork. Both short cranks must point the same way. |
| 78–94 | Infrared head on two short links with paired blades and white vanes. | The model puts the lower ball at Y,Z = −18.2,2.6 and upper ball at −23,4. The five-pitch separation matches the two sockets. The cradle, rear pivot, linkage layers and cheek folds are proposals. Check a full nod with no side load and keep both vanes outside the infrared window. |
| 95–112 | Upright display, touch switch on one arm and one grey eccentric gear on each side. | Long links span eight pitches. Equal eccentric phase is a starting position. Wrist axes, eccentric clocking, shoulder clearances and the small red finger angles are inferred. Attach the linkage before closing the wrist, check both arms at both extremes and make sure the button springs back. |
| 113–120 | Rear yoke and colour sensor pointing at the floor behind the drives. | Confirm the bracket sits square between the motor tabs. Check the lens clears the ground and the cable exits upwards. |
| 121–124 | Handset side rails, cams, rollers and V-shaped blades. | Beam, tooth and cam angles are inferred. Check that the small rollers turn and the paired links reach the cam balls without spreading the rails. |

Pages 93–97 show three 25 cm motor leads and the 50 cm infrared lead. Use A for the medium motor, B for the drive on the left when looking at the upright LCD, C for the other drive, and 4 for infrared. Page 106 shows a 35 cm lead from the switch to 1. Pages 118–120 route the colour sensor to 3. Allow slack at the arm and head. Wires, sticker graphics, paper and batteries are omitted from the model.

## Limits

The static pose and captions were reconstructed from the page illustrations. No assembled CAD was imported. Compare pin and axle depths with the cited close-ups, especially around the geared frames and wrists. Gaps or overlaps may remain in the small fittings. There has been no physical test, full collision sweep or validation of motion under load.

## Red track rails · 32525

[LEGO’s boxed-set inventory, page 47](https://www.lego.com/cdn/product-assets/product.bi.core.pdf/6124045.pdf#page=47) lists **four** red 11-hole straight beams, element `4562805`. In [John Holbrook’s 31313 file](https://www.johnholbrook.us/LEGO/sets/31313.ldr) there are three red `64290.dat` rows and no `32525.dat` rows. The pinned LDraw library identifies 64290 as an alias of 32525. Both represent the same 11-hole beam. The LEGO inventory and the four separate calls in the KRAZ3 booklet agree.

Across PDF pages 2–124 only these four trays call for the part. Each shows a straight red beam marked 11, quantity 1. The track instructions restart at step 1 for the opposite side. In [model.ldr](model.ldr) all four rails have colour 4, Y = 0 and Z = 80. The X coordinates below are LDraw units.

| PDF page | Track step | Guide stage | Added | Position | X |
| --- | --- | --- | --- | --- | --- |
| [14](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_KRAZ3.pdf#page=14) | 1 | 4 | 1 | First track, outer rail | −200 |
| [22](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_KRAZ3.pdf#page=22) | 9 | 5 | 1 | First track, inner rail | −120 |
| [30](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_KRAZ3.pdf#page=30) | 1 | 8 | 1 | Second track, outer rail | +200 |
| [38](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_KRAZ3.pdf#page=38) | 9 | 9 | 1 | Second track, inner rail | +120 |

Each track needs both rails to capture its wheel shafts. Count the two outer rails and the two closing rails once each. Later assembly images reuse the completed tracks.

### Other inventory conventions

The two little tyres (pages 27 and 43) and segmented belts use different representations. The studded shafts and small curved panels use tan and white in these views, although the comparison list uses dark tan and very light bluish grey. Check those pieces against the original diagrams before sorting. LDraw line counts include segment references. [Part attribution and library terms](PARTS.md).
