# Curve Gauge · original classroom variant

[Inspiration from FLLCasts material 757](https://www.fllcasts.com/materials/757-rollbar-a-lego-mindstorms-ev3-distance-measuring-robot). New geometry, assembly sequence and illustrations by ev3-rbf contributors. The sequence is a proposed build. There has been no physical trial, EV3 connection, upload or motor run.

The **Curve Gauge** uses an open frame grip, a removable shaft and a short yellow sight. The sight indicates the forward direction only. Put the rolling contact directly on the curve. The touch sensor can mark the start of a reading. That button function needs a program.

The motor remains unpowered. With direct drive, a net encoder angle θ in degrees gives a signed length of π × D × θ / 360. D is the effective rolling diameter in the same units as the result. The 56 mm nominal tyre gives 175.93 mm per turn. Calibrate by counting turns over a measured straight length. Reversing the wheel subtracts distance. Slip, tyre compression and changing direction on a tight bend affect the result.

Two cables are needed, one for the motor and one for the touch sensor. The pointer and sensor do not touch the measuring surface in the nominal pose. Keep cables clear of the wheel. The reach of a child's hand and the grip load are untested.

Fit four full bushes against the keyed blocks at the rear of the long rails. The touch sensor accepts the red axle in its centre cross hole. Keep the motor socket accessible between the long rails when routing the leads.

## Rebuild and inspect

Run the following from the repository root using the pinned LDraw library, checker dependencies and the studio rendering dependencies. Set SCRATCH to a writable directory containing ldraw-library.zip.

```sh
G=studio/guides/cad/geometry
M="$G/models/fll-757"
python -B "$M/assemble.py" "$SCRATCH"
python -B "$M/fit.py"
python -B "$G/check.py" "$SCRATCH/ldraw-library.zip" "$M/model.ldr"
python -B "$G/models/check_fieldguide.py" "fll-757" --replay "$SCRATCH"
quarto render "$M/guide.qmd" --to html
```

[Bill of materials](parts.md) · [Education kit comparison](kit.md) · [LDraw creators and licences](credits.json) · [LDraw library](https://library.ldraw.org/). The drawings use coloured LDraw geometry with assembly highlights. See the per-part notices for [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Accessories and flexible leads are excluded from placement counts.
