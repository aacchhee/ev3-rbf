# Color Sorter · LEGO Education 45544

[LEGO instructions](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltc07cd1e69ab4c867/5f8801f31e95ad78fa1e8bac/ev3-model-core-set-color-sorter.pdf?locale=en-us) · [Original picture](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltc07cd1e69ab4c867/5f8801f31e95ad78fa1e8bac/ev3-model-core-set-color-sorter.pdf?locale=en-us#page=1) · [Front alignment](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltc07cd1e69ab4c867/5f8801f31e95ad78fa1e8bac/ev3-model-core-set-color-sorter.pdf?locale=en-us#page=112) · [Completed build](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltc07cd1e69ab4c867/5f8801f31e95ad78fa1e8bac/ev3-model-core-set-color-sorter.pdf?locale=en-us#page=114)

[Build from loose parts](BUILD.md) · [Full view](overview.png) · [Front](front.png) · [Back](back.png) · [Side](side.png) · [LDraw file](model.ldr)

## Scope and sources

LEGO Education designed the conveyor with an inclined dispensing chute and eight loose samples. The 115-page PDF has SHA-256 `0bef095511d563dc9f509a58ab3a7c2cf931306ee043605d4cc4c926b911370b`. The 29 stages in this static reconstruction group the operations on pages 3–114. Each links to its original diagrams. The photographs and instructions remain with LEGO. No hardware or powered movement was tested.

[Kuramapicka1’s comparison model](https://bricksafe.com/files/Kuramapicka1/mindstormev3-education/45544%20core%20color%20sorter.lxf) is the Education variant named “45544 mind color sorter”, LXFML 5.0, LEGO Digital Designer 4.3 Extended, brick set 2670. SHA-256 `154476e23108bac742003d62162c68dda9506471d18460912b6bde5574029369`. The [author’s notes](https://www.eurobricks.com/forum/forums/topic/41226-key-topic-official-lego-sets-made-in-ldd/page/198/) describe omitted battery and stickers. No redistribution grant identified. Only metadata and component counts were compared. Neither geometry nor images from the LXF are inputs to this redraw.

The comparison inventory has 391 top-level bricks, including four cables. Both inventories have 50 tread links, four sprockets, one motor of each size and 16 coloured sample beams. The redraw uses the rechargeable EV3 assembly `95646c01` and omits cables. It counts four 5L axles using the callouts on pages 31, 70, 91 and 92, one more than the comparison file. Pin numbers also differ by LDraw variant.

## Inspect before building

- Pages 4–16. Verify how the 11-hole uprights and front black spacers brace the tilted EV3. Its screen faces the operator. Route the 25 cm lead from input 3 to the upward-facing colour sensor and the 35 cm lead from input 1 to the touch sensor at the far end.
- Pages 17–61. Check the four shafts and the order of the 24-tooth gear, sprocket and 16-tooth gear. The end frames use the same rail pattern. Only the driven end carries the knob gears, large motor, paired 36-tooth gears and touch switch. Check gear phasing, the switch pivot, motor support angles, lower ties and the passage for the 50 cm D lead.
- Pages 62–110. Pages 97–100 are drawn with an alternative outer mount for each red elbow to avoid putting the axle pin across the lower 5L shaft. Verify the mouth clearance and retainer depth against pages 102–104. The gate crank, thin links, lower posts, bracket holes and panel attachment depths are estimated. Verify concentricity and clearance at the discharge lip. The static incline uses three units of rise for four of run. The chute and its posts may require adjustment before the pins seat. Check the two triangular plates together on the upper bridge and one below.
- Pages 111–114. The seven starter links are part of the same 50-link conveyor as the 43 added at the end. The redraw shows their final positions even before installation. It uses a 30 LDU pitch, two 20-link straight runs and two five-link turns. The mathematical loop closes. Engagement, tension, moving clearances and the 35 cm lead from A to the medium motor remain unverified. Cables and optional decorations are omitted. Some small fasteners are hidden by surrounding parts in the stage pictures.

## Rebuild offline

From this folder run the following with Python 3.11+ and Node 22.15+ and a copy of the [official library](https://library.ldraw.org/library/updates/complete.zip) at `build/ldraw-library.zip` in the repository root.

```sh
python -B assemble.py
python -B assemble.py --render
```

[assemble.py](assemble.py) specifies placements and captions. [guide.py](guide.py) writes all 388 placements, the English manual, and [the chapter data](assemblies.yml) in English, Norwegian Bokmål, Russian and German. [The renderer](../plates.py) checks transforms, rejects identical placements, resolves parts and writes the 29 stage pictures and four review views. Keep the [LDraw terms and creator credits](https://library.ldraw.org/documentation/licenses-and-legal/legal-information) with the parts. The reader files are local to this model.
