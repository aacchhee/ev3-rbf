# Classroom models • static review copies

Open a model's **BUILD.md** beside its original and read **AUDIT.md** before building. Every model.ldr is a flat, editable list of placements. **INVENTORY.md** identifies the part numbers and numeric LDraw colours in each manual. Counts refer to CAD instances. Cables and consumables can be specified separately. These are independent reconstructions. Mechanical operation and fit still need physical review.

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

## Attribution

Design credit and source links are per model. Rights in the original material remain with the authors. No licence for a third-party design is inferred from its availability. The drawings use [LDraw.org parts](https://library.ldraw.org/documentation/licenses-and-legal/legal-information). The part files and original instructions are external. Each PNG carries the design credit, catalogue source and library notice.
