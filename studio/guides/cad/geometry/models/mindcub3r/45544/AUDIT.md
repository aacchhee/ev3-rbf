# MINDCUB3R · Education 45544 + 45560

[David Gilday, Education v1.1](https://mindcuber.com/mindcub3r/MindCub3r-Ed-v1p1.pdf)

[Build](BUILD.md) · [Parts used here](INVENTORY.md) · [Editable placements](model.ldr) · [Reproduction](../../CLASSROOM.md)

David Gilday’s design is © 2015 David Gilday. See the [cover](https://mindcuber.com/mindcub3r/MindCub3r-Ed-v1p1.pdf#page=1), [original parts list](https://mindcuber.com/mindcub3r/MindCub3r-Ed-v1p1.pdf#page=2) and [finished pose](https://mindcuber.com/mindcub3r/MindCub3r-Ed-v1p1.pdf#page=135). The manual numbers count PDF pages from the cover. The original pages, code, stickers and cable artwork are external. The CAD and drawings here are an independent reconstruction. They include proposed connections and need a trial assembly.

## Reading this edition

Use the 45544 and 45560 combination shown in the Education guide. The base has longer beams and four larger tyres. The spindle carries three bushes. The distance sensor has two ultrasonic eyes, cams below them and a black panel crest. The red links under the eyes simplify the curved trim.

* Steps 1–10 establish the bed. Put the EV3 edge nearest you, fork left, scanner right. In the generator one unit equals a hole pitch, with X to the right, Y down and Z toward the back. Mark the centre shaft before closing the two rails. The rear rail splice, lugs on B, frame under A and foot retention are inferred. Trial-fit the rear socket and its lead before attaching the two uprights. If a pin bottoms out, check both faces against [the motor view](https://mindcuber.com/mindcub3r/MindCub3r-Ed-v1p1.pdf#page=19) before adding a second pin.
* Steps 11–16 build the tray. The underside carries a 36-tooth gear flanked by 12-tooth gears on parallel axes. At 2.5 LDraw units per tooth of pitch diameter, their nominal centre distance is 60 units, three holes. Turn the empty table through a quarter turn in each direction. The rails must pass the spine and the bevels must stay seated. Retainers, slats, corner locks and axle stops are proposed. Fit the centre spacer during insertion, before closing the lower bearing.
* Steps 17–21 show the fork 48° above horizontal. Insert the transverse shaft ahead of the panels. A six-pitch link joins the yoke to the long side beam. Compare the hub and the two returns with [the underside](https://mindcuber.com/mindcub3r/MindCub3r-Ed-v1p1.pdf#page=90). Check that both crank ends move together and the bar sits flat across a cube. The absolute crank phase, fairing fasteners and the lower pivots need a side view with the crank at each end of travel.
* Steps 22–26 keep the four 13-hole arms parallel. The 7.2 by 9.6 stud offsets give 12 pitches from pin to pin. Fit the wheel before trapping the second frame. The tan gear drives across axes here. Its depth, the crank-to-arm joints and the tower connection need a close-up with the gear and cam on the same axis. Test the head by hand with the tray clear. Keep the sensor window down and the cable outside both link pairs.
* Steps 27–31 finish the face and controller. The mast is set back three pitches in this proposal to clear the test cube. Use the two rear extensions, with six pitches between uprights. Check that the hinged supports hold their angle. Recheck the distance window, nose trim, upright braces and EV3 support before loading. Panel angles, fastener depths and lower anchors are provisional. The rear housing, crown tips and fork may approach one another in motion.

## Wiring

[Final connections](https://mindcuber.com/mindcub3r/MindCub3r-Ed-v1p1.pdf#page=133) use 25 cm leads to large motor A (fork), large motor B (tray) and medium motor C (scanner). Run 35 cm from the ultrasonic sensor to 1 and 50 cm from the colour sensor to 2 for the original. The two project profiles expect colour on **3**. Select the port that matches the software in use. Free the loop at both ends of the scan. Five flexible leads are described in the steps and excluded from the CAD count.

## Kit differences

The study uses 110 short friction pins, 25 straight 5s, 17 straight 7s and seven 8L axles. The Education sheet lists 94, nine, seven and eight respectively. The study also uses an extra 11 and substitutes links, bushes and panels in the crest. These are selected differences from the original list. Sort against the generated inventory, including the proposed colours, before starting. Extra stock is needed for this sequence. Do not assume that a single kit supplies the alternate bracing.

## Check the reference cube

Use a **56 mm** square gauge as a test assumption. For this check it is centred at X = Z = 0, from Y = −110 to −250 in LDraw units. The rails are 160 units apart on centre. Running the mesh test against the parked model finds zero penetrations at 56 mm and intersections with 24 parts of the side rails at 57 mm. The larger test intentionally exits with a failure. Measure the actual puzzle across each face. Leave the fork and scanner clear while lowering it. This static test excludes cables, rounded corners, rotation, layer turns and the path into the tray.

From the models folder with the pinned library available locally, run

```sh
python -B mindcub3r/45544/assemble.py
python -B classroom.py mindcub3r/45544 --render /path/to/build
python -B classroom.py mindcub3r/45544 --check
node mindcub3r/check-cube.cjs /path/to/build 45544 56
```

The Education entry point imports the shared fixture generator and builds only this edition. The two output sets use separate page maps, component choices and local step lists. Geometry checks cannot confirm gear phase, real tolerances, support under load or motion. No brick, motor, cable or physical puzzle has been tested.
