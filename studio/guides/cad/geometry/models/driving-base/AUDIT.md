# Robot Educator · 45544

[LEGO instructions](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltc8481dd2666822ff/5f8801e3f4f4cf0fa39d2fef/ev3-rem-driving-base.pdf?locale=en-us) · [Cover picture](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltc8481dd2666822ff/5f8801e3f4f4cf0fa39d2fef/ev3-rem-driving-base.pdf?locale=en-us#page=1)

Manual SHA-256 `848d2e8506c170119bf62ce2ef9049f2de1594a23327ad30c73c11306a1c0985`. See the [assembled view](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltc8481dd2666822ff/5f8801e3f4f4cf0fa39d2fef/ev3-rem-driving-base.pdf?locale=en-us#page=46) for cable routing.

[Build from loose parts](BUILD.md) · [Model](model.ldr) · [Overview](overview.png) · [Front](front.png) · [Back](back.png) · [Side](side.png)

## Reading the geometry

The two 8L shafts share the X axis. Front is +Z. The red couplers meet the 3L axle under the display. Check that the black 4L axles enter from the outside on both sides, the white tips face forward and the four EV3 mounting pins point up. The LDraw EV3 shortcut `95646c01` includes the rechargeable pack shown on page 36. Each of the 85 placements belongs to one of 15 stages. Pin heads can disappear behind the rear frame, especially on page 30. Fit the blue axle pins before pressing the caster assembly home.

The tyres and rims are coaxial with the large motors. The model keeps their shafts level, leaving the ball roughly 7 LDU above the tyre tangent. The exact chassis pitch, axle depth, tooth orientation, rear socket retention and clearance of the 35 cm B and C leads have no physical verification. Cables and decals are omitted. No load, collision or motion test was made.

## Comparison

[Kuramapicka1’s comparison LXF](https://bricksafe.com/files/Kuramapicka1/mindstormev3-education/45544%20education%20web%20driving%20base%2C%20color%20%28d-f%29%2C%20gyro%2C%20medium%20motor%2C%20touch%2C%20ultrasonic%20sensors%20and%20cuboid.lxf) · [author’s notes under Kuramapika1](https://www.eurobricks.com/forum/forums/topic/41226-key-topic-official-lego-sets-made-in-ldd/page/198/). LEGO Digital Designer 4.3, LXFML 5.0, brick set 2670, SHA-256 `8cc04f0c8b6dad39e80cdb144ffbfa0b60deb3fdf254369254f1d757c1f988ef`. No redistribution permission was identified. Only the official assembly drawings and library parts are needed to understand the reconstruction. The generator takes no fan files as input.

The archive groups the base, loose attachments, accessory and cable ends. It omits the rechargeable pack and represents the colour sensor once. The checks used the distance between the two motor hubs (six holes), the rear caster offset (thirteen holes) and the front fork spacing (ten holes). The separate modules require their own mounting directions.

## Reproduction

Use Python 3.11 or later and Node.js 22.15 or later. Save the [official LDraw archive](https://library.ldraw.org/library/updates/complete.zip) as `build/ldraw-library.zip` at the repository root. [prepare.py](../../../prepare.py) verifies its SHA-256. Run these commands in this folder, offline.

```sh
python -B assemble.py
python -B assemble.py --render
```

The first command regenerates the flat LDraw model, illustrated Markdown and Quarto chapter data in English, Norwegian Bokmål, Russian and German. The second resolves all subfiles and redraws the PNGs. [LDraw authors and terms](https://library.ldraw.org/documentation/licenses-and-legal/legal-information) apply to the referenced parts. The design is by LEGO. The drawings and captions were prepared independently by ev3-rbf contributors.
