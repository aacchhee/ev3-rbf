# WACK3M · static assembly study

Martijn Boogaarts designed this arcade game for LEGO MINDSTORMS EV3 set 31313. His name appears on [the original cover](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_WACK3M.pdf#page=1) and in [Robotsquare’s bonus model collection](https://robotsquare.com/2013/08/01/lego-mindstorms-ev3-bonus-models/). The 123-page PDF has a creation date of 23 October 2013 and SHA-256 `f7baab9462c43536a6f5495a2de3931c8111ac29f31a6989b12892c88a8d19b3`. The [independent drawings](BUILD.md) use original placements and [LDraw geometry](PARTS.md). No original instruction pictures, decoration artwork or third-party assembled model are included.

## Read the original by PDF page

The cover is page 1. Printed step counters restart when an insert begins. Each chapter in [the guide](BUILD.md) links to the corresponding first PDF page. Pages 22, 31, 32, 57, 59, 61, 63, 65, 86, 88, 90, 99, 113 and 123 include pose or attachment views. The guide draws additions in their installed positions. The mallet remains a separate object even though it shares the LDraw file.

| PDF pages | Subassembly and orientation |
|---|---|
| 2–22 | First large motor, output cam, grey H-frame, pivoting arm, black gear and rubber-rimmed target. |
| 23–32 | Loose mallet. Fit the two black wheels side by side on its stopped axle. Only strike the game targets. The cover shows the mallet, which is outside the frame on p. 123. |
| 33–54 | Centre drive. Keep the 12-tooth input at right angles to the 36-tooth wheel and fit the second target above the crank. |
| 55–65 | Rear ball link, lower bridge, socket cradle and first bay attachment. |
| 66–90 | Opposite motor bay. The generator uses the other hand of the first mechanism and adds its two attachment fasteners. |
| 91–102 | Rear rails, three long panel pairs, EV3 brick and motor leads. |
| 103–113 | Forward-looking infrared sensor under the two curved white covers. |
| 114–123 | Short panel pair, lower touch switch, side foot and final placement. |

## Cables and limits

Face the discs with the EV3 at the right. The centre medium motor goes to A and the far outer motor to B using 35 cm leads. The near outer motor uses 25 cm to C. Follow the cable drawings on pp. 100–102 from the rear. Use separate 25 cm cables from the infrared sensor to 4 and the touch sensor to 1. Keep the cable loops clear of the three rockers. Flexible cables, plugs, stickers and batteries are omitted. The EV3 library assembly includes its battery cover.

Use [the front](wack3m-reference.png), [rear](wack3m-rear.png) and [underside](wack3m-underside.png) as visual checks. The longitudinal rails and pivots are inferred from the part counts and opposite views. The side axles, depth of the centre bevel mesh, lever phase, attachment of the two control arms, ball-link offsets, panel pins and mallet spacers remain approximate. Several fasteners may interfere or lack engagement. Inspect pp. 14–21, 38–56, 60–65 and 104–123 before relying on these joints. The figures show a static pose with the discs level. Mechanical travel, load, cable clearance and physical assembly have not been verified.

## Parts and stage reconciliation

Count each blue parts box once. The yellow substeps and the installed views show the same pieces again. The [WACK3M booklet](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_WACK3M.pdf) counts below use PDF page numbers. The stage numbers refer to [BUILD.md](BUILD.md) and the corresponding groups in [model.ldr](model.ldr). A pair such as 3 → 12 means stage 3, PDF page 12. Each listed page adds one piece unless a multiplier follows it.

| LDraw part and colour | Stage → PDF page | Model | LEGO element and kit quantity | Holbrook file |
|---|---|---:|---|---:|
| 32009, black (0), double-bent beam | 3 → 12, 4 → 15, 5 → 18 and 20, 11 → 41, 13 → 46, 14 → 52 and 53, 19 → 76, 20 → 79, 21 → 82 and 84 | 12 | 4111998 × 12 | 9 |
| 32034, red (4), straight No. 2 connector | 4 → 15, 5 → 18, 11 → 38, 13 → 47, 20 → 79, 21 → 82 | 6 | 4234429 × 6 | 6 |
| 32525, red (4), straight 11L beam | 5 → 18, 7 → 24, 8 → 29, 21 → 82 | 4 | 4562805 × 4 | 3 under 64290 |
| 32138, light bluish grey (71), double pin with axle hole | 15 → 58 × 4 | 4 | 4211888 × 4 | 3 |
| 6628, black (0), ball pin | 6 → 21, 14 → 50, 15 → 55 × 2, 22 → 85 | 5 | 4184169 × 6 | 4 |

The kit quantities and element numbers come from [LEGO booklet 6124045, p. 47](https://www.lego.com/cdn/product-assets/product.bi.core.pdf/6124045.pdf#page=47) (SHA-256 `a5477efbebbaf75bf9932358b3e6b1d9122100932dfc0b2bcf41a85fc5a1b6d8`). [BrickLink’s 31313-1 inventory](https://v2.bricklink.com/en-us/catalog/set/31313-1/inventory) associates these element numbers with the design IDs and calls the ball pin 6628a. The last column counts top-level part references in [John Holbrook’s set file](https://www.johnholbrook.us/LEGO/sets/31313.ldr). For stock, use LEGO’s printed inventory. The counts here cover the identified parts only.

The pinned LDraw library also maps 41486 to 32009, the older ID 32136 to 32138, and both 50 and 66906 to 6628. None of those four alternate IDs appears in the set file. Its SHA-256 is `b629218867058385c66eca9790324486e55ffaf0fb471e4f7ef7d8b93b9a7ea9`.

* **Arches.** Each bay uses four 32009 beams. Look for the two bends with a diagonal segment between them. Compare the single bend on 32271 in the lever tray on p. 14 with the post on p. 15. The two profiles are distinct.
* **Centre socket.** The straight connector has two inline axle sockets and a transverse hole. [Page 47](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_WACK3M.pdf#page=47) adds one in the centre frame under the target. Its two ends take the guard axles. [Page 54](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_WACK3M.pdf#page=54) shows a red 32054 pin with a stop bush and a short perpendicular 6536 connector. It adds zero 32034s. Stage 14 uses the existing centre socket.
* **Red rails.** The red 11 above the row of holes is the length. The two outer bays take one rail each and the separate mallet takes two. In the pinned LDraw library, `64290.dat` is an alias for `32525.dat`. Counting both IDs together still gives three in the set file.
* **Lower bridge.** The [p. 58 tray and inset](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_WACK3M.pdf#page=58) show four pairs of parallel pins, each with one common axle hole. Two join the 5L splice to the 15L beams. Two carry the red blocks. The larger grey three-hole blocks on p. 55 are 48989.
* **Small fasteners.** The blue pin on p. 37 has an axle end (43093). The bottom hole of the second rocker’s 3L beam takes a long blue 6558 on p. 78, where the first rocker takes a black 2780 on p. 14. Count six black pins for the rocker on p. 45, then two black pins and a ball pin for the short beam assembly on p. 50. The model now has 437 references including the separate mallet, with the EV3 and lid counted together.

### Outer pivots and shared bush seats

On pp. 5–6 and 69–70 place the upper black pin one hole below the top of the upright. The short beam leaves its axle hole free for the 7L pivot. On pp. 9 and 73 the 3L reinforcement follows the lower slope of the crank. The 7L axle at pp. 10 and 74 enters the frame from the side opposite the blue pin. Fit the 9L beam and the end rocker in separate holes. Compare the two white teeth against pp. 13 and 77.

Four axle ends enter hollow red 32054 bushes. Two are the 3L axles at the centre supports (see the inset on p. 41). The other two are the short axle ends of the blue 43093 pins on pp. 6 and 70. The offline check tests the direction and nominal location of each end.

## Reproduce offline

From the parent `models` directory, use the [pinned library and renderer instructions](../BONUS.md). Edit [assemble.py](assemble.py) to change the placements, captions and viewpoints.

```sh
python -B bonus.py wack3m --render /path/to/library-folder
python -B bonus.py wack3m --render /path/to/library-folder --check
```

The check compares regenerated files byte for byte. It checks part resolution, rotation matrices, drawing credits and stage coverage. It cannot establish collision-free travel or successful assembly.
