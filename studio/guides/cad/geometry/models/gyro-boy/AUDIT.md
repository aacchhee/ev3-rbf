# Gyro Boy · 45544

[Build from loose parts](BUILD.md) · [Static LDraw](model.ldr) · [Overview](overview.png) · [Front](front.png) · [Back](back.png) · [Side](side.png)

## Sources

LEGO designed this model. The [LEGO Education instructions](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt9b683d3a8c4c4078/5f8801eba0ee6b216678e013/ev3-model-core-set-gyro-boy.pdf?locale=en-us) show the complete [three-quarter view](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt9b683d3a8c4c4078/5f8801eba0ee6b216678e013/ev3-model-core-set-gyro-boy.pdf?locale=en-us#page=118) and [side elevation](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt9b683d3a8c4c4078/5f8801eba0ee6b216678e013/ev3-model-core-set-gyro-boy.pdf?locale=en-us#page=119). The [open drivetrain](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt9b683d3a8c4c4078/5f8801eba0ee6b216678e013/ev3-model-core-set-gyro-boy.pdf?locale=en-us#page=68) and [first arm](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt9b683d3a8c4c4078/5f8801eba0ee6b216678e013/ev3-model-core-set-gyro-boy.pdf?locale=en-us#page=98) expose the joints behind the finished model. The external PDF has 119 pages and SHA-256 `3f8a00b09fb9e077dd503ebcf2dbef38d334bf1fc8e8c77b40defb0eaf3f03c5`. The chapter links use PDF page numbers, since the numbered LEGO steps restart after the separate stand.

The independent reconstruction by ev3-rbf contributors uses the [official LDraw library](https://library.ldraw.org/documentation/licenses-and-legal/legal-information). It includes the stand, two large motors, both wheels, the gyro, the rear medium motor and touch sensor, both arms and the EV3 with rechargeable battery (`95646c01`, p. 78). The two halves of each turntable have separate references. Seven flexible leads and decorative stickers are omitted from CAD.

[Kuramapicka1’s LXF](https://bricksafe.com/files/Kuramapicka1/mindstormev3-education/45544%20core%20gyro%20boy.lxf) is an inventory comparison only. No redistribution terms were identified. No third-party placement data or pictures were imported. SHA-256 `053e2d4e776ae8af34b55adebec739df794c81a48c913b378b46106dfa378921`, LXFML 5.0, LDD 4.3, BrickSet 2670. The [author’s notes](https://www.eurobricks.com/forum/forums/topic/41226-key-topic-official-lego-sets-made-in-ldd/page/198/) describe the omitted 45501 battery and stickers. Its 284 bricks (297 part records) include four 25 cm, two 35 cm and one 50 cm cables. After removing the cables and splitting both turntables, that inventory gives 279 references. This model has 282. The extra references are two grey `63869` blocks and one long blue pin. The reconstruction follows the pairs shown on pp. 13 and 59 plus one block each on pp. 42 and 44. The long pins include nine in the stand, six at the motor cases, two on the uprights and six on the shoulders.

## Fit checks and limits

- The origin is the midpoint between the wheel hubs. One hole interval is 20 LDraw units. The side view uses the 3–4–5 triangles of the white supports to estimate the brick tilt. The front rail uses its second hole at the brick. Check this against p. 82 before closing the side. The forward tread links are angled to guide the leads. Their hinge setting can change with the cable route.
- Compare the separate cradle to pp. 15–19. Check the lower grey blocks and the white teeth before resting the model on it. Hold the body throughout. There is no balancing or stability test.
- Stages 7–13 mirror the drive mounts. Check the order of the two inner discs, their opposing pin holes and clearance between rim and motor. The grey rear tie, gyro mount and tight space under the medium motor need a trial fit at stages 16–19. Check that the 7L axle clears the touch switch and the button is accessible at the rear.
- The turntable centres and lateral shafts share a transverse axis. Check the three knob wheels mesh freely before adding the electronics supports. The hidden pins on the red and black motor brackets, upper T joints, guard fasteners and forearm blocks are inferred. Check for an occupied hole or trapped axle before seating them. Arm angle, panel tilt and wrist clearances remain approximate. The sensor faces and handed panels follow pp. 95–99 and 111–115.
- Keep the EV3 off. Follow pp. 79–81 and 99, 115–116 for the leads. Large motors use A and D, medium motor C, colour sensor 1, gyro 2, touch 3 and ultrasonic sensor 4. Allow slack around the tilting brick and turning shoulders. Wires are described in the stages.
- The generator samples one centre per stud on the straight pins and axles listed in `check_fasteners`. It flags centre separations below 0.7 stud. The eight intentional exceptions are four axle pins in red stop bushes (stage 16) and both ends of two 3L axles in red stop bushes (stage 25). This test helped separate the drive lug pins, guard stops, upright pins and wrist fittings. It leaves the surrounding moulded parts and in-between clearances unchecked.
- Offline checks also cover rigid transforms, repeated placements, official part resolution and a visible change in every stage. Pins inside other parts can be hidden at the end of a group. These checks do not establish mechanical fit, gear phase, collision clearance or working motion. No physical build or brick test was performed.

## Offline reproduction

Use Python 3.11+ and Node.js 22.15+ with the repository’s local `build/ldraw-library.zip` (SHA-256 `5aa29ab0e89f8956922eb3ccee8bdc98b99c1b51f2766ca3419315b9ad210241`). Run from this folder.

```sh
python -B build.py
python -B build.py --render
```

The first command reads [stud coordinates](layout.py) and [stage text](instructions.txt) to recreate the LDraw model, manual and [four-language chapters](assemblies.yml). The second command also renders four review views and 43 step plates. No PDF, LXF or network connection is needed.
