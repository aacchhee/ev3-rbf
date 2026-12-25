# EV3RSTORM · 31313 · Mission 6

The final build has the elbow-mounted magazine, three-blade crest and separate one-wheel beacon vehicle. Start with [LEGO’s original instructions](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_EV3RSTORM.pdf), the [cover photograph](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_EV3RSTORM.pdf#page=1) and the [assembled view](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_EV3RSTORM.pdf#page=129). The SHA-256 of the manual checked was `25199d3c557277da61345dbd59b50b198f3d5ea2b892a4147266ff1b89f0aaf6`.

[Build from loose parts](BUILD.md) · [Inspect the LDraw file](model.ldr) · [Overview](overview.png) · [Front](front.png) · [Back](back.png) · [Side](side.png)

## Source and scope

The original design is by LEGO. The [parametric reconstruction](assemble.py), captions and drawings are independent studies by ev3-rbf contributors. The local chapters use [English, Norwegian Bokmål, Russian and German](assemblies.yml) in that order. Only the illustrations and captions are intended for a future reader. The geometry and source record are separate.

This sequence goes directly to the final wrist fitting. It deliberately skips the temporary three-blade rotor on pages 89–93. The three head blades on pages 100–101 stay in the final build. Follow the warning on page 115 and keep the launcher away from faces. The rover on pages 120–129 is a separate build.

Each foot has an end rim opposite two gears and uses one belt represented by 12 curved and 24 straight segments. Check the tireless rim, axle seating and independent hip angles against pages 4–51. These legs differ from both TRACK3R’s chassis and GRIPP3R’s triangular drive. The upright pose approximates the pivots. Use pages 55–57 to open and reseat the EV3 for the leads. Use 25 cm for B, C, 1 (touch) and 3 (colour), and 35 cm for A and 4 (infrared). Keep slack at the elbows. Batteries, stickers and cable runs are omitted.

Check the support pins below the EV3 and the mirrored fairings against pages 49–63. Worm engagement, elbow spacing, the elastic band around the gripper, shoulder arch, visor angle, magazine closure and beacon carriage all need physical checks. Use pages 79 and 116 to confirm the arms. The attachment on A is centred on the output and points straight forward in this pose. The beacon uses a slope of three holes up for four forward, inferred from the angled rail. The band is shown relaxed. The model does not establish firing or gripping function.

## Independent comparison

[JGW3000’s 31313EV3RSTORM-m6.lxf](https://bricksafe.com/files/JGW3000/31313/31313EV3RSTORM-m6.lxf) · [Author’s notes](https://www.eurobricks.com/forum/forums/topic/41226-key-topic-official-lego-sets-made-in-ldd/page/183/). LEGO Digital Designer 4.3, LXFML 5.0, brick set 2075. SHA-256 `f405733da225fd72babcbb64a0771991c31a6a6e3248d99c4665041dd509376b`. No redistribution grant was identified. The archive was used for comparison only. No fan placements, images or files are included.

The LXF contains 470 brick records, six of them leads. The combination of 54271 and 53550, three 54821 balls, 72156 remote and 44309 tyre matches the final two missions. Both inventories have three motors and three sensors. The study uses 543 placements in 32 stages. Counting the two tracks as one piece each gives 473 items, nine more than the cable-free comparison. The pin count and types differ, including 12 more 43093 axle pins and four fewer 6558 pins. Recheck the axle lengths, towball seating and the rear blue connector before relying on the list.

## Reproduce offline

Use Python 3.11+, Node.js 22 and the official [LDraw library](https://library.ldraw.org/) ZIP in the repository’s `build/ldraw-library.zip`. The SHA-256 is pinned in [prepare.py](../../../prepare.py). From this directory run

```sh
python -B assemble.py
python -B assemble.py --render
```

The first command rewrites the flat model, captions and illustrated Markdown from [the generator](assemble.py) and [chapter helper](../home_steps.py). It checks finite placements, duplicate transforms and right-handed axes. The second also resolves the library recursively and produces the three elevations, overview and numbered plates with [the renderer](../plates.py). Pale parts precede the current stage. Some pins are hidden by the adjoining pieces. Use the linked page in each step for the insertion view.

The [LDraw authors and terms](https://library.ldraw.org/documentation/licenses-and-legal/legal-information) apply to the referenced parts. The LEGO manual and pictures remain external. No powered, interference, motion or physical test has been made.
