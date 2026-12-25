# Robot model library

Open the originals before the redraws. The tables below cover the original **17 static poses**. The [classroom model index](CLASSROOM.md) adds ten designs, with separate manuals for both MINDCUB3R editions. Open any `model.ldr` with an LDraw viewer and the official [parts library](https://library.ldraw.org/). Each file contains all placements for one robot. No other robot file is needed.

## New reconstructions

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
```

[export.py](export.py) exports the 11 digital poses from the verified archive. To regenerate the other six, run the generator linked in the table above from its model directory. Use Node 22.15+ for the Bunny and Python 3.11+ for the rest. For the tracked pair, the common and variant files are included. To reimport the original MPD, run `python -B tracked-base/convert.py "path/to/31313 - Mindstorms EV3 - Track3r.mpd"` first, then run both generators.

[render.py](render.py) validates the six placement sets, right-handed transforms, complete shared base and credited pictures. To rebuild the 49 review PNGs, run `python -B render.py --render path/to/library-folder`. That folder must contain the pinned `ldraw-library.zip` from [prepare.py](../../prepare.py). It receives two temporary JSON files. Node loads these to render each scene. Early assemblies appear separately until fitted. The script flags hidden parts for review. [manuals.py](manuals.py) refreshes both illustrated manuals. Review the generated changes before committing.

## Attribution

Keep each model's source notes and licence with it. EV3Lessons adaptations are [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). The adapted TRACK3R and shared chassis retain Philippe Hurbain's [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) credit. The [library terms](https://library.ldraw.org/documentation/licenses-and-legal/legal-information) apply separately to the parts. The files here refer to those parts by name.
