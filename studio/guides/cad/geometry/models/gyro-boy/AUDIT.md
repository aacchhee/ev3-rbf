# Gyro Boy · 45544

[Build from loose parts](BUILD.md) · [Static LDraw](model.ldr) · [Overview](overview.png) · [Front](front.png) · [Back](back.png) · [Side](side.png)

## Sources

LEGO designed this model. The [LEGO Education instructions](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt9b683d3a8c4c4078/5f8801eba0ee6b216678e013/ev3-model-core-set-gyro-boy.pdf?locale=en-us) show the complete [three-quarter view](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt9b683d3a8c4c4078/5f8801eba0ee6b216678e013/ev3-model-core-set-gyro-boy.pdf?locale=en-us#page=118) and [side elevation](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt9b683d3a8c4c4078/5f8801eba0ee6b216678e013/ev3-model-core-set-gyro-boy.pdf?locale=en-us#page=119). The [open drivetrain](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt9b683d3a8c4c4078/5f8801eba0ee6b216678e013/ev3-model-core-set-gyro-boy.pdf?locale=en-us#page=68) and [first arm](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt9b683d3a8c4c4078/5f8801eba0ee6b216678e013/ev3-model-core-set-gyro-boy.pdf?locale=en-us#page=98) expose the joints behind the finished model. The external PDF has 119 pages and SHA-256 `3f8a00b09fb9e077dd503ebcf2dbef38d334bf1fc8e8c77b40defb0eaf3f03c5`. The chapter links use PDF page numbers, since the numbered LEGO steps restart after the separate stand.

The independent reconstruction by ev3-rbf contributors uses the [official LDraw library](https://library.ldraw.org/documentation/licenses-and-legal/legal-information). It includes the stand, two large motors, both wheels, the gyro, the rear medium motor and touch sensor, both arms and the EV3 with rechargeable battery (`95646c01`, p. 78). The two halves of each turntable have separate references. Seven flexible leads and decorative stickers are omitted from CAD.

[Kuramapicka1’s LXF](https://bricksafe.com/files/Kuramapicka1/mindstormev3-education/45544%20core%20gyro%20boy.lxf) is an inventory comparison only. No redistribution terms were identified. No third-party placement data or pictures were imported. SHA-256 `053e2d4e776ae8af34b55adebec739df794c81a48c913b378b46106dfa378921`, LXFML 5.0, LDD 4.3, BrickSet 2670. The [author’s notes](https://www.eurobricks.com/forum/forums/topic/41226-key-topic-official-lego-sets-made-in-ldd/page/198/) describe the omitted 45501 battery and stickers. Its 284 bricks (297 part records) include four 25 cm, two 35 cm and one 50 cm cables. After removing the cables and splitting both turntables, that inventory gives 279 references. This model has 282. The extra references are two grey `63869` blocks and one long blue pin. The reconstruction follows the pairs shown on pp. 13 and 59 plus one block each on pp. 42 and 44. The long pins include nine in the stand, six at the motor cases, two on the uprights and six on the shoulders.

For quantities, use the [LEGO Education 45544 Element Survey](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltd9e811d9ff83b385/5f8801d5887a311d8fa19812/45544_element_survey.pdf?locale=en-gb). A 3713 or 6590 is one full grey bush. Count the two turntable halves as one unit per shoulder and the tyre and rim separately.

## Fit checks and limits

- In stages 8 and 11 use the two opposite holes on the horizontal diameter of both 4185a discs. The pins enter the red motor flange (pp. 26 and 36). In stages 36 and 43 use the corner hole on each short black panel, with the row of three running towards the lens (pp. 97 and 113).
- The drive axle is horizontal and the gyro sits across the body. The centres of the shoulder rings and both side knob wheels lie on one transverse line. Compare the upright pose and stand gap with p. 119. Stability, the gyro signal and powered travel need physical tests.

- The origin is the midpoint between the wheel hubs. One hole interval is 20 LDraw units. The side view uses the 3–4–5 triangles of the white supports to estimate the brick tilt. The front rail uses its second hole at the brick. Check this against p. 82 before closing the side. The forward tread links are angled to guide the leads. Their hinge setting can change with the cable route.
- Compare the separate cradle to pp. 15–19. Check the lower grey blocks and the white teeth before resting the model on it. Hold the body throughout. There is no balancing or stability test.
- The LEGO callouts account for all six grey 63869 blocks and all 23 long 6558 pins. The pins are 4 + 4 + 1 on pp. 5, 6 and 9, 1 + 1 + 4 on pp. 28, 38 and 41, one each on pp. 69 and 73, then 2 + 1 on each side on pp. 84, 86, 100 and 102. These illustrated quantities take precedence over the LXF comparison.
- The two 42003 pairs sit between the drive motor flanges at three pitches either side of the centre. The four 3L pins pass through these blocks and the outer flanges into the shoulder frames. The black pins in the grey carriers enter holes 4 and 8 of the rear 11L beam. With the grey angles on the same two columns, both corner connectors above engage at two and four pitches from the centre (pp. 46–56). The touch switch tab and the corner holes share the 7L axle.
- The side shafts are one pitch forward of the central knob wheel. The motor and central wheel share the X/Y key. The side wheel sockets start at 45° so their gaps face the central knobs. The red brackets reach the 9L axle at the front, leaving the rear T holes free for the grey posts (pp. 63–71). The black links lie outside the grey posts. Their tips also seat on the 9L axle. The grey eye pins join the post bends to the white EV3 braces. The shoulder frames have separate fixed and rotating turntable halves.
- Each forearm uses two parallel 3L axles a hole apart. One passes through the round hole of the short black beam in the lower fork. The other uses the axle hole and the upper fork. The long pin through the sensor tab carries the panel above it (pp. 91–98 and 107–114). The tread holes register with the first and third holes of the bent beam. Exact clip retention and insertion depths still require a physical check.
- [Static checks](checks.py) inspect the saved LDraw model. They check those counts, tie and shoulder pins, motor corners, touch tab, knob phase, EV3 side holes, support triangles, elbow clips, both rows of wrist fittings and the two guard bores. The default centre tolerance is 0.005 hole pitches. It applies to the CAD positions only.
- Keep the EV3 off. Follow pp. 79–81 and 99, 115–116 for the leads. Large motors use A and D, medium motor C, colour sensor 1, gyro 2, touch 3 and ultrasonic sensor 4. Allow slack around the tilting brick and turning shoulders. Wires are described in the stages.
- The generator samples one centre per stud on the straight pins and axles listed in `check_fasteners`. It flags centre separations below 0.7 stud. The eight intentional exceptions are four axle pins in red stop bushes (stage 16) and both ends of two 3L axles in red stop bushes (stage 25). This test helped separate the drive lug pins, guard stops, upright pins and wrist fittings. It leaves the surrounding moulded parts and in-between clearances unchecked.
- Offline checks also cover rigid transforms, repeated placements, official part resolution and a visible change in every stage. Pins inside other parts can be hidden at the end of a group. Check disc spacing and tyre clearance, fit beneath the medium motor, button access, free gear mesh, arm sweep, wrist and guard clearance before use. No physical build, full collision analysis, powered motion or brick test was performed.

The [joint exceptions](../../joint-exceptions.json) cover the eight hollow stop bushes above plus the touching faces of the rubber link and the right angle connector in stage 22. Each record is tied to one placement pair.

In stages 31 and 38 this version shows both shoulder forks at 45°. Match the flats of the 4L input axle, the red sleeve, the 2L axle and the angle connector before advancing the blue pins. The wrists use the cross profile of the short beam to clock the shafts. The drawing is a neutral assembly pose. The cable slack and powered arm travel still need a physical check.

## Offline reproduction

Use Python 3.11+ and Node.js 22.15+ with the repository’s local `build/ldraw-library.zip` (SHA-256 `5aa29ab0e89f8956922eb3ccee8bdc98b99c1b51f2766ca3419315b9ad210241`). Run from this folder.

```sh
python -B build.py
python -B build.py --render
quarto render manual.qmd --to html
```

The first command reads [stud coordinates](layout.py) and [stage text](instructions.txt) to recreate the LDraw model, manual, [Quarto steps](_steps.qmd) and [four-language chapters](assemblies.yml). The second command renders four review views, 43 step plates, loose parts and exposed joints. The final command uses Quarto to build a standalone multilingual HTML guide from [manual.qmd](manual.qmd). Open the local HTML file offline. Only the optional source links need an internet connection.
