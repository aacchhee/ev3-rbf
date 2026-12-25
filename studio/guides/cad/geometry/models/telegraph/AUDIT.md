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
* **Feed and lift** — pp. 35–38 and 46–52 guide the revised stagger of the four-pin blocks, the outward-facing hubs and the two crank couplers. Each upper roller swings on a four-pitch arm. With the arm 20.49° above horizontal, the two 54 LDU tyres have about 0.05 mm nominal clearance before paper or load. Both pairs of coupler pins now align with the crank and the long L-shaped support. The 3° lift calculation gives 3.76 mm of rise at the nominal pen jaw, assuming the carrier follows the shaft rigidly.
* **Carriage** — compare pp. 61–65 and 71–76. The short L sides are on the front, the long ones at the rear. Four-pin blocks bridge them. The pulley shaft passes through both cheeks. This version swings both idlers 20.36° around their third holes. The drive rings and lower tyres are tangent to the same rail at a nominal separation of 3.75 pitches between bearing heights. At 161 positions over ±4 pitches, both lower contact points and the footprint of the drive rings stay inside the end fittings. This is a section check. Test actual grip and whether the friction pins hold their angles under the pen load.
* **Shaft fit** — both pinions are indexed half a tooth (15°) against the 36s. Seat the motor rotors to match the shafts when assembling. The library represents the motors as static units. The feed pinion shaft and two upper roller shafts now seat their stop shoulders against the outer bearing faces. The inner face of each upper hub relies on the axle fit across the remaining half-pitch gap. The alternative 5L worm shaft enters the medium motor by one pitch, with a 3L stay carrying the free end.
* **Bench checks outstanding** — test axle insertion depth, free rotation and actual paper grip, then the elastic pen grip, drive traction, clearance to the bed and lift through a full stroke. The model does not simulate compliance, removal of a stopped shaft or collisions of every moving part. There has been no physical test.
* **Inventory** — 336 rigid references against 337 listed pieces. Set aside the 4L stop axle for the worm. This variant needs one extra 32073 axle, 32523 beam and 2780 pin. Two 43093 axle pins lack a confirmed cross bore in this layout and are left out. Use the single flexible red band around the ball pins as described at step 19. The CAD omits the stretched band, flexible leads, ink pen and paper. The standard AA EV3 housing (95646) follows the Home cover and battery feet on p. 66. The online list labels that unit 95646c01, which denotes a rechargeable assembly in the pinned library. Inline sleeves use 59443 and the decorated blades use 98568p02. Compare to 6538c and 98568pb02 in the list.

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

From this folder run `python -B assemble.py` and `python -B check.py`, then from its parent run `python -B classroom.py telegraph --render <library-folder>` and `python -B classroom.py telegraph --check`. The library folder contains the pinned ZIP.
