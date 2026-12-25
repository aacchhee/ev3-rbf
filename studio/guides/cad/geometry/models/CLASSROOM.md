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
| [EasyBot](fll-3/BUILD.md) | Material 3, caster and [45544 wheel option](fll-3/WHEELS.md) | [View](fll-3/fll-3-reference.png) | [LDraw](fll-3/model.ldr) | [Parts](fll-3/INVENTORY.md) | [Notes](fll-3/AUDIT.md) |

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

In a clean worktree, run `python -B repeat_classroom.py --render /path/to/scratch` from this directory. This regenerates the files **in place** and compares their bytes with the versions on disk at startup. Pass space-separated model folder names to check a subset. Omit `--render` to reuse the existing pictures. The comparison includes EXPLOR3R’s colour attachment and the second set of EasyBot wheels. The generators and the local `check.py` or `check_fit.py` scripts also verify selected joints and movement. The render run checks a 56 mm gauge in both MINDCUB3R editions. See the edition notes for an oversize control.

Run `python -B classroom_axes.py` to screen standard pin and axle centre lines in every LDraw file. It catches coincident shafts and interior crossings within one LDraw unit, ignoring the final unit at each end. The part list is in the script. A pass leaves the diameters, moulded connectors, engagement depth, support and moving clearance to check.

## Mechanical checks

These checks run offline. Each model’s notes identify the measured parts, assumed dimensions and limits. Run a single check from this directory or use the full comparison above. A nominal contact or a clear path in a sample does not establish traction, stiffness, friction or safe motor limits.

| Model | Command | What to inspect |
|---|---|---|
| EasyBot | `python -B fll-3/check_fit.py` | Two wheel sets, caster sweep and support |
| DomaBot | `python -B domabot/check_fit.py` | Caster, axle seating and ground clearance |
| EXPLOR3R | `python -B explor3r/check_fit.py` | Bumper contact, mount and colour variant |
| BALANC3R | `python -B balanc3r/check_fit.py` | Pitch clearance, stops and gyro |
| Telegraph and Printer | `python -B telegraph/check.py` | Roller contact, carriage and pen |
| LuuMa | `python -B luuma/check.py` | Hatch links, switch, wheels and supports |
| MINDCUB3R | `python -B mindcub3r/check_fit.py` | Both editions, tray, return links, pressure bar and scanner |
| Egg Decorator | `python -B egg-decorator/assemble.py` | Clamp, spindle and gearing |
| SH3LL Game | `python -B sh3ll-game/assemble.py` | Opposed jaws, shaft and paddle positions |
| EL3CTRIC GUITAR | `python -B el3ctric-guitar/assemble.py` | Slider, lever and stand |

The last three commands also regenerate the corresponding model. For the five alternate wheel views use `python -B fll-3/wheels.py /path/to/scratch` after the EasyBot generator.

### Gear tooth clearance

After rendering Egg Decorator, run `node classroom_gears.cjs /path/to/scratch`. Its cached library contains all four gear shapes used in these four pair tests. The render replay includes this check. The script projects the triangles of the two facing surfaces onto a common grid, one pair at a time. At each sampled angle it measures the smallest space along the separation axis. Read the results in LDraw units (1 LDU = 0.4 mm). Local tests in each model cover the actual shaft positions.

| Pair | Samples | Starting gap | Smallest sampled gap |
|---|---:|---:|---:|
| 36T and 12T on parallel shafts | 21 | 0.093 | −0.179 |
| 20T and 12T on parallel shafts | 21 | 0.093 | −0.157 |
| Scanner 36T and tan bevel | 41 | 1.100 | 0.311 |
| Pen lift bevels | 7 | 0.117 | 0.002 |

The parallel shafts use nominal LEGO hole spacing and a half-tooth offset on the 12T gears. Negative values indicate slight overlap of the faceted library surfaces at intermediate angles. The largest is about 0.072 mm. A static motor housing depicts a fixed rotor. Index the real shaft to its socket and check for binding through the stroke. The very small positive bevel gaps are not tolerance margins. Real engagement and backlash need a trial assembly.

## Attribution

Design credit and source links are per model. Rights in the original material remain with the authors. No licence for a third-party design is inferred from its availability. The drawings use [LDraw.org parts](https://library.ldraw.org/documentation/licenses-and-legal/legal-information). The part files and original instructions are external. Each PNG carries the design credit, catalogue source and library notice.
