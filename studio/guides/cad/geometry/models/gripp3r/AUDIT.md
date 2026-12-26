# GRIPP3R · 31313 · Tracked gripper

[Build from loose parts](BUILD.md) · [Guide](guide.qmd) · [Editable model](model.ldr) · [Captions](assemblies.yml) · [Overview](overview.png) · [Front](front.png) · [Back](back.png) · [Side](side.png)

This is an independent functional variant. [LEGO’s original GRIPP3R instructions](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_GRIPP3R.pdf) document the original mechanism. Manual SHA-256 `dd1e3c13fa57bca9da677cb9e4d74355f27d2c60cfc62d0447cc9ff459ea9ce1`. For a separate comparison of the official design see [Kuramapicka1’s 31313 gripper.lxf](https://bricksafe.com/files/Kuramapicka1/mindstormev3-standard/31313%20gripper.lxf) · [Author’s notes](https://www.eurobricks.com/forum/forums/topic/41226-key-topic-official-lego-sets-made-in-ldd/page/198/). The new mechanism uses none of those fan placements.

## Gripping mechanism

LEGO pages 16–22 show the roller jaws. Pages 26–39 show the triangular tracks and pages 44–51 the controller and studded axles. The tower appears on pages 54–56. This build substitutes the first 23 TRACK3R stages, including the rear IR fork at stages 22–23. There is no original reduction train, underside switch, wrist, helmet or four-tyre tower. Use a new limited-angle program. Large motors use B and C, the IR sensor input 4.

| Stage | Placements | Function |
| --- | --- | --- |
| 24–25 | 198–202 | Two mount locks, two support pins and the fixed 9L bar. |
| 26 | 203–208 | Two pins secure the L to the bar. Two more attach the fixed 7L jaw. |
| 27 | 209–213 | The 5L axle enters A through the bar. The red 32184 crank and a 2L cross axle drive the moving 7L arm through hole 3. A red bush captures the outer end. |
| 28–29 | 214–227 | Each 5L spindle has an inner yellow stop and a full red bush on opposite faces of the arm. Two more yellow stops locate the 42610 rim with 50951 tyre. |
| 30 | 228–229 | Two 44309 tyres form a separate load. Approach the stack until the top tyre is centred at the depth of the two rollers. |

The open arm lies horizontal. Its tip travels on a six-pitch radius. If the arm angle from vertical is a, the lateral gap is 4 + 6 sin(a) − 1.90 pitches. It decreases from 8.10 to 5.40 at 33.367° from vertical, about 56.63° travel. The upper tyre centre is then 3.65 pitches sideways from each roller centre. Both roller centres are within its 2.70-pitch thickness. This is a nominal approach calculation. The displayed stack stands clear of the open jaws. Keep it on the table and stop at first contact. The design has no lift or measured gripping force.

The 229 placements represent 159 physical pieces, including the 127-piece base and the two loose tyres. All nine grey 5L axles and all nine red bushes are used. The sweep samples 20 angles with 217 shaft samples per pose. The open arm, 60° and nominal contact are the three strict poses.

For an additional loaded clearance test, regenerate each pose with `build(angle)`. In the final two type-1 lines only (placements 228 and 229), change X from −520 to −376 LDU. This moves the stack to the same depth as the roller centres while preserving its height and lateral position. The strict check found zero faults in each of the three loaded poses. This extra test concerns the unloaded shapes of the rubber parts. It does not establish compression or friction.

## Chassis and inventory

Use the [LEGO TRACK3R instructions](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_TRACK3R.pdf) for the base. The editable [chassis](../tracked-base/chassis.ldr) comes from Philippe Hurbain (Philo), [31313 TRACK3R, LDraw OMR](https://library.ldraw.org/omr/sets/1018), [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/). The original MPD SHA-256 is `2f459ca6b33ae17dd8fe01ebb729532ca96706f4c53e6748047957bbb1dffb30`. The [generator](assemble.py) and [shared generator](../tracked-base/tracked_variant.py) adapt that chassis and add a new mechanism, placement checks and drawings by ev3-rbf contributors. [LDraw credits and terms](https://library.ldraw.org/documentation/licenses-and-legal/legal-information) apply to the underlying part library. The LEGO photographs and fan CAD stay external.

The placement numbers below count type-1 records starting at 1. Stages 1–4 build the frame, motors and controller. The AA housing 95646 at placement 28 replaces 95646c01. Its four underside holes take pins 21–24. Stages 5–9 and 10–14 mirror the track modules. Each has two 56145 rims 12 pitches apart. Stop axles 35 and 94 pass through the drive wheels and reach the large motor hubs. Each rubber belt counts once for 12 curved and 24 straight drawing segments. Stages 15–21 support motor A. Both 6587 studded axles at placements 182 and 185 are dark tan (LDraw 28), with the studs outward and the red bushes fitted first. Two 74695 beams secure the exposed pairs of pins at the 32034 connectors. The added 40490 support sits on two 2780 pins flanking the output socket.

The [stock file](../tracked-base/home-stock.txt) maps each used design and colour to its LEGO element on [31313 inventory page 47](https://www.lego.com/cdn/product-assets/product.bi.core.pdf/6124045.pdf#page=47). The [illustrated guide](guide.qmd) gives used and available quantities for one set. Neither the four red 11L beams nor the six black ball pins is needed. The tally covers modelled pieces. Allow four additional leads from the same set for three motors and the IR sensor. Batteries, leads, decals, remote and spare parts are outside the CAD total. The builds are alternatives and cannot share one assembled chassis simultaneously.

## Offline verification

Use Python 3.11 or newer with NumPy, Node.js 22 and Quarto. Put the official LDraw ZIP pinned in [prepare.py](../../../prepare.py) in the repository's `build` directory. From this model folder run

```sh
python -B assemble.py --render
python -B check_fit.py --sweep-library ../../../../../../build/ldraw-library.zip
python -B ../../check.py ../../../../../../build/ldraw-library.zip model.ldr
quarto render guide.qmd --to html
```

[The local checks](check_fit.py) and [shared checks](../tracked-base/tracked_fit.py) compare the exported stages with the base, trace seats and stops, count parts, and sample straight shafts and aligned sleeves. The sweep option runs the full strict geometry check in three representative poses without pair exemptions. These checks concern rigid geometry. They do not establish cable flex, belt tension, torque, stability, friction or wear. There was no hardware test.
