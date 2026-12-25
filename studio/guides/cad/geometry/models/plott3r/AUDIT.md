# PLOTT3R · BANNER PRINT3R

[LEGO, 31313_X_BANNER PRINT3R.pdf](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_BANNER%20PRINT3R.pdf) · [Final views, p. 59](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_BANNER%20PRINT3R.pdf#page=59) · [Robotsquare collection](https://robotsquare.com/2013/08/01/lego-mindstorms-ev3-bonus-models/)

The 59-page PDF dated 23 October 2013 reads **BANNER PRINT3R** on its cover. The catalogue calls this printer **PLOTT3R**. Ralph Hempel designed and programmed it. The building instructions credit Ralph Hempel and Philippe “Philo” Hurbain. PDF SHA-256 `ff1936bbcb4c94532aa5067af1a5b2105202afba92131eb5abe5ac9dafc47177`.

## Page references and engineering limits

The first page is the design reference. [BUILD.md](BUILD.md) links one-based PDF page ranges. New parts appear in their installed position. The corresponding loose subassemblies can be seen in the original.

- Pages 2–21 show two parallel feed rollers, four identical wide rims with tyres, and both 36-tooth gears on the same side with the 12-tooth gear midway. The drawing places these gears 60 LDU apart, centre to centre, along the feed axis. The axle shoulders, bushes and joiner seating inside the wheel hubs are approximate. The short pin stops underneath need checking before loading the rollers.
- Pages 22–37 show the rails, two large motors, outriggers and rear brace. Pages 38–48 add the medium motor with its upright crank shaft and the hinged guide. Check the small bevel engagement and the clearance between the medium motor frame, the adjacent hub and the guide. The journal depths, foot height and crank phase are inferred.
- Pages 49–52 place the moving clamp across the red rails. A felt-tip marker fits point down through the centre. Paper travels along Z over the tyres, perpendicular to the X traverse. A marker and paper are external supplies, excluded from the CAD. The source does not specify their dimensions or supply a calibrated pen height. Keep paper clear of the side gears. The split-block seating, top jaw pivots, lever position and motion at either end of the stroke require a fit check. Some supports or pins may overlap or miss their intended holes.
- Pages 53–59 show the EV3 bracket and leads. The 50 cm lead goes to A on the medium motor, 25 cm to B on the nearer large motor and 35 cm to C on the farther one. Cable runs are omitted. Compare the clearances in the two final views before routing.

## Parts recount

The [LEGO 31313 inventory on page 47 of booklet 6124045](https://www.lego.com/cdn/product-assets/product.bi.core.pdf/6124045.pdf#page=47) lists the entire quantity of each of the following three elements needed for this build. Its SHA-256 is `a5477efbebbaf75bf9932358b3e6b1d9122100932dfc0b2bcf41a85fc5a1b6d8`. The secondary inventory linked below lists fewer ball pins and red 11-hole beams. The red 64290.dat in that file is an LDraw alias of 32525.dat.

| LDraw part and colour | Shape | LEGO element | Kit | Holbrook | PDF callouts | CAD |
|---|---|---|---:|---:|---:|---:|
| 40490 black (0) | Straight thick beam, 9 holes | 4645732 | 8 | 8 | 8 | 8 |
| 32525 red (4) | Straight thick beam, 11 holes | 4562805 | 4 | 3 | 4 | 4 |
| 6628 black (0) | Towball on a split friction pin | 4184169 | 6 | 4 | 6 | 6 |

| PDF page | Guide stage | New parts from these three families | Position in the drawing |
|---|---:|---|---|
| 11 | 5 | 1 × 40490 | Stepped support under the front frame with the shorter 5-hole beam |
| 20 | 7 | 4 × 6628 | Two pairs under the bed for the two long links |
| 22 | 8 | 1 × 32525 | First guide above the rollers |
| 24 | 9 | 1 × 40490 | Centre tie with four red fittings |
| 26 | 9 | 1 × 32525 | Second parallel guide |
| 31 | 11 | 1 × 32525 | Lower tie between the first pair of bent legs |
| 33 | 12 | 1 × 40490 | Rail above the second large motor |
| 36 | 13 | 1 × 32525 | Matching tie on the other stand |
| 37 | 14 | 2 × 40490 | Rear bridge above the motor sockets. The overlapping centre piece is 7L |
| 38 | 15 | 2 × 40490 | Insets 2 and 6, one outside each short 5L rail of the medium motor |
| 39 | 16 | 1 × 6628 | Inset 11, short arm of the crank |
| 43 | 17 | 1 × 40490 | Single crossbeam joining three upright pins by the medium motor |
| 51 | 20 | 1 × 6628 | Carriage end of the short crank link |

Compare [page 42](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_BANNER%20PRINT3R.pdf#page=42) with [page 43](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_BANNER%20PRINT3R.pdf#page=43). The new beam covers the three exposed black pins. Page 44 turns the model and shows two red pins being pushed home. [Page 45](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_BANNER%20PRINT3R.pdf#page=45) shows the result from behind. Neither page has a parts box. Counting a second beam here would duplicate the page 43 part. The model places one beam on the three pins introduced on pages 22, 38 and 39. Page 38 also calls for **ten** plain black 2780 friction pins in insets 1, 2, 4 and 5 (5 + 2 + 1 + 2). The red 2L axle on page 38 and both stopped axles on page 39 are separate pieces.

The table below counts every new rigid piece in the original parts boxes, including both rims and tyres. Each group between dots is one guide stage, with page counts added in order. The external pen on page 51 and the cables on pages 56–58 are excluded. Total **273**.

| Guide stages | PDF pages | Pieces per page | CAD per stage |
|---|---|---|---|
| 1–4 | 2–10 | 14 · 10+0 · 12+10+0 · 2+5+3 | 14 · 10 · 22 · 10 |
| 5–7 | 11–21 | 5+4+2 · 4+2+4+2 · 4+2+6+0 | 11 · 12 · 12 |
| 8–11 | 22–31 | 8+0 · 13+0+11+0 · 6+0+0 · 12 | 8 · 24 · 6 · 12 |
| 12–15 | 32–38 | 9+6+0+0 · 12 · 11 · 18 | 15 · 12 · 11 · 18 |
| 16–19 | 39–49 | 11+1+0+0 · 1+0+0 · 12+0+0 · 18 | 12 · 1 · 12 · 18 |
| 20–21 | 50–59 | 14+2+0 · 13+4+0+0+0+0+0 | 16 · 17 |

The count establishes agreement for the three element types above. The illustration still estimates hidden pin depths, the medium motor gear stack and the carriage pose. A count alone cannot verify clearance, motion or fit.

## Rebuild offline

From the parent directory (`studio/guides/cad/geometry/models`), use Python 3.11+ and Node 22.15+. The library directory must contain the pinned `ldraw-library.zip` named in [prepare.py](../../../prepare.py).

```sh
python -B bonus.py plott3r --render /path/to/library-directory
python -B bonus.py plott3r --render /path/to/library-directory --check
```

[Generator](assemble.py) · [Manual](BUILD.md) · [Editable model](model.ldr) · [Part authors and terms](PARTS.md)

The model names LDraw parts without bundling them. These are independently placed parts, new captions and new renders. The linked LEGO instructions and their artwork remain with their respective owners. The illustrated manual lists counts by LDraw reference and colour. For a secondary count check see [John Holbrook’s set inventories](https://www.johnholbrook.us/LDD_sets.html), [31313.ldr](https://www.johnholbrook.us/LEGO/sets/31313.ldr), SHA-256 `b629218867058385c66eca9790324486e55ffaf0fb471e4f7ef7d8b93b9a7ea9`. The inventory supplies no assembly positions. Compare equivalent IDs 64290/32525, 64871/32278 and 32123a/32123b together. No hardware, clearance or physical build tests were performed.
