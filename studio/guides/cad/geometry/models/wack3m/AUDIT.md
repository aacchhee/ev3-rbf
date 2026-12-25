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

One parts discrepancy remains. The red straight No. 2 connector appears in the callouts on pp. 15, 18, 38, 47, 54, 79 and 82. The model includes seven. [BrickLink’s inventory for 31313-1](https://v2.bricklink.com/en-us/catalog/set/31313-1/inventory) lists six of 32034. Check the part variant and stock before building. The LDraw bill counts the brick and lid as one.

The 3L axles on the two centre supports enter the bush ends of the red 32054 pins. See the inset on p. 41. A coarse check that treats a pin and its bush as three solid studs will report a shared cell at each of these two connections.

## Reproduce offline

From the parent `models` directory, use the [pinned library and renderer instructions](../BONUS.md). Edit [assemble.py](assemble.py) to change the placements, captions and viewpoints.

```sh
python -B bonus.py wack3m --render /path/to/library-folder
python -B bonus.py wack3m --render /path/to/library-folder --check
```

The check compares regenerated files byte for byte. It checks part resolution, rotation matrices, drawing credits and stage coverage. It cannot establish collision-free travel or successful assembly.
