# Iftx · Open rocker · 662

[Original FLLCasts challenge](https://www.fllcasts.com/materials/662-iftx-a-useless-machine-built-from-lego-mindstorms-ev3) · [Illustrations](BUILD.md) · [Inventory](parts.md) · [CAD](model.ldr) · [Quarto](guide.qmd)

Original variant by ev3-rbf contributors. The placements, sequence and views are independent proposals. The hidden connections, cable route and travel limits have no claim to source fidelity. Keep power disconnected.

## One rocker, one roller

The switch uses a single exposed 7L beam. The motor returns it with a short twin arm and a bushed roller. Open frame guards and a removable cross tie leave the plunger, pivot and return path visible. There is no intermediate gear mesh to phase or hidden enclosure to remove. This variant follows the switch-return challenge of material 662. It is independent of LuuMa.

The two 13L rails sandwich the rib. Put the loose rocker and four spacers between the white upright brackets before threading the long pivot through both side frames. At step 4 place the three bushes **between** the arms before sliding the axle through. The other two bushes go outside. Centre each 12L axle with equal exposed ends. The upper tie limits how far fingers can enter from above. It is not a safety guard.

The test checks the rocker through first contact with the button, from the front tip at Y = 29 to a nominal button plane at 40 LDU. Tip overtravel in the calculation is a demand for plunger movement, never a test of permissible compression. Calculated 8° roller retreat clears the raised tail. The program, return timing, switching force, stability and travel stops need physical evaluation. Keep the mechanism supported, unloaded and disconnected.

At step 5 the 95648 socket opens downwards at (0, 149, −231) LDU on the tabletop plane. Keep it unplugged. A wired adaptation would require a slot under the socket and support on both sides. Plug, bend and support dimensions have not been verified. The nominal 1.47 LDU demand falls short of the 10 LDU full stroke in 99385c01. Do not assume switching.

## Kit check

Use [LEGO Education 45544](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltd9e811d9ff83b385/5f8801d5887a311d8fa19812/45544_element_survey.pdf). Count one large motor, one rechargeable EV3, one touch sensor and two loose leads. The [parts list](parts.md) uses 13 full grey bushes against 10 in one core set. **Add three 3713 bushes**. Both 12L axles, two of three 5 × 7 frames, three of four 7L beams, two grey and two white 3 × 5 elbows, and the other listed rigid parts fit the core counts.

## Rebuild

From the parent models directory with the pinned LDraw zip in SCRATCH, Python, NumPy and Node on the path, run

```sh
python -B fll-662/assemble.py SCRATCH
python -B fll-662/fit.py
python -B ../check.py SCRATCH/ldraw-library.zip fll-662/model.ldr
python -B check_fieldguide.py --replay SCRATCH fll-662
python -B mechanism_guides.py --write --stage SITE fll-662
cd SITE
quarto render fll-662/guide.qmd
```

SITE is a local Quarto project with the current [CTM Assessment extension](https://github.com/Erasmus-CTM/ctm-assessment) installed. Keep the generated [LDraw author and licence notices](credits.json) with the plates.
