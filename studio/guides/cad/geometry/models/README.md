# Robot model library

Open the originals before the redraws. This branch holds **37 robot designs and a separate controller** for review and editing. Open any `model.ldr` with an LDraw viewer and the official [parts library](https://library.ldraw.org/). Each file contains all placements for one robot. No other robot file is needed.

## Independent builds inspired by the EV3 Discovery Book

Start with any one manual. Each has a complete inventory, steps in English, Norwegian Bokmål, Russian and German, and a close-up at every step. In each drawing the newest pieces keep their colours. Pale parts are already in place. A detail may hide an outer piece to show what goes underneath.

| Manual | Steps | Parts | Extra EV3 leads | Assembly check | Editable model |
|---|---:|---:|---:|---|---|
| [Interleaved Walker](lava-r3x/BUILD.md) | 21 | [187](lava-r3x/parts.md) | 3 | [Crank phase and interleaved soles](lava-r3x/SOURCES.md) | [LDraw](lava-r3x/model.ldr) |
| [Pivot Carrier](snatch3r/BUILD.md) | 25 | [180](snatch3r/parts.md) | 5 | [Sensor mounting and 8T/40T mesh](snatch3r/SOURCES.md) | [LDraw](snatch3r/model.ldr) |
| [Twin Dial Console](sk3tchbot/BUILD.md) | 19 | [65](sk3tchbot/parts.md) | 5 | [Dial orientation and ports](sk3tchbot/SOURCES.md) | [LDraw](sk3tchbot/model.ldr) |
| [Split Drive Racer](formula-ev3/BUILD.md) | 17 | [102](formula-ev3/parts.md) | 3 | [Steering and wheel retention](formula-ev3/SOURCES.md) | [LDraw](formula-ev3/model.ldr) |

Allow six AA cells for each model and check the extra Technic parts before you start. A complete motor counts once, even where the CAD shows the hub separately to set the crank or gear angle. The drawings omit the cables. Route them as described in each manual.

The four mechanisms, construction steps and illustrations are independent designs inspired by [Laurens Valk’s projects](https://robotsquare.com/books/ev3discovery/). These static models have been checked digitally. Physical operation, including balance and grip on the walker, remains untested. The manuals do not include motor programs.

### Open a manual offline

Run the following commands in this folder with Python 3.11+ and Quarto. Choose a destination outside the checkout. You can also pass just one folder name. Each HTML file includes its pictures and a language switch for the inventory, steps and final checks.

```sh
python -B check_fieldguide.py lava-r3x snatch3r sk3tchbot formula-ev3
python -B fieldbook.py OUTPUT lava-r3x snatch3r sk3tchbot formula-ev3
```

To reproduce the drawings, edit the model’s `assemble.py` and run it with the directory containing the [pinned LDraw archive](../../prepare.py). Use Node 22.15 or newer. To compare all files without modifying the checkout, run the following with the same directory in place of `SCRATCH`.

```sh
python -B check_fieldguide.py --replay SCRATCH lava-r3x snatch3r sk3tchbot formula-ev3
```

## Independent builds inspired by FLLCasts

For a tablet, run `python -B fieldbook.py OUTPUT fll-282` here with Quarto installed.
Open `OUTPUT/fll-282.html` offline. Pick EN, NB, RU or DE and start at Parts.
Use the numbers to revisit a joint, or choose Views for the front, back and underside.
The [exporter](fieldbook.py) accepts any of the six folder names below, separately
or together. It checks each manual and embeds its drawings, parts and credits.
Use a destination outside this checkout.

Each manual starts with loose parts. Use the detail views before covering the pins. The source notes identify the public photos and explain which hidden connections are proposed. These are our own static designs and assembly sequences. Each source link identifies the inspiration. The part licences cover the LDraw assets. They do not grant rights to FLLCasts materials. See the [FLLCasts terms](https://www.fllcasts.com/terms_of_use). Check the fit, wiring and clearance before use. These static models have not been physically tested.

| Manual | Stages | Rigid placements | Views and fit checks | Editable model |
|---|---:|---:|---|---|
| [Twin Roller Drive](fll-263/BUILD.md) | 11 | 45 | [Rear rollers](fll-263/SOURCES.md) | [263](fll-263/model.ldr) |
| [Wide Track Caster](fll-265/BUILD.md) | 13 | 37 | [Caster height](fll-265/SOURCES.md) | [265](fll-265/model.ldr) |
| [Crossrail Cart](fll-282/BUILD.md) | 11 | 51 | [Ball retention](fll-282/SOURCES.md) | [282](fll-282/model.ldr) |
| [Low Deck Drive](fll-337/BUILD.md) | 10 | 36 | [Extra wheel pair](fll-337/SOURCES.md) | [337](fll-337/model.ldr) |
| [Twin Skid Tracker](fll-414/BUILD.md) | 15 | 52 | [Sensor height](fll-414/SOURCES.md) | [414](fll-414/model.ldr) |
| [Parallel Rail Shuttle](fll-1044/BUILD.md) | 20 | 133 | [Two removable rails](fll-1044/SOURCES.md) | [1044](fll-1044/model.ldr) |

The totals include one complete EV3 per build. Count the loose cables separately. The last model includes a 53-piece carriage and an 80-piece rail assembly. [Shared motor mounts](five_minute.py) expand into the individual manuals at generation time.

Run the following command here with Python 3.11+, Node 22.15+ and the [pinned LDraw archive](../../prepare.py) named `ldraw-library.zip` in a writable scratch directory. The checker generates new files in temporary folders and compares every drawing, caption and placement with the checked-in copy. Omit `--replay SCRATCH` for a quick structural check.

```sh
python -B check_fieldguide.py --replay SCRATCH fll-263 fll-265 fll-282 fll-337 fll-414 fll-1044
```

Each model has its own `assemble.py`, `parts.md`, `credits.json` and camera settings. To edit a build, change its generator, then run e.g. `python -B fll-414/assemble.py SCRATCH`. Keep the [LDraw](https://library.ldraw.org/) author and licence notices with the drawings. Original designs by FLLCasts.

## Illustrated EV3Lessons builds

Each manual starts from loose parts. The captions run in English, Norwegian Bokmål, Russian and German. The 128 stages link to original drawings or the digital source. Each drawing highlights the group being installed. Use the linked original for pin insertion, hidden connections and cable routing. The 139 drawings and 1,673 placements are static reconstructions for comparison. No physical build or motion test has been run.

| Manual | Stages | Placements | Evidence | Full view | Model | Source |
|---|---:|---:|---|---|---|---|
| [DroidBot Jr](droidbot-jr/BUILD.md) | 13 | 150 | [Originals and build notes](droidbot-jr/AUDIT.md) | [Picture](droidbot-jr/droidbot-jr-reference.png) | [LDraw](droidbot-jr/model.ldr) | [Generator](droidbot-jr/assemble.py) |
| [NXT Driving Base](nxt-driving-base/BUILD.md) | 9 | 73 | [Originals and build notes](nxt-driving-base/AUDIT.md) | [Picture](nxt-driving-base/nxt-driving-base-reference.png) | [LDraw](nxt-driving-base/model.ldr) | [Generator](nxt-driving-base/assemble.py) |
| [Simple SuGo Bot](simple-sugo/BUILD.md) | 10 | 97 | [Originals and build notes](simple-sugo/AUDIT.md) | [Picture](simple-sugo/simple-sugo-reference.png) | [LDraw](simple-sugo/model.ldr) | [Generator](simple-sugo/assemble.py) |
| [SamBot](sambot/BUILD.md) | 13 | 140 | [Originals and build notes](sambot/AUDIT.md) | [Picture](sambot/sambot-reference.png) | [LDraw](sambot/model.ldr) | [Generator](sambot/assemble.py) |
| [I'm Possible Too](im-possible-too/BUILD.md) | 16 | 231 | [Originals and build notes](im-possible-too/AUDIT.md) | [Picture](im-possible-too/im-possible-too-reference.png) | [LDraw](im-possible-too/model.ldr) | [Generator](im-possible-too/assemble.py) |
| [COR3](cor3/BUILD.md) | 11 | 174 | [Originals and build notes](cor3/AUDIT.md) | [Picture](cor3/cor3-reference.png) | [LDraw](cor3/model.ldr) | [Generator](cor3/assemble.py) |
| [HOMI3](homi3/BUILD.md) | 15 | 195 | [Originals and build notes](homi3/AUDIT.md) | [Picture](homi3/homi3-reference.png) | [LDraw](homi3/model.ldr) | [Generator](homi3/assemble.py) |
| [Quadcopter](quadcopter/BUILD.md) | 11 | 185 | [Originals and build notes](quadcopter/AUDIT.md) | [Picture](quadcopter/quadcopter-reference.png) | [LDraw](quadcopter/model.ldr) | [Generator](quadcopter/assemble.py) |
| [Quadcopter Controller](quadcopter/controller/BUILD.md) | 8 | 51 | [Originals and build notes](quadcopter/controller/AUDIT.md) | [Picture](quadcopter/controller/quadcopter-controller-reference.png) | [LDraw](quadcopter/controller/model.ldr) | [Generator](quadcopter/controller/assemble.py) |
| [Porter Robot](porter/BUILD.md) | 12 | 195 | [Originals and build notes](porter/AUDIT.md) | [Picture](porter/porter-reference.png) | [LDraw](porter/model.ldr) | [Generator](porter/assemble.py) |
| [Seesaw](seesaw/BUILD.md) | 10 | 182 | [Originals and build notes](seesaw/AUDIT.md) | [Picture](seesaw/seesaw-reference.png) | [LDraw](seesaw/model.ldr) | [Generator](seesaw/assemble.py) |

The Quadcopter and its controller use different assemblies. Count them as one catalogue robot. Keep the Quadcopter unpowered. DroidBot Jr includes the extra infrared assembly from the digital model as a separate final stage. COR3 shows the base machine without optional tools. Simple SuGo Bot needs [sugoeyes.dat](simple-sugo/sugoeyes.dat) beside its model for the approximate third-party sensor housing. These files store rigid placements. A motor shortcut may include a hub, and cables are generally omitted.

The [shared helpers](assembly.py) place matching NXT drive components on NXT Driving Base and NXT Rov3r. The 56 mm wheel assembly also appears on Simple SuGo with its own spacing. Each model contains the full set of placements.

## Earlier reconstructions

| Sources and uncertainties | Manual | Full view | Model | Generator |
|---|---|---|---|---|
| [Driving Bas3](driving-bas3/AUDIT.md) | [Build notes](driving-bas3/AUDIT.md) | [Picture](driving-bas3/driving-bas3-reference.png) | [LDraw](driving-bas3/model.ldr) | [Source](driving-bas3/assemble.py) |
| [NXT Rov3r](nxt-rov3r/AUDIT.md) | [Build notes](nxt-rov3r/AUDIT.md) | [Picture](nxt-rov3r/nxt-rov3r-reference.png) | [LDraw](nxt-rov3r/model.ldr) | [Source](nxt-rov3r/assemble.py) |
| [Roost3r](roost3r/AUDIT.md) | [Build notes](roost3r/AUDIT.md) | [Picture](roost3r/roost3r-reference.png) | [LDraw](roost3r/model.ldr) | [Source](roost3r/model.py) |
| [East3r Bunny](east3r-bunny/AUDIT.md) | [Build notes](east3r-bunny/AUDIT.md) | [Picture](east3r-bunny/east3r-bunny-reference.png) | [LDraw](east3r-bunny/model.ldr) | [Source](east3r-bunny/assemble.cjs) |
| [Wytch3](wytch3/AUDIT.md) | [38 illustrated stages](wytch3/BUILD.md) | [Picture](wytch3/wytch3-reference.png) | [LDraw](wytch3/model.ldr) | [Source](wytch3/assemble.py) |
| [TRACK3R with spinner](track3r/AUDIT.md) | [28 illustrated stages](track3r/BUILD.md) | [Picture](track3r/track3r-reference.png) | [LDraw](track3r/model.ldr) | [Source](track3r/assemble.py) |

The five Ahmad Sahar designs were reconstructed from photographs. TRACK3R uses a published LDraw model by Philippe Hurbain. These are review copies. The build notes are in English. The public reader still has the source photographs. Visual checks do not establish hidden joints, moving clearance or compatibility with a particular kit inventory. No physical tests have been run.

## Shared assemblies

A student opens one manual and starts with loose parts. When two robots use the same assembly, store its text, parts and views once. Include it at the right point with continuous numbers and local navigation. Identify the other design only after that section. Keep any different holes, wiring, mounting choices or attachments in the individual instructions. Reuse requires checking the actual assembly.

The [tracked chassis](tracked-base/chassis.ldr) supplies both guides through stage 23, including captions, placement data and 23 shared drawings. [Wytch3](wytch3/BUILD.md#23) continues with the broom and rider. [TRACK3R](track3r/BUILD.md#23) continues with side panels and the spinner. Each stage lists new references. Each belt counts once. These Markdown pages are generated review copies. Edit the common source, then regenerate both. The review drawings are kept off the website pending comparison with the source photographs.

## Models from the original digital designs

The [source index](../README.md#credits-and-licences) links the designers and their LXF files. Each export reproduces the [cover](../../../lessons/COVERS.md) exactly as placed in the archive, including any documented corrections, omitted accessories and unconnected cable plugs. See the individual file headers and [drawing audit](../../../lessons/DRAWING-AUDIT.md). These files preserve a pose. The archive also retains the separate instructional views.

| Robot | Full view | Model |
|---|---|---|
| Enterprise | [Picture](../../../lessons/cad-covers/enterprise.png) | [LDraw](enterprise/model.ldr) |
| Discovery | [Picture](../../../lessons/cad-covers/discovery.png) | [LDraw](discovery/model.ldr) |
| Endeavour | [Picture](../../../lessons/cad-covers/endeavour.png) | [LDraw](endeavour/model.ldr) |
| Compact Bot | [Picture](../../../lessons/cad-covers/compact-bot.png) | [LDraw](compact-bot/model.ldr) |
| DroidBot 2.0 | [Picture](../../../lessons/cad-covers/droidbot-2.png) | [LDraw](droidbot-2/model.ldr) |
| Triple Torque Battlebot | [Picture](../../../lessons/cad-covers/triple-torque.png) | [LDraw](triple-torque/model.ldr) |
| Flipper SumoBot | [Picture](../../../lessons/cad-covers/flipper-sumo.png) | [LDraw](flipper-sumo/model.ldr) |
| 4WD Sumo Bot | [Picture](../../../lessons/cad-covers/four-wheel-sumo.png) | [LDraw](four-wheel-sumo/model.ldr) |
| Cyberbot | [Picture](../../../lessons/cad-covers/cyberbot.png) | [LDraw](cyberbot/model.ldr) |
| NXTBot | [Picture](../../../lessons/cad-covers/nxtbot.png) | [LDraw](nxtbot/model.ldr) |
| NXT Camp Bot | [Picture](../../../lessons/cad-covers/nxt-camp-bot.png) | [LDraw](nxt-camp-bot/model.ldr) |

## Additional references

[The source survey](SOURCES.md) covers the ten core and home models, mission variants, NXT models, DroidBot Jr and two more Compact Bot configurations. Each entry distinguishes files examined from links checked for availability. No BrickSafe files are bundled.

## Reproduce and check

From this directory on the `cad/geometry` branch, run these checks with Python 3.11+. They work offline with the standard library.

```sh
python -B ../snapshot.py verify
python -B export.py --check
python -B render.py
python -B manuals.py --check
python -B guides.py
```

[guides.py](guides.py) checks the 11 newer manuals and their credited illustrations. Use `python -B guides.py --render path/to/library-folder --write` to regenerate all 139 images and manuals. Append one or more folder names to regenerate a subset. For example, use `python -B guides.py --render path/to/library-folder --write quadcopter quadcopter/controller`. Use Node 22.15+ with the [pinned LDraw archive](../../prepare.py) in that folder. Temporary mesh files are generated there. Each stage needs a page number, camera and four captions in `steps.json`. Only DroidBot Jr's optional LXF-only stage uses a null page.

[reproduce.py](reproduce.py) rebuilds the eleven assemblies and NXT Rov3r in a temporary folder, checks the placement and stage counts and follows every local source and illustration link in the new manuals. Use `python -B reproduce.py path/to/input-folder` with the pinned [DroidJR.lxf](https://ev3lessons.com/RobotDesigns/instructions/DroidJR.lxf) and [ldraw.xml](../../README.md) in that folder. See [the conversion notes](droidbot-jr/AUDIT.md) for details.

[export.py](export.py) exports the 11 digital poses from the verified archive. To regenerate the six earlier reconstructions, run the generator linked in the table above from its model directory. Use Node 22.15+ for the Bunny and Python 3.11+ for the rest. For the tracked pair, the common and variant files are included. To reimport the original MPD, run `python -B tracked-base/convert.py "path/to/31313 - Mindstorms EV3 - Track3r.mpd"` first, then run both generators.

[render.py](render.py) validates the six placement sets, right-handed transforms, complete shared base and credited pictures. To rebuild the 49 review PNGs, run `python -B render.py --render path/to/library-folder`. That folder must contain the pinned `ldraw-library.zip` from [prepare.py](../../prepare.py). It receives two temporary JSON files. Node loads these to render each scene. Early assemblies appear separately until fitted. The script flags hidden parts for review. [manuals.py](manuals.py) refreshes both illustrated manuals. Review the generated changes before committing.

## Attribution

Keep each model's source notes and licence with it. EV3Lessons adaptations are [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). The adapted TRACK3R and shared chassis retain Philippe Hurbain's [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) credit. The [library terms](https://library.ldraw.org/documentation/licenses-and-legal/legal-information) apply separately to the parts. The files here refer to those parts by name.
