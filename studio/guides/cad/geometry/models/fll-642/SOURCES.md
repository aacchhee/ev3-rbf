# Twin Trail · original classroom variant

[Inspiration from FLLCasts material 642](https://www.fllcasts.com/materials/642-skid00-the-lego-mindstorms-ev3-snowmobile-robot). New geometry, assembly sequence and illustrations by ev3-rbf contributors. The sequence is a proposed build. There has been no physical trial, EV3 connection, upload or motor run.

**Twin Trail** uses a direct large-motor drive axle and a parallel idler axle. Each removable loop is built separately. The hanging skis steer together from the medium motor. The model has no powered tensioner or suspension. This is an original alternative to the construction challenge on the linked page.

Each belt has two runs of six links and two five-link returns. The pitch model uses 30 LDraw units per link, 180 between shafts and a ten-sided pitch circle. The deck inclines relative to the ground. The upper run rises to the drive end. The two skis can pitch on smooth pins. The centre position is a drawing reference.

Two motor cables are required. Keep them above the returns. Check track wear, real tooth phase, link tension, ski articulation, turning stops and snow loads separately. Closing the ideal pitch polygon does not establish friction, tension or traction.

The ground reference uses the lowest lug of the last straight tread section and the underside of each ski. The deck uprights are braced with white L beams. Keep both mounting stations on each steering rail engaged. The rear axle keys into the outer cross block and ends at the motor web. Each forward pin connects directly to a motor side socket.

## Rebuild and inspect

Run the following from the repository root using the pinned LDraw library, checker dependencies and the studio rendering dependencies. Set SCRATCH to a writable directory containing ldraw-library.zip.

```sh
G=studio/guides/cad/geometry
M="$G/models/fll-642"
python -B "$M/assemble.py" "$SCRATCH"
python -B "$M/fit.py"
python -B "$G/check.py" "$SCRATCH/ldraw-library.zip" "$M/model.ldr"
python -B "$G/models/check_fieldguide.py" "fll-642" --replay "$SCRATCH"
quarto render "$M/guide.qmd" --to html
```

[Bill of materials](parts.md) · [Education kit comparison](kit.md) · [LDraw creators and licences](credits.json) · [LDraw library](https://library.ldraw.org/). The drawings use coloured LDraw geometry with assembly highlights. See the per-part notices for [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Accessories and flexible leads are excluded from placement counts.

**Digital tooth contact exception.** The 57519 sprocket teeth sit between the 57518 hinges. Some local LDraw surfaces cross near the drive wrap. The pitch calculation checks closure and ground contact only. Verify meshing and tension on physical parts before a loaded trial.
