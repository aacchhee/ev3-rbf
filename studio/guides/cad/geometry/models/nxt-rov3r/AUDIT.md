# NXT Rov3r

Start with Ahmad Sahar’s [design](https://ev3lessons.com/en/RobotDesigns.html#panel10), [picture](https://ev3lessons.com/RobotDesigns/images/NXTRov3r.jpg) and [original photo manual](https://ev3lessons.com/RobotDesigns/instructions/NXTRov3r.pdf). Compare the side and front views on [pages 107–109](https://ev3lessons.com/RobotDesigns/instructions/NXTRov3r.pdf#page=107). The NXT controller, three NXT motors, ultrasonic unit and two touch sensors are the original NXT equipment.

Original PDF SHA-256 `909e34d16a3f61a55691d3442703efa377a4958152bc551e03b375c44c82a98e`.

## Build from loose parts

The numbers count the cover as page 1. Start with two bare NXT motors. No assembled base is required.

1. [Pages 2–24](https://ev3lessons.com/RobotDesigns/instructions/NXTRov3r.pdf#page=2). Fit a dark L-beam to the inside of each drive motor, a white bent beam to the outside and an axle through each orange hub. Mirror the second side. Fit the small dark supports and the light grey bent outriggers with their short axles pointing outwards. Check that the wheel axles point away from each other as on page 24.
2. [Pages 25–32](https://ev3lessons.com/RobotDesigns/instructions/NXTRov3r.pdf#page=25). Slide the black connectors onto the grey cross axle. Join the two motor sides with this assembly and the long black axle. Build the white seven-hole front crossbeam with two light grey mounts and blue axle pins, then clip it between the white side beams.
3. [Pages 33–40](https://ev3lessons.com/RobotDesigns/instructions/NXTRov3r.pdf#page=33). Put the third NXT motor over the middle of the chassis, its orange hub facing the front. Use the two grey retaining pins and short axle at the support. Pass a long grey axle through the hub and add a bent grey arm on each side. Link their free ends with the second axle. Keep the arms parallel.
4. [Pages 41–50](https://ev3lessons.com/RobotDesigns/instructions/NXTRov3r.pdf#page=41). Add the tall bent side braces, grey corner connectors and white nine-hole crossbeam above the lift motor. Fit a tyre and rim on each drive axle with the spoke face outwards. Put an orange pointer outside each wheel.
5. [Pages 51–54](https://ev3lessons.com/RobotDesigns/instructions/NXTRov3r.pdf#page=51). Lay two white eleven-hole rails and two grey five-hole rails under the two white crossbars. Pin each bar at positions 1, 5, 7 and 11. The two grey rails must meet both crossbars at their end holes. Add four pins on the motor side and one at each free rail end. Attach the frame across the rear of the motors.
6. [Pages 55–68](https://ev3lessons.com/RobotDesigns/instructions/NXTRov3r.pdf#page=55). Place a bare rim on the rear axle between the two dark brackets. Join the light grey links with the red axles. Fit the swivel between the two black connectors using the tan pin. Secure it to the inner rear rails and add the two short dark beams above it. The rear rim has no tyre.
7. [Pages 69–75](https://ev3lessons.com/RobotDesigns/instructions/NXTRov3r.pdf#page=69). Press the four blue pins of the black connector pair through holes 3, 5, 9 and 11 of the white thirteen-hole beam. Fit the beam across the rear uprights. Seat the NXT brick on both upper crossbars with its motor sockets facing the fork.
8. [Pages 76–87](https://ev3lessons.com/RobotDesigns/instructions/NXTRov3r.pdf#page=76). Follow the leads from the two drive motors to C and B, then the lifting motor to A. Route them inside the supports and clear of the moving fork.
9. [Pages 88–94](https://ev3lessons.com/RobotDesigns/instructions/NXTRov3r.pdf#page=88). Put a blue axle pin in each of the light grey mounts. Join them through the ultrasonic sensor with two long blue pins. Hang the unit under the front crossbeam with both eyes facing forwards. Plug into input 4.
10. [Pages 95–106](https://ev3lessons.com/RobotDesigns/instructions/NXTRov3r.pdf#page=95). Facing the robot, put the downward-facing switch on your left. Use two pins on the same side of its dark L-beam and connect to input 3. Fit the forward-facing switch on your right with opposite-facing pins and connect to input 1. Check the cable loops and the difference in switch orientation on [page 109](https://ev3lessons.com/RobotDesigns/instructions/NXTRov3r.pdf#page=109).

## What to compare

Check all twelve blue 43093 pins. The cross ends seat in the dark L-beams and white bent outer beams on [pages 7–12](https://ev3lessons.com/RobotDesigns/instructions/NXTRov3r.pdf#page=7), in the light grey mounts under the front crossbeam on pages 32 and 90, and in the black rear brackets on page 71. The round ends face the receiving beams.

The 149 placements show the fork raised and the rear swivel straight. Check page 40 for the two fork axles, page 65 for the free rim and page 104 for the front-facing switch. The exact fork and pointer angles, seating depth of the switch mounts, hidden fasteners under the motors and swivel clearances are estimates. In particular, check the downward-facing switch against the floor before relying on its height. The camera views do not establish contact clearance.

## Check the reconstruction

Open [model.ldr](model.ldr) with an LDraw viewer and the official [parts library](https://library.ldraw.org/). To recreate the placement list, run `python -B assemble.py` in this folder with Python 3.11 or newer. [The generator](assemble.py) uses 20 LDraw units per stud. The drive axle midpoint is the origin, +Z points towards the fork and +Y points down. Each line beginning with 1 places one library part. The generator rejects duplicate placements and checks the rotation determinant.

This is a photographic reconstruction by Brick Studio. It has been compared with the source in rendered views only. It has no physical assembly test or full interference analysis. Use the source photos for cable routing. Flexible cables, their plugs and internal mechanisms are omitted.

© 2020 EV3Lessons.com. Original design and photographs by Ahmad Sahar, Tomafuwi Productions. Brick Studio's adapted placements and notes are shared under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). LDraw part files are referenced by name and retain their [own credits and terms](https://library.ldraw.org/).
