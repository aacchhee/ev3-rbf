# GRIPP3R · 31313 · Mission 4

The final build includes the tower of four tyres, the underside touch sensor and the separate beacon. Start with [LEGO’s original instructions](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_GRIPP3R.pdf), the [cover photograph](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_GRIPP3R.pdf#page=1) and the [assembled view](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_GRIPP3R.pdf#page=122). The SHA-256 of the manual checked was `dd1e3c13fa57bca9da677cb9e4d74355f27d2c60cfc62d0447cc9ff459ea9ce1`.

[Build from loose parts](BUILD.md) · [Inspect the LDraw file](model.ldr) · [Overview](overview.png) · [Front](front.png) · [Back](back.png) · [Side](side.png)

## Source and scope

The original design is by LEGO. The [parametric reconstruction](assemble.py), captions and drawings are independent studies by ev3-rbf contributors. The local chapters use [English, Norwegian Bokmål, Russian and German](assemblies.yml) in that order. Only the illustrations and captions are intended for a future reader. The geometry and source record are separate.

Check the train on pages 6–11 before attaching the three-layer jaws. Compare the two pivot stops, the centred pulley and each small roller with pages 12–22. Three parallel shafts carry the reduction gears. The 9L shaft turns both pairs of four-knob gears. The gears and pivots have estimated heights and the mesh has no torque test. Pages 26–39 show a raised gear pair over **each motor**. These triangular tracks differ from TRACK3R’s flat rail assembly. Two independent loops each use 12 curved and 24 straight segments. The 11L lower run and the two 7L and 6L upper runs meet at the rim and idler arcs. The transitions, tooth engagement and clearance around the idlers are approximate.

Pages 49–52 put the tilted EV3 display towards the rear and use three 25 cm leads. Seen from the screen, the left drive goes to B, the right to C and the claw to A. Leave the pivot clear. Use 35 cm for the infrared sensor on 4 (page 74) and 25 cm for the underside switch on 1 (pages 119–121). Batteries, cable runs and stickers are omitted. Compare the upper arm and wrist axles against pages 95 and 103, particularly the mirrored holes, tilt, links, clearances against the tracks, chest panels and crest sockets. The drawing shows the jaws open 20° on each side. The tower stands clear of the jaws for inspection. Pages 18 and 21 show the 5.5L stop axles above the short jaw axles. Check their seating in the knob gears. Pages 63 and 72 show a stopped 8L shaft at each shoulder. The offline check follows each shaft through the grey connector, the full 2L sleeve and the upper socket of the red block. The inner tips have a one-stud gap. Verify the inferred level and clearance against the EV3 mount.

## Independent comparison

[Kuramapicka1’s 31313 gripper.lxf](https://bricksafe.com/files/Kuramapicka1/mindstormev3-standard/31313%20gripper.lxf) · [Author’s notes](https://www.eurobricks.com/forum/forums/topic/41226-key-topic-official-lego-sets-made-in-ldd/page/198/). LEGO Digital Designer 4.3, LXFML 5.0, brick set 2670. SHA-256 `ffc37ba51f3ac6460c1bddb2feb854704b08140be22aaf44718506027e3c91f8`. No redistribution grant was identified. The archive was used for comparison only. No fan placements, images or files are included.

The LDD inventory contains 476 brick records including five leads. Two 53992 belts are reported loose in that model. Its EV3, motor set, infrared and touch sensors, beacon, four load tyres and six crest blades distinguish the equipped variant. The reconstruction has 543 placements in 27 stages or 473 items counting each belt once. The comparison has 471 after excluding five leads. The remaining difference by function is two more black 2780 pins (75 versus 73), one more five-hole beam (9 versus 8) and one fewer long blue pin (37 versus 38). LEGO shows three five-hole beams on page 10, two per track on pages 29–30 and 36–37 and two over the motors on page 42. Counts by function group 6558 with the blue 32556 records and 43093 with the blue 6562 records. The pin types are not identical. Both inventories include two black cams and four black 6L tower axles. Both inventories contain four knob gears, three reinforced 20-tooth gears and five 36-tooth gears. One 36-tooth gear caps the tower and each track carries a pair. The list is a drawing aid, not a kit inventory.

## Dimensions checked in the exported pose

- Pages 16–21 put the tip roller between two long bent beams. The shorter upper beam ends before the roller. Its pivot shares the same centreline. The two 50951 tyre surfaces are 6.055 studs apart at the closest point. The 44309 load is 5.400 studs wide, leaving 0.655 stud total clearance at that height. This does not establish closing travel or grip.
- Pages 44–51 show four tan 3L axles with studs, two ball-ended links and two pairs of rear red pins. Check the angle of the EV3 support, pin depths and the attachment holes on the brick before loading the joints.
- On pages 54–56 each of the four 6L axles passes through two red blocks. The two upright shafts meet the end holes of the thin top beam. The wheel stack uses 2.7 studs per tyre.
- Page 85 shows two black cams. The 2L red shafts run through both cams and the centre beam at a separation of two studs. The crest on pages 112–115 has four axle sockets on the seven-hole bar and an outer pair of blades. The drawing uses a symmetric spread. Check the outer roots and inclination against the actual helmet.
- Each track has five curved sections at each rim and two at the top. The nominal top arc is 0.091 stud forward of the gear centreline. The 36-tooth outer radius reaches the nominal belt path to within 0.01 stud at the summit. This compares the envelope only. It leaves tooth phase, belt tension and deformation untested.

## Reproduce offline

Use Python 3.11+, Node.js 22 and the official [LDraw library](https://library.ldraw.org/) ZIP in the repository’s `build/ldraw-library.zip`. The SHA-256 is pinned in [prepare.py](../../../prepare.py). From this directory run

```sh
python -B assemble.py
python -B assemble.py --render
python -B check_fit.py
```

The first command rewrites the flat model, captions and illustrated Markdown from [the generator](assemble.py) and [chapter helper](../home_steps.py). It checks finite placements, duplicate transforms and right-handed axes. The second also resolves the library recursively and produces the three elevations, overview and numbered plates with [the renderer](../plates.py). The third runs [the dimensional checks](check_fit.py) directly on the exported placements. Pale parts precede the current stage. Some pins are hidden by the adjoining pieces. Use the linked page in each step for the insertion view.

The [LDraw authors and terms](https://library.ldraw.org/documentation/licenses-and-legal/legal-information) apply to the referenced parts. The LEGO manual and pictures remain external. No powered, interference, motion or physical test has been made.
