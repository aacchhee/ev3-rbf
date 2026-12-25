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

The fastener test samples stud centres along the axes of common pins and axles. All ten models include 7L axles in this check. A 32054 has a hollow bush at one end. The test accepts a coaxial axle tip only when it enters that end in the correct direction. The observed seats are six in ROBODOZ3R, four each in BOBB3E and WACK3M, and two each in DINOR3X and MR. B3AM. These samples cannot establish interference, insertion depth or motion.

The [BOBB3E lift check](bobb3e/AUDIT.md#lift-pivot) follows the page 41 shaft through the two red joiners to the short axles on page 60. It checks both five-hole uprights, the positions of the blue pins and grey pivots, the front mounting pins and the two pairs of lift links. These checks use the raised fork position on page 72.

## Sorting parts

Use [LEGO booklet 6124045, page 47](https://www.lego.com/cdn/product-assets/product.bi.core.pdf/6124045.pdf#page=47) for the set contents (SHA-256 `a5477efbebbaf75bf9932358b3e6b1d9122100932dfc0b2bcf41a85fc5a1b6d8`). For each design count each blue parts box once, apply its multipliers and use yellow insets to check placement. A new view of a completed assembly adds no pieces. Page numbers start at the PDF cover. The models are alternatives built one at a time from set 31313.

Each pair below is **booklet and CAD quantity / LEGO kit quantity**. Click a model for the source pages and the parts that distinguish similar connectors. Every listed CAD count agrees with the original build steps.

| Model | LDraw design and quantity | What to check |
| --- | --- | --- |
| [RAC3R](rac3r/AUDIT.md) | 6628 · 6/6 | The parts key and pages 12, 19 and 23 agree on three pairs of black ball pins. The two grey axle balls are separate. |
| [ROBODOZ3R](robodoz3r/AUDIT.md) | 32140 · 8/8 | The two infrared arches on pages 21–22 use 3×5 elbows. Eight shorter 2×4 elbows go on later. |
| [EV3D4](ev3d4/AUDIT.md) | 6558 · 38/38, 48989 · 12/12, 6536 · 7/8 | Separate short axle pins from long pins, the page 28 double pins from four-pin blocks, and 1×2 from 1×3 cross blocks. Include the handset. |
| [KRAZ3](kraz3/AUDIT.md) | 32525 · 4/4 | Each track uses two red 11L rails. |
| [PLOTT3R](plott3r/AUDIT.md) | 40490 · 8/8, 6628 · 6/6, 32525 · 4/4 | Page 43 adds one 9L reinforcement. Pages 44–45 show the assembly turned. |
| [WACK3M](wack3m/AUDIT.md) | 32009 · 12/12, 32034 · 6/6, 32525 · 4/4, 32138 · 4/4 | The page 47 centre socket serves both sides. Page 54 uses a stop-bush pin and a perpendicular block. |

[John Holbrook’s 31313 list](https://www.johnholbrook.us/LEGO/sets/31313.ldr) (SHA-256 `b629218867058385c66eca9790324486e55ffaf0fb471e4f7ef7d8b93b9a7ea9`) is a secondary comparison. Even after grouping aliases it lists four black ball pins, three red 11L beams, nine double-bent beams and three grey double pins. LEGO lists six, four, twelve and four respectively.

### Recheck the counts offline

Run `python -B verify_bonus.py` in this directory. [kit_31313.py](kit_31313.py) contains 14 selected element numbers, colours and stock limits plus the page lists for 19 model/part combinations. Each occurrence of a page number represents one added piece. The check groups equivalent LDraw files, including 64290 and 32525. It applies the limits to each of the ten models separately, then compares each transcribed part with its actual additions in every LDraw step. EV3D4 explicitly sets aside the page 93 pin and block until docking at stage 23.

These checks cover the listed families. The complete per-stage bills describe the drawings. Belt segments, alternative tyre representations and the omitted flexible leads make reference totals unsuitable as a physical piece count. See the individual source notes before sorting the rest of the kit.

## Credits

The original designs belong to their respective designers. LEGO instructions and photographs belong to The LEGO Group and are linked separately. The redrawn plates use [LDraw parts](https://library.ldraw.org/documentation/licenses-and-legal/legal-information) with attribution in each `PARTS.md`. No licence for the original designs, manuals or marks is implied by the parts licence. These independent review chapters stay outside the website.
