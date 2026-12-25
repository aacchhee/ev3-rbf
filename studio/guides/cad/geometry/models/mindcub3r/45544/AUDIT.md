# MINDCUB3R · Education 45544 + 45560

[David Gilday, Education v1.1](https://mindcuber.com/mindcub3r/MindCub3r-Ed-v1p1.pdf)

[Build](BUILD.md) · [Parts used here](INVENTORY.md) · [Editable placements](model.ldr) · [Reproduction](../../CLASSROOM.md)

David Gilday’s design is © 2015 David Gilday. See the [cover](https://mindcuber.com/mindcub3r/MindCub3r-Ed-v1p1.pdf#page=1), [original parts list](https://mindcuber.com/mindcub3r/MindCub3r-Ed-v1p1.pdf#page=2) and [finished pose](https://mindcuber.com/mindcub3r/MindCub3r-Ed-v1p1.pdf#page=135). The manual numbers count PDF pages from the cover. The original pages, code, stickers and cable artwork are external. The CAD and drawings here are an independent reconstruction. They include proposed connections and need a trial assembly.

## Reading this edition

Use the 45544 and 45560 combination shown in the Education guide. The base has longer beams and four larger tyres. The spindle carries three bushes. The distance sensor has two ultrasonic eyes, cams below them and a black panel crest. The red links under the eyes simplify the curved trim.

* Steps 1–10 establish the bed. Put the EV3 edge nearest you, fork left, scanner right. In the generator one unit equals a hole pitch, with X to the right, Y down and Z toward the back. Mark the centre shaft before closing the two rails. The rear rail splice, lugs on B, frame under A and foot retention are inferred. Trial-fit the rear socket and its lead before attaching the two uprights. If a pin bottoms out, check both faces against [the motor view](https://mindcuber.com/mindcub3r/MindCub3r-Ed-v1p1.pdf#page=19) before adding a second pin.
* Steps 11–16 reconstruct the tray. The 36-tooth wheel sits three pitches (60 LDU) from either 12-tooth pinion. Turn the two small shafts half a tooth (15°) to face a tooth into a valley. The LDraw motor depicts a fixed rotor. Index the actual output to the axle. On a seven-stud-wide deck pin the six slats together, pass the pair of 7L shafts through the inner blocks, then lock the outer blocks to the hub. The end rails use 7L axles and the side rails 5L. The feet at the short sides take 2L axles through the paired blocks. Test all four rail pairs for rocking before fitting the spindle and centre spacer. A 60 LDU centre distance is fixed by the stud pitch. In a sampled roll the faceted gear surfaces can overlap by roughly 0.18 LDU (0.07 mm). Check for binding in the real pair.
* Steps 17–21 show the fork at −48°. The left end of each 7-hole bearing rail carries the common 12L pivot. A two-pitch crank on A drives the second hole of each tail via holes 2 and 7 of a 7-hole rod. The 15-hole arms carry the return rods at their centres. The right ends of the bearing rails support the two short return cranks. Pin the tip elbows before inserting the 10L pressure shaft. Compare [the underside](https://mindcuber.com/mindcub3r/MindCub3r-Ed-v1p1.pdf#page=90). This is a proposed linkage with two closed loops per side. The original hidden pivots, trim attachment and crank phase still need side views at both limits.
* Steps 22–26 fit C below the H crossbar. Its side pins sit one hole above the 6L shaft. The projecting end picks up the lower brace. The top bridge lands on the last hole of the five-hole rail. The two blocks extend past that rail, so the blue pin and 10L pivot can pass across the gap. The two-pitch cranks drive hole 4 of each inner rocker through a three-pitch link. The four 13-hole arms keep the window facing down.
* Place the scanner wheel against the front support with two bushes behind it. The 12-tooth bevel faces up. Its reference point is 48 LDU below the 36-tooth axis. The latter wheel is set forward 20 LDU from the C shaft. These are offsets between part origins, including the backing and tooth depth. The pitch radii alone are 15 and 45 LDU. The tooth spacing is based on the pinned meshes. Check the seating of both hubs and the phase of the two output cranks before fitting the arms.
* Run the [joint check](../check_fit.py) for both editions. It checks the actual LDraw bores, directions and seating of key shafts, then samples 161 positions for each linkage. From −66° to −94.78° the scanner crank moves from 3.50° to 72.12°. The window midpoint, two pitches left of the attachment eye, moves from X = 5.88 to the centre. At the centre the nominal gap is 15.67 mm above a 56 mm gauge. On the fork the ideal cylindrical sleeve reaches the gauge at −40.055°, X = −1.82. These are geometry checks. Leave the fork up when scanning and return the scanner to the right before moving the fork.
* Steps 27–31 finish the face and controller. The mast is set back three pitches in this proposal to clear the test cube. The left extension sits on the short splice tie. Pin the right one to the rear rail. Keep the uprights six pitches apart and clip them to the keyed lower blocks. Recheck the distance window, nose trim, upright braces and EV3 support before loading. Panel angles, fastener depths and lower anchors are provisional. The rear housing, crown tips and fork may approach one another in motion.

## Wiring

[Final connections](https://mindcuber.com/mindcub3r/MindCub3r-Ed-v1p1.pdf#page=133) use 25 cm leads to large motor A (fork), large motor B (tray) and medium motor C (scanner). Run 35 cm from the ultrasonic sensor to 1 and 50 cm from the colour sensor to 2 for the original. The two project profiles expect colour on **3**. Select the port that matches the software in use. Free the loop at both ends of the scan. Five flexible leads are described in the steps and excluded from the CAD count.

## Kit differences

The study uses 91 short friction pins, 14 straight 5s, 17 straight 7s and 3 8L axles. The Education sheet lists 94, nine, seven and eight respectively. The study also substitutes links, bushes and panels in the crest. These are selected differences from the original list. Sort against the generated inventory, including the proposed colours, before starting. Extra stock is needed for this sequence. Do not assume that a single kit supplies the alternate bracing.

## Check the reference cube

Use a **56 mm** square gauge as a test assumption. For this check it is centred at X = Z = 0, from Y = −110 to −250 in LDraw units. The rails are 160 units apart on centre. Running the mesh test against the parked model finds zero penetrations at 56 mm and intersections with 24 parts of the side rails at 57 mm. The larger test intentionally exits with a failure. Measure the actual puzzle across each face. Leave the fork and scanner clear while lowering it. The 56 mm check also samples 33 positions of the fork beams and pressure bar, and 33 of the translated sensor shell. It measures 19.25 LDU minimum vertical separation of the sensor from the gauge, and 8.44 LDU minimum horizontal separation from the raised fork. The faceted sleeve retains 0.46 LDU at nominal cylinder contact. Bisection on the mesh finds first contact at −39.962°. The extra fraction of a degree is a computational probe. Stop at first contact by hand. The test excludes trim, simultaneous motion, cable loops, rounded puzzle corners, layer turns and insertion. It does not demonstrate a complete flip or optical calibration.

From the models folder with the pinned library available locally, run

```sh
python -B mindcub3r/45544/assemble.py
python -B classroom.py mindcub3r/45544 --render /path/to/build
python -B classroom.py mindcub3r/45544 --check
python -B mindcub3r/check_fit.py
node mindcub3r/check-cube.cjs /path/to/build 45544 56
```

The Education entry point imports the shared fixture generator and builds only this edition. The two output sets use separate page maps, component choices and local step lists. Real backlash, tolerances, support under load and powered motion require a trial build. No brick, motor, cable or physical puzzle has been tested.
