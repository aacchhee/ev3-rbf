# PLOTT3R · BANNER PRINT3R

[LEGO, 31313_X_BANNER PRINT3R.pdf](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_BANNER%20PRINT3R.pdf) · [Final views, p. 59](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_BANNER%20PRINT3R.pdf#page=59) · [Robotsquare collection](https://robotsquare.com/2013/08/01/lego-mindstorms-ev3-bonus-models/)

The 59-page PDF dated 23 October 2013 reads **BANNER PRINT3R** on its cover. The catalogue calls this printer **PLOTT3R**. Ralph Hempel designed and programmed it. The building instructions credit Ralph Hempel and Philippe “Philo” Hurbain. PDF SHA-256 `ff1936bbcb4c94532aa5067af1a5b2105202afba92131eb5abe5ac9dafc47177`.

## Page references and engineering limits

The first page is the design reference. [BUILD.md](BUILD.md) links one-based PDF page ranges. New parts appear in their installed position. The corresponding loose subassemblies can be seen in the original.

- Pages 2–21 show two parallel feed rollers, four identical wide rims with tyres, and both 36-tooth gears on the same side with the 12-tooth gear midway. The drawing places these gears 60 LDU apart, centre to centre, along the feed axis. The axle shoulders, bushes and joiner seating inside the wheel hubs are approximate. The short pin stops underneath need checking before loading the rollers.
- Pages 22–37 show the rails, two large motors, outriggers and rear brace. Pages 38–48 add the medium motor with its upright crank shaft and the hinged guide. Check the small bevel engagement and the clearance between the medium motor frame, the adjacent hub and the guide. The journal depths, foot height and crank phase are inferred.
- Pages 49–52 place the moving clamp across the red rails. A felt-tip marker fits point down through the centre. Paper travels along Z over the tyres, perpendicular to the X traverse. A marker and paper are external supplies, excluded from the CAD. The source does not specify their dimensions or supply a calibrated pen height. Keep paper clear of the side gears. The split-block seating, top jaw pivots, lever position and motion at either end of the stroke require a fit check. Some supports or pins may overlap or miss their intended holes.
- Pages 53–59 show the EV3 bracket and leads. The 50 cm lead goes to A on the medium motor, 25 cm to B on the nearer large motor and 35 cm to C on the farther one. Cable runs are omitted. Compare the clearances in the two final views before routing.
- Counting the callouts gives four red 11-hole beams (pp. 22, 26, 31, 36), nine black 9-hole beams (pp. 11, 24, 33, 37–38, 43, 45) and six ball pins (pp. 20, 39, 51). These exceed the comparison inventory below by one, one and two respectively. Check the actual parts available before starting. This is a reconstruction of the instructions, without a guarantee of set inventory compatibility.

## Rebuild offline

From the parent directory (`studio/guides/cad/geometry/models`), use Python 3.11+ and Node 22.15+. The library directory must contain the pinned `ldraw-library.zip` named in [prepare.py](../../../prepare.py).

```sh
python -B bonus.py plott3r --render /path/to/library-directory
python -B bonus.py plott3r --render /path/to/library-directory --check
```

[Generator](assemble.py) · [Manual](BUILD.md) · [Editable model](model.ldr) · [Part authors and terms](PARTS.md)

The model names LDraw parts without bundling them. These are independently placed parts, new captions and new renders. The linked LEGO instructions and their artwork remain with their respective owners. The illustrated manual lists counts by LDraw reference and colour. For a secondary count check see [John Holbrook’s set inventories](https://www.johnholbrook.us/LDD_sets.html), [31313.ldr](https://www.johnholbrook.us/LEGO/sets/31313.ldr), SHA-256 `b629218867058385c66eca9790324486e55ffaf0fb471e4f7ef7d8b93b9a7ea9`. The inventory supplies no assembly positions. Compare equivalent IDs 64290/32525, 64871/32278 and 32123a/32123b together. No hardware, clearance or physical build tests were performed.
