# BOBB3E · source and build checks

[LEGO, 31313_X_BOBB3E.pdf](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_BOBB3E.pdf) · [Finished assembly, p. 72](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_BOBB3E.pdf#page=72) · [Robotsquare collection](https://robotsquare.com/2013/08/01/lego-mindstorms-ev3-bonus-models/)

The 23 October 2013 PDF has 72 pages. Its cover credits Kenneth R. Madsen for the design, building and programming instructions. PDF SHA-256 `8342770709d5a5b17e7bee04adc6821bbfecb1b65b2b8de510fe888ca45131ff`. The catalogue shortens the designer's name to Kenneth Madsen.

## Reading the reconstruction

Use the one-based PDF pages shown at every stage in [BUILD.md](BUILD.md). The cover is page 1. Pages 2–21 build the paired drive and two track modules. Pages 22–40 join the rear supports, wires and EV3. Pages 41–63 assemble the geared bed, fairings and IR head. Pages 64–72 close the parallel links on the fork carriage. New parts are drawn in their installed positions, including subassemblies made separately in the source.

- The drawing shows raised, level tines as on the last page. The cover shows a lower pose. The 12- and 20-tooth pairs have parallel X axes on 40 LDU centres. Each belt uses 24 straight and 12 curved LDraw references for a single continuous moulded part. Count 72 references as two belts. Rim recess, axle stop depths and track tension need checking against pp. 6–9 and 15–18.
- Pages 34–37 show four 25 cm leads. Seen from the screen, C drives the left track and B the right. A runs to the medium lift motor and 4 to the IR sensor, completed on p. 60. The figure colours identify cable routes. The physical leads are black. Keep loops outside the linkage sweep.
- Pages 41–45 show the medium motor driving a tan bevel against a 36-tooth wheel. The transverse shaft drives the upper links, the lower links follow and four free tan pins support the vertical carriage. No chain appears in this edition. Neither endpoint angle nor a safe mechanical tilt limit is specified. Do not infer travel limits from the straight pose.
- The inclined bed pitch, engagement of the small bevel, concealed tower pin depths, lower tie-to-frame holes, red panel mounts, head angle and shell registrations are inferred. Some pin or panel positions may overlap or miss their seats. Recheck these against the corresponding page before using the file as a parts-fit plan. The model omits cable curves, stickers and the separate remote. The two small head panels use white in place of the inventory's colour 151. This file is a static CAD study.

## Rebuild offline

From the parent directory (`studio/guides/cad/geometry/models`), use Python 3.11+ and Node 22.15+. The library directory must contain the pinned `ldraw-library.zip` named in [prepare.py](../../../prepare.py).

```sh
python -B bonus.py bobb3e --render /path/to/library-directory
python -B bonus.py bobb3e --render /path/to/library-directory --check
```

[Generator](assemble.py) · [Manual](BUILD.md) · [Editable model](model.ldr) · [Part authors and terms](PARTS.md)

The model names LDraw parts without bundling them. These are independently placed parts, new captions and new renders. The linked LEGO instructions and their artwork remain with their respective owners. The illustrated manual lists counts by LDraw reference and colour. For a secondary count check see [John Holbrook’s set inventories](https://www.johnholbrook.us/LDD_sets.html), [31313.ldr](https://www.johnholbrook.us/LEGO/sets/31313.ldr), SHA-256 `b629218867058385c66eca9790324486e55ffaf0fb471e4f7ef7d8b93b9a7ea9`. The inventory supplies no assembly positions. Compare equivalent IDs 64290/32525, 64871/32278 and 32123a/32123b together. No hardware, clearance or physical build tests were performed.
