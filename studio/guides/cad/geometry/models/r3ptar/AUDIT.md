# R3PTAR · 31313 · Mission 4

This is the raised snake with the IR beacon beside it. Missions 2 and 3 use the same body. Start with [LEGO’s original instructions](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_R3PTAR.pdf), the [cover photograph](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_R3PTAR.pdf#page=1) and the [assembled view](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_R3PTAR.pdf#page=98). The SHA-256 of the manual checked was `861dcbcdb88dedc707b279b018bb54008155cc064731892213acc64964e05dc3`.

[Build from loose parts](BUILD.md) · [Inspect the LDraw file](model.ldr) · [Overview](overview.png) · [Front](front.png) · [Back](back.png) · [Side](side.png)

## Source and scope

The original design is by LEGO. The [parametric reconstruction](assemble.py), captions and drawings are independent studies by ev3-rbf contributors. The local chapters use [English, Norwegian Bokmål, Russian and German](assemblies.yml) in that order. Only the illustrations and captions are intended for a future reader. The geometry and source record are separate.

Check the double hinge and the inclined tail blade on pages 4–17. The 7L drive axle and pulley rims on pages 20–23 share a centreline. The lengths of the side braces, wheel spacing, bevel gear depth and motor coupling on pages 29–51 still need fit checks. The drawing approximates the neck angle, jaw opening, mirrored fairings and pin depths. Look closely at the upper links and jaw pivots on pages 77–90. The drawing places the two red tail axles one hole apart, offsets the horizontal bevel shaft from the vertical shaft and uses a single long blue pin through the steering bridge. Check these inferred joints on pages 11, 32–33 and 50 before pressing the frames together.

The plates show final positions and omit the brief removal and replacement of the rear cover on pages 61–65 and the temporary red pin removed on page 97. Route B with 25 cm, A and D with 35 cm each, and port 4 with 50 cm. Check slack over the brick and at the raised neck before moving either joint. Cables, batteries and decals are omitted.

## Independent comparison

[JGW3000’s 31313_R3PTAR_M4.lxf](https://bricksafe.com/files/JGW3000/31313/31313_R3PTAR_M4.lxf) · [Author’s notes](https://www.eurobricks.com/forum/forums/topic/41226-key-topic-official-lego-sets-made-in-ldd/page/184/). LEGO Digital Designer 4.3, LXFML 5.0, brick set 2075. SHA-256 `8ffe6a3b85c280ad4e12d862bfb717285c5587d5b85eafd1122f50053151178c`. No redistribution grant was identified. The archive was used for comparison only. No fan placements, images or files are included.

The comparison archive contains 351 brick records, including four cable records. Both inventories contain one EV3, two large motors, one medium motor, an IR sensor, six saw blades and one remote. This study has 341 placements in 22 stages. The difference includes the omitted cables and a net six other elements. Both have the same numbers of 2780 and 6558 pins. This study has four fewer 43093 axle pins and two 32526 brackets where the comparison has three. Check the mixed red cross blocks against pages 29–35 and 95, along with the pin depths and clearances at the steering rims. Do not use the listed quantities to order parts.

## Reproduce offline

Use Python 3.11+, Node.js 22 and the official [LDraw library](https://library.ldraw.org/) ZIP in the repository’s `build/ldraw-library.zip`. The SHA-256 is pinned in [prepare.py](../../../prepare.py). From this directory run

```sh
python -B assemble.py
python -B assemble.py --render
```

The first command rewrites the flat model, captions and illustrated Markdown from [the generator](assemble.py) and [chapter helper](../home_steps.py). It checks finite placements, duplicate transforms and right-handed axes. The second also resolves the library recursively and produces the three elevations, overview and numbered plates with [the renderer](../plates.py). Pale parts precede the current stage. Some pins are hidden by the adjoining pieces. Use the linked page in each step for the insertion view.

The [LDraw authors and terms](https://library.ldraw.org/documentation/licenses-and-legal/legal-information) apply to the referenced parts. The LEGO manual and pictures remain external. No powered, interference, motion or physical test has been made.
