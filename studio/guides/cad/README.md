# Render the teaching drawings

[Read the original material first](../lessons/DRAWING-AUDIT.md). The authors' PDFs establish the assembly sequence. The original LXF files constrain positions and rotations but contain only the completed robots. Each row of plates.json identifies the new Part refIDs. We chose those rows and the camera angles by hand. Steps are cumulative. A detail can select a subset, the newly added parts, or the whole assembly. The views table stores eye vectors and optional up vectors in LDraw coordinates. The case-sensitive id in step-parts.json selects a part illustration and an optional quantity. Suffixes g, d, w and r select grey, dark grey, white and red.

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
