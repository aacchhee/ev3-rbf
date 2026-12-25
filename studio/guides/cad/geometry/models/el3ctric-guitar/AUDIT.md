# EL3CTRIC GUITAR · Home 31313

Daniele Benedettelli’s [LEGO building guide](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_EL3CTRIC%20GUITAR.pdf) shows the playing pose on p. 1 and the loose display stand on pp. 44–50. See the [redrawn manual](BUILD.md) for linked pages and the [parts count](INVENTORY.md). Original art and design rights remain with their owners. The LDraw geometry and captions are an independent reconstruction.

## What to check

Lay the guitar screen up with the head to the left. The IR window looks down the neck at the sliding carriage. The source uses a sprung switch, a handled motor and a separate easel. Input 4 is IR, 1 is touch and D is optional in the software. Lead routes, return band and graphics are omitted from the static geometry. Add the red elastic at stage 6 and keep leads off the mobile lever and away from the viewing path.

## Mechanism checks

* **Plucking arm, pp. 11–14.** Two 7L uprights support the 5L pivot. Three red links straddle the uprights. The stopped 4L holds the wheel outboard of the button and the nearest red link bears over it. The band runs between the two ball pins. With the arm lifted the proposed vertical gap is 0.25 stud. The two-stud arm radius puts the pressing end within 0.08 stud of the button axis through 26 samples down to nominal contact. Test spring preload and actual switch travel by hand. The shorter original block stack is adapted here to keep the moving shaft free.
* **Handle D, pp. 15–19.** The motor uses the lower holes of the 5×7 support, two intervals apart. A 3L axle connects the output to the 4×4 bent beam. Two more 3L axles pass through matching sloped sockets in the red links and both bends. The two links are 2 studs between crosses, 1.2 across and 1.6 up before raising the whole handle 45° away from the bow. Turn the physical motor hub to match this illustrated position. The library rotor is fixed. Test a small arc before wiring and stop before any contact with the body, controls or leads.
* **Carriage, pp. 39–41.** The two ends use blue axle pins with the cross down. Each slider panel has two fasteners. The long head panels use two adjacent rows with opposing 2L and 3L pins spanning the five layers. Seat the slider before closing either end. The 3×1 passage has nominal 0.10-stud height allowance around the 0.90-stud beam. The coordinate check requires all three rail layers to be continuous over the working section. It tests 53 quarter-stud positions covering 13 studs of travel between the head and IR assembly. A protruding pin or cable can still catch. The IR signal requires a bench test.
* **Easel, pp. 44–50.** The matching 3×7 bends share the entire sloped section. Blue axle pins point in opposite directions into the two end crosses. The elbow spacing is 2 studs, with 1.2 horizontal offset and 1.6 rise. The 7L rear diagonal uses holes 1 and 6 across a 3–4–5 triangle. A shared 3L axle locks its lower end to the foot and frame. Keep hold of the instrument until both sides bear weight. The drawing shows a separate empty stand, with no loaded balance calculation.

The rebuild script checks the exported pivot, motor, lever, slider, head and stand axes. The attachment stack, risers below the covers and pin selections differ from the source where needed for this layout. The shoulder braces, outer bow joints, exact horn supports and band routing still require a dry fit.

Compare the [31313 inventory](https://www.brickowl.com/catalog/lego-mindstorms-ev3-set-31313/inventory) to the generated list. The study uses substitute fasteners and braces. Check available lengths against the schematic before sorting. No claim of exact or physical verification.

From the models folder run `python -B el3ctric-guitar/assemble.py` and `python -B classroom.py el3ctric-guitar --render PATH_TO_BUILD`. [Offline preparation](../CLASSROOM.md).
