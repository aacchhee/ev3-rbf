# MR-B3AM · source and build checks

[LEGO, 31313_X_MR B3AM.pdf](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_MR%20B3AM.pdf) · [Finished assembly, p. 88](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_MR%20B3AM.pdf#page=88) · [Robotsquare collection](https://robotsquare.com/2013/08/01/lego-mindstorms-ev3-bonus-models/)

The 23 October 2013 PDF contains 88 pages and credits Kenneth R. Madsen for the design, building and programming instructions. PDF SHA-256 `96b8605bc308282daceecce0db12d263f09e4f75ef6502948e529fef7476d041`.

## Reading the reconstruction

Page 1 shows a loose red test beam in the entry slot. Pages 2–88 describe the measuring station. The CAD follows the empty pose on p. 88. Every stage in [BUILD.md](BUILD.md) links to its one-based source pages. Some steps isolate the new subassembly for a closer view.

- Pages 2–19 show the two frame walls and four driven tyres. Each 36-tooth wheel sits outside the red upright. The shaft centres are 120 LDU apart in both directions with a 12-tooth gear between each horizontal pair. Check the recesses at the wheel centres and the stop ends against pp. 8–10 before seating both walls.
- Pages 20–44 show the lowered tray and the colour sensor looking into the channel between the tyres. The 39° tray pitch is inferred from the illustration. Check the white halves, ball support, base pins, split blocks and sensor position on the actual assembly. The linked pages show the facing of the sensor under its upper bracket.
- Pages 45–65 show the medium motor above the tyres, bevel drive, vertical shaft and four knob wheels. The two pinions each drive a pair of large gears. The drawing places the teeth and knobs at nominal angles. It does not establish working mesh or the correct engagement phase. Check the vertical shaft couplings and hidden pin depths before closing the white guards.
- Pages 66–85 show the two angled side supports and the offset EV3 stand. The screen leans back by about 37° from vertical. The exact rise, support holes, clearance of the side panels, gear guard and lower braces are estimates. Some pieces may overlap or miss their intended holes. Use the original close-ups to resolve joint positions before loading the mechanism.
- [Page 86](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_MR%20B3AM.pdf#page=86) shows two 25 cm leads behind the EV3. The green route connects the medium motor to output A and the blue route connects the colour sensor to input 3. Pages 87–88 add four pins and the white display trim. The 343 rigid part references exclude cables, stickers and the test beam. Part counts agree with the illustrated additions by stage, and fit the comparison inventory below when `32198` and its successor `32198a` count as the same bevel gear.


## Rebuild offline

From the parent directory (`studio/guides/cad/geometry/models`), use Python 3.11+ and Node 22.15+. The library directory must contain the pinned `ldraw-library.zip` named in [prepare.py](../../../prepare.py).

```sh
python -B bonus.py mr-b3am --render /path/to/library-directory
python -B bonus.py mr-b3am --render /path/to/library-directory --check
```

[Generator](assemble.py) · [Manual](BUILD.md) · [Editable model](model.ldr) · [Part authors and terms](PARTS.md)

The model names LDraw parts without bundling them. These are independently placed parts, new captions and new renders. The linked LEGO instructions and their artwork remain with their respective owners. The illustrated manual lists counts by LDraw reference and colour. For a secondary count check see [John Holbrook’s set inventories](https://www.johnholbrook.us/LDD_sets.html), [31313.ldr](https://www.johnholbrook.us/LEGO/sets/31313.ldr), SHA-256 `b629218867058385c66eca9790324486e55ffaf0fb471e4f7ef7d8b93b9a7ea9`. The inventory supplies no assembly positions. Compare equivalent IDs 64290/32525, 64871/32278 and 32123a/32123b together. No hardware, clearance or physical build tests were performed.
