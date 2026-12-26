# Paddle Skiff · original classroom variant

[Inspiration from FLLCasts material 747](https://www.fllcasts.com/materials/747-gen-lego-mindstorms-ev3-pedalo-robot). New geometry, assembly sequence and illustrations by ev3-rbf contributors. The sequence is a proposed build. There has been no physical trial, EV3 connection, upload or motor run.

**Paddle Skiff** replaces eight open paddle frames with crossed 13L beams and coloured feet. Two 40-tooth wheels act as perforated discs without meshing with each other. Each motor turns one rotor directly. The change reduces the number of frame parts to zero and exposes the shaft retainers.

Set red feet vertical on both sides to identify a common starting angle. There is no fixed phase requirement. See the first two tasks of [the creator's lesson](https://www.fllcasts.com/tutorials/1201-teacher-s-note-the-tasks-and-main-points-in-lesson-1-level-d2). The two motors can turn at different speeds. The gyro observes heading. Fit three cables above the chassis, clear of the two rotors. There is no sonar attachment in this variant.

Check tooth edges for clearance even though they transmit no torque. The feet can lift the body away from the runners. Traction, rocking, gyro drift and cable sweep need physical checks.

## Rebuild and inspect

Run the following from the repository root using the pinned LDraw library, checker dependencies and the studio rendering dependencies. Set SCRATCH to a writable directory containing ldraw-library.zip.

```sh
G=studio/guides/cad/geometry
M="$G/models/fll-747"
python -B "$M/assemble.py" "$SCRATCH"
python -B "$M/fit.py"
python -B "$G/check.py" "$SCRATCH/ldraw-library.zip" "$M/model.ldr"
python -B "$G/models/check_fieldguide.py" "fll-747" --replay "$SCRATCH"
quarto render "$M/guide.qmd" --to html
```

[Bill of materials](parts.md) · [Education kit comparison](kit.md) · [LDraw creators and licences](credits.json) · [LDraw library](https://library.ldraw.org/). The drawings use coloured LDraw geometry with assembly highlights. See the per-part notices for [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Accessories and flexible leads are excluded from placement counts.
