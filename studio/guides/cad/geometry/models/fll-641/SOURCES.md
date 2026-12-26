# SecurityDoor · Three lights · 641

[Original FLLCasts challenge](https://www.fllcasts.com/materials/641-securitydoor-robot-door-built-with-lego-mindstorms-ev3) · [Illustrations](BUILD.md) · [Inventory](parts.md) · [CAD](model.ldr) · [Quarto](guide.qmd)

Original variant by ev3-rbf contributors. The placements, sequence and views are independent proposals. The hidden connections, cable route and travel limits have no claim to source fidelity. Keep power disconnected.

## A leaf with three windows

An unpowered, hand-driven door for the open-door sensor problem. Three identical frames make a replaceable leaf. Two smooth pins carry it directly in the sill and header. The off-centre bearing leaves the handle well away from the hinge. A yellow half bush on the handle faces the sensor, with a separate 5L friction-mounted stop above. This layout needs neither a motor nor an intervening hinge linkage.

The drawing looks from positive Z. The EV3 and sensor sit left of the free edge in assembly coordinates. Count from the free edge along the frame to find X = 200, one pitch in from the last frame corner. In step 8 seat the two blue axle pins in the inner foot first. The blue axle ends face the cross blocks, round pins enter the leg. Route one loose touch lead to the EV3 outside the swing. Leave it disconnected.

The offline check covers the proposed forward arc and rear upright envelope. The pad reaches the nominal button face at closure. The model includes no switch compression, snap threshold or rebound. The stop needs setting, and the hinge, sensor support, cable and foot stability remain untested.

## Kit check

Use [LEGO Education 45544](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltd9e811d9ff83b385/5f8801d5887a311d8fa19812/45544_element_survey.pdf) plus [45560](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt2d5a6a3dbe648199/5f8801d6b74e541ab55846d2/45560_element_survey.pdf). Seven grey 5 × 7 frames use three core and four expansion frames (element 4539880). The 13L rails, long and short pins, smooth pins, elbows, cross blocks, handle bushes, 15L stiles and the two double-bent legs fit the combined inventory. Count both yellow half bushes as 32123. One rechargeable EV3, one touch unit and one loose sensor lead. No extra actuator.

## Rebuild

From the parent models directory with the pinned LDraw zip in SCRATCH, Python, NumPy and Node on the path, run

```sh
python -B fll-641/assemble.py SCRATCH
python -B fll-641/fit.py
python -B ../check.py SCRATCH/ldraw-library.zip fll-641/model.ldr
python -B check_fieldguide.py --replay SCRATCH fll-641
python -B mechanism_guides.py --write --stage SITE fll-641
cd SITE
quarto render fll-641/guide.qmd
```

SITE is a local Quarto project with the current [CTM Assessment extension](https://github.com/Erasmus-CTM/ctm-assessment) installed. Keep the generated [LDraw author and licence notices](credits.json) with the plates.
