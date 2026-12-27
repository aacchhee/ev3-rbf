# Drawing audit

## 1. Read the originals first

Start with Sanjay and Arvind Seshan’s descriptions and model pictures. Read the PDF pages and write down the new pieces, their side, hole positions, orientation and the parts still visible from earlier steps. Do this before reading the proposed checks below. Use the LXF to confirm hidden connections. The complete model has no assembly order. Record disagreements with the manual separately.

**ENTERPRISE** · [Original description](https://ev3lessons.com/en/RobotDesigns.html#panel4) · [Original picture](https://ev3lessons.com/RobotDesigns/images/enterprise.png) · [Full manual](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf) · [Original 3D model](https://ev3lessons.com/RobotDesigns/instructions/enterprise.lxf)

Original page images · [1](enterprise/page-1.webp) · [2](enterprise/page-2.webp) · [3](enterprise/page-3.png) · [4](enterprise/page-4.png) · [5](enterprise/page-5.png) · [6](enterprise/page-6.png) · [7](enterprise/page-7.png) · [8](enterprise/page-8.png)

**DISCOVERY** · [Original description](https://ev3lessons.com/en/RobotDesigns.html#panel7) · [Original picture](https://ev3lessons.com/RobotDesigns/images/discovery.png) · [Full manual](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf) · [Original 3D model](https://ev3lessons.com/RobotDesigns/instructions/discovery.lxf)

Original page images · [1](discovery/page-1.webp) · [2](discovery/page-2.webp) · [3](discovery/page-3.png) · [4](discovery/page-4.png) · [5](discovery/page-5.png) · [6](discovery/page-6.png) · [7](discovery/page-7.png) · [8](discovery/page-8.png)

For the other models start with the original links at the top of each inventory.

- [TRACK3R and Wytch3 chassis, TRACK3R side panels and spinner](cad-tracked/AUDIT.md)
- [Catalogue covers, full model views and photo windows](COVERS.md)
- [Triple Torque and Flipper step drawings and part trays](cad-steps/AUDIT.md)
- [DroidBot 2.0 photo sequence](cad-drive/DROIDBOT-STEPS.md)
- [Driving Bas3 and NXT Rov3r details](cad-bases/AUDIT.md)
- [Wytch3, Roost3r and East3r Bunny details](cad-animals/AUDIT.md)
- [Endeavour, Compact Bot, Triple Torque and DroidBot 2](cad-drive/AUDIT.md)
- [NXT Camp Bot, NXTBot and Cyberbot](cad-nxt/README.md)
- [Four-wheel and Flipper Sumo](../cad/sumo/README.md)

- [Wytch3 original description](https://ev3lessons.com/en/RobotDesigns.html#panel21) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/wytch3.pdf#page=80) · [loose pieces](ev3lessons/wytch3/79.webp) · [joint](ev3lessons/wytch3/80.webp) · [mounted](ev3lessons/wytch3/81.webp)

## 2. Compare each picture

For [Wytch3 page 80](cad-drive/wytch3-80.png) compare the two matching red 32184 connectors and blue 43093 axle pins with the three photographs. Each cross axle goes into an end hole. Both round pin ends stay exposed. This is a manual reconstruction from the photos, with no LXF. After preparing the pilot geometry, run `node studio/guides/cad/wytch3.cjs`.

See [per-picture screening](ev3lessons/quality.csv), [photographic source measurements](ev3lessons/photos-base.md) and [obscured connections](ev3lessons/photos-animals.md). The [alternate views](../related.json) link to nearby originals without inferring hidden joints.

These instructions and checks are our interpretation. The source drawings have no equivalent prose for every step. Each assembly retains all earlier pieces. Reference numbers in backticks are LXF Part refIDs, not part numbers. Each detail uses only the listed references. Compare front and back views before calling a part missing.

The printed parts, assemblies and insets are too small for a high-density tablet. Dimensions below give approximate original pixel bounds for each view. New parts have a 640 px long edge, assemblies 1440 px and insets 900 px except for the final underside view. Each part link displays one piece. Counts are separate text.

Rebuild using the [rendering instructions](../cad/README.md), [camera and step table](../cad/plates.json) and [parts inventory](../cad/step-parts.json). Use [the other guide sources](ev3lessons/CREDITS.md) for catalogue pages that have no CAD substitution.

### enterprise 1

[Original page 3](enterprise/page-3.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=3) · [Four languages](_enterprise.qmd#L20) · parts 592×180, build 294×292

Pin the two large motors to the rectangular frame with four red stop pins. The red hubs of both motors are at one end, the cable sockets at the other. On each side, find the red pin nearest the cable sockets. Push the cross-shaped end of a blue pin into its hollow end. The round blue end sticks out, as in the close-up. **Check** — Both red hubs face out. Page 3 shows two red stop pins per side. The axle end of the blue pin sits in the cross-shaped hole of the red stop, and its round end sticks out.

4 × [32054](cad/32054.png), 2 × [43093](cad/43093.png), 2 × [95658](cad/95658.png), 1 × [64178](cad/64178.png) · [Assembly](cad/enterprise-1.png) · camera `y` · added `1 52 54 55 56 57 58 59 80`

- [Detail 1](cad/enterprise-1-d1.png) · camera `a` · `54 55 56`

### enterprise 2

[Original page 3](enterprise/page-3.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=3) · [Four languages](_enterprise.qmd#L25) · parts 114×178, build 294×282

Pin the black five-hole beam to the rear of the frame with two black pins, one in each end hole. Push two blue pins into the holes next to them. The cross-shaped blue ends point out to the rear. **Check** — The five-hole beam spans the rear. The two blue axle ends point to the rear, away from the red hubs.

1 × [32316](cad/32316.png), 2 × [43093](cad/43093.png), 2 × [2780](cad/2780.png) · [Assembly](cad/enterprise-2.png) · camera `y` · added `48 50 51 53 89`

### enterprise 3

[Original page 3](enterprise/page-3.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=3) · [Four languages](_enterprise.qmd#L30) · parts 214×228, build 420×256

Join the L-shaped beam to the long black beam with two black pins. Put two more black pins in the short arm, as in the small picture. Now set the motors down with the rectangular frame underneath. Look at them from behind, with the red hubs pointing away from you. Push the bottom hole of the long beam onto the round blue pin on the left. **Check** — The upright reaches above the motors. Its top bends over the brick position.

1 × [40490](cad/40490.png), 1 × [32526](cad/32526.png), 4 × [2780](cad/2780.png) · [Assembly](cad/enterprise-3.png) · camera `b` · added `81 92 93 94 95 96`

- [Detail 1](cad/enterprise-3-d1.png) · camera `b` · `81 92 93 94 95 96`

### enterprise 4

[Original page 3](enterprise/page-3.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=3) · [Four languages](_enterprise.qmd#L35) · parts 496×384, build 486×386

Put the batteries in the EV3 brick first, because later the motors cover the lid. Hold the brick over the motors. The display faces up and ports 1 to 4 are above the red hubs. Push the brick sideways onto the two black pins at the top of the upright. Then build the bent support from the small pictures. Push its four pin ends into the brick and the motor from the same side as the upright. The last small picture shows that side. **Check** — The display is on top. The brick slides sideways onto the upright. The bent support then goes in from the same side as the first upright, which the last detail shows.

1 × [32523](cad/32523.png), 1 × [43093](cad/43093.png), 1 × [6558](cad/6558.png), 1 × [32009](cad/32009.png), 3 × [2780](cad/2780.png), 1 × [95646](cad/95646.png) · [Assembly](cad/enterprise-4.png) · camera `a` · added `23 26 27 29 76 77 78 79`

- [Detail 1](cad/enterprise-4-d1.png) · camera `c` · `76 77 78 79`
- [Detail 2](cad/enterprise-4-d2.png) · camera `c` · `26 27 29 76 77 78 79`
- [Detail 3](cad/enterprise-4-d3.png) · camera `d` · `all`

### enterprise 5

[Original page 3](enterprise/page-3.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=3) · [Four languages](_enterprise.qmd#L40) · parts 174×298, build 440×374

Build the second upright as a mirror image of the first. Push it on from the other side. The bottom hole goes onto the round blue pin and the two black pins at the top go into the brick. **Check** — Both rear uprights now stand beside the cable sockets. Check their top bends against each other.

1 × [40490](cad/40490.png), 1 × [32526](cad/32526.png), 4 × [2780](cad/2780.png) · [Assembly](cad/enterprise-5.png) · camera `c` · added `37 38 39 40 98 99`

- [Detail 1](cad/enterprise-5-d1.png) · camera `c` · `37 38 39 40 98 99`

### enterprise 6

[Original page 3](enterprise/page-3.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=3) · [Four languages](_enterprise.qmd#L45) · parts 174×388, build 494×388

Build the second bent support as a mirror image of the first. Push its four pin ends into the brick and the motor on this side. **Check** — A matching bent brace now supports each side of the brick.

1 × [32523](cad/32523.png), 1 × [43093](cad/43093.png), 1 × [6558](cad/6558.png), 1 × [32009](cad/32009.png), 3 × [2780](cad/2780.png) · [Assembly](cad/enterprise-6.png) · camera `c` · added `24 25 28 100 101 102 103`

- [Detail 1](cad/enterprise-6-d1.png) · camera `c` · `100 101 102 103`
- [Detail 2](cad/enterprise-6-d2.png) · camera `c` · `24 25 28 100 101 102 103`

### enterprise 7

[Original page 4](enterprise/page-4.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=4) · [Four languages](_enterprise.qmd#L56) · parts 118×172, build 358×422

Push two black pins into the short arm of an L-shaped beam, as in the small picture. Pin it to the outside of the upright on the USB side. Its lower edge is level with the bottom of the upright and its long arm points to the rear. **Check** — Only one rear L is installed. The detail shows its two black pins. Its long arm points past the motor sockets.

1 × [32526](cad/32526.png), 2 × [2780](cad/2780.png) · [Assembly](cad/enterprise-7.png) · camera `c` · added `41 42 97`

- [Detail 1](cad/enterprise-7-d1.png) · camera `b` · `41 42 97`

### enterprise 8

[Original page 4](enterprise/page-4.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=4) · [Four languages](_enterprise.qmd#L61) · parts 118×172, build 420×382

Turn the robot around. Pin the second L-shaped beam to the other upright in the same way. Both long arms point to the rear and are level. **Check** — The two free axle holes at the back are level.

1 × [32526](cad/32526.png), 2 × [2780](cad/2780.png) · [Assembly](cad/enterprise-8.png) · camera `d` · added `82 83 91`

- [Detail 1](cad/enterprise-8-d1.png) · camera `c` · `82 83 91`

### enterprise 9

[Original page 4](enterprise/page-4.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=4) · [Four languages](_enterprise.qmd#L66) · parts 176×210, detail 236×138, build 416×384

Make two identical rails from the long black beams. Put a blue pin in the second hole from the rear and a black pin in the third hole from the front. The cross-shaped blue end sticks out. Slide the rails in from the front, between the two motors, with the pins pointing outwards. Push each blue end into the cross-shaped hole in the raised part on top of the motor beside it. **Check** — Both rails run between the hubs and their pins point outwards. Each blue axle end sits in the cross-shaped hole on top of a motor.

2 × [40490](cad/40490.png), 2 × [43093](cad/43093.png), 2 × [2780](cad/2780.png) · [Assembly](cad/enterprise-9.png) · camera `a` · added `7 8 9 61 67 68`

- [Detail 1](cad/enterprise-9-d1.png) · camera `a` · `7 8 9 61 67 68`

### enterprise 10

[Original page 4](enterprise/page-4.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=4) · [Four languages](_enterprise.qmd#L71) · parts 98×122, build 428×414

Push a short dark grey axle from the outside through the last hole of each long arm. The wide end of the axle stays outside. Slide a yellow half bush onto each axle on the inside. **Check** — A half bush is between each outer support and the space for the rim. Neither bush is on the external face.

2 × [32123a](cad/32123a.png), 2 × [87083](cad/87083.png) · [Assembly](cad/enterprise-10.png) · camera `c` · added `43 44 84 85`

### enterprise 11

[Original page 4](enterprise/page-4.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=4) · [Four languages](_enterprise.qmd#L76) · parts 122×232, build 332×416

Slide a black rim onto each rear axle. The deep side of the rim faces the middle of the robot, as in the small picture. These two rims stay without tyres. If a rim hits the black beam in the middle, pull the axle out a little. Hold the rim against the yellow half bush and push the axle back through it. Push a long red connector onto the end of each axle, then a short red axle into the other end of each connector. The short axles point towards the middle. **Check** — The two rear rims stay bare, with the deep side towards the middle of the robot. Both short red axles point into the gap.

2 × [56145](cad/56145.png), 2 × [32062](cad/32062.png), 2 × [32034](cad/32034.png) · [Assembly](cad/enterprise-11.png) · camera `rear` · added `45 46 47 86 87 88`

- [Detail 1](cad/enterprise-11-d1.png) · camera `b` · `43 44 84 85 45 46 47 86 87 88`

### enterprise 12

[Original page 5](enterprise/page-5.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=5) · [Four languages](_enterprise.qmd#L81) · parts 68×76, build 332×428

Take one L-shaped beam off again together with its wheel. Push a red angle connector onto the blue pin at the rear. Put the L-shaped beam back so that the short red axle slides into the round hole of the connector. Do the same on the other side. The small pictures show the finished joint. **Check** — Two red connectors join the projecting blue pins to the short red axles. A connector cannot slide straight on while the axle is in the way, so the L beam comes off first.

2 × [32013](cad/32013.png) · [Assembly](cad/enterprise-12.png) · camera `rear` · added `49 90`

- [Detail 1](cad/enterprise-12-d1.png) · camera `b` · `48 50 89 49 90`
- [Detail 2](cad/enterprise-12-d2.png) · camera `b` · `48 50 89 49 90 41 42 97 43 44 45 46 47 82 83 91 84 85 86 87 88`

### enterprise 13

[Original page 5](enterprise/page-5.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=5) · [Four languages](_enterprise.qmd#L86) · parts 114×128, build 332×378

Push a light grey axle into each red hub from the outside. The axle is as long as five holes. Stop when its inner end is level with the inside of the hub. Then 16 mm sticks out, as long as two holes. Slide a yellow half bush onto each axle, close to the hub. **Check** — The two drive axles project equally. Look for a yellow half bush at each hub.

2 × [32123a](cad/32123a.png), 2 × [32073](cad/32073.png) · [Assembly](cad/enterprise-13.png) · camera `front` · added `2 3 62 63`

### enterprise 14

[Original page 5](enterprise/page-5.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=5) · [Four languages](_enterprise.qmd#L91) · parts 144×308, build 474×454

Push a tyre onto a rim. The deep side of the rim faces out. Slide the wheel onto the axle on the USB side and lock it with a yellow half bush. **Check** — Only one large tyre is fitted. The opposite drive axle remains exposed. The deep side of the rim faces out.

1 × [44309](cad/44309.png), 1 × [32123a](cad/32123a.png), 1 × [56145](cad/56145.png) · [Assembly](cad/enterprise-14.png) · camera `c` · added `4 5 6`

### enterprise 15

[Original page 5](enterprise/page-5.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=5) · [Four languages](_enterprise.qmd#L96) · parts 146×306, build 474×452

Fit the second wheel on the other side in the same way. Leave a small gap so that neither tyre rubs against the robot. For your own programs: the wheel diameter is 43.2 mm and the track width about 97 mm. **Check** — Both outer half bushes retain their wheels. Check tyre clearance on both sides.

1 × [44309](cad/44309.png), 1 × [32123a](cad/32123a.png), 1 × [56145](cad/56145.png) · [Assembly](cad/enterprise-15.png) · camera `b` · added `64 65 66`

### enterprise 16

[Original page 6](enterprise/page-6.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=6) · [Four languages](_enterprise.qmd#L107) · parts 196×186, build 440×502

Turn the robot over. Take the new, smaller rectangular frame. Put two black pins in the outer holes on one of its long edges, as in the first small picture. Pull both black rails a little towards the middle until their blue pins come out of the motors. Slide the frame over the front ends of the rails. Press its two pins into the underside of the EV3 brick. Now push the rails outwards again. Their black pins go into the sides of the frame and their blue pins back into the motors. **Check** — Look underneath. Two black pins join the top bar of the 5 × 7 frame to the underside of the EV3 brick. The black pins of the rails go into the sides of the frame.

1 × [64179](cad/64179.png), 2 × [2780](cad/2780.png) · [Assembly](cad/enterprise-16.png) · camera `j` · added `19 22 30`

- [Detail 1](cad/enterprise-16-d1.png) · camera `a` · `19 22 30`
- [Detail 2](cad/enterprise-16-d2.png) · camera `a` · `19 22 30 7 8 9 61 67 68`

### enterprise 17

[Original page 6](enterprise/page-6.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=6) · [Four languages](_enterprise.qmd#L112) · parts 104×150, build 470×446

Set the robot on its wheels. Pin a small L-shaped beam to the outside of each rail with two black pins. Use the two front holes of the rail. The long arms point down. **Check** — Two brackets drop down on the outside of the rails. Their spacing leaves room for the motor.

2 × [32140](cad/32140.png), 4 × [2780](cad/2780.png) · [Assembly](cad/enterprise-17.png) · camera `a` · added `69 73 74 75 116 120`

### enterprise 18

[Original page 6](enterprise/page-6.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=6) · [Four languages](_enterprise.qmd#L117) · build 478×452

Compare the rear of your robot with the pictures. You need no new parts. Seen from behind, connect the left motor to port B and the right motor to port C. The two cables cross, because port C is to the left of port B. The base is now ready for the sensors. **Check** — Rear check only. This unnumbered view adds no pieces. The detail shows ports D, C, B and A from left to right above the two motor sockets, so the cables for B (left) and C (right) cross.

No new parts · [Assembly](cad/enterprise-18.png) · camera `c` · added `none`

- [Detail 1](cad/enterprise-18-d1.png) · camera `back` · `all`

### enterprise 19

[Original page 7](enterprise/page-7.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=7) · [Four languages](_enterprise.qmd#L128) · parts 142×410, detail 176×134, build 518×442

Build the touch sensor and its small L-shaped beam as in the small picture. Pin it to the bent support on the USB side. Use the fifth and sixth holes from the top. The red button faces forward and must spring back freely. Connect the sensor to port 1. **Check** — The touch button faces forward. Do not mistake the cable socket for the button.

1 × [32140](cad/32140.png), 1 × [43093](cad/43093.png), 1 × [95648](cad/95648.png), 3 × [2780](cad/2780.png) · [Assembly](cad/enterprise-19.png) · camera `c` · added `10 14 104 105 106 107`

- [Detail 1](cad/enterprise-19-d1.png) · camera `d` · `10 14 104 105 106 107`

### enterprise 20

[Original page 7](enterprise/page-7.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=7) · [Four languages](_enterprise.qmd#L133) · parts 180×338, detail 184×172, build 558×446

Build the infrared sensor in the same way. Pin it to the bent support on the other side. Again use the fifth and sixth holes from the top. The dark window faces forward and stays clear. Connect the sensor to port 4. **Check** — The IR receiver sits opposite the touch sensor. Its front window is visible.

1 × [32140](cad/32140.png), 1 × [43093](cad/43093.png), 1 × [95654](cad/95654.png), 3 × [2780](cad/2780.png) · [Assembly](cad/enterprise-20.png) · camera `b` · added `31 32 33 34 35 36`

- [Detail 1](cad/enterprise-20-d1.png) · camera `c` · `31 32 33 34 35 36`

### enterprise 21

[Original page 7](enterprise/page-7.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=7) · [Four languages](_enterprise.qmd#L138) · parts 142×244, detail 134×148, build 558×442

Pin the first colour sensor to the outside of the small L-shaped beam at the front, on the same side as the touch sensor. Use the two middle holes. The lens points at the floor. The colour sensor and the infrared sensor stick out further than the red button, so a flat wall does not press the button. Connect the colour sensor to port 3. **Check** — The first downward lens sits below the touch sensor side, as on page 7. The infrared side is still free.

1 × [43093](cad/43093.png), 1 × [95650](cad/95650.png), 1 × [2780](cad/2780.png) · [Assembly](cad/enterprise-21.png) · camera `a` · added `117 118 119`

- [Detail 1](cad/enterprise-21-d1.png) · camera `c` · `117 118 119`

### enterprise 22

[Original page 7](enterprise/page-7.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=7) · [Four languages](_enterprise.qmd#L143) · parts 142×306, detail 148×140, build 432×534

The gyro sensor is an extra part. It is not in set 31313. To use one, turn the robot over and build the mount from the small picture. The arrows on the sensor face the EV3 brick. Bring the sensor in behind the front frame. Push its two round blue ends forward into the frame bar that is farthest from the brick. Then set the robot on its wheels again. Connect the sensor to port 2. **Check** — From below, check the gyro orientation between its two red mounts. Both round blue ends enter the lower frame bar from behind. The first colour sensor is on the touch sensor side.

1 × [99380](cad/99380.png), 2 × [43093](cad/43093.png), 1 × [6558](cad/6558.png), 2 × [32034](cad/32034.png) · [Assembly](cad/enterprise-22.png) · camera `j` · added `110 111 112 113 114 115`

- [Detail 1](cad/enterprise-22-d1.png) · camera `c` · `110 111 112 113 114 115`

### enterprise 23

[Original page 8](enterprise/page-8.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=8) · [Four languages](_enterprise.qmd#L154) · parts 196×352, detail 204×176, build 404×506

For a powered attachment, fit the pins and the two red connectors to the medium motor as in the small picture. Turn the robot over. Press the two round blue ends into the bar of the front frame that is farthest from the brick. The red part that the motor turns faces the front. Then set the robot on its wheels again. The motor hangs only 1 to 2 mm above the floor, so drive on a flat, hard surface. Connect the medium motor to port A. **Check** — The medium motor sits between the rails. Two round blue ends enter the lower frame bar from below. The red output faces the front.

2 × [42003](cad/42003.png), 4 × [43093](cad/43093.png), 1 × [99455](cad/99455.png), 2 × [2780](cad/2780.png) · [Assembly](cad/enterprise-23.png) · camera `m` · added `12 13 15 16 17 18 20 21 109`

- [Detail 1](cad/enterprise-23-d1.png) · camera `c` · `12 13 15 16 17 18 20 21 109`

### enterprise 24

[Original page 8](enterprise/page-8.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=8) · [Four languages](_enterprise.qmd#L159) · parts 142×244, detail 120×152, build 522×460

The version with two colour sensors needs one extra sensor. Pin it to the small L-shaped beam on the infrared side, at the same height as the first one. In Brick Studio, connect this sensor to port 1 and the one beside the touch sensor to port 3. The touch sensor is then not connected. **Check** — Two colour lenses face down at matching heights. The second one is on the infrared side. Use the dual sensor port assignment.

1 × [43093](cad/43093.png), 1 × [95650](cad/95650.png), 1 × [2780](cad/2780.png) · [Assembly](cad/enterprise-24.png) · camera `d` · added `70 71 72`

- [Detail 1](cad/enterprise-24-d1.png) · camera `c` · `70 71 72`

### discovery 1

[Original page 3](discovery/page-3.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=3) · [Four languages](_discovery.qmd#L20) · parts 786×252, build 290×250

Pin the two large motors to the rectangular frame with four red stop pins. Line up the red wheel hubs. On each side, find the red pin nearest the cable sockets. Push the cross-shaped end of a blue pin into its hollow end. The round blue end sticks out, as in the close-up. **Check** — Both wheel hubs line up. Page 3 shows the axle end of each blue pin in the cross-shaped hole of the red stop pin, with the round blue end out.

4 × [32054](cad/32054.png), 2 × [43093](cad/43093.png), 1 × [64178](cad/64178.png), 2 × [95658](cad/95658.png) · [Assembly](cad/discovery-1.png) · camera `u` · added `6 8 104 105 106 120 121 122 129`

- [Detail 1](cad/discovery-1-d1.png) · camera `d` · `104 105 120`

### discovery 2

[Original page 3](discovery/page-3.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=3) · [Four languages](_discovery.qmd#L25) · parts 168×262, build 340×276

Turn the motors over, so that the frame is underneath. Push the long light grey axle through the cross-shaped middle hole of the raised part on top of each motor. Put five black pins into a white L-shaped beam, as in the small picture. Three pins point towards the middle of the robot and two point outwards. Slide the end hole of the long arm onto the axle and pin the beam to the outside of the motor. The other end of the axle stays free. **Check** — Only one white angle is fitted. The detail shows three pins pointing inwards and two outwards. The long axle spans the gap with its other end exposed.

1 × [60485](cad/60485.png), 1 × [32526](cad/32526w.png), 5 × [2780](cad/2780.png) · [Assembly](cad/discovery-2.png) · camera `c` · added `7 16 24 27 131 132 83`

- [Detail 1](cad/discovery-2-d1.png) · camera `a` · `16 24 27 83 131 132`

### discovery 3

[Original page 3](discovery/page-3.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=3) · [Four languages](_discovery.qmd#L30) · parts 234×274, detail 176×336, build 344×270

Take the smaller rectangular frame. Fix two black T-shaped beams to it with two black pins and two long blue pins, as in the small pictures. Put two more black pins in the top edge, pointing up. Push the frame sideways onto the two free pins of the white beam. The frame stands upright in front of the motors and the T-shaped beams face forward. **Check** — The front frame stands upright. Check for two black pins projecting from its top edge and for both black T beams at the bottom.

1 × [64179](cad/64179.png), 2 × [60484](cad/60484.png), 2 × [6558](cad/6558.png), 4 × [2780](cad/2780.png) · [Assembly](cad/discovery-3.png) · camera `c` · added `28 29 30 56 57 58 67 74 130`

- [Detail 1](cad/discovery-3-d1.png) · camera `c` · `28 29 57 74 130`
- [Detail 2](cad/discovery-3-d2.png) · camera `c` · `28 29 57 74 130 30 56 58 67`

### discovery 4

[Original page 3](discovery/page-3.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=3) · [Four languages](_discovery.qmd#L35) · parts 68×70, build 352×268

Put three black pins on the other side for the next white beam. One goes into the motor, in the hole in front of the long axle. Two go into the two lower holes in the side of the front frame. **Check** — One pin projects from the exposed motor side and two from the upright frame. Preserve both top pins.

3 × [2780](cad/2780.png) · [Assembly](cad/discovery-4.png) · camera `c` · added `23 72 73`

### discovery 5

[Original page 3](discovery/page-3.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=3) · [Four languages](_discovery.qmd#L40) · parts 116×174, build 344×266

Push the second white L-shaped beam onto the three pins and the end of the long axle. Put the two new black pins into its long arm so that they point outwards, just as on the first side. You will need them later. **Check** — Both white angles now meet the transverse axle. Two black pin ends project from each side.

1 × [32526](cad/32526w.png), 2 × [2780](cad/2780.png) · [Assembly](cad/discovery-5.png) · camera `c` · added `17 26 88`

### discovery 6

[Original page 3](discovery/page-3.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=3) · [Four languages](_discovery.qmd#L45) · parts 86×168, detail 172×128, build 344×270

Put two blue pins and one black pin into each black three-hole connector, as in the small picture. Lift the robot and look at its back from below, as in the large picture. Put one connector on each motor. Its black pin goes into the middle hole below the cable socket. The round blue ends point down. **Check** — Two black connectors sit beneath the motor sockets. Each has two blue pins with their round ends down.

4 × [43093](cad/43093.png), 2 × [32184](cad/32184.png), 2 × [2780](cad/2780.png) · [Assembly](cad/discovery-6.png) · camera `v` · added `112 113 114 115 116 117 127 128`

- [Detail 1](cad/discovery-6-d1.png) · camera `c` · `112 113 114 115 116 117 127 128`

### discovery 7

[Original page 3](discovery/page-3.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=3) · [Four languages](_discovery.qmd#L50) · parts 172×318, detail 192×266, build 346×344

Press the steel ball firmly into the dark grey socket. Then build the ball caster in the order of the first three small pictures. Take the two black connectors from step 6 off again. Push their blue pins into the top of the grey connectors, as in the fourth small picture. Now push everything onto the rear of the robot together. The black pins go into the motors and the grey pins into the frame. Check that the ball rolls. **Check** — The ball sits between the red arms. Follow the axle through both arms and check that the ball is free. The grey connectors cannot slide on while the black ones are fixed, so the last detail joins them first.

1 × [99948](cad/99948.png), 1 × [92911](cad/92911.png), 2 × [32140](cad/32140r.png), 1 × [4519](cad/4519.png), 2 × [55615](cad/55615.png), 1 × [6558](cad/6558.png) · [Assembly](cad/discovery-7.png) · camera `d` · added `107 108 109 110 111 118 119 155`

- [Detail 1](cad/discovery-7-d1.png) · camera `c` · `107 110 111 119`
- [Detail 2](cad/discovery-7-d2.png) · camera `c` · `107 110 111 119 118 155`
- [Detail 3](cad/discovery-7-d3.png) · camera `c` · `107 110 111 119 118 155 108 109`
- [Detail 4](cad/discovery-7-d4.png) · camera `c` · `107 110 111 119 118 155 108 109 112 113 114 115 116 117 127 128`

### discovery 8

[Original page 4](discovery/page-4.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=4) · [Four languages](_discovery.qmd#L61) · parts 88×124, build 346×344

Put two blue pins into each black three-hole connector. Push the round blue ends into the two outer holes above the cable socket of each motor. The middle hole of the connector points up. **Check** — Directly above each cable socket, a black three-hole connector has blue ends and an open centre. Two black pins still project above the distant frame.

4 × [43093](cad/43093.png), 2 × [32184](cad/32184.png) · [Assembly](cad/discovery-8.png) · camera `d` · added `10 11 12 13 14 15`

### discovery 9

[Original page 4](discovery/page-4.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=4) · [Four languages](_discovery.qmd#L66) · parts 176×168, detail 170×264, build 346×320

Lay the two light grey nine-hole beams on top of each other and join them with three black pins. Put two black pins in the bottom and four in the top, as in the small pictures. Press the two bottom pins into the middle holes of the black connectors. **Check** — Join the two long beams at the rear. Check the four upward pin ends along the top.

2 × [40490](cad/40490g.png), 9 × [2780](cad/2780.png) · [Assembly](cad/discovery-9.png) · camera `c` · added `89 90 91 92 93 94 95 96 97 98 99`

- [Detail 1](cad/discovery-9-d1.png) · camera `c` · `92 93 94 91 95 96`
- [Detail 2](cad/discovery-9-d2.png) · camera `c` · `89 90 91 92 93 94 95 96 97 98 99`

### discovery 10

[Original page 4](discovery/page-4.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=4) · [Four languages](_discovery.qmd#L71) · parts 350×392, build 356×400

Put the battery in the EV3 brick first, because later the motors are in the way. Put two long blue pins into each red three-hole beam. Push one red beam onto each side of the brick, near ports 1 to 4. Press the brick down onto the six upright black pins. The display faces up and ports A to D face the front. **Check** — The display faces up. Each red side connector takes two blue pins, including the far pair.

2 × [32523](cad/32523r.png), 1 × [95646](cad/95646.png), 4 × [6558](cad/6558.png) · [Assembly](cad/discovery-10.png) · camera `c` · added `75 100 101 102 124 125 126`

### discovery 11

[Original page 4](discovery/page-4.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=4) · [Four languages](_discovery.qmd#L76) · parts 234×310, build 356×398

Push a 13-hole beam onto the blue pins at the rear on each side. Its bottom hole goes onto the blue pin from step 1. Pin an 11-hole beam to each side of the brick at the front with two black pins. Its bottom hole goes onto the rear one of the two free black pins on the white beam. **Check** — Each side has a 13-hole rear beam and an 11-hole front beam. The pins on the far side may be hidden.

2 × [41239](cad/41239.png), 2 × [32525](cad/32525.png), 4 × [2780](cad/2780.png) · [Assembly](cad/discovery-11.png) · camera `c` · added `81 82 84 85 86 87 103 123`

### discovery 12

[Original page 4](discovery/page-4.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=4) · [Four languages](_discovery.qmd#L81) · parts 262×168, build 416×408

Push the long white crossbeam onto the two blue pins at the front. It sticks out by the same length on both sides. **Check** — The long white beam extends beyond the front frame on both sides.

1 × [32278](cad/32278.png) · [Assembly](cad/discovery-12.png) · camera `c` · added `59`

### discovery 13

[Original page 5](discovery/page-5.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=5) · [Four languages](_discovery.qmd#L86) · parts 306×398, detail 390×424, build 436×492

Push each tyre onto a rim. Slide a white pointed piece onto a dark grey axle, up to its wide end. Add the wheel, a light grey bush and a light grey five-hole beam. The axle goes through the fourth hole from the top of the beam. Push the axle into the red hub and the top hole of the beam onto the free black pin. The last small picture shows this without the wheel. Do the same on the other side. **Check** — Follow the wheel stack from each outer spacer to the inner five-hole beam. The last detail shows the top hole of the beam on the black pin. Check the opposite side separately.

2 × [41897](cad/41897.png), 2 × [56908](cad/56908.png), 2 × [6590](cad/6590.png), 2 × [41669](cad/41669.png), 2 × [55013](cad/55013.png), 2 × [32316](cad/32316g.png) · [Assembly](cad/discovery-13.png) · camera `c` · added `0 1 2 3 4 18 19 20 21 22 25 133`

- [Detail 1](cad/discovery-13-d1.png) · camera `c` · `18 19`
- [Detail 2](cad/discovery-13-d2.png) · camera `c` · `18 19 20 21 22`
- [Detail 3](cad/discovery-13-d3.png) · camera `a` · `18 19 20 21 22 25`
- [Detail 4](cad/discovery-13-d4.png) · camera `c` · `0 1 2 3 4 133`
- [Detail 5](cad/discovery-13-d5.png) · camera `d` · `6 16 83 132 133 0 1`

### discovery 14

[Original page 6](discovery/page-6.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=6) · [Four languages](_discovery.qmd#L97) · parts 340×490, detail 270×858

Now build a module with the medium motor on the table. Take two black three-hole connectors. Push the cross-shaped ends of two blue pins into the outer holes of each one. The round blue ends of the two connectors point towards each other. **Check** — Each connector has two blue pins in its end holes with the round ends out. The two connectors mirror each other.

2 × [32184](cad/32184.png), 4 × [43093](cad/43093.png) · [Assembly](cad/discovery-14.png) · camera `c` · added `40 41 42 43 44 45`

### discovery 15

[Original page 6](discovery/page-6.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=6) · [Four languages](_discovery.qmd#L102) · parts 340×490, detail 270×858

Hold the medium motor so that its two raised parts with holes are on top. Push one connector onto each side, next to the red part that the motor turns. Push the short red axle into this red part. Put a black wheel with four knobs on the axle. **Check** — The two raised parts of the motor are on top. Both connectors sit at the end with the output. The knob wheel is on the short red axle.

1 × [99455](cad/99455.png), 1 × [32062](cad/32062.png), 1 × [32072](cad/32072.png) · [Assembly](cad/discovery-15.png) · camera `c` · added `37 38 39`

### discovery 16

[Original page 6](discovery/page-6.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=6) · [Four languages](_discovery.qmd#L107) · parts 340×490, detail 270×858

Push two black pins into the outer holes of one short side of the rectangular frame. Lay the frame on top of the motor. The black pins are at the end with the cable socket. Fix the frame with two red stop pins on each side. Use the middle side hole and the one closer to the black pins. **Check** — The 5 × 7 frame lies along the motor. Its black pins are at the end with the cable socket. Two red stop pins per side leave the front side hole empty.

1 × [64179](cad/64179.png), 4 × [32054](cad/32054.png), 2 × [2780](cad/2780.png) · [Assembly](cad/discovery-16.png) · camera `c` · added `34 35 46 68 69 70 71`

### discovery 17

[Original page 6](discovery/page-6.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=6) · [Four languages](_discovery.qmd#L112) · parts 340×490, detail 270×858

Turn the module over, so that the frame is underneath. Push the round ends of two blue pins into the front corners of the frame. The front is the end with the black wheel. The cross-shaped ends point up. **Check** — The module is upside down. Both blue pins stand in the front corners of the frame with the axle ends up.

2 × [43093](cad/43093.png) · [Assembly](cad/discovery-17.png) · camera `inverted` · added `33 49`

### discovery 18

[Original page 6](discovery/page-6.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=6) · [Four languages](_discovery.qmd#L117) · parts 340×490, detail 270×858

Put a black corner connector on each cross-shaped end. Its other arm points back to the middle hole of the black three-hole connector. **Check** — Each corner connector goes straight down onto its pin. Page 6 draws the axle first, but then the pin cannot go in. Fit the connector first and the axle in the next step.

2 × [32014](cad/32014.png) · [Assembly](cad/discovery-18.png) · camera `inverted` · added `32 48`

### discovery 19

[Original page 6](discovery/page-6.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=6) · [Four languages](_discovery.qmd#L122) · parts 340×490, detail 270×858

Look at the module from behind. Take the two light grey axles that are seven holes long. Push one along each side of the motor, through the middle hole of the black three-hole connector and into the corner connector. Stop when you feel the end. Both axles stick out by the same length. **Check** — Seen from behind and below. Each seven-hole axle passes the middle hole of the three-hole connector and ends in the corner connector.

2 × [44294](cad/44294.png) · [Assembly](cad/discovery-19.png) · camera `behind` · added `31 47`

### discovery 20

[Original page 6](discovery/page-6.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=6) · [Four languages](_discovery.qmd#L127) · parts 340×490, detail 270×858

Turn the module back, so that the frame is on top. Push the light grey axle that is nine holes long through both corner connectors from the side. Between them, put the second black wheel and two light grey bushes on the axle. The knobs of the two black wheels fit between each other. Add a bush on the outside of each corner connector. **Check** — From the front, left to right: bush, corner connector, knob wheel, two bushes, corner connector, bush. The knob wheels mesh at a right angle.

1 × [60485](cad/60485.png), 1 × [32072](cad/32072.png), 4 × [6590](cad/6590.png) · [Assembly](cad/discovery-20.png) · camera `c` · added `50 51 52 53 54 55`

### discovery 21

[Original page 6](discovery/page-6.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=6) · [Four languages](_discovery.qmd#L132) · build 434×490

First plug a cable into the medium motor, because its socket ends up under the EV3 brick. Feed the free end of the cable through the front frame. Push the two black pins at the back of the module into the front frame of the robot, above the white crossbeam. At the same time the two light grey axles beside the motor slide into the holes of the black T-shaped beams. The small picture shows the back of the module. Lead the cable out on the USB side and connect it to port A. It must not touch the tyre. **Check** — Two black pins enter the front frame above the crossbeam and both grey axles enter the black T beams. No new parts.

No new parts · [Assembly](cad/discovery-21.png) · camera `c` · added `none`

- [Detail 1](cad/discovery-21-d1.png) · camera `d` · `module`

### discovery 22

[Original page 6](discovery/page-6.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=6) · [Four languages](_discovery.qmd#L144) · parts 142×362, detail 146×154, build 434×472

Fit the axle, the two grey connectors and the two black pins to the touch sensor, as in the small picture. Lower it into the opening of the frame on top of the motor module. Slide it forward so that the two black pins go into the front bar of the frame. The red button faces forward. Connect the sensor to port 1. **Check** — The touch sensor sits above the module. Its two black pins enter the front frame bar from behind. The red switch is at the front.

1 × [95648](cad/95648.png), 1 × [4519](cad/4519.png), 2 × [6536](cad/6536.png), 2 × [2780](cad/2780.png) · [Assembly](cad/discovery-22.png) · camera `c` · added `148 149 151 152 153 154`

- [Detail 1](cad/discovery-22-d1.png) · camera `c` · `148 149 151 152 153 154`

### discovery 23

[Original page 6](discovery/page-6.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=6) · [Four languages](_discovery.qmd#L149) · parts 142×306, detail 176×126, build 434×480

Build the gyro sensor and its red three-hole beam as in the small picture. Push the two pins into the speaker side of the brick, near the top and next to the tall rear beam. The arrows on the sensor face up. Connect the sensor to port 2. **Check** — The gyro sits high at the rear. Compare its arrows and the red mounting beam with the original.

1 × [99380](cad/99380.png), 1 × [32523](cad/32523r.png), 1 × [6558](cad/6558.png), 2 × [2780](cad/2780.png) · [Assembly](cad/discovery-23.png) · camera `c` · added `76 77 78 79 80`

- [Detail 1](cad/discovery-23-d1.png) · camera `d` · `76 77 78 79 80`

### discovery 24

[Original page 7](discovery/page-7.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=7) · [Four languages](_discovery.qmd#L154) · parts 178×378, detail 184×178, build 432×490

Build the ultrasonic sensor and its red three-hole beam as in the small picture. Push the two long blue pins into the middle of the white crossbeam from the front. Both round openings face forward. Connect the sensor to port 4. **Check** — Two circular transducers look forward below the motor module.

1 × [32523](cad/32523r.png), 1 × [4519](cad/4519.png), 2 × [6536](cad/6536.png), 2 × [6558](cad/6558.png), 1 × [95652](cad/95652.png) · [Assembly](cad/discovery-24.png) · camera `c` · added `60 61 62 63 64 65 66`

- [Detail 1](cad/discovery-24-d1.png) · camera `c` · `60 61 62 63 64 65 66`

### discovery 25

[Original page 7](discovery/page-7.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=7) · [Four languages](_discovery.qmd#L159) · parts 140×370, detail 144×182, build 434×508

Build the first colour sensor and its holder as in the small picture. Push the two long blue pins into the end of the white crossbeam on the same side as the gyro sensor. Use the end hole and the third hole. The lens points at the floor. Connect the sensor to port 3. **Check** — The first colour sensor hangs from the gyro side of the crossbeam with its lens down.

1 × [32523](cad/32523.png), 1 × [95650](cad/95650.png), 2 × [42003](cad/42003d.png), 1 × [4519](cad/4519.png), 2 × [6558](cad/6558.png) · [Assembly](cad/discovery-25.png) · camera `c` · added `141 142 143 144 145 146 147`

- [Detail 1](cad/discovery-25-d1.png) · camera `c` · `141 142 143 144 145 146 147`

### discovery 26

[Original page 7](discovery/page-7.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=7) · [Four languages](_discovery.qmd#L164) · parts 142×370, detail 144×182, build 462×508

The version with two colour sensors needs one extra sensor. Build it like the first one and push it into the other end of the white crossbeam. Again use the end hole and the third hole. In Brick Studio, connect this sensor to port 1 and the one on the gyro side to port 3. The touch sensor is then not connected. **Check** — The second downward lens is at the same height on the opposite end. Check the dual sensor wiring.

1 × [32523](cad/32523.png), 1 × [95650](cad/95650.png), 2 × [42003](cad/42003d.png), 1 × [4519](cad/4519.png), 2 × [6558](cad/6558.png) · [Assembly](cad/discovery-26.png) · camera `c` · added `134 135 136 137 138 139 140`

- [Detail 1](cad/discovery-26-d1.png) · camera `c` · `134 135 136 137 138 139 140`

### discovery 27

[Original page 8](discovery/page-8.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=8) · [Four languages](_discovery.qmd#L175) · detail 538×578, build 482×562

Compare your robot with both pictures, from above and from below. The pictures show the version with two colour sensors. You need no new parts. Seen from behind, connect the left large motor to port B and the right one to port C. Turn both wheels by hand. They must not touch the white crossbeam or the sensors. If a tyre rubs, pull the sensor or the crossbeam forward a little on its blue pins. Check that the sensors do not touch the floor and that the ball at the rear rolls. For your own programs: the wheel diameter is 56 mm and the track width about 118 mm. **Check** — Compare the front and underside, including the rear ball and clearance under the two lenses. No new parts.

No new parts · [Assembly](cad/discovery-27.png) · camera `a` · added `none`

- [Detail 1](cad/discovery-27-d1.png) · camera `w` · `all`
