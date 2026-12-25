# EXPLOR3R · Laurens Valk

[Build](BUILD.md) · [Touch version](model.ldr) · [Colour option](COLOUR.md) · [Inventory](INVENTORY.md) · [Reproduction](../CLASSROOM.md)

Design by [Laurens Valk](https://robotsquare.com/2015/10/06/explor3r-building-instructions/), *The LEGO MINDSTORMS EV3 Discovery Book*. See his published [base parts list](https://robotsquare.com/wp-content/uploads/2015/10/LEGOMINDSTORMSEV3DiscoveryBook-EXPLOR3R-BOM.jpg) and the individual page links in the guide. These are independently written instructions and static LDraw drawings. The original text and illustrations remain with their rights holders. [LDraw part terms](https://library.ldraw.org/documentation/licenses-and-legal/legal-information) apply separately.

## Which build

- Steps 1–13 follow the base on pp. 11–19. The illustrated inventory accounts for all **73 rigid pieces** here. Set aside two 25 cm leads for motors B and C and a 35 cm lead for infrared input 4.
- Steps 14–21 follow the bumper on pp. 63–65. Add **27 pieces** and a 25 cm lead for input 1. Both `explor3r` and `explor3r-remote` use this 100-piece build. The [base profile and remote profile](../../../../../../models.py) use the same B/C motors, touch on 1 and IR on 4. The [remote example](../../../../../../examples/robots.py) reads both sensors. Supply the hand-held IR beacon separately and keep the black window clear. Its sensor, notches and fairings are shown without optional stickers.
- [Page 76](COLOUR.md) starts after step 13 and uses **six pieces** and a 25 cm lead for input 3. The IR mast stays on. This option has 79 rigid pieces. It replaces the touch assembly, so check the program's expected sensor before use.
- Cables are described at the joining steps and excluded from CAD counts. Check that both drive leads can be unplugged and the display, battery lid fasteners and buttons are clear before running the robot.

## Fit notes

The published pictures establish the frame, pin counts, wheel stack, caster, mast, controls and port assignments. Hidden insertion depths, mould revisions and moving poses are reconstructed. The widths and offsets below are checks on these placements in LDraw units, with 20 per Technic hole spacing.

- Axle holes are five pitches behind the foremost red pins. The sloping side support rises 16 and advances 12 per hole. The two side pins on each arm land 40 apart on the EV3. The back of the mast steps away from the T fitting so its red pin heads clear the bend.
- The half-bush, rim hub and red retainer occupy 10 + 20 + 20 units on each drive shaft. The stop shoulders sit flush inside the rails and the turning tyres have 3 units of nominal axial clearance from the drive cases near the hubs.
- The caster fork turns on the round centre of connector #2. The stop is 1 unit below it and each red bush has 1 unit to its fork cheek. This leaves 19 units of nominal roller shaft per round bearing. The pulley tops pass 10 units below the lower tie and the swept roller radius stays below 91 units. The pulley bottoms are about 6 units below the nominal tyre contact plane. Expect a slight nose-down tilt, about 1° trailing. Allowing 1 additional unit of drop and the most forward caster position still gives the colour lens over 16.6 units (6.6 mm) of nominal floor clearance. Swivel fully and check for rubbing before use.
- Both grey hinge pins share a line 100 units above the shaft plane. The drawn 16° bumper pose leaves 0.73 units between the moving 3L beam and the top lip of the red button. Closing the angle makes geometric contact at 14.8–14.9°. Reaching 10° would require about 3.10 units (1.24 mm) of button travel. The script samples this sector every 0.1° against the fixed upright and case. These angles are construction checks. Do not force the arm to either limit. Test both tips separately for switching and return. Button travel, electrical threshold, frame flex and real wheel clearances still need physical checks. No physical assembly or program run was performed.

## Rebuild

From this directory run `python -B assemble.py`. This writes both LDraw files and checks the three inventories. Run `python -B check_fit.py` to check both emitted LDraw files and the mechanism dimensions above without network access. From the parent run `python -B classroom.py explor3r --render <library-folder>`, then `python -B explor3r/colour.py <library-folder>` for the colour manual, `colour.yml` and five alternative views. Run `python -B explor3r/colour.py --check` for the colour variant without rendering. Use `python -B classroom.py explor3r --check` to check the main guide. The folder contains the pinned LDraw ZIP.
