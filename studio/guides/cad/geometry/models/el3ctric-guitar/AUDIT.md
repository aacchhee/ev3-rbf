# EL3CTRIC GUITAR · Home 31313

Daniele Benedettelli’s [LEGO building guide](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_EL3CTRIC%20GUITAR.pdf) shows the playing pose on p. 1 and the loose display stand on pp. 44–50. See the [redrawn manual](BUILD.md) for linked pages and the [parts count](INVENTORY.md). Original art and design rights remain with their owners. The LDraw geometry and captions are an independent reconstruction.

## What to check

Lay the guitar screen up with the head to the left. The IR window looks down the neck at the sliding carriage. The source uses a sprung switch, a handled motor and a separate easel. Input 4 is IR, 1 is touch and D is optional in the software. Lead routes, return band and graphics are omitted from the static geometry. Add the red elastic at stage 6 and keep leads off the mobile lever and away from the viewing path.

The screen, neck and slider are shown in a playing pose beside the empty stand. The exact shoulder cross-pin rows, spring preload, upright motor bracket, bracing ribs and cosmetic panel anchors are proposed. Use a dry fit. Slide the carriage onto the neck before fitting the head and check a clear aperture along both outside rails. Move it gently from the tip toward the IR lens. The 3×1 opening has nominal 0.1-stud height clearance under a straight beam, so check projecting pins and the red joint first. The stand is independently posed. Confirm both cradle angles and support the guitar while checking the loaded centre of gravity.

Compare the [31313 inventory](https://www.brickowl.com/catalog/lego-mindstorms-ev3-set-31313/inventory) to the generated list. The study uses substitute fasteners and braces. Check available lengths against the schematic before sorting. No claim of exact or physical verification.

From the models folder run `python -B el3ctric-guitar/assemble.py` and `python -B classroom.py el3ctric-guitar --render PATH_TO_BUILD`. [Offline preparation](../CLASSROOM.md).
