# EV3 Home • set 31313

These editable reconstructions follow the [Robotsquare collection](https://robotsquare.com/2013/08/01/lego-mindstorms-ev3-bonus-models/). Each directory stands alone for reading. Open its `BUILD.md` for numbered views, `AUDIT.md` for coverage and uncertainties and `model.ldr` for editing in an LDraw application. The drawings are static engineering references. Verify hidden connections, gear engagement, travel and cable slack against the linked instructions before building. No physical tests have been made.

## Models and instructions

| Design | Designer | Files | Review drawings |
| --- | --- | --- | --- |
| [RAC3R](rac3r/BUILD.md) | Laurens Valk | [LDraw](rac3r/model.ldr) · [Generator](rac3r/assemble.py) · [Notes](rac3r/AUDIT.md) | [Front](rac3r/rac3r-reference.png) · [Rear](rac3r/rac3r-rear.png) · [Below](rac3r/rac3r-underside.png) |
| [ROBODOZ3R](robodoz3r/BUILD.md) | Mark Crosbie | [LDraw](robodoz3r/model.ldr) · [Generator](robodoz3r/assemble.py) · [Notes](robodoz3r/AUDIT.md) | [Front](robodoz3r/robodoz3r-reference.png) · [Rear](robodoz3r/robodoz3r-rear.png) · [Below](robodoz3r/robodoz3r-underside.png) |
| [BOBB3E](bobb3e/BUILD.md) | Kenneth Madsen | [LDraw](bobb3e/model.ldr) · [Generator](bobb3e/assemble.py) · [Notes](bobb3e/AUDIT.md) | [Front](bobb3e/bobb3e-reference.png) · [Rear](bobb3e/bobb3e-rear.png) · [Below](bobb3e/bobb3e-underside.png) |
| [DINOR3X](dinor3x/BUILD.md) | Lasse Lauesen | [LDraw](dinor3x/model.ldr) · [Generator](dinor3x/assemble.py) · [Notes](dinor3x/AUDIT.md) | [Front](dinor3x/dinor3x-reference.png) · [Rear](dinor3x/dinor3x-rear.png) · [Below](dinor3x/dinor3x-underside.png) |
| [EV3D4](ev3d4/BUILD.md) | Vassilis Chryssanthakopoulos | [LDraw](ev3d4/model.ldr) · [Generator](ev3d4/assemble.py) · [Notes](ev3d4/AUDIT.md) | [Front](ev3d4/ev3d4-reference.png) · [Rear](ev3d4/ev3d4-rear.png) · [Below](ev3d4/ev3d4-underside.png) |
| [EV3MEG](ev3meg/BUILD.md) | Martijn Boogaarts | [LDraw](ev3meg/model.ldr) · [Generator](ev3meg/assemble.py) · [Notes](ev3meg/AUDIT.md) | [Front](ev3meg/ev3meg-reference.png) · [Rear](ev3meg/ev3meg-rear.png) · [Below](ev3meg/ev3meg-underside.png) |
| [KRAZ3](kraz3/BUILD.md) | Marc-André Bazergui | [LDraw](kraz3/model.ldr) · [Generator](kraz3/assemble.py) · [Notes](kraz3/AUDIT.md) | [Front](kraz3/kraz3-reference.png) · [Rear](kraz3/kraz3-rear.png) · [Below](kraz3/kraz3-underside.png) |
| [MR. B3AM](mr-b3am/BUILD.md) | Kenneth Madsen | [LDraw](mr-b3am/model.ldr) · [Generator](mr-b3am/assemble.py) · [Notes](mr-b3am/AUDIT.md) | [Front](mr-b3am/mr-b3am-reference.png) · [Rear](mr-b3am/mr-b3am-rear.png) · [Below](mr-b3am/mr-b3am-underside.png) |
| [PLOTT3R](plott3r/BUILD.md) | Ralph Hempel | [LDraw](plott3r/model.ldr) · [Generator](plott3r/assemble.py) · [Notes](plott3r/AUDIT.md) | [Front](plott3r/plott3r-reference.png) · [Rear](plott3r/plott3r-rear.png) · [Below](plott3r/plott3r-underside.png) |
| [WACK3M](wack3m/BUILD.md) | Martijn Boogaarts | [LDraw](wack3m/model.ldr) · [Generator](wack3m/assemble.py) · [Notes](wack3m/AUDIT.md) | [Front](wack3m/wack3m-reference.png) · [Rear](wack3m/wack3m-rear.png) · [Below](wack3m/wack3m-underside.png) |

The design names open the manuals. Each stage lists the parts to add, links to the relevant pages of the LEGO booklet and gives instructions in English, Norwegian Bokmål, Russian and German. Each local `assemblies.yml` follows the [shared chapter structure](https://github.com/aacchhee/ev3-rbf/blob/5905c33bc9436205a595e45c14e664f4e48f94e9/studio/guides/lessons/assemblies.yml). The CAD files use `0 STEP` to preserve that order. Some views isolate a smaller assembly, such as a handset, at its own scale.

## Reproduce locally

From `studio/guides/cad/geometry/models`, substitute a model directory name for `rac3r`. Use Python 3.11 or later and Node 22.15 or later with the official LDraw ZIP matching [prepare.py](../../prepare.py). No network access or external Python packages are required. Use a checkout with LF line endings for byte comparison.

```sh
python -B bonus.py rac3r --render path/to/library-folder
python -B bonus.py rac3r --check
python -B bonus.py rac3r --render path/to/library-folder --check
```

The folder must contain `ldraw-library.zip` (SHA-256 `5aa29ab0e89f8956922eb3ccee8bdc98b99c1b51f2766ca3419315b9ad210241`). The renderer reads the cache and builds a temporary mesh per run. The first command writes drawings, a flat LDraw file, the manual, part credits and a local Quarto chapter. The second checks placements, step boundaries, camera vectors, translations, page coverage within the sequence and picture credits. The last one also resolves part dependencies and compares the rendered files byte for byte. Without either option the script regenerates the text files against existing drawings.

Each `assemble.py` supplies the PDF digest, front camera and numbered groups of new placements in their final coordinates. Page numbers count the front cover as 1. The reference image shows the whole scene. Assembly views show preceding steps in pale grey within the active assembly. A second view below a stage isolates its additions when some project to fewer than twelve visible pixels. These are placement views, so a subassembly can appear suspended until its support is added. Numbers in the inventory count LDraw references, including any separately modelled belt sections. The value after each part ID is its LDraw colour code. This count alone does not establish that the set contains all required pieces.

## Cross-checks

Run `python -B verify_bonus.py` from this directory to check the ten local chapters together. This verifies the drawing links, coverage of every assembly page, the language arrays and the counts from each LDraw file. To compare all pixels with fresh renders, run the final command above for each model using the same environment.

The additional fastener test samples stud centres along the axes of common pins and axles. It allows a 3L axle tip to enter the hollow bush of a 32054 on the same axis. The ten shared centres in these layouts correspond to four insertions in BOBB3E, two in DINOR3X, two in MR. B3AM and two in WACK3M. The check does not test solid intersections, insertion depths or motion. It can miss an offset pin, an unsupported panel or a linkage that binds.

## Sorting parts

The per-stage bills describe the drawings. A secondary count check uses [John Holbrook’s 31313 inventory](https://www.johnholbrook.us/LEGO/sets/31313.ldr), SHA-256 `b629218867058385c66eca9790324486e55ffaf0fb471e4f7ef7d8b93b9a7ea9`. That file describes loose parts. No geometry or placements were copied from it. Check the booklet and physical kit when sorting. Counts below compare shape IDs across colours. They group 64871 with 32278, 64290 with 32525, and variants of 32123, 32198, 32556, 4185 and 6575. Belt links represent sections of a continuous rubber belt. See KRAZ3 for its small tyre substitution.

| Model | Higher counts in the drawing than in the comparison inventory, shown as drawing / list |
| --- | --- |
| RAC3R | 6628 × 6 / 4 |
| ROBODOZ3R | 32140 × 10 / 8 |
| EV3D4 | 6558 × 42 / 38, 48989 × 14 / 12, 6536 × 10 / 8 |
| KRAZ3 | 32525 × 4 / 3 |
| PLOTT3R | 40490 × 9 / 8, 6628 × 6 / 4, 32525 × 4 / 3 |
| WACK3M | 32009 × 12 / 9, 32034 × 7 / 6, 32525 × 4 / 3, 32138 × 4 / 3 |

These differences may reflect a different inventory revision or a misread connector. Do not treat them as a shopping list. Check the part in the corresponding PDF callout first.

## Credits

The original designs belong to their respective designers. LEGO instructions and photographs belong to The LEGO Group and are linked separately. The redrawn plates use [LDraw parts](https://library.ldraw.org/documentation/licenses-and-legal/legal-information) with attribution in each `PARTS.md`. No licence for the original designs, manuals or marks is implied by the parts licence. These independent review chapters stay outside the website.
