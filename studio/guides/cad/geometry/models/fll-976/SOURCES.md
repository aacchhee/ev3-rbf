# Short Reach · 976

[Original FLLCasts challenge](https://www.fllcasts.com/materials/976-cup-up-and-away-lego-mindstorms-cup-lifting-robot) · [Illustrations](BUILD.md) · [Inventory](parts.md) · [CAD](model.ldr) · [Quarto](guide.qmd)

Original variant by ev3-rbf contributors. The placements, sequence and views are independent proposals. The hidden connections, cable route and travel limits have no claim to source fidelity. Keep power disconnected.

## Why the short links

This version uses four grey 13L arms and a removable twin-frame dry cup. Substituting a 13L for a 15L link at the same hole offsets cuts the horizontal pivot span from 260 to 220 LDU (104 to 88 mm). At the same vertical tip force this reduces the link-end moment by 15.4%. It also sacrifices 16 mm of reach. The two upper pins on each hub transfer torque. The lower pair follows on the bushed through-shaft. The four smooth outer pins release the whole carrier without taking the drive apart.

In step 6, use the foremost hole of the narrow fixed rib, two pitches behind and three below the hub. Attach the carrier outside the drive first as shown in steps 9–11. The check covers the proposed 0–25° lift in side elevation, the two frame envelopes relative to the EV3 and constant cup attitude. It does not test side play, wire clearance, grip, tipping, payload, liquid or powered operation. Do not substitute a glass.

## Kit check

Use [LEGO Education 45544](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltd9e811d9ff83b385/5f8801d5887a311d8fa19812/45544_element_survey.pdf) with the listed [45560](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt2d5a6a3dbe648199/5f8801d6b74e541ab55846d2/45560_element_survey.pdf) available. All 40 listed rigid placements fit the core counts, including 4/6 grey 13L, 2/4 each grey 5L and 7L, 2/2 grey L beams, 2/3 frames, 4/10 smooth pins, 6/30 blue pins, 11/60 black pins, 4/10 bushes and 1/5 grey 7L axles. One complete rechargeable EV3, one large motor and one loose motor cable. No extra rigid parts. No cup insert.

## Rebuild

From the parent models directory with the pinned LDraw zip in SCRATCH, Python, NumPy and Node on the path, run

```sh
python -B fll-976/assemble.py SCRATCH
python -B fll-976/fit.py
python -B ../check.py SCRATCH/ldraw-library.zip fll-976/model.ldr
python -B check_fieldguide.py --replay SCRATCH fll-976
python -B mechanism_guides.py --write --stage SITE fll-976
cd SITE
quarto render fll-976/guide.qmd
```

SITE is a local Quarto project with the current [CTM Assessment extension](https://github.com/Erasmus-CTM/ctm-assessment) installed. Keep the generated [LDraw author and licence notices](credits.json) with the plates.
