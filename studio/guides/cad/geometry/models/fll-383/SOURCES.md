# Open Axle · original classroom variant

[Inspiration from FLLCasts material 383](https://www.fllcasts.com/materials/383-dwell-lego-mindstorms-ev3-car-with-a-medium-motor). New geometry, assembly sequence and illustrations by ev3-rbf contributors. The sequence is a proposed build. There has been no physical trial, EV3 connection, upload or motor run.

**Open Axle** uses a visible 5 × 7 differential frame with separate bearing rails. A single pivot turns the complete front axle. Two medium motors are required, including one beyond the combined education sets. Allow one cable for each.

The proposed rear drive is a 20-tooth input and 28-tooth bevel crown. The nominal carrier speed is 5/7 of motor speed. The two 8L rear half-shafts pass through the side walls and the second bearing rails before reaching the two side gears. Inspect mesh, gear phase and retention before applying load. The two front shafts rotate separately. The standing motor steers the yoke through the two keyed cross blocks.

No hard steering limit or centring feedback is provided. The drawing shows the nominal straight reference. Leave the two front half bushes free to turn without rubbing each other. Verify differential backlash and steering under load on a separate bench before use.

**Digital tooth contact exception.** At step 3, part 32269 (input pinion) and part 62821 (carrier) still show about 0.875 LDU of axial tooth overlap in a sampled LDraw section at the 9° starting angle. Moving the pinion toward the frame would foul its wall. The two side gears and upper planet face inward, with the planet indexed by 15°. No interference with the carrier was identified for those side gears. The strict socket check does not test running gear contact. Physical meshing and backlash remain unverified. Check free rotation by hand before applying power or load.

## Rebuild and inspect

Run the following from the repository root using the pinned LDraw library, checker dependencies and the studio rendering dependencies. Set SCRATCH to a writable directory containing ldraw-library.zip.

```sh
G=studio/guides/cad/geometry
M="$G/models/fll-383"
python -B "$M/assemble.py" "$SCRATCH"
python -B "$M/fit.py"
python -B "$G/check.py" "$SCRATCH/ldraw-library.zip" "$M/model.ldr"
python -B "$G/models/check_fieldguide.py" "fll-383" --replay "$SCRATCH"
quarto render "$M/guide.qmd" --to html
```

[Bill of materials](parts.md) · [Education kit comparison](kit.md) · [LDraw creators and licences](credits.json) · [LDraw library](https://library.ldraw.org/). The drawings use coloured LDraw geometry with assembly highlights. See the per-part notices for [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Accessories and flexible leads are excluded from placement counts.
