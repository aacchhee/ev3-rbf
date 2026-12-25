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
- The pulley bottoms are about 6 units below the nominal tyre contact plane in the chassis coordinate system. Expect a slight nose-down tilt, about 1°. Let the caster trail. Test a full swivel and check that neither red bush rubs a pulley.
- The two grey hinge pins are coaxial. The bumper is shown swung 15° around that line. The exact trip angle, spring return and flex of the long panels need a physical test. Check both ends separately before driving. No physical assembly, program run or collision-free motion is certified.

## Rebuild

From this directory run `python -B assemble.py`. This writes both LDraw files and checks the three inventories. From the parent run `python -B classroom.py explor3r --render <library-folder>`, then `python -B explor3r/colour.py <library-folder>` for the colour manual, `colour.yml` and five alternative views. Run `python -B explor3r/colour.py --check` for the colour variant without rendering. Use `python -B classroom.py explor3r --check` to check the main guide. The folder contains the pinned LDraw ZIP.
