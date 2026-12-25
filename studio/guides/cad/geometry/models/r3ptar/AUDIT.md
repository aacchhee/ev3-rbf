# R3PTAR · 31313 · Mission 4

This is the raised snake with the IR beacon beside it. Missions 2 and 3 use the same body. Start with [LEGO’s original instructions](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_R3PTAR.pdf), the [cover photograph](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_R3PTAR.pdf#page=1) and the [assembled view](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_R3PTAR.pdf#page=98). The SHA-256 of the manual checked was `861dcbcdb88dedc707b279b018bb54008155cc064731892213acc64964e05dc3`.

[Build from loose parts](BUILD.md) · [Inspect the LDraw file](model.ldr) · [Overview](overview.png) · [Front](front.png) · [Back](back.png) · [Side](side.png)

## Source and scope

The original design is by LEGO. The [parametric reconstruction](assemble.py), captions and drawings are independent studies by ev3-rbf contributors. The local chapters use [English, Norwegian Bokmål, Russian and German](assemblies.yml) in that order. Only the illustrations and captions are intended for a future reader. The geometry and source record are separate.

Check the double hinge and the inclined tail blade on pages 4–17. The 7L drive axle and pulley rims on pages 20–23 share a centreline. Pages 13–15 put a 13-hole rail over a 15-hole rail. Check the two red tail axles, the bracing around the rear motor and the steering bridge against pages 11, 24–28 and 50. The neck inclination, jaw opening, mirrored fairings and pin depths are inferred from the illustrations.

The plates show final positions and omit the brief removal and replacement of the rear cover on pages 61–65 and the temporary red pin removed on page 97. Route B with 25 cm, A and D with 35 cm each, and port 4 with 50 cm. Check slack over the brick and at the raised neck before moving either joint. Cables, batteries and decals are omitted.

## Independent comparison

[JGW3000’s 31313_R3PTAR_M4.lxf](https://bricksafe.com/files/JGW3000/31313/31313_R3PTAR_M4.lxf) · [Author’s notes](https://www.eurobricks.com/forum/forums/topic/41226-key-topic-official-lego-sets-made-in-ldd/page/184/). LEGO Digital Designer 4.3, LXFML 5.0, brick set 2075. SHA-256 `8ffe6a3b85c280ad4e12d862bfb717285c5587d5b85eafd1122f50053151178c`. No redistribution grant was identified. The archive was used for comparison only. No fan placements, images or files are included.

The comparison archive contains 351 brick records, including four cable records. Both inventories contain one EV3, two large motors, one medium motor, an IR sensor, six saw blades and one remote. This study has 347 placements in 22 stages. The cable-free comparison also has 347 items. Matching the patterned 98568p02 to 98568, bush 3713 to 6590, rims 4185a to 4185, half bushes 32123b to 32123 and gear 32198a to 32198 accounts for all differences in family totals. Equivalent counts cannot establish identical moulds, colours, locations or physical fit.

## Dimensions checked in the exported pose

- On pages 29–37 the central 32184 blocks bridge two 3L axles each. The outer 42003 blocks each take two black pins from below and a blue axle pin facing the brick. The red brow blocks on page 95 have axle holes at both ends.
- The two bevel axes cross at right angles. The gear backs on pages 31–33 sit 1.5 and 0.5 studs from that crossing, against the inside faces of the 87408 fork. The drawing leaves one stud of the horizontal 3L axle in the medium motor. The 62462 sleeves share their transverse pin.
- The bare steering rim sits one stud farther out and five studs behind the rim with a tyre. The tyre radii of 0.95 and 1.90 studs place the steering and drive tyres on a common plane. Check clearance at the lower edges of both frames and the tail before applying weight.
- On pages 77–90 both red blocks hold the lower hinge shafts two studs apart. The 3 × 5 top bracket connects the paired 13-hole rails to the last hole in each 9-hole head beam. The head pivot is one hole forward. The tan jaw pin sits four holes below it. The grey pins pass through the second holes in the jaw beams and the penultimate holes in the bent side links. The generator computes the link angles from these distances in one open pose.

Check gear phase, engagement under load, pin insertion depths, free motion at the mouth, tail hinge retention and fairing clearance on the actual parts. The tests cover selected hole centres and nominal surfaces. They do not simulate loads, backlash or motion.

## Reproduce offline

Use Python 3.11+, Node.js 22 and the official [LDraw library](https://library.ldraw.org/) ZIP in the repository’s `build/ldraw-library.zip`. The SHA-256 is pinned in [prepare.py](../../../prepare.py). From this directory run

```sh
python -B assemble.py
python -B assemble.py --render
python -B check_fit.py
```

The first command rewrites the flat model, captions and illustrated Markdown from [the generator](assemble.py) and [chapter helper](../home_steps.py). It checks finite placements, duplicate transforms and right-handed axes. The second also resolves the library recursively and produces the three elevations, overview and numbered plates with [the renderer](../plates.py). The third runs [the dimensional checks](check_fit.py) directly on the exported placements. Pale parts precede the current stage. Some pins are hidden by the adjoining pieces. Use the linked page in each step for the insertion view.

The [LDraw authors and terms](https://library.ldraw.org/documentation/licenses-and-legal/legal-information) apply to the referenced parts. The LEGO manual and pictures remain external. No powered, interference, motion or physical test has been made.
