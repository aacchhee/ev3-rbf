# Telegraph and Printer · JK Brickworks 1701

[Build from loose parts](BUILD.md) · [Editable model](model.ldr) · [Inventory](INVENTORY.md) · [Reproduction](../CLASSROOM.md)

Jason Allemann designed this [EV3 Home 31313 plotter](https://jkbrickworks.com/telegraph-machine-and-printer/). Compare the [original demonstration](https://www.youtube.com/watch?v=dIgSKPzLC9g), [setup demonstration](https://www.youtube.com/watch?v=9Ichozq0f6s), [construction drawings](https://bricksafe.com/files/JKBrickworks/instructions/1701printer.pdf) and [parts list](https://jkbrickworks.com/lego/customs/1701/1701printerparts.htm). The page references in the manual refer to the numbered sheets in that PDF. Its cover and p. 77 show the whole assembly, pp. 75–76 show other angles and p. 78 shows the inventory.

These original engineering sketches, captions and proposed assembly order are an independent study. Copyright in the design, instructions and video remains with Jason Allemann. The source guide specifies personal use and restricts redistribution and modification. Use the links to consult it. No source page, video, project or third-party CAD asset is included. [LDraw parts terms](https://library.ldraw.org/documentation/licenses-and-legal/legal-information) apply separately.

## Original video checkpoints

* **Steps 22–24** — [00:07](https://www.youtube.com/watch?v=dIgSKPzLC9g&t=7s) shows a disc key on a black arm with a separate EV3 and a brown base. The [01:43 wide view](https://www.youtube.com/watch?v=dIgSKPzLC9g&t=103s) shows the second unit to the left of the receiver. These steps build the receiver and its own key per 1701. The remote sender, brown plinth and alphabet card are separate demonstration equipment.
* **Steps 1–10, 12, 19 and 22–24** — [00:51](https://www.youtube.com/watch?v=dIgSKPzLC9g&t=51s) shows the left-hand controller screen up, leads in 1 and 4, disc key, red rail, paired black feed wheels, sheet under the wheels and a vertical pen. A red spot falls on the paper.
* **Steps 14–21 and 24** — [02:17](https://www.youtube.com/watch?v=dIgSKPzLC9g&t=137s) shows the pen nearer the grey pulley on the right with marks on the page. Use this view to check lateral travel. Motor letters come from the written instructions.

## Fit and evidence

* **Observed** — separate cabled key, colour sensor below the paper, two pairs of feed tyres, two 12/36 drives, pulley carriage, a worm lift and an elastic pen clip. The two drive pairs each have 60 LDU between centres. The 24-tooth gear is 40 LDU above the worm. Leave room to slide it out of mesh. A sideways gear adjustment frees the carriage for the initial height check.
* **Proposed** — the upper roller pivots four pitches from the hinge. The unloaded drawing allows 108 LDU vertically between tyre centres, plus the small fore-aft offset from the pivot arc. Check that both sides take up a sheet equally and that the free wheels turn. The stopped axles, z-order of the bearing cheeks and depth of the three couplings need comparison with real hubs.
* **Unresolved** — this is a complete provisional pose. The pen clip, rail bearings, motor lug pins, stacked cross blocks, bed extensions, lift cranks and joints between the side frames and carriage are inferred. Mesh proximity and hole-centre checks do not prove that the pins can all seat or that the carriage clears the rollers throughout a stroke. Dry-fit these assemblies before closing the sides. Use the original close-ups on pp. 35–38, 46–52, 61–65 and 71–76 if they bind. There has been no physical test.
* **Inventory** — 336 rigid references against 337 listed pieces. Use the single flexible red band around the ball pins as described at step 19. The CAD omits the stretched band, flexible leads, ink pen and paper. The standard AA EV3 housing (95646) follows the Home cover and battery feet on p. 66. The online list labels that unit 95646c01, which denotes a rechargeable assembly in the pinned library. Inline sleeves use 59443 and the decorated blades use 98568p02. Compare to 6538c and 98568pb02 in the list.

## Connections and preparation

For the **original** mechanism use five leads, keeping loops away from the nip, gear train and carriage. The numbered ports face the operator. Give the pen clip clearance to move across the page. The standard consumables are a gel pen and half a US Letter sheet. Check the lowest and highest pen positions by hand without power.

Function | Creator wiring | Catalogue profile
---|---|---
Lateral travel | A · large | A · medium
Paper feed | B · large | B · large
Pen lift | C · medium | C · large
Key | 1 · touch | 1 · touch
Sheet detection | 4 · colour | absent

The existing profile is a separate software configuration. Its motor and sensor set differs from this construction. No profile, program or hardware settings are changed.

From this folder run `python -B assemble.py`, then from its parent run `python -B classroom.py telegraph --render <library-folder>` and `python -B classroom.py telegraph --check`. The library folder contains the pinned ZIP.
