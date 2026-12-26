# Comet · three-arm variant

A Formula-style steering experiment inspired by [FLLCasts material 625](https://www.fllcasts.com/materials/625-comet-a-lego-mindstorms-ev3-formula-1-racing-car). The [creator’s programme notes](https://www.fllcasts.com/programs/692hkz-comet-program) identify the EV3 medium motor for steering and an infrared remote. This original variant uses direct drive on each rear wheel and three parallel steering arms. The linkage can be inspected from below without removing the EV3.

## Fit and centring

1. **Steps 1–4.** Build the short red bridge before closing the two motors around it. The outer 15L rails give each 7L drive shaft a bearing outside the red motor hub. The rear shafts are separate. Mark the sides before routing their leads.
2. **Steps 5–11.** Aim the IR receiver backwards for a driver standing behind the car. Its two side stacks reinforce the wing. Route the receiver lead through the clear centre away from the hubs. The controller has two upright supports on each side and its motor ports face the rear.
3. **Steps 12–15.** Check that the steering motor faces straight down. The rear crossbar is 9L to clear the inside shoulder of each turning tyre. The forward crossbar is 11L to support both kingpins. Only the two outer pivot pins should project below the front crossbar. Its centre hole receives the 4L motor shaft.
4. **Steps 16–19.** Set the two outer 5L arms parallel to the centre arm. Three hole pitches separate each pivot from the tie rod. The arm pivots and corresponding tie-rod holes each have five pitches between neighbours. At neutral the rod and fixed bridge are parallel. The black lever below the centre arm couples it to the motor. Check the neutral alignment before programming a zero. The steering does not spring back to centre on its own.
5. **Steps 20–22.** Check the inner grey bushes and the yellow outer stops. Each 6L front axle has a grey bush inboard. Seat the outer yellow half bushes beyond the rim sleeves, with 0.8 mm of clearance. The front wheels must rotate freely around their own axes. Sight along the sides. All four tread centres should be level, with a 264 mm wheelbase.

The [kinematic check](fit.py) samples the proposed steering envelope from −12° to +12°. It verifies common tie-rod motion and projected clearances at the tyres, bridge, nose rails and tie-rod ends. Parallel steering produces tyre scrub in a turn. The sample range is a design target, not a calibrated motor limit. A power-off check should confirm steering effort, spacer play, wire clearance and frame stiffness. These loads and behaviour have not been tested on a physical build.

## Additional items

See the [counted inventory](parts.md), [kit comparison](kit.md) and [LDraw credits](credits.json). The original IR-control concept needs one EV3 IR receiver (95654) and a handheld infrared beacon, both outside [45544](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltd9e811d9ff83b385/5f8801d5887a311d8fa19812/45544_element_survey.pdf?locale=en-us) and [45560](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt2d5a6a3dbe648199/5f8801d6b74e541ab55846d2/45560_element_survey.pdf?locale=en-us). The receiver is included in the CAD. The handheld beacon, batteries and four flexible leads are separate. The referenced program has not been tested against this different mechanism.

## Rebuild

Use Python 3.11 or newer with NumPy, Node 22.15 or newer and a scratch directory containing the [pinned LDraw ZIP](../../../prepare.py). From this folder run the following commands, substituting the path for SCRATCH.

```sh
python -B assemble.py SCRATCH
python -B ../../check.py SCRATCH/ldraw-library.zip model.ldr
python -B ../check_fieldguide.py --replay SCRATCH fll-625
python -B fit.py
quarto render guide.qmd --to html
```

Inspiration credited to FLLCasts. Their original material and images remain with their authors. All plates here are rendered independently from LDraw geometry. Preserve the [part author notices and licences](credits.json).
