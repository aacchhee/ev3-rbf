# EV3RSTORM · 31313 · Mission 6

The final build has the elbow-mounted magazine, three-blade crest and separate one-wheel beacon vehicle. Start with [LEGO’s original instructions](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_EV3RSTORM.pdf), the [cover photograph](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_EV3RSTORM.pdf#page=1) and the [assembled view](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_EV3RSTORM.pdf#page=129). The SHA-256 of the manual checked was `25199d3c557277da61345dbd59b50b198f3d5ea2b892a4147266ff1b89f0aaf6`.

[Build from loose parts](BUILD.md) · [Inspect the LDraw file](model.ldr) · [Overview](overview.png) · [Front](front.png) · [Back](back.png) · [Side](side.png)

## Source and scope

The original design is by LEGO. The [parametric reconstruction](assemble.py), captions and drawings are independent studies by ev3-rbf contributors. The local chapters use [English, Norwegian Bokmål, Russian and German](assemblies.yml) in that order. Only the illustrations and captions are intended for a future reader. The geometry and source record are separate.

This sequence goes directly to the final wrist fitting. It deliberately skips the temporary three-blade rotor on pages 89–93. The three head blades on pages 100–101 stay in the final build. Follow the warning on page 115 and keep the launcher away from faces. The rover on pages 120–129 is a separate build.

Each foot has an end rim opposite two gears and uses one belt represented by 12 curved and 24 straight segments. Check the tireless rim, axle seating and independent hip angles against pages 4–51. These legs differ from both TRACK3R’s chassis and GRIPP3R’s triangular drive. The upright pose approximates the pivots. Use pages 55–57 to open and reseat the EV3 for the leads. Use 25 cm for B, C, 1 (touch) and 3 (colour), and 35 cm for A and 4 (infrared). Keep slack at the elbows. Batteries, stickers and cable runs are omitted.

Check the support pins below the EV3 and the mirrored fairings against pages 49–63. Use pages 79 and 116 to confirm the arms. The attachment on A is centred on the output and points straight forward in this pose. The beacon uses a slope of three holes up for four forward, taken from the angled rail. The model does not establish firing or gripping function.

## Joint positions to verify

- **Feet and upper legs, pp. 4–49.** One 3L spacer per foot supports the end rim. A 5L beam sits on the other side. The three red blocks receive the transverse axle and support the crossbar. The first hip carries the shared 13L rail. The second hip joins that assembly. The shin panels use the hardware from the preceding stage. Confirm the offsets at the hip, motor and shin panels, belt tension and free running of the rims on a build.
- **Upper frame, pp. 63–74.** The 32291 fits inside the split 41678 on each rear clamp. The 8L stop axles run through the round bores of four 32068 supports. Two transverse 3L axles hold each support pair. The 24T wheels sit two pitches from the worm axes. Both ends of each 5L wheel shaft meet the bent arms. Confirm the end stops, tooth engagement, bracket insertion depths and panel clearance through the full arm travel.
- **Gripper and visor, pp. 75–102.** Both 5.5L stop axles pass through the common grey block. A 32138 traps each pair of jaw plates on its outer edge. Two 6628 ball pins take the red elastic. The drawing locates its relaxed circle midway between the pins. The actual loop must stretch around both stems as on p. 78. Check retention and return force separately. Both visor joiners face down the pin axes and two tan studded axles attach the head. Verify clearance around the lens and the arch.
- **Magazine, pp. 106–116.** The studded input axle enters the motor by 0.9 pitch. From the centre of the red input connector the bevel occupies +10 to +20 LDU and the yellow half bush +20 to +30 LDU, reaching the stud shoulder. One 3L axle holds the 36T gear and the other uses its off-centre hole. The red eye on that axle carries a 6L pusher aligned with the centre bore. The two 2L axles centre the fork ears in the split blocks. The twin holes below each split block align with the last two holes of its outer 5L rail. The magazine's sockets are offset by 22.5° and the upper peg engages the right-angle cap. Check the guide fit, gear timing, cap retention, ball feed and unobstructed stroke with the motor disconnected.
- **Rover, pp. 120–129.** The 9L axle uses the angled end holes. The 5L axle carries the tyre, rim and all three pulley wheels. The beacon's two towballs sit in the second holes from the black end. Each 32348 terminates on an axle pin at the handset. The rover is inclined by 3.20° to put both nominal wheel radii on the track plane at Y = −2 LDU. With the pinned library's polygonal surfaces the rear rims reach −2.022 and the front tyre −2.084 LDU. The other rover parts stay at or above −6.727 LDU in this Y-down coordinate system. Check blade clearance and stability on a real build.

[Connection checks](checks.py) read the saved model. They pair the selected mounting points, journal and gear axes, jaw pivots, ball pins, visor joiners, magazine guide, retainer, rover axles and beacon pivots. The usual centre tolerance is 0.005 pitch. A separate offline test sampled 626 centres at approximately one-stud intervals on straight pins and axles, including the 8L worm shafts and the 3L studded axles. No pair fell below 0.65 pitch. These samples exclude the surrounding moulded parts, built-in pegs and continuous shaft surfaces.

## Independent comparison

[JGW3000’s 31313EV3RSTORM-m6.lxf](https://bricksafe.com/files/JGW3000/31313/31313EV3RSTORM-m6.lxf) · [Author’s notes](https://www.eurobricks.com/forum/forums/topic/41226-key-topic-official-lego-sets-made-in-ldd/page/183/). LEGO Digital Designer 4.3, LXFML 5.0, brick set 2075. SHA-256 `f405733da225fd72babcbb64a0771991c31a6a6e3248d99c4665041dd509376b`. No redistribution grant was identified. The archive was used for comparison only. No fan placements, images or files are included.

The LXF contains 470 brick records, six of them leads. The combination of 54271 and 53550, three 54821 balls, 72156 remote and 44309 tyre matches the final two missions. Both inventories have three motors and three sensors. The [stage census](inventory.txt) uses the LEGO page callouts. The generator compares every stage against these quantities. The 534 placements in 32 stages give 464 physical items when each belt counts once. This matches the cable-free comparison. Both counts include 22 blue axle pins, 34 long blue pins and four towballs. After normalising part aliases, the remaining length difference is 23 ordinary grey 3L axles here versus 22 and one tan 4L centre-stop axle (99008) in the comparison. The LEGO drawings specify 3L axles, including the four at the worm supports on p. 69, four at the wrist brackets on p. 112 and one retaining axle on p. 115.

## Reproduce offline

Use Python 3.11+, Node.js 22 and the official [LDraw library](https://library.ldraw.org/) ZIP in the repository’s `build/ldraw-library.zip`. The SHA-256 is pinned in [prepare.py](../../../prepare.py). From this directory run

```sh
python -B assemble.py
python -B assemble.py --render
```

The first command rewrites the flat model, captions and illustrated Markdown from [the generator](assemble.py) and [chapter helper](../home_steps.py). It checks finite placements, duplicate transforms and right-handed axes. The second also resolves the library recursively and produces the three elevations, overview and numbered plates with [the renderer](../plates.py). Pale parts precede the current stage. Some pins are hidden by the adjoining pieces. Use the linked page in each step for the insertion view.

The [LDraw authors and terms](https://library.ldraw.org/documentation/licenses-and-legal/legal-information) apply to the referenced parts. The LEGO manual and pictures remain external. No powered, interference, motion or physical test has been made.
