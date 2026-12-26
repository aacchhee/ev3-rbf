# R3PTAR · 31313 · Tracked cobra

[Build from loose parts](BUILD.md) · [Guide](guide.qmd) · [Editable model](model.ldr) · [Captions](assemblies.yml) · [Overview](overview.png) · [Front](front.png) · [Back](back.png) · [Side](side.png)

This is an independent functional variant. [LEGO’s original R3PTAR instructions](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_R3PTAR.pdf) document the original mechanism. Manual SHA-256 `861dcbcdb88dedc707b279b018bb54008155cc064731892213acc64964e05dc3`. For a separate comparison of the official design see [JGW3000’s 31313_R3PTAR_M4.lxf](https://bricksafe.com/files/JGW3000/31313/31313_R3PTAR_M4.lxf) · [Author’s notes](https://www.eurobricks.com/forum/forums/topic/41226-key-topic-official-lego-sets-made-in-ldd/page/184/). The new mechanism uses none of those fan placements.

## Articulated head

LEGO pages 20–23 show the wheel shaft. Pages 41–49 show the drive and rear supports. Pages 66–80 and 85–90 show the hinged structure and mouth, followed by the head details on pages 94–97. This build substitutes the first 21 TRACK3R stages for the wheeled body. The tail, bevel transmission, striking motion and opening mouth are omitted. Motor A instead moves the raised IR head sideways on a parallel linkage. Use a new limited-angle program. Large motors use B and D, the IR sensor input 4.

| Stage | Placements | Function |
| --- | --- | --- |
| 22–23 | 186–190 | Two mount locks, two support pins and the fixed 9L bar. |
| 24 | 191–195 | Motor A drives a 5L cross axle through the 9L bar. The 32184 crank and red 2L axle carry the first upright. A red bush closes the outer end. |
| 25–26 | 196–206 | A second 9L and a 5L bridge complete the four-bar. Each free joint has one 4519 shaft and two 32123b half bushes. |
| 27 | 207–212 | Two black pins fasten the short L to the bridge. The blue 43093 axle end fits its top cross hole. A black pin below prevents rotation of the 48989 block. |
| 28–29 | 213–220 | The side brackets engage all four block pins. Two blue 6558 pins hold the IR housing across three layers. The middle 5L axle carries both white fangs. |

The 8-pitch moving links begin upright, four pitches apart. A sweep of ±18° moves the head 4.944 pitches from side to side. The minimum spacing between the parallel centre lines is 3.804 pitches. The bridge remains horizontal. Leave a loose bend in the 50 cm sensor lead above the bracket and check it at both limits. The cable is not simulated.

The 220 placements represent 150 physical pieces, including the 115-piece base. The sweep samples 13 angles in 3° increments, with 207 shaft samples per pose. The centre and both limits are the three strict poses.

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
