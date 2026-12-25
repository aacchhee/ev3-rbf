# Puppy · LEGO Education 45544

[LEGO instructions](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt074d025a1a1eccd9/5f8801e41189001a2dc76d4d/ev3-model-core-set-puppy.pdf?locale=en-us) · [Original picture](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt074d025a1a1eccd9/5f8801e41189001a2dc76d4d/ev3-model-core-set-puppy.pdf?locale=en-us#page=1) · [Assembled puppy and bone](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt074d025a1a1eccd9/5f8801e41189001a2dc76d4d/ev3-model-core-set-puppy.pdf?locale=en-us#page=133) · [Neck angle and cables](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt074d025a1a1eccd9/5f8801e41189001a2dc76d4d/ev3-model-core-set-puppy.pdf?locale=en-us#page=134)

[Build from loose parts](BUILD.md) · [Complete view](overview.png) · [Front](front.png) · [Back](back.png) · [Side](side.png) · [LDraw file](model.ldr)

## Design and comparison

LEGO Education designed the standing puppy, its geared head, touch switch and separate coloured bone. This independent static study groups operations on pages 3–134 into 38 stages. The first and last views include the bone. Intermediate views isolate the assembly being built. Each stage links to the source pictures. The 134-page Education manual has SHA-256 `6fd20be42adce8ba68677f9e1cb7aa62414f6faa929c39acd5924156b876336b`. The diagrams remain with LEGO.

[Kuramapicka1’s comparison file](https://bricksafe.com/files/Kuramapicka1/mindstormev3-education/45544%20core%20puppy.lxf) identifies the variant as “45544 core puppy”, LXFML 5.0, LEGO Digital Designer 4.3 Extended, brick set 2670. SHA-256 `c9731bdf6c23d687efcf1c65815be5a11ca0896beba32c0e585bf30cfd24b55b`. The [author’s notes](https://www.eurobricks.com/forum/forums/topic/41226-key-topic-official-lego-sets-made-in-ldd/page/198/) mention the missing battery and stickers and four detached red pins. No redistribution grant identified. Only metadata and inventory counts were compared. The LXF supplies no geometry or imagery to this reconstruction.

The comparison inventory has 298 top-level bricks including four short leads and one medium lead. The 293 placements here include one EV3 with rechargeable battery (`95646c01`), two large motors, one medium motor, the colour and touch sensors, four pulley tyres, the ball and socket and the separate bone. The redraw omits cable geometry and stickers. Axle pins, friction pins, bushes, gears and pulleys have some different design or variant IDs. Matching totals alone cannot verify a connection.

## What to check during assembly

- **Steps 2–5, head drive.** The drawing puts the worm two studs below the transverse 24-tooth gear shaft. The two 12-tooth and 36-tooth pairs use three-stud centre spacing, (12 + 36) / 16. Check the worm can clear both grey supports, both large gears have matching phase, the small gears engage and the touch sensor faces the moving switch. Check space for the lead before closing the rails.
- **Steps 6–17, body.** The angle of the raised tail, the rubber links at the floor, the motor brackets and the switch panel pivots are inferred. Check the socket and lower hinge against pages 27–37 and 43–47. Fit the floor before closing the second hip. The paddle links are shown in a resting position. Check end clearances and red button travel against pages 57–63.
- **Steps 18–28, legs.** The sloping front uprights use the bend angle of the two shoulder pieces. Check the stagger of the inner and outer beams on pages 65–69 and the contact points of the transverse brace on page 71. Each rear hub takes two pins before the central axle and gear. Check both feet face forward, all pulleys clear nearby pins and the legs reach a common floor. The static pulley centres differ in height by 0.68 stud between front and rear. The pose may need adjustment.
- **Steps 29–38, head and ears.** The white elbow reaches the neck pivot by offsets of 1.8 and 2.4 studs along and perpendicular to the rail. Check each black strap sits flush before fitting the EV3. Four red stop pins are shown at estimated insertion depth. Check the battery underside and the white ear supports for interference. The ear angle and cable loops are unconstrained. Use page 134 to check how much space the cables need around the gears.

Use four 25 cm cables for the two large motors (A and D), the touch sensor (1) and the colour sensor (4). The 35 cm lead runs from the medium motor to C. Their installation order follows pages 26, 97–98, 108, 117 and 119–128. No physical build, collision simulation, powered motion or cable test has been performed. Some fasteners are hidden in the assembled stage pictures.

## Rebuild offline

Use Python 3.11+, Node 22.15+ and the [official parts library](https://library.ldraw.org/library/updates/complete.zip) stored at `build/ldraw-library.zip` at the repository root. From this folder run

```sh
python -B assemble.py
python -B assemble.py --render
```

[assemble.py](assemble.py) supplies every placement and caption. [The shared writer](../color-sorter/guide.py) checks rotation vectors and duplicate placements, writes the English build guide and exports [captions](assemblies.yml) in English, Norwegian Bokmål, Russian and German. [The renderer](../plates.py) resolves the referenced library parts, creates the 38 step images and four review views and checks image metadata. Retain the [LDraw terms and creator credits](https://library.ldraw.org/documentation/licenses-and-legal/legal-information) with the parts.
