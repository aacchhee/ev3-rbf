# Brick Studio geometry archive

**[Open 37 robot models, a separate controller, build notes and pictures](models/README.md)** · [Additional design sources](models/SOURCES.md)

The source branch keeps the inputs for 315 teaching views. The website and apps use the rendered pictures. Recovering a scene needs no network, LDraw installation, conversion map or physical brick.

## Recover a model

From the repository root, use Python 3.11 or later with the standard `lzma` module. Pick a new destination directory. Extraction stops if it already exists.

```sh
python -B studio/guides/cad/geometry/snapshot.py verify
python -B studio/guides/cad/geometry/snapshot.py extract build/recovered
node studio/guides/cad/geometry/replay.cjs build/recovered cad-covers/droidbot-2.png
```

The optional third command uses Node 22.15+ and the [repository renderer](../renderer.cjs). It writes a PNG in the recovery directory and compares it with the checked-in picture. PNG compression can differ between Node versions. It never changes a gallery file.

Open `views.json` and select a key such as `cad-covers/enterprise.png`, `cad-steps/triple-torque-s19.10.png` or `cad-animals/roost3r-p85.png`. Each key gives a complete scene for that view. The 11 keys starting with `cad-covers/` contain whole robots. For the other five photographed designs, this frozen snapshot contains selected subassemblies. New whole-robot studies are stored separately in [models](models/README.md). A part tray or isolated joint does not establish an unseen mounting position.

* `rows` contains one entry per placed component. Each row gives a mesh ID, LDraw colour, optional three-coordinate origin, optional row-major 3 × 3 rotation and optional source reference number. Missing origins are zero and missing rotations are the identity. Multiply each local vertex by the rotation and add the origin. A stud pitch is 20 LDraw units and positive Y points down.
* `eye` and `up` define the orthographic view. `size` is the requested long edge, `ss` the samples per axis and `previous` the count of earlier components to dim.
* Look up the mesh ID followed by `.dat` in `geometry.json`. The 640 shared records use LDraw type 1 references, type 3 triangles and type 4 quads. Resolve references recursively after lowercasing filenames and replacing backslashes with slashes. The existing renderer handles transforms, colours and face edges.
* The seven original renderer mesh sets and their corresponding credit lists are recovered byte for byte. The early `nxt-geometry.json` is identical to `nxt-cad.json` and `nxt-credits.json` duplicates the same credit mapping in a different order. The archive also contains the recorded build order, cameras, trays, step inventories, page mappings and pilot plates.

## Source and verification

Run `python studio/guides/cad/geometry/check.py build/ldraw-library.zip` with
NumPy and the official LDraw library. The checker examines every `model.ldr`,
including module variants. It reports pins that miss a hole, crooked joints,
socket surrounds that share space, and part surfaces that enter a pin's core.
The overlap check covers material around the holes. Use the source instructions
to review other contacts and assembly order. An exception belongs in
`joint-exceptions.json` with the model path, finding, placement numbers and reason.

[geometry.json.xz](geometry.json.xz) uses lossless XZ compression. [manifest.json](manifest.json) gives SHA-256 digests for the compressed and uncompressed JSON, recovered files, licence texts and source models. Verification also checks references, pose dimensions and attribution. The checked-in [author index](AUTHORS.md) corresponds to the complete per-file attribution records in the extracted `notices.json`.

To rebuild on a production checkout, first prepare the original inputs per the [CAD guide](../README.md), [drive guide](../drive/README.md), [NXT guide](../../lessons/cad-nxt/README.md), [sumo guide](../sumo/README.md), [base details](../../lessons/cad-bases/AUDIT.md) and [animal details](../../lessons/cad-animals/AUDIT.md). Include the DroidBot preparation and the cover renders. Then run the following from the repository root.

```sh
python -B studio/guides/cad/geometry/snapshot.py build
```

[collect.cjs](collect.cjs) records the inputs the trusted local recipes pass to the renderer, including hand corrections, loose subassemblies and temporary placements. It checks the view set against the existing gallery. The packer compares each shape to the pinned library before deduplicating it. The pilots use composite motors, except for Discovery’s separately angled medium rotor. The DroidBot 2 cover includes the caster correction from [photos 106–110](../../lessons/cad-drive/DROIDBOT-STEPS.md). The Cyberbot module and Flipper handset remain in their assembly guides.

The archive preserves render-ready coordinates and orientations. The preparation stage uses [Sylvain Sauvage’s conversion map](http://slswww.free.fr/ldraw.xml). Its redistribution terms were unclear, so we omitted the XML, the general transform table and the intermediate LDD-to-LDraw mapping rows. No raw ZIP, LXF, PDF or unrelated parts library is included. To change the upstream conversion itself, obtain the original inputs separately. The final placements are available without them.

## Credits and licences

Keep these notices and the part credits with redistributed data.

**Part shapes.** The [LDraw.org official library](https://library.ldraw.org/library/updates/complete.zip) is the source of the selected shapes. [AUTHORS.md](AUTHORS.md) names each creator. The per-file title, archive path, original hash, `Author`, `!LICENSE` and `!HISTORY` lines are stored in `notices.json`. Brick Studio selected and converted the geometry to indexed JSON, discarding edge and comment records from the drawing data. [LDraw’s legal notes](https://library.ldraw.org/documentation/licenses-and-legal/legal-information) cover converted geometry.

610 files specify [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). For the other 30, [CAreadme.txt](CAreadme.txt) assigns modifications before 5 March 2023 to [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) and later modifications to CC BY 4.0. Both original licence texts are included in [CAlicense.txt](CAlicense.txt) and [CAlicense4.txt](CAlicense4.txt).

**Robot designs and instructions.** The model layouts, step selections and instructional poses are Brick Studio adaptations of the original [EV3Lessons designs](https://ev3lessons.com/en/RobotDesigns.html), © 2020 EV3Lessons.com, under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Changes include coordinate conversion, substitutions of matching parts, isolated and exploded views, colour choices and assembly corrections. The links below identify the originals. The project’s software licence is separate.

| Designer | Original models and manuals |
|---|---|
| Sanjay Seshan and Arvind Seshan | [Enterprise](https://ev3lessons.com/RobotDesigns/instructions/enterprise.lxf), [Discovery](https://ev3lessons.com/RobotDesigns/instructions/discovery.lxf), [Endeavour](https://ev3lessons.com/RobotDesigns/instructions/Endeavour.lxf), [Cyberbot](https://ev3lessons.com/RobotDesigns/instructions/cyberbot.lxf), [DroidBot 2](https://ev3lessons.com/RobotDesigns/instructions/droidbot2.lxf) with [XCode Monks’ photographs](https://ev3lessons.com/RobotDesigns/instructions/droidbot2instructions.pdf) |
| Brian Wheeler, Hoosier Girlz | [Compact Bot](https://ev3lessons.com/RobotDesigns/instructions/compact-bot_ball-caster.lxf) |
| David Luders | [Triple Torque Battlebot](https://ev3lessons.com/RobotDesigns/instructions/TripleTorqueBattlebot.lxf), [Flipper SumoBot](https://ev3lessons.com/RobotDesigns/instructions/Flipper.lxf) |
| Sam Last | [4WD Sumo Bot](https://ev3lessons.com/RobotDesigns/instructions/4WheelDriveSumoBot.lxf), [NXT Camp Bot](https://ev3lessons.com/RobotDesigns/instructions/campbotNXT.lxf) |
| Tim, Team Cassapeia | [NXTBot](https://ev3lessons.com/RobotDesigns/instructions/NXTBot.lxf) |
| Ahmad Sahar, Tomafuwi Productions | [Driving Bas3](https://ev3lessons.com/RobotDesigns/instructions/DrivingBas3.pdf), [NXT Rov3r](https://ev3lessons.com/RobotDesigns/instructions/NXTRov3r.pdf), [Wytch3](https://ev3lessons.com/RobotDesigns/instructions/wytch3.pdf), [East3r Bunny](https://ev3lessons.com/RobotDesigns/instructions/EAST3RBUNNY.pdf), [Roost3r](https://ev3lessons.com/RobotDesigns/instructions/ROOST3R.pdf) |

LDraw™ is a trademark of the Estate of James Jessiman. LEGO® is a registered trademark of the LEGO Group. No endorsement is implied.
