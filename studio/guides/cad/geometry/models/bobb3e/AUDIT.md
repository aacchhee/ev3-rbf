# BOBB3E · source and build checks

[LEGO, 31313_X_BOBB3E.pdf](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_BOBB3E.pdf) · [Finished assembly, p. 72](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_BOBB3E.pdf#page=72) · [Robotsquare collection](https://robotsquare.com/2013/08/01/lego-mindstorms-ev3-bonus-models/)

The 23 October 2013 PDF has 72 pages. Its cover credits Kenneth R. Madsen for the design, building and programming instructions. PDF SHA-256 `8342770709d5a5b17e7bee04adc6821bbfecb1b65b2b8de510fe888ca45131ff`. The catalogue shortens the designer's name to Kenneth Madsen.

## Reading the reconstruction

Use the one-based PDF pages shown at every stage in [BUILD.md](BUILD.md). The cover is page 1. Pages 2–21 build the paired drive and two track modules. Pages 22–40 join the rear supports, wires and EV3. Pages 41–63 assemble the geared bed, fairings and IR head. Pages 64–72 close the parallel links on the fork carriage. New parts are drawn in their installed positions, including subassemblies made separately in the source.

- The drawing shows raised, level tines as on the last page. The cover shows a lower pose. The 12- and 20-tooth pairs have parallel X axes on 40 LDU centres. Each belt uses 24 straight and 12 curved LDraw references for a single continuous moulded part. Count 72 references as two belts. Rim recess, axle stop depths and track tension need checking against pp. 6–9 and 15–18.
- Pages 34–37 show four 25 cm leads. Seen from the screen, C drives the left track and B the right. A runs to the medium lift motor and 4 to the IR sensor, completed on p. 60. The figure colours identify cable routes. The physical leads are black. Keep loops outside the linkage sweep.
- Pages 41–45 show the medium motor driving a tan bevel against a 36-tooth wheel. The transverse shaft drives the upper links, the lower links follow and four free tan pins support the vertical carriage. No chain appears in this edition. Neither endpoint angle nor a safe mechanical tilt limit is specified. Do not infer travel limits from the straight pose.
- The bed slope follows the two mounting points below. Engagement of the small bevel, concealed pin depths, lower tie-to-frame holes, red panel mounts, head angle and shell registrations remain estimates. Some pin or panel positions may overlap or miss their seats. Recheck these against the corresponding page before using the file as a parts-fit plan. The model omits cable curves, stickers and the separate remote. The two small head panels use white in place of the inventory's colour 151. This file is a static CAD study.

## Lift pivot

Use the tower close-ups on [pages 22–24](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_BOBB3E.pdf#page=22) and [28–30](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_BOBB3E.pdf#page=28) to identify the support layers. The vertical black 5L beam has its grey pin pointing outwards. The other 5L beam runs towards the rear inside the tower. The 2×4 elbow sits between these layers. The [front view on page 60](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_BOBB3E.pdf#page=60) shows where the grey extensions enter the red axle joiners. The 7L shaft and the two long blue pins on each tower are all needed.

Count the holes of the **outer vertical 5L beam** downwards. Its centre is 100 LDraw units from the machine centreline on either side. The table uses the final raised pose, where positive Y points down and positive Z points towards the forks. All five holes lie at Z = −220. One stud pitch is 20 LDraw units.

| Hole | Y | Part and location | Stage |
| --- | ---: | --- | --- |
| 1 | −220 | Leave open until the grey 3L axle (4519) slides into the red joiner from outside. | 22 |
| 2 | −200 | Upper blue 3L pin (6558) through the elbow and the horizontal 5L beam. | 13 and 15 |
| 3 | −180 | Grey free pin (3673) projecting out to the lower lever. | 13 and 15 |
| 4 | −160 | Lower blue 3L pin (6558) through the elbow and the inner 3×5 angle. | 13 and 15 |
| 5 | −140 | Outer hole stays open. The short blue axle pin belongs to the two inner layers. | 13 and 15 |

On [pages 41–42](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_BOBB3E.pdf#page=41), slide the 7L axle (44294) through the long frame, sleeve and 36-tooth gear. Its nominal ends are at X = ±70, the centres of the two red 59443 joiners. Each 3L extension is centred at X = ±100. It enters one joiner, passes through the top bearing and drives the bent lever at X = ±120. The grey pin two pitches below it carries the short straight lever. The paired 13L links start three pitches forward of these pivot centres. The lower 5L lever overlaps the first two holes and the upper bent lever overlaps the first four holes. Pin the first and last of those holes in each pair of beams. The carriage pivots are fifteen pitches ahead of the tower pivots at Z = +80. Compare [pages 64–65](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_BOBB3E.pdf#page=64) and [70–72](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_BOBB3E.pdf#page=70) before closing the fork linkage.

The front mounting pins on [pages 60–61](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_BOBB3E.pdf#page=60) are at Y = −100, Z = −60. From the lift axis the mount is six pitches lower and eight forward, ten along the bed. The generator derives a downward slope of about 36.87° from these two attachments. These coordinates are reconstructed from the diagrams. LEGO does not print dimensions for this pose.

Run `python -B verify_bonus.py` in the parent directory to check the shaft, joiners, bearing holes, outer levers, front T supports and carriage pins against the saved LDraw steps. The four coaxial seats reported for BOBB3E belong to the axle tips inside hollow red bushes on page 12. No blue pin shares the lift shaft axis. The 27 stages retain their original part counts by design and colour, with 406 references in total. The checks test selected centres and directions. They cannot establish full clearance or motion under load.

## Rebuild offline

From the parent directory (`studio/guides/cad/geometry/models`), use Python 3.11+ and Node 22.15+. The library directory must contain the pinned `ldraw-library.zip` named in [prepare.py](../../../prepare.py).

```sh
python -B bonus.py bobb3e --render /path/to/library-directory
python -B bonus.py bobb3e --render /path/to/library-directory --check
```

[Generator](assemble.py) · [Manual](BUILD.md) · [Editable model](model.ldr) · [Part authors and terms](PARTS.md)

The model names LDraw parts without bundling them. These are independently placed parts, new captions and new renders. The linked LEGO instructions and their artwork remain with their respective owners. The illustrated manual lists counts by LDraw reference and colour. For a secondary count check see [John Holbrook’s set inventories](https://www.johnholbrook.us/LDD_sets.html), [31313.ldr](https://www.johnholbrook.us/LEGO/sets/31313.ldr), SHA-256 `b629218867058385c66eca9790324486e55ffaf0fb471e4f7ef7d8b93b9a7ea9`. The inventory supplies no assembly positions. Compare equivalent IDs 64290/32525, 64871/32278 and 32123a/32123b together. No hardware, clearance or physical build tests were performed.
