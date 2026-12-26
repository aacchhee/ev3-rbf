# Cron · Low tower · 576

[Original FLLCasts challenge](https://www.fllcasts.com/materials/576-cron-lego-mindstorms-ev3-crane) · [Illustrations](BUILD.md) · [Inventory](parts.md) · [CAD](model.ldr) · [Quarto](guide.qmd)

Original variant by ev3-rbf contributors. The placements, sequence and views are independent proposals. The hidden connections, cable route and travel limits have no claim to source fidelity. Keep power disconnected.

## Two independent motions

This original variant makes a short tower from an upright EV3 and a large motor. The motor pitches the whole jib on its transverse hub. Two long skids widen the base. There is no slew bearing or string winch. A separate medium motor turns a direct through-shaft at the nose. Two red fingers swing towards two fixed grey fingers. This avoids gear phasing and separates grip from lift. The nose close-up shows the two mounting pins before the motor encloses them.

The [FLLCasts balancing lesson](https://www.fllcasts.com/tutorials/1012-balancing-the-jib-of-the-crane) requires rear ballast. The two wheel assemblies are illustrative ballast positions. **Keep the jib supported throughout. Leave the brick disconnected and the jaws empty.** Inspect the opposed fingers and both shaft retainers on the drawing only. No weight, stability or safe travel has been established.

The fit script samples the proposed 15° elevation and 15° jaw approach separately. It tests rear tyre reach against the brick, height of the moving nose axle and a conservative finger gap in side elevation. It does not simulate the cables, torque, joint friction, deflection, centre of mass or payload. The ultrasonic sensor looks forward from the right runner. The short mast limits the available load height.

## Kit check

Use [LEGO Education 45544](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltd9e811d9ff83b385/5f8801d5887a311d8fa19812/45544_element_survey.pdf) plus [45560](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt2d5a6a3dbe648199/5f8801d6b74e541ab55846d2/45560_element_survey.pdf). Four grey 3 × 5 elbows need two from the expansion set (4211713). The four white elbows, four white 15L beams, 35 friction pins, two red 2 × 4 arms, two complete 56 mm wheels, remaining rigid parts and the electronics fit the combined counts. One EV3 with battery, one of each motor and one ultrasonic unit. Reserve three loose leads separately. No ballast beyond the shown wheels is included in the inventory.

## Rebuild

From the parent models directory with the pinned LDraw zip in SCRATCH, Python, NumPy and Node on the path, run

```sh
python -B fll-576/assemble.py SCRATCH
python -B fll-576/fit.py
python -B ../check.py SCRATCH/ldraw-library.zip fll-576/model.ldr
python -B check_fieldguide.py --replay SCRATCH fll-576
python -B mechanism_guides.py --write --stage SITE fll-576
cd SITE
quarto render fll-576/guide.qmd
```

SITE is a local Quarto project with the current [CTM Assessment extension](https://github.com/Erasmus-CTM/ctm-assessment) installed. Keep the generated [LDraw author and licence notices](credits.json) with the plates.
