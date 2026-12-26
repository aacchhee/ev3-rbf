# Driving Bas3 · 12-tooth lift variant

Start with Ahmad Sahar’s [design](https://ev3lessons.com/en/RobotDesigns.html#panel6), [picture](https://ev3lessons.com/RobotDesigns/images/DrivingBas3.jpg) and [original photo manual](https://ev3lessons.com/RobotDesigns/instructions/DrivingBas3.pdf). Check [page 89](https://ev3lessons.com/RobotDesigns/instructions/DrivingBas3.pdf#page=89) for the bare drive chassis and [pages 129–132](https://ev3lessons.com/RobotDesigns/instructions/DrivingBas3.pdf#page=129) for the completed EV3 Home robot with the lifting fork.

Original PDF SHA-256 `fa9e60004398c8cfa2ab9c72e1069d5c58d6b85edc1c1ac02fc6de871b8dc2b5`.

## Lift variation

The photographs on [page 93](https://ev3lessons.com/RobotDesigns/instructions/DrivingBas3.pdf#page=93) and [page 111](https://ev3lessons.com/RobotDesigns/instructions/DrivingBas3.pdf#page=111) use two 32072 knob wheels. The illustrated build instead uses **two black 32270 double bevel gears with 12 teeth each** in stages 26 and 31. Change both together. The [Home inventory, p. 47](https://www.lego.com/cdn/product-assets/product.bi.core.pdf/6124045.pdf#page=47) lists two 4177431. See [part identification](https://www.bricklink.com/v2/catalog/catalogitem.page?ccName=4177431&id=2103&idColor=11) and the [LDraw profile](https://library.ldraw.org/library/official/parts/32270.dat).

The two replacement gears preserve the 1:1 ratio, the two perpendicular axles, the one-stud seats and the fork geometry. At the pictured angle the gears are staggered by half a tooth modulo the 30° pitch. The motor gear seats against the motor face. The driven gear sits between the black T-beam and red joiner. Use both yellow half bushes outside the supports. The smooth Home joiner 59443 has the same axle socket depths as the ribbed 6538b shown here.

Run `python -B check_fit.py path/to/ldraw-library.zip` to test the seated gear meshes, insertion and sample a tooth pitch. The digital teeth clear at the illustrated angle but their surfaces cross at some intermediate angles. This is a static build guide. Disconnect power and check the actual travel by hand without forcing the gears. Loaded operation and the full range of motion are unverified.

## Build from loose parts

Use [the 37 stages](BUILD.md) or render [the standalone manual](manual.qmd) with `quarto render manual.qmd`. Start from loose Home parts. The drawings omit the three leads. The photographs show the B/C and A routing. This build is a reconstruction under review.

The [Home inventory](https://www.lego.com/cdn/product-assets/product.bi.core.pdf/6124045.pdf#page=47) includes the three red straight sleeves, both stop-axle sizes, yellow spacers, two black drive wheels and small grey rollers. Keep 5L plain axles separate from 4L and 8L stop axles. The two 5L shafts at the motor rails enter the outer halves of the red sleeves. The 3L axle seats in the inner halves and spans a one-stud gap. Leave two studs of each 5L axle outside its rail.

The numbers count the cover as page 1. Start with two bare EV3 large motors and the loose beams, connectors and axles in the photos. No assembled base is required.

1. [Pages 2–18](https://ev3lessons.com/RobotDesigns/instructions/DrivingBas3.pdf#page=2). Pin the long bent black beam to the first motor above the red hub. Fit the grey cross axle and red sleeve. Add the dark wheel axle, its black outside support and the lower bent outrigger with a short outward-facing axle at the tip.
2. [Pages 19–27](https://ev3lessons.com/RobotDesigns/instructions/DrivingBas3.pdf#page=19). Stand a light grey five-by-seven frame on its long edge. Put black pins in the second and sixth positions along the top. Fit blue axle pins and red right-angle connectors at the bottom corners. Attach the frame to the first side and fit the short central axle in the red sleeve.
3. [Pages 28–44](https://ev3lessons.com/RobotDesigns/instructions/DrivingBas3.pdf#page=28). Build the opposite motor side as a mirror image, keeping both motor sockets at the back. Join its red sleeve to the central axle and press the second side against the frame. Check that the front outriggers and both drive axles point outwards.
4. [Pages 45–59](https://ev3lessons.com/RobotDesigns/instructions/DrivingBas3.pdf#page=45). Turn the chassis over. Secure the underside frame with four red pins. Fit the small grey rollers in their forks under the long black rear beam. Add the two red brackets, with blue pins into the beam and black pins towards the motor housings. Attach the beam below the motor sockets.
5. [Pages 60–67](https://ev3lessons.com/RobotDesigns/instructions/DrivingBas3.pdf#page=60). Fit the upper red connectors and black L-beams above the motor sockets. Press the EV3 onto the front and rear supports, screen facing up and lettered motor sockets facing the front.
6. [Pages 68–89](https://ev3lessons.com/RobotDesigns/instructions/DrivingBas3.pdf#page=68). Pin each tall black brace to the EV3 and the motor side. Fit both black rims and tyres with the spoke faces outwards. Add the white pointers on the hub ends. Follow the leads to B and C, keeping the wheels clear.
7. [Pages 90–106](https://ev3lessons.com/RobotDesigns/instructions/DrivingBas3.pdf#page=90). Fit the first 12-tooth double bevel gear to the medium motor. Pass the axle through its raised lugs and add the red side connectors. Join a red split block and its centre lug with a vertical grey axle. Put both black pins on the motor side of the pivot. Fit the first black T-beam and outer L-beam.
8. [Pages 107–120](https://ev3lessons.com/RobotDesigns/instructions/DrivingBas3.pdf#page=107). Pass the short grey shaft through the side support and fit its yellow spacer and red sleeve. Join the longer black shaft and perpendicular 12-tooth double bevel gear. Build the mirror pivot and close the other side with its T-beam, L-beam and second yellow spacer.
9. [Pages 121–126](https://ev3lessons.com/RobotDesigns/instructions/DrivingBas3.pdf#page=121). Join equal grey axles in the red straight connector to make the tip crossbar. Fit it between the two long bent black arms. Slide their short ends onto the lift shaft outside the yellow spacers.
10. [Pages 127–132](https://ev3lessons.com/RobotDesigns/instructions/DrivingBas3.pdf#page=127). Attach the lead to the medium motor before sliding it into the upright frame. Fit the two red locking pins from opposite sides. Compare their position with [the close-up on page 131](https://ev3lessons.com/RobotDesigns/instructions/DrivingBas3.pdf#page=131).

## What to compare

Use the upper round hole nearest the hub in [the first motor view](https://ev3lessons.com/RobotDesigns/instructions/DrivingBas3.pdf#page=3). Keep the middle cross hole free. Seat the 8L and 4L axle flanges against the inner faces. Each stop takes up 2 LDraw units outside its bore. In [the first wheel](https://ev3lessons.com/RobotDesigns/instructions/DrivingBas3.pdf#page=75) and [its mirror](https://ev3lessons.com/RobotDesigns/instructions/DrivingBas3.pdf#page=83) turn the curved white tips outwards. The drawing leaves 8.5 units of each drive axle inside the pointer. Check grip and tyre clearance by hand.

Check all fourteen blue 43093 pins. The cross ends seat in the outer bent beams, the red 6536 elbows on page 24, the red rear brackets on pages 55 and 62, and the tips of the black uprights on page 69. The round ends go through the receiving holes. The elbows face up to meet the long blue pins through the side beams on [page 26](https://ev3lessons.com/RobotDesigns/instructions/DrivingBas3.pdf#page=26).

The 128 placements include the fork at one illustrative intermediate angle. Check the paired red sleeves on page 44, rear wheel brackets on page 59, raised motor lugs on page 97 and yellow spacers on page 120. The fork angle, pointer orientation, timing of the substitute gears, and pins hidden behind the red pivots are estimates. The scene does not establish backlash or freedom of movement.

## Check the reconstruction

Open [model.ldr](model.ldr) with an LDraw viewer and the official [parts library](https://library.ldraw.org/). To recreate the placement list, run `python -B assemble.py` in this folder with Python 3.11 or newer. [The generator](assemble.py) uses 20 LDraw units per stud. The drive axle midpoint is the origin, +Z points towards the fork and +Y points down. Each line beginning with 1 places one library part. The generator checks rotations and duplicate placements. Run `python -B check_build.py` to compare the stages, counts and transverse shafts. To regenerate the plates from the pinned LDraw ZIP in a scratch directory, run the following from this folder.

```sh
python -B ../guides.py driving-bas3 --render SCRATCH --write
python -B ../standalone.py driving-bas3 --parts SCRATCH --render
```

This is a photographic reconstruction by Brick Studio. It has been compared with the source in rendered views only. It has no physical assembly test or full interference analysis. Use the source photos for cable routing. Flexible cables, their plugs and internal mechanisms are omitted.

© 2020 EV3Lessons.com. Original design and photographs by Ahmad Sahar, Tomafuwi Productions. Brick Studio's adapted placements and notes are shared under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). LDraw part files are referenced by name and retain their [own credits and terms](https://library.ldraw.org/).
