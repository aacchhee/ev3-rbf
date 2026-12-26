# EV3 Quadcopter

[Sanjay and Arvind Seshan, EV3Lessons](https://ev3lessons.com/RobotDesigns/instructions/Quadcopter.pdf) · [Illustrated steps](BUILD.md) · [Quarto](manual.qmd) · [LDraw](model.ldr)

Build this as an **unpowered teaching model**. Use four matching large motors, with their output hubs at the outer ends of the arms and the sockets pointing inwards. Rotate the complete motor and gearbox for each arm. Keep the 40T gear on the same local side of all four hubs. Do not mirror alternate gearboxes. Neither electrical polarity nor rotation under power has been tested.

Build stages 5–11 on the bench. Fit both guide blocks, the vertical shaft and the side knob gear before fitting the second 9L upright. Repeat the complete unit three times. Fit the red lock beams to the inner pairs of moulded pegs before closing the carriers around the centre. The four black pin ends must still project above the frames when you fit the upper bridge. The gyro bracket sits on the display side. Its cable clearance, timing of the knob gears, blade position and insertion paths are inferred. The gear check covers static centres and face depths only.

## Parts

The total is 185 placements including the brick, gyro and motors. Cables are omitted. Allow four large motors, four 5 × 7 frames, twelve grey 9L beams, eight black 4 × 6 bent beams and eight 8T gears. Check the full illustrated inventory before building. One [45544 Core Set](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltd9e811d9ff83b385/5f8801d5887a311d8fa19812/45544_element_survey.pdf?locale=en-us) does not provide all the parts. Extra motors alone are insufficient.

## Local checks

Run `python assemble.py` here. Then run `python check_build.py PATH_TO_LDRAW_ZIP` and `python ../../check.py PATH_TO_LDRAW_ZIP model.ldr`. The eight individual 9L/8T contacts are checked against the surfaces of the parts. Rebuild the pictures with `python ../guides.py --render SCRATCH --write quadcopter` using the pinned archive in SCRATCH. Run `python ../standalone.py quadcopter --parts SCRATCH --render` to make the offline guide.

Original design © 2020 EV3Lessons.com. CAD and new illustrations by Brick Studio, [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
