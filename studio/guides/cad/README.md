# Render the teaching drawings

[Read the original material first](../lessons/DRAWING-AUDIT.md). For Enterprise and Discovery the authors' PDFs establish the assembly sequence. The original LXF files constrain positions and rotations but contain only the completed robots. Each row of plates.json identifies the new Part refIDs. We chose those rows and the camera angles by hand. Steps are cumulative. A detail can select a subset, the newly added parts, or the whole assembly. The optional module range names steps that build a separate unit on the table. They show that unit alone, with earlier pieces pale and new ones outlined, and the step after them puts it on the robot. The views table stores eye vectors and optional up vectors in LDraw coordinates. The case-sensitive id in step-parts.json selects a part illustration and an optional quantity. Suffixes g, d, w and r select grey, dark grey, white and red.

The production site serves the rendered pictures. It never downloads a 3D library or renders geometry on the tablet. To reproduce them from the repository root with Node 22.15+ and Python 3.11+, put these trusted inputs in the ignored `build/` directory. [prepare.py](prepare.py) pins all four hashes. If an upstream library changes, review the changes before updating a pin.

- [discovery.lxf](https://ev3lessons.com/RobotDesigns/instructions/discovery.lxf)
- [enterprise.lxf](https://ev3lessons.com/RobotDesigns/instructions/enterprise.lxf)
- [LDraw official library](https://library.ldraw.org/library/updates/complete.zip) saved as `ldraw-library.zip`
- [ldraw.xml](http://slswww.free.fr/ldraw.xml) from Sylvain Sauvage, listed on the [LDraw mapping page](https://wiki.ldraw.org/wiki/LDraw.xml)

```sh
python studio/guides/cad/prepare.py
node studio/guides/cad/shapes.cjs
node studio/guides/cad/plates.cjs studio/guides/lessons/cad 1440
node studio/guides/cad/inventory.cjs
```

For a single assembly and its insets, add a final argument such as `"^discovery-8$"` to the plates command. The renderer checks that every active LXF reference is used once and that every step matches its parts list. Geometry processing uses the inverse part transform, a 25 LDU unit conversion and the LDraw axis convention. The two large motors, medium motor and touch sensor count as complete units including their moving components. The Discovery medium rotor follows the inclined cross axle. We use light casing colours for the EV3 assemblies. The simplified colours, hidden mating faces and small moulding details require visual review. No cables are inferred.

See the [licensing notes](../lessons/README.md) for credits. The extracted part geometry is kept out of the repository and released apps.

## Triple Torque and Flipper

Read the [designers’ originals and step index](../lessons/cad-steps/AUDIT.md) first. These two models have recorded build instructions. After preparing the pilot geometry, follow the [drive](drive/README.md) and [sumo](sumo/README.md) instructions to generate the drive and sumo geometry files. From the repository root run

```sh
python -B studio/guides/cad/order.py
node studio/guides/cad/loose.cjs
node studio/guides/cad/sequence.cjs triple-torque
node studio/guides/cad/sequence.cjs flipper-sumo
node studio/guides/cad/inventory.cjs
node studio/guides/cad/inventory.cjs --check
```

[order.py](order.py) reads the pinned files and records each step label as text so 19.10 remains distinct from 19.1. It records the camera direction and every part reference in [order.json](order.json). A nested unit grows on its own until its parent attaches exactly those parts. The program checks the top-level references against the source, including both parts of each motor. [loose.cjs](loose.cjs) counts each motor once in [trays.json](trays.json) and matches a drawing by part number and colour.

[sequence.cjs](sequence.cjs) renders a 1200-pixel long edge. It logs the visible pixel count for each new reference and flags small counts for inspection. A count of zero can mean that a part is hidden on the other side of a completed unit. Check the separate substeps and compare the original before changing the camera. [cameras.json](cameras.json) contains the alternate directions selected after review. To reproduce just 19.4, append the filter `"^19[.]4$"` to the Triple Torque command.

## Photograph details

The [DroidBot](../lessons/cad-drive/DROIDBOT-STEPS.md), [base](../lessons/cad-bases/AUDIT.md) and [animal](../lessons/cad-animals/AUDIT.md) inventories give original pages, local detail views, remaining uncertainty and reproduction instructions. [pages.json](pages.json) associates each view with the corresponding pages. Some details show a loose component before the guide's checkpoint. Preserve these source-page labels when moving a checkpoint.

## Catalogue pictures and preservation

After preparing all four model families, including the [NXT models](../lessons/cad-nxt/README.md), run `node studio/guides/cad/covers.cjs`. Eleven 720-pixel views use the finished geometry from a front or side angle. The Flipper cover leaves the separate handset out. The two pilot builds include their optional sensors. Inspect the [cover comparison list](../lessons/COVERS.md).

The remaining [15 card viewports](../card-pages.json) specify a page, source width and height, then left, top, width and height in source pixels. The reader frames the existing image using CSS. The full pages and attributions stay in the guides.

Use `python -B studio/guides/cad/archive.py` after preparing the models. Each unique input set gets its own local snapshot outside the build directory. Run with `--verify` to check the stored copies. Keep that archive private. For independent review the [cad/geometry branch](https://github.com/aacchhee/ev3-rbf/tree/cad/geometry/studio/guides/cad/geometry) stores generated geometry and placement records separately. The site ships static images. See the [rotation plan](../../../classroom/SIMULATION_PLAN.md#rotating-a-build).
