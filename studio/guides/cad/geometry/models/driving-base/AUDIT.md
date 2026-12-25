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

## Separate configurations

Add one module file in the base coordinate system without translating it. Keep the cuboid in its own scene. Run the same two commands above to recreate all the options. [modules.py](modules.py) defines their stages, mounts and views.

| Build | References | LEGO sources | PDF SHA-256 |
|---|---:|---|---|
| [Colour sensor facing forward](color-front/BUILD.md) | 4 | [Guide](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt4e905d4d328957d7/5f8801d9d041c37a4af70688/ev3-color-sensor-forward-driving-base.pdf?locale=en-us) · [Picture](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt4e905d4d328957d7/5f8801d9d041c37a4af70688/ev3-color-sensor-forward-driving-base.pdf?locale=en-us#page=1) | `fa96610a537d30e07f84dcf530066d7da03fd8edc6c95d3c153889ba2e9f8f52` |
| [Colour sensor facing down](color-down/BUILD.md) | 4 | [Guide](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt8b300493e30608e9/5f8801dfb8b59a77a945d13c/ev3-rem-color-sensor-down-driving-base.pdf?locale=en-us) · [Picture](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt8b300493e30608e9/5f8801dfb8b59a77a945d13c/ev3-rem-color-sensor-down-driving-base.pdf?locale=en-us#page=1) | `15f00147a91a2c3dc81634e339becb2ea81dceb6000bdd58697013ac278c2d0f` |
| [Touch sensor](touch/BUILD.md) | 4 | [Guide](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt95682a19090a6923/5f8801e2ad20281d51fbc1cc/ev3-touch-sensor-driving-base.pdf?locale=en-us) · [Picture](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt95682a19090a6923/5f8801e2ad20281d51fbc1cc/ev3-touch-sensor-driving-base.pdf?locale=en-us#page=1) | `5ef6833f5279837b2bca55382237a80f92aced70ab9afa72c1d066b1d4e3d21c` |
| [Gyro mast](gyro/BUILD.md) | 12 | [Guide](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltc961107e6587a579/5f8801dd3b19d21d4a6085bf/ev3-gyro-sensor-driving-base.pdf?locale=en-us) · [Picture](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltc961107e6587a579/5f8801dd3b19d21d4a6085bf/ev3-gyro-sensor-driving-base.pdf?locale=en-us#page=1) | `5af50391a77a83948b47f35a984a2e593b4bc9a273b573a08372ee017556ec40` |
| [Ultrasonic rangefinder](ultrasonic/BUILD.md) | 10 | [Guide](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blte04fb7bf4f716f3d/5f8801e3bf5ab07ee90076c9/ev3-ultrasonic-sensor-driving-base.pdf?locale=en-us) · [Picture](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blte04fb7bf4f716f3d/5f8801e3bf5ab07ee90076c9/ev3-ultrasonic-sensor-driving-base.pdf?locale=en-us#page=1) | `72c4463f77517095a352f002d1894e3a6be42ed7a4b547c078daf47fd3c4b214` |
| [Medium motor and lifting fork](medium/BUILD.md) | 43 | [Guide](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt9f94cc95ebe17900/5f8801dd69efd81ab4debf02/ev3-medium-motor-driving-base.pdf?locale=en-us) · [Picture](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt9f94cc95ebe17900/5f8801dd69efd81ab4debf02/ev3-medium-motor-driving-base.pdf?locale=en-us#page=1) | `62b5e68fbde046eccd044b2e10580d1fe34fb1419c38001944c9c2953d3ba4a6` |
| [Colour cuboid](cuboid/BUILD.md) | 34 | [Guide](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt1fe124b60c33b2b7/5f8801dd30c48e7ee7c062df/ev3-cuboid.pdf?locale=en-us) · [Picture](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt1fe124b60c33b2b7/5f8801dd30c48e7ee7c062df/ev3-cuboid.pdf?locale=en-us#page=1) | `eae5562acd445f1490add93ce89a99ec283febe6552122573cbb9661182058b4` |

Compare both colour guides on pp. 2–4. The loose assembly is identical. Both manuals expand those actions and reference one pair of pictures. The installed part frames differ by a quarter turn. The touch carrier is handed. The last image in each chapter shows the attachment on the base, or the closed cuboid. The medium motor and ultrasonic unit use the same front space. No simultaneous fit is implied. Check the probe height, gyro mast lean, clearance of all leads, cross-axle stops, knob gear phase, fork travel and capture of the four red pins. Cable paths are described only.
