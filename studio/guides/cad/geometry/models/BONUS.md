# EV3 Home • set 31313

These editable reconstructions follow the [Robotsquare collection](https://robotsquare.com/2013/08/01/lego-mindstorms-ev3-bonus-models/). Each directory stands alone for reading. Open its `BUILD.md` for numbered views, `AUDIT.md` for coverage and uncertainties and `model.ldr` for editing in an LDraw application. The drawings are static engineering references. Verify hidden connections, gear engagement, travel and cable slack against the linked instructions before building. No physical tests have been made.

## Reproduce locally

From `studio/guides/cad/geometry/models`, substitute a model directory name for `rac3r`. Use Python 3.11 or later and Node 22.15 or later with the official LDraw ZIP matching [prepare.py](../../prepare.py). No network access or external Python packages are required. Use a checkout with LF line endings for byte comparison.

```sh
python -B bonus.py rac3r --render path/to/library-folder
python -B bonus.py rac3r --check
python -B bonus.py rac3r --render path/to/library-folder --check
```

The folder must contain `ldraw-library.zip` (SHA-256 `5aa29ab0e89f8956922eb3ccee8bdc98b99c1b51f2766ca3419315b9ad210241`). The renderer reads the cache and builds a temporary mesh per run. The first command writes drawings, a flat LDraw file, the manual, part credits and a local Quarto chapter. The second checks placements, step boundaries, camera vectors, translations, page coverage within the sequence and picture credits. The last one also resolves part dependencies and compares the rendered files byte for byte. Without either option the script regenerates the text files against existing drawings.

Each `assemble.py` supplies the PDF digest, front camera and numbered groups of new placements in their final coordinates. Page numbers count the front cover as 1. The reference image shows the whole scene. Assembly views show preceding steps in pale grey. A second view below a stage isolates its additions when some project to fewer than twelve visible pixels. These are placement views, so a subassembly can appear suspended until its support is added. Numbers in the inventory count LDraw references, including any separately modelled belt sections. The value after each part ID is its LDraw colour code. This count alone does not establish that the set contains all required pieces.

The original designs belong to their respective designers. LEGO instructions and photographs belong to The LEGO Group and are linked separately. The redrawn plates use [LDraw parts](https://library.ldraw.org/documentation/licenses-and-legal/legal-information) with attribution in each `PARTS.md`. No licence for the original designs, manuals or marks is implied by the parts licence. These independent review chapters stay outside the website.
