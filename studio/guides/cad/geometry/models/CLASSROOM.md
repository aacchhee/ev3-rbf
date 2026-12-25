# Classroom models • static review copies

Open a model's **BUILD.md** beside its original and read **AUDIT.md** before building. Every model.ldr is a flat, editable list of placements. **INVENTORY.md** identifies the part numbers and numeric LDraw colours in each manual. Counts refer to CAD instances. Cables and consumables can be specified separately. These are independent reconstructions. Mechanical operation and fit still need physical review.

## Illustrated manuals

The ten designs below have eleven manuals. MINDCUB3R has a separate build for each kit. Several mechanisms use proposed links or extra stock. See each set of notes for the source views and the connections that still need checking.

| Manual | Included | Picture | Model | Inventory | Fit and sources |
|---|---|---|---|---|---|
| [SH3LL Game](sh3ll-game/BUILD.md) | Loose cups, concealed ball and paddles | [View](sh3ll-game/sh3ll-game-reference.png) | [LDraw](sh3ll-game/model.ldr) | [Parts](sh3ll-game/INVENTORY.md) | [Notes](sh3ll-game/AUDIT.md) |
| [EL3CTRIC GUITAR](el3ctric-guitar/BUILD.md) | Neck slider, control lever and easel | [View](el3ctric-guitar/el3ctric-guitar-reference.png) | [LDraw](el3ctric-guitar/model.ldr) | [Parts](el3ctric-guitar/INVENTORY.md) | [Notes](el3ctric-guitar/AUDIT.md) |
| [EXPLOR3R](explor3r/BUILD.md) | IR mast, bumper and [colour option](explor3r/COLOUR.md) | [View](explor3r/explor3r-reference.png) | [LDraw](explor3r/model.ldr) | [Parts](explor3r/INVENTORY.md) | [Notes](explor3r/AUDIT.md) |
| [BALANC3R](balanc3r/BUILD.md) | Gyro axis and remote profile | [View](balanc3r/balanc3r-reference.png) | [LDraw](balanc3r/model.ldr) | [Parts](balanc3r/INVENTORY.md) | [Notes](balanc3r/AUDIT.md) |
| [MINDCUB3R Home](mindcub3r/BUILD.md) | 31313, infrared head | [View](mindcub3r/mindcub3r-reference.png) | [LDraw](mindcub3r/model.ldr) | [Parts](mindcub3r/INVENTORY.md) | [Notes](mindcub3r/AUDIT.md) |
| [MINDCUB3R Education](mindcub3r/45544/BUILD.md) | 45544 + 45560, ultrasonic head | [View](mindcub3r/45544/mindcub3r-45544-reference.png) | [LDraw](mindcub3r/45544/model.ldr) | [Parts](mindcub3r/45544/INVENTORY.md) | [Notes](mindcub3r/45544/AUDIT.md) |
| [DomaBot](domabot/BUILD.md) | NXT build and notes on EV3 substitutions | [View](domabot/domabot-reference.png) | [LDraw](domabot/model.ldr) | [Parts](domabot/INVENTORY.md) | [Notes](domabot/AUDIT.md) |
| [Telegraph and Printer](telegraph/BUILD.md) | Key, feed and pen carriage | [View](telegraph/telegraph-reference.png) | [LDraw](telegraph/model.ldr) | [Parts](telegraph/INVENTORY.md) | [Notes](telegraph/AUDIT.md) |
| [LuuMa EV3](luuma/BUILD.md) | Wheeled core, lid and switch | [View](luuma/luuma-reference.png) | [LDraw](luuma/model.ldr) | [Parts](luuma/INVENTORY.md) | [Notes](luuma/AUDIT.md) |
| [Egg Decorator](egg-decorator/BUILD.md) | Egg cups, spindle and pen arm | [View](egg-decorator/egg-decorator-reference.png) | [LDraw](egg-decorator/model.ldr) | [Parts](egg-decorator/INVENTORY.md) | [Notes](egg-decorator/AUDIT.md) |
| [EasyBot](fll-3/BUILD.md) | Material 3, proposed rear wheel mount | [View](fll-3/fll-3-reference.png) | [LDraw](fll-3/model.ldr) | [Parts](fll-3/INVENTORY.md) | [Notes](fll-3/AUDIT.md) |

## Reading a drawing

Each number starts with the source view, followed by the same action in English, Norwegian Bokmål, Russian and German. The figures in parentheses after each part ID are LDraw colours. New pieces retain their colours. Earlier work appears pale. Some stages show a detached group alone. A second drawing beneath a step isolates the additions from the other side when a previous piece hides one of them. The two links beneath the final image open the reverse and underside views.

## Reproduce locally

Use Python 3.11+ and Node 22.15+ from this directory. For example, with a local copy of the [pinned library](../../prepare.py) in a writable scratch directory, run the following commands. Use the model folder name in place of `explor3r`. Run its generator from its own folder. For MINDCUB3R see [the edition notes](mindcub3r/AUDIT.md).

```sh
cd explor3r
python -B assemble.py
cd ..
python -B classroom.py explor3r --render /path/to/scratch
python -B classroom.py explor3r --check
```

The renderer verifies the SHA-256 of `ldraw-library.zip`, resolves the dependency tree and writes separate mesh and author lists prefixed with the model name under the scratch directory. Use the same Python, Node and zlib versions for binary comparison. Repeat the commands and inspect the directory diff. Without `--render`, the script uses local plates and the saved part names. With `--check` alone it checks the existing manual, inventory, caption structure, source metadata, step counts, rotations and duplicate placements without writing. Geometry validation cannot establish physical connections, available cable slack, kit completeness or full moving clearance.

Edit the model generator to revise placements and captions together. The stage list uses `en`, `nb`, `ru`, `de`, `source`, an optional camera vector `eye`, and optional one-based `first` for a detached module. The final stage may specify `front`. Each local `assemblies.yml` uses the Quarto title, plate and four-caption structure. These sources and figures stay in the model library and do not change the reader.

## Check repeatability

In a clean worktree, run `python -B repeat_classroom.py --render /path/to/scratch` from this directory. This regenerates the files **in place** and compares their bytes with the versions on disk at startup. Pass space-separated model folder names to check a subset. Omit `--render` to reuse the existing pictures. The full check covers the EXPLOR3R colour attachment as well. For the stationary puzzle gauge, run the additional commands in the two MINDCUB3R notes.

Run `python -B classroom_axes.py` to screen standard pin and axle centre lines in every LDraw file. It catches coincident shafts and interior crossings within one LDraw unit, ignoring the final unit at each end. The part list is in the script. A pass leaves the diameters, moulded connectors, engagement depth, support and moving clearance to check.

## Attribution

Design credit and source links are per model. Rights in the original material remain with the authors. No licence for a third-party design is inferred from its availability. The drawings use [LDraw.org parts](https://library.ldraw.org/documentation/licenses-and-legal/legal-information). The part files and original instructions are external. Each PNG carries the design credit, catalogue source and library notice.
