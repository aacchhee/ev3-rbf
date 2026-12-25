# Color Sorter · LEGO Education 45544

[LEGO instructions](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltc07cd1e69ab4c867/5f8801f31e95ad78fa1e8bac/ev3-model-core-set-color-sorter.pdf?locale=en-us) · [Original picture](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltc07cd1e69ab4c867/5f8801f31e95ad78fa1e8bac/ev3-model-core-set-color-sorter.pdf?locale=en-us#page=1) · [Front alignment](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltc07cd1e69ab4c867/5f8801f31e95ad78fa1e8bac/ev3-model-core-set-color-sorter.pdf?locale=en-us#page=112) · [Completed build](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltc07cd1e69ab4c867/5f8801f31e95ad78fa1e8bac/ev3-model-core-set-color-sorter.pdf?locale=en-us#page=114)

[Build from loose parts](BUILD.md) · [Full view](overview.png) · [Front](front.png) · [Back](back.png) · [Side](side.png) · [LDraw file](model.ldr)

## Scope and sources

LEGO Education designed the conveyor with an inclined dispensing chute and eight loose samples. The 115-page PDF has SHA-256 `0bef095511d563dc9f509a58ab3a7c2cf931306ee043605d4cc4c926b911370b`. The 29 stages in this static reconstruction group the operations on pages 3–114. Each links to its original diagrams. The photographs and instructions remain with LEGO. No hardware or powered movement was tested.

[Kuramapicka1’s comparison model](https://bricksafe.com/files/Kuramapicka1/mindstormev3-education/45544%20core%20color%20sorter.lxf) is the Education variant named “45544 mind color sorter”, LXFML 5.0, LEGO Digital Designer 4.3 Extended, brick set 2670. SHA-256 `154476e23108bac742003d62162c68dda9506471d18460912b6bde5574029369`. The [author’s notes](https://www.eurobricks.com/forum/forums/topic/41226-key-topic-official-lego-sets-made-in-ldd/page/198/) describe omitted battery and stickers. No redistribution grant identified. Only metadata and component counts were compared. Neither geometry nor images from the LXF are inputs to this redraw.

The comparison inventory has 391 top-level bricks, including four cables. Both inventories have 50 tread links, four sprockets, one motor of each size and 16 coloured sample beams. The redraw uses the rechargeable EV3 assembly `95646c01` and omits cables. The resulting 387 parts agree in total. The comparison groups 23 axle pins together where the drawing distinguishes eight tan and 15 blue. Six grey pins and four long tan pins also have different IDs.

**The 5L axle on pages 91–92.** Page 91 shows one in the parts box. Its arrow fits the first side beam onto a short grey peg already present on the four-pin block from page 63. Page 92 shows the long shaft entering the motor bracket. Page 94 shows a round peg in the first hole of the second beam, and the exposed shafts are the 7L and 5L. Counting the 5L once across those two pages is consistent with the three 5L axles in the comparison, including those on pages 31 and 70. It also leaves the socket below each guide free for the blue axle pin shown on pages 97–100.

## Inspect before building

- Pages 4–16. Verify how the 11-hole uprights and front black spacers brace the tilted EV3. Its screen faces the operator. Route the 25 cm lead from input 3 to the upward-facing colour sensor and the 35 cm lead from input 1 to the touch sensor at the far end.
- Pages 17–61. Check the four shafts and the order of the 24-tooth gear, sprocket and 16-tooth gear. The end frames use the same rail pattern. Only the driven end carries the knob gears, large motor, paired 36-tooth gears and touch switch. Check gear phasing, the switch pivot, motor support angles, lower ties and the passage for the 50 cm D lead.
- Pages 62–90. The bent arms use the last round hole next to the axle hole. Five holes separate the rocker pivot from the long cross shaft. From there a two-hole span reaches the corner block. The four downward pins on the two corners now meet tread holes exactly four pitches apart. Check the side catches, stop depth and the loaded frame against the rails.
- Pages 91–110. The chute uses three units of rise for four of run. Both red elbows sit under the guides. The blue pin in each third hole points into the elbow. Four 3L axles cross the retainer left to right. Its blue pin points down the chute. The two upper triangles and single lower triangle match the lip in pages 102–104. The nominal distance between the rail faces is 62 LDU for a 58 LDU sample. This 4 LDU allowance applies to the straight rail section. Check the crank stroke, freedom of the sliding retainer, panel spacing and actual sample release at the narrower outlet.
- Pages 111–114. The seven starter links are part of the same 50-link conveyor as the 43 added at the end. The redraw shows their final positions even before installation. The exported hinges close at 30 LDU pitch with two 20-link straight runs and two five-link turns at 48.541 LDU pitch radius. Both intermediate sprockets lie on the same pitch tangents. Tooth loading, physical tension, moving clearance and the 35 cm lead from A to the medium motor remain unverified. Cables and optional decorations are omitted. Some small fasteners are hidden by surrounding parts in the stage pictures.

## Rebuild offline

From this folder run the following with Python 3.11+ and Node 22.15+ and a copy of the [official library](https://library.ldraw.org/library/updates/complete.zip) at `build/ldraw-library.zip` in the repository root.

```sh
python -B assemble.py
python -B check_fit.py
python -B assemble.py --render
```

[assemble.py](assemble.py) specifies placements and captions. [guide.py](guide.py) writes all 387 placements, the English manual, and [the chapter data](assemblies.yml) in English, Norwegian Bokmål, Russian and German. [The fit check](check_fit.py) reads the exported model and compares the actual hinge, shaft, bearing and pin positions with LDraw feature coordinates. [The renderer](../plates.py) checks transforms, rejects identical placements, resolves parts and writes the 29 stage pictures and four review views. Keep the [LDraw terms and creator credits](https://library.ldraw.org/documentation/licenses-and-legal/legal-information) with the parts. The reader files are local to this model.
