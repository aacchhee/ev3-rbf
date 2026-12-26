# WRO large ball container · independent variant 17

The challenge comes from [FLLCasts material 17](https://www.fllcasts.com/materials/17-wro-robot-with-large-ball-container). Its [tutorial 136](https://www.fllcasts.com/tutorials/136-contain-and-release-ping-pong-balls-wro-elementary-2015-part-1) describes a tilted, preloaded container and a motor at the outlet. Balls jammed during the demonstration. The challenge limit of 27 balls is not a capacity rating for this design. Keep the model empty, supported and unpowered.

### What changes in this build

- **Steps 1–8** place a horizontal EV3 between the drive motors. Fit the two blue pin pairs before the motor tabs. The single rear steel ball saves a second caster. Its projected contact is 3 mm above the tyre tangent plane in the drawing, so the frame will pitch slightly when supported on three points. Neither balance nor tipping resistance has been measured.
- **Steps 9–16** use two pairs of short mounting pads, four simple posts and a separate slatted tray with an open top. The new support triangle has a 12-hole horizontal run, 5-hole rise and 13-hole rail spacing. This gives a repeatable 22.62° pitch using straight parts and leaves all four retaining holes accessible from outside. Hold the posts upright during construction. Check the frame for racking before any load test.
- **Steps 17–22** use an outboard medium motor and removable transverse shaft. This keeps both shaft ends visible and the motor out of the loading path. Right and left are as seen from behind the robot. The motor projects beyond the right side, so no competition envelope is claimed.

### Empty check

Follow the open top down to the five slats above the frames, then along the two middle slats to the outlet. [fit.py](fit.py) checks the actual CAD against a 40 mm sphere in the tilted tray frame. At the centre line the guide gauge can descend and approach the front shaft up to 16 mm beyond the front pivot plane. It grazes the slats. This is a geometric path, with no margin for deformation. The shaft, the two knob wheels and the gap between the slats may stop, deflect or trap balls. Exit, side retention, multi-ball loading, wiring, rotation and carrying strength remain untested. Stop at visual inspection.

The kit pair covers this bill by shape and colour, including 18 white 15L beams, eight frames, one caster and two knob wheels. Set aside three loose motor leads. The smooth red connector is 59443 and the yellow half bushes use LDraw 4265c.

### Inventory and reuse

Count the entries of [the parts list](parts.md) per physical robot. Compare one [LEGO Education EV3 45544](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltd9e811d9ff83b385/5f8801d5887a311d8fa19812/45544_element_survey.pdf?locale=en-us) and one [45560](https://brickset.com/inventories/45560-1). The bill uses LDraw shape IDs, for example 32278 for the 15L beam (64871), 40490 for 9L (64289), 32525 for 11L (64290), 56908 for the 43.2 mm rim (51488) and 3713 for the bush (42798). The compact EV3 body uses its standard lid. The battery, wires and payload are outside the rigid inventory.

These are original placements, diagrams and captions by ev3-rbf contributors. FLLCasts retains rights to its original material. Only public descriptions and previews were consulted. No FLLCasts files, instruction sequence or video frames are included. Keep the [part authors and licence notices](credits.json) and [LDraw attribution](../../README.md#credits-and-licences) with the drawings.

### Reproduce

Run from this folder with Python, NumPy and Node. The scratch folder must contain the [pinned LDraw library](../../../prepare.py).

```sh
python -B assemble.py SCRATCH
python -B fit.py SCRATCH/ldraw-library.zip
python -B ../../check.py SCRATCH/ldraw-library.zip model.ldr
python -B ../check_fieldguide.py fll-17 --replay SCRATCH
```

