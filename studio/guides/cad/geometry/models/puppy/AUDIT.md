# Puppy · LEGO Education 45544

[LEGO instructions](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt074d025a1a1eccd9/5f8801e41189001a2dc76d4d/ev3-model-core-set-puppy.pdf?locale=en-us) · [Original picture](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt074d025a1a1eccd9/5f8801e41189001a2dc76d4d/ev3-model-core-set-puppy.pdf?locale=en-us#page=1) · [Assembled puppy and bone](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt074d025a1a1eccd9/5f8801e41189001a2dc76d4d/ev3-model-core-set-puppy.pdf?locale=en-us#page=133) · [Neck angle and cables](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt074d025a1a1eccd9/5f8801e41189001a2dc76d4d/ev3-model-core-set-puppy.pdf?locale=en-us#page=134)

[Build from loose parts](BUILD.md) · [Complete view](overview.png) · [Front](front.png) · [Back](back.png) · [Side](side.png) · [LDraw file](model.ldr)

## Design and comparison

LEGO Education designed the standing puppy, its geared head, touch switch and separate coloured bone. This independent static study groups operations on pages 3–134 into 38 stages. The first and last views include the bone. Intermediate views isolate the assembly being built. Each stage links to the source pictures. The 134-page Education manual has SHA-256 `6fd20be42adce8ba68677f9e1cb7aa62414f6faa929c39acd5924156b876336b`. The diagrams remain with LEGO.

[Kuramapicka1’s comparison file](https://bricksafe.com/files/Kuramapicka1/mindstormev3-education/45544%20core%20puppy.lxf) identifies the variant as “45544 core puppy”, LXFML 5.0, LEGO Digital Designer 4.3 Extended, brick set 2670. SHA-256 `c9731bdf6c23d687efcf1c65815be5a11ca0896beba32c0e585bf30cfd24b55b`. The [author’s notes](https://www.eurobricks.com/forum/forums/topic/41226-key-topic-official-lego-sets-made-in-ldd/page/198/) mention the missing battery and stickers and four detached red pins. No redistribution grant identified. Only metadata and inventory counts were compared. The LXF supplies no geometry or imagery to this reconstruction.

The comparison inventory has 298 top-level bricks including four short leads and one medium lead. The 301 placements here include one EV3 with rechargeable battery (`95646c01`), two large motors, one medium motor, the colour and touch sensors, four pulley tyres, the ball and socket and the separate bone. The redraw omits cable geometry and stickers. Axle pins, friction pins, bushes, gears and pulleys have some different design or variant IDs. Matching totals alone cannot verify a connection.

This version uses the [45544 Education inventory](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltd9e811d9ff83b385/5f8801d5887a311d8fa19812/45544_element_survey.pdf?locale=en-gb). The alternative rear mount replaces four red 32054 and four red 32062 with two green and two blue 32523, four blue 43093, and eight black 2780. It needs 18 of 20 blue axle pins, 56 of 60 black pins, four of each blue and green 3L beam, and both dark tan 6587 studded axles. Use the specified eight short black pins for the display. Do not add the red posts pictured on pp. 103 and 113.

## What to check during assembly

- **Steps 2–5, head drive.** The worm is two studs below the 24T shaft. The 12T and 36T axes are three studs apart. The large spokes are upright relative to the body as on page 14. The shared 7L axle, its 24T gear and both 12T gears turn together by 15° to present a gap to each large tooth. Worm thread contact, drag and backlash still need a physical check.
- **Steps 6–17, body.** Seat the grey axle and blue pin two holes apart in both white elbows, through the two outer bearing holes of the tail socket. Put the 7L shaft in the first rail hole and the 5L in the second. The next hole is the rocker pivot. Its resting angle is inferred. The ball shares the socket centre. The touch sensor folds onto the 9L axle after the 5L hinge on pages 18–24. The two transverse holes of each paddle now share its pivot shaft and link pin. Check the flexible floor links, upper motor brackets, tail swing and paddle travel to the red button before closing the body.
- **Steps 18–28, legs.** The 0.68-stud height change over 12.24 studs between axles calls for a 3.18° nose-up pitch. Turning the complete body leaves the leg joints unchanged. In the exported mesh all four tyres and the nine beams of the separate bone touch one plane. The next lowest robot part clears it by 7.93 LDU. The upper red pin pairs engage the large motor faces. Both rear legs seat on the outer hub flanges. The two front pulleys share the angle of their supporting beams. Check the crossbar brackets on page 71, grip and balance under load.
- **Steps 29–38, head and ears.** Both bent beams meet the pivot. The rear sockets start at local Y = 90 LDU and end at 70 LDU in this EV3 mesh. The coloured spacers and short pins use exactly that depth. Check the centre axle pins in both end blocks before seating the display. On each side the white support pin and the grey ear pivot use the upper row two holes apart as on pages 123–125. The EV3 with battery and the colour sensor have at least 13 and 20 LDU respectively between their bounding boxes and the 36T gear tip cylinder throughout rotation about that axle. This bound excludes the rails, ear panels, idler and leads. Check the clips, ear swing and wiring loops by hand.

Use four 25 cm cables for the two large motors (A and D), the touch sensor (1) and the colour sensor (4). The 35 cm lead runs from the medium motor to C. Their installation order follows pages 26, 97–98, 108, 117 and 119–128. No physical build, collision simulation, powered motion or cable test has been performed. Some fasteners are hidden in the assembled stage pictures.

[The fit check](check_fit.py) reads the exported placements and the pinned library. It samples 41 head angles at 1° intervals from −20° to +20° relative to the drawing. This is a sensitivity test. Page 134 gives no numerical travel limits. The largest straight distances between socket mouths in millimetres were A 102.6, D 104.4, C 177.8, 1 149.5 and 4 67.4. These distances are lower bounds on the cable lengths needed. They omit plug insertion, bend radii, routing around the gears and slack for movement.

The [joint exceptions](../../joint-exceptions.json) identify four shared faces where a flexible 45590 bore extends past its mesh, and two pins through the hollow ear pivots. Each record applies to a single pair. Trial-fit the ear joints, rocker, cable clearances and head movement by hand before use.

## Rebuild offline

Use Python 3.11+, Node 22.15+ and the [official parts library](https://library.ldraw.org/library/updates/complete.zip) stored at `build/ldraw-library.zip` at the repository root. From this folder run

```sh
python -B assemble.py
python -B check_fit.py
python -B assemble.py --render
quarto render manual.qmd --to html
```

[assemble.py](assemble.py) supplies every placement and caption. [The shared writer](../color-sorter/guide.py) checks rotation vectors and duplicate placements, writes the English build guide and exports [captions](assemblies.yml) in English, Norwegian Bokmål, Russian and German. [The renderer](../plates.py) resolves the referenced library parts, creates the 38 step images and four review views and checks image metadata. Retain the [LDraw terms and creator credits](https://library.ldraw.org/documentation/licenses-and-legal/legal-information) with the parts. [The Quarto guide](manual.qmd) uses 38 detail plates and loose-part images. Its self-contained HTML runs offline in all four languages.
