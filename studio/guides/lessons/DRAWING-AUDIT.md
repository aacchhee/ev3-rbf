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

Pin the two large motors to the rectangular frame. The red hubs face out and the cable sockets face the same end. On each side, push the round end of a blue axle pin into the hollow end of the red pin shown in the close-up. The blue axle end sticks out. **Check** — Both red hubs face out. Page 3 shows two red stop pins per side, one sleeved over the round end of a projecting blue axle pin.

4 × [32054](cad/32054.png), 2 × [43093](cad/43093.png), 2 × [95658](cad/95658.png), 1 × [64178](cad/64178.png) · [Assembly](cad/enterprise-1.png) · camera `y` · added `1 52 54 55 56 57 58 59 80`

- [Detail 1](cad/enterprise-1-d1.png) · camera `a` · `54 55 56`

### enterprise 2

[Original page 3](enterprise/page-3.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=3) · [Four languages](_enterprise.qmd#L25) · parts 114×178, build 294×282

Fix the short black beam to the frame with two black pins. Leave the two blue pins pointing out. **Check** — The five-hole beam spans the rear. Both new blue tips point away from the sockets.

1 × [32316](cad/32316.png), 2 × [43093](cad/43093.png), 2 × [2780](cad/2780.png) · [Assembly](cad/enterprise-2.png) · camera `y` · added `48 50 51 53 89`

### enterprise 3

[Original page 3](enterprise/page-3.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=3) · [Four languages](_enterprise.qmd#L30) · parts 214×228, build 420×256

Join the long and angled beams as shown in the inset. Pin this upright to the motor frame. **Check** — The upright reaches above the motors. Its top bends over the brick position.

1 × [40490](cad/40490.png), 1 × [32526](cad/32526.png), 4 × [2780](cad/2780.png) · [Assembly](cad/enterprise-3.png) · camera `b` · added `81 92 93 94 95 96`

- [Detail 1](cad/enterprise-3-d1.png) · camera `b` · `81 92 93 94 95 96`

### enterprise 4

[Original page 3](enterprise/page-3.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=3) · [Four languages](_enterprise.qmd#L35) · parts 496×384, build 486×386

Fit the bent support to the side of the EV3. Lower the brick onto the motor frame with the display facing up. **Check** — The display is on top. The bent brace and short beam belong on the same side as the first upright.

1 × [32523](cad/32523.png), 1 × [43093](cad/43093.png), 1 × [6558](cad/6558.png), 1 × [32009](cad/32009.png), 3 × [2780](cad/2780.png), 1 × [95646](cad/95646.png) · [Assembly](cad/enterprise-4.png) · camera `a` · added `23 26 27 29 76 77 78 79`

- [Detail 1](cad/enterprise-4-d1.png) · camera `c` · `26 27 29 76 77 78 79`

### enterprise 5

[Original page 3](enterprise/page-3.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=3) · [Four languages](_enterprise.qmd#L40) · parts 174×298, build 440×374

Make the second upright. Attach it on the other side, next to the motor sockets. **Check** — Both rear uprights now stand beside the cable sockets. Check their top bends against each other.

1 × [40490](cad/40490.png), 1 × [32526](cad/32526.png), 4 × [2780](cad/2780.png) · [Assembly](cad/enterprise-5.png) · camera `c` · added `37 38 39 40 98 99`

- [Detail 1](cad/enterprise-5-d1.png) · camera `c` · `37 38 39 40 98 99`

### enterprise 6

[Original page 3](enterprise/page-3.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=3) · [Four languages](_enterprise.qmd#L45) · parts 174×388, build 494×388

Add the second bent support. Check both sides against the drawing before pressing the pins home. **Check** — A matching bent brace now supports each side of the brick.

1 × [32523](cad/32523.png), 1 × [43093](cad/43093.png), 1 × [6558](cad/6558.png), 1 × [32009](cad/32009.png), 3 × [2780](cad/2780.png) · [Assembly](cad/enterprise-6.png) · camera `c` · added `24 25 28 100 101 102 103`

- [Detail 1](cad/enterprise-6-d1.png) · camera `c` · `24 25 28 100 101 102 103`

### enterprise 7

[Original page 4](enterprise/page-4.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=4) · [Four languages](_enterprise.qmd#L56) · parts 118×172, build 358×422

Attach an L-shaped beam beside one motor socket. Point its long arm towards the rear. **Check** — Only one rear L is installed. Its long arm points past the motor sockets.

1 × [32526](cad/32526.png), 2 × [2780](cad/2780.png) · [Assembly](cad/enterprise-7.png) · camera `c` · added `41 42 97`

### enterprise 8

[Original page 4](enterprise/page-4.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=4) · [Four languages](_enterprise.qmd#L61) · parts 118×172, build 420×382

Turn the chassis around. Attach the matching L-shaped beam so the two ends line up. **Check** — The two free axle holes at the back are level.

1 × [32526](cad/32526.png), 2 × [2780](cad/2780.png) · [Assembly](cad/enterprise-8.png) · camera `d` · added `82 83 91`

### enterprise 9

[Original page 4](enterprise/page-4.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=4) · [Four languages](_enterprise.qmd#L66) · parts 176×210, detail 236×138, build 416×384

Make two matching rails. Fit one beside each red hub with the blue pins facing out. **Check** — Both horizontal rails run beside the hubs. Compare the two sets of pin holes before attaching the front frame.

2 × [40490](cad/40490.png), 2 × [43093](cad/43093.png), 2 × [2780](cad/2780.png) · [Assembly](cad/enterprise-9.png) · camera `a` · added `7 8 9 61 67 68`

- [Detail 1](cad/enterprise-9-d1.png) · camera `b` · `7 8 9 61 67 68`

### enterprise 10

[Original page 4](enterprise/page-4.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=4) · [Four languages](_enterprise.qmd#L71) · parts 98×122, build 428×414

Slide a short dark grey axle through each rear support. Fit a yellow half bush inside each support, next to the rim. **Check** — A half bush is between each outer support and the space for the rim. Neither bush is on the external face.

2 × [32123a](cad/32123a.png), 2 × [87083](cad/87083.png) · [Assembly](cad/enterprise-10.png) · camera `c` · added `43 44 84 85`

### enterprise 11

[Original page 4](enterprise/page-4.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=4) · [Four languages](_enterprise.qmd#L76) · parts 122×232, build 332×416

Fit the two small rims on the rear axles. Point the red connectors towards the middle. **Check** — Small rims are still bare. Both red axle connections point into the gap.

2 × [56145](cad/56145.png), 2 × [32062](cad/32062.png), 2 × [32034](cad/32034.png) · [Assembly](cad/enterprise-11.png) · camera `rear` · added `45 46 47 86 87 88`

### enterprise 12

[Original page 5](enterprise/page-5.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=5) · [Four languages](_enterprise.qmd#L81) · parts 68×76, build 332×428

Add the red connectors and secure the rear supports to the two blue pins. **Check** — Two red connectors meet the projecting blue pins. The small rims must still turn.

2 × [32013](cad/32013.png) · [Assembly](cad/enterprise-12.png) · camera `rear` · added `49 90`

### enterprise 13

[Original page 5](enterprise/page-5.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=5) · [Four languages](_enterprise.qmd#L86) · parts 114×128, build 332×378

Fit one long axle and a yellow bush in each drive hub. Leave equal lengths sticking out. **Check** — The two drive axles project equally. Look for a yellow half bush at each hub.

2 × [32123a](cad/32123a.png), 2 × [32073](cad/32073.png) · [Assembly](cad/enterprise-13.png) · camera `front` · added `2 3 62 63`

### enterprise 14

[Original page 5](enterprise/page-5.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=5) · [Four languages](_enterprise.qmd#L91) · parts 144×308, build 474×454

Push a tyre onto a rim. Slide the wheel onto the first drive axle and secure it with a yellow bush. **Check** — Only one large tyre is fitted. The opposite drive axle remains exposed.

1 × [44309](cad/44309.png), 1 × [32123a](cad/32123a.png), 1 × [56145](cad/56145.png) · [Assembly](cad/enterprise-14.png) · camera `c` · added `4 5 6`

### enterprise 15

[Original page 5](enterprise/page-5.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=5) · [Four languages](_enterprise.qmd#L96) · parts 146×306, build 474×452

Fit the second drive wheel. Leave a small gap so neither tyre rubs against the chassis. **Check** — Both outer half bushes retain their wheels. Check tyre clearance on both sides.

1 × [44309](cad/44309.png), 1 × [32123a](cad/32123a.png), 1 × [56145](cad/56145.png) · [Assembly](cad/enterprise-15.png) · camera `b` · added `64 65 66`

### enterprise 16

[Original page 6](enterprise/page-6.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=6) · [Four languages](_enterprise.qmd#L107) · parts 196×186, build 440×502

Turn the robot over. Pin the rectangular frame across the two rails underneath the front. **Check** — Look underneath. Two pins join the top of the 5 × 7 frame to the rails, one on each side.

1 × [64179](cad/64179.png), 2 × [2780](cad/2780.png) · [Assembly](cad/enterprise-16.png) · camera `j` · added `19 22 30`

### enterprise 17

[Original page 6](enterprise/page-6.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=6) · [Four languages](_enterprise.qmd#L112) · parts 104×150, build 470×446

Set the robot upright. Add the two angled brackets at the front, with their ends pointing down. **Check** — Two brackets drop down at the front. Their spacing leaves room for the motor.

2 × [32140](cad/32140.png), 4 × [2780](cad/2780.png) · [Assembly](cad/enterprise-17.png) · camera `a` · added `69 73 74 75 116 120`

### enterprise 18

[Original page 6](enterprise/page-6.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=6) · [Four languages](_enterprise.qmd#L117) · build 478×452

Compare the rear of your base with this view. No new parts are needed. The base is ready for attachments. **Check** — Rear check only. This unnumbered view adds no pieces.

No new parts · [Assembly](cad/enterprise-18.png) · camera `c` · added `none`

### enterprise 19

[Original page 7](enterprise/page-7.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=7) · [Four languages](_enterprise.qmd#L128) · parts 142×410, detail 176×134, build 518×442

Attach the touch sensor on its bracket. The red button should face forward and spring back freely. **Check** — The touch button faces forward. Do not mistake the cable socket for the button.

1 × [32140](cad/32140.png), 1 × [43093](cad/43093.png), 1 × [95648](cad/95648.png), 3 × [2780](cad/2780.png) · [Assembly](cad/enterprise-19.png) · camera `c` · added `10 14 104 105 106 107`

- [Detail 1](cad/enterprise-19-d1.png) · camera `d` · `10 14 104 105 106 107`

### enterprise 20

[Original page 7](enterprise/page-7.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=7) · [Four languages](_enterprise.qmd#L133) · parts 180×338, detail 184×172, build 558×446

Fit the infrared sensor on the other side. Keep its dark window clear. **Check** — The IR receiver sits opposite the touch sensor. Its front window is visible.

1 × [32140](cad/32140.png), 1 × [43093](cad/43093.png), 1 × [95654](cad/95654.png), 3 × [2780](cad/2780.png) · [Assembly](cad/enterprise-20.png) · camera `b` · added `31 32 33 34 35 36`

- [Detail 1](cad/enterprise-20-d1.png) · camera `c` · `31 32 33 34 35 36`

### enterprise 21

[Original page 7](enterprise/page-7.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=7) · [Four languages](_enterprise.qmd#L138) · parts 142×244, detail 134×148, build 558×442

Pin the first colour sensor to the front rail with the lens facing the floor. **Check** — One downward lens sits below the IR side. The other end of the frame is still free.

1 × [43093](cad/43093.png), 1 × [95650](cad/95650.png), 1 × [2780](cad/2780.png) · [Assembly](cad/enterprise-21.png) · camera `a` · added `70 71 72`

- [Detail 1](cad/enterprise-21-d1.png) · camera `c` · `70 71 72`

### enterprise 22

[Original page 7](enterprise/page-7.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=7) · [Four languages](_enterprise.qmd#L143) · parts 142×306, detail 148×140, build 432×534

For the optional gyro, turn the robot over. Build the mount and fit the sensor as shown. **Check** — From below, check the gyro orientation between its two red mounts. Confirm optional hardware before wiring.

1 × [99380](cad/99380.png), 2 × [43093](cad/43093.png), 1 × [6558](cad/6558.png), 2 × [32034](cad/32034.png) · [Assembly](cad/enterprise-22.png) · camera `j` · added `110 111 112 113 114 115`

- [Detail 1](cad/enterprise-22-d1.png) · camera `c` · `110 111 112 113 114 115`

### enterprise 23

[Original page 8](enterprise/page-8.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=8) · [Four languages](_enterprise.qmd#L154) · parts 196×352, detail 204×176, build 404×506

For a powered attachment, fit the pins and red connectors to the medium motor. Mount it between the rails. **Check** — The medium motor sits between the rails. The red output shaft points out of the front.

2 × [42003](cad/42003.png), 4 × [43093](cad/43093.png), 1 × [99455](cad/99455.png), 2 × [2780](cad/2780.png) · [Assembly](cad/enterprise-23.png) · camera `k` · added `12 13 15 16 17 18 20 21 109`

- [Detail 1](cad/enterprise-23-d1.png) · camera `c` · `12 13 15 16 17 18 20 21 109`

### enterprise 24

[Original page 8](enterprise/page-8.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf#page=8) · [Four languages](_enterprise.qmd#L159) · parts 142×244, detail 120×152, build 522×460

For the dual version, fit a second colour sensor at the same height. Use ports 1 and 3 for colour instead of using 1 for touch. **Check** — Two colour lenses face down at matching heights. Use the dual sensor port assignment.

1 × [43093](cad/43093.png), 1 × [95650](cad/95650.png), 1 × [2780](cad/2780.png) · [Assembly](cad/enterprise-24.png) · camera `d` · added `117 118 119`

- [Detail 1](cad/enterprise-24-d1.png) · camera `b` · `117 118 119`

### discovery 1

[Original page 3](discovery/page-3.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=3) · [Four languages](_discovery.qmd#L20) · parts 786×252, build 290×250

Pin the two large motors to the frame and line up the red wheel hubs. On each side, push the round end of a blue axle pin into the hollow end of the red pin shown in the close-up. The blue axle end sticks out. **Check** — Both wheel hubs line up. Page 3 shows the round end of each blue axle pin inside the hollow red stop pin, with the blue axle end out.

4 × [32054](cad/32054.png), 2 × [43093](cad/43093.png), 1 × [64178](cad/64178.png), 2 × [95658](cad/95658.png) · [Assembly](cad/discovery-1.png) · camera `u` · added `6 8 104 105 106 120 121 122 129`

- [Detail 1](cad/discovery-1-d1.png) · camera `d` · `104 105 120`

### discovery 2

[Original page 3](discovery/page-3.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=3) · [Four languages](_discovery.qmd#L25) · parts 168×262, build 340×276

Add the long axle and one white angled beam beside the motor. Keep the other end of the axle clear. **Check** — Only one white angle is fitted. The long axle spans the gap with its other end exposed.

1 × [60485](cad/60485.png), 1 × [32526](cad/32526w.png), 5 × [2780](cad/2780.png) · [Assembly](cad/discovery-2.png) · camera `c` · added `7 16 24 27 131 132 83`

### discovery 3

[Original page 3](discovery/page-3.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=3) · [Four languages](_discovery.qmd#L30) · parts 234×274, detail 176×336, build 344×270

Pin both black corner pieces to the frame. Stand it upright across the front of the two motors. **Check** — The front frame stands upright. Check for two black pins projecting from its top edge, plus both lower black corners.

1 × [64179](cad/64179.png), 2 × [60484](cad/60484.png), 2 × [6558](cad/6558.png), 4 × [2780](cad/2780.png) · [Assembly](cad/discovery-3.png) · camera `c` · added `28 29 30 56 57 58 67 74 130`

- [Detail 1](cad/discovery-3-d1.png) · camera `c` · `28 29 57 74 130`
- [Detail 2](cad/discovery-3-d2.png) · camera `c` · `28 29 57 74 130 30 56 58 67`

### discovery 4

[Original page 3](discovery/page-3.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=3) · [Four languages](_discovery.qmd#L35) · parts 68×70, build 352×268

Insert one black pin in the motor and two in the front frame for the next white bracket. **Check** — One pin projects from the exposed motor side and two from the upright frame. Preserve both top pins.

3 × [2780](cad/2780.png) · [Assembly](cad/discovery-4.png) · camera `c` · added `23 72 73`

### discovery 5

[Original page 3](discovery/page-3.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=3) · [Four languages](_discovery.qmd#L40) · parts 116×174, build 344×266

Fit the second white angled beam to match the first. Secure it with the two pins. **Check** — Both white angles now meet the transverse axle. Two black pin ends project from each side.

1 × [32526](cad/32526w.png), 2 × [2780](cad/2780.png) · [Assembly](cad/discovery-5.png) · camera `c` · added `17 26 88`

### discovery 6

[Original page 3](discovery/page-3.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=3) · [Four languages](_discovery.qmd#L45) · parts 86×168, detail 172×128, build 344×270

Turn the chassis over. Fit the two short black connectors at the ends of the motors. **Check** — Two black connectors sit beneath the motor sockets. Fit a pair of blue pins per connector.

4 × [43093](cad/43093.png), 2 × [32184](cad/32184.png), 2 × [2780](cad/2780.png) · [Assembly](cad/discovery-6.png) · camera `v` · added `112 113 114 115 116 117 127 128`

- [Detail 1](cad/discovery-6-d1.png) · camera `c` · `112 113 114 115 116 117 127 128`

### discovery 7

[Original page 3](discovery/page-3.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=3) · [Four languages](_discovery.qmd#L50) · parts 172×318, detail 192×266, build 346×344

Assemble the ball caster in the order shown. Attach it at the rear and check that the ball rolls. **Check** — The ball sits between the red arms. Follow the axle through both arms and check that the ball is free.

1 × [99948](cad/99948.png), 1 × [92911](cad/92911.png), 2 × [32140](cad/32140r.png), 1 × [4519](cad/4519.png), 2 × [55615](cad/55615.png), 1 × [6558](cad/6558.png) · [Assembly](cad/discovery-7.png) · camera `d` · added `107 108 109 110 111 118 119 155`

- [Detail 1](cad/discovery-7-d1.png) · camera `c` · `107 110 111 119`
- [Detail 2](cad/discovery-7-d2.png) · camera `c` · `107 110 111 119 118 155`
- [Detail 3](cad/discovery-7-d3.png) · camera `c` · `107 110 111 119 118 155 108 109`

### discovery 8

[Original page 4](discovery/page-4.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=4) · [Four languages](_discovery.qmd#L61) · parts 88×124, build 346×344

Pin the two short beams above the motor cable sockets. **Check** — Directly above each cable socket, a black three-hole connector has blue ends and an open centre. Two black pins still project above the distant frame.

4 × [43093](cad/43093.png), 2 × [32184](cad/32184.png) · [Assembly](cad/discovery-8.png) · camera `d` · added `10 11 12 13 14 15`

### discovery 9

[Original page 4](discovery/page-4.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=4) · [Four languages](_discovery.qmd#L66) · parts 176×168, detail 170×264, build 346×320

Join the two long beams and add the upright pins. Fit the pair across the motors at the rear. **Check** — Join the two long beams at the rear. Check the four upward pin ends along the top.

2 × [40490](cad/40490g.png), 9 × [2780](cad/2780.png) · [Assembly](cad/discovery-9.png) · camera `c` · added `89 90 91 92 93 94 95 96 97 98 99`

- [Detail 1](cad/discovery-9-d1.png) · camera `c` · `92 93 94 91 95 96`
- [Detail 2](cad/discovery-9-d2.png) · camera `c` · `89 90 91 92 93 94 95 96 97 98 99`

### discovery 10

[Original page 4](discovery/page-4.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=4) · [Four languages](_discovery.qmd#L71) · parts 350×392, build 356×400

Fit the red connectors to the EV3 and press the brick onto the supports with the display facing up. **Check** — The display faces up. Each red side connector takes two blue pins, including the far pair.

2 × [32523](cad/32523r.png), 1 × [95646](cad/95646.png), 4 × [6558](cad/6558.png) · [Assembly](cad/discovery-10.png) · camera `c` · added `75 100 101 102 124 125 126`

### discovery 11

[Original page 4](discovery/page-4.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=4) · [Four languages](_discovery.qmd#L76) · parts 234×310, build 356×398

Secure the brick with the four vertical beams. On each side, put the 13-hole beam at the back and the 11-hole beam at the front. **Check** — Each side has a 13-hole rear beam and an 11-hole front beam. The pins on the far side may be hidden.

2 × [41239](cad/41239.png), 2 × [32525](cad/32525.png), 4 × [2780](cad/2780.png) · [Assembly](cad/discovery-11.png) · camera `c` · added `81 82 84 85 86 87 103 123`

### discovery 12

[Original page 4](discovery/page-4.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=4) · [Four languages](_discovery.qmd#L81) · parts 262×168, build 416×408

Attach the long white crossbeam to the two blue pins at the front. **Check** — The long white beam extends beyond the front frame on both sides.

1 × [32278](cad/32278.png) · [Assembly](cad/discovery-12.png) · camera `c` · added `59`

### discovery 13

[Original page 5](discovery/page-5.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=5) · [Four languages](_discovery.qmd#L86) · parts 306×398, detail 390×424, build 436×492

Fit both tyres to their rims. Follow the axle and spacer details, then press the wheels into the red hubs. **Check** — Follow the wheel stack from each outer spacer to the inner five-hole beam. Check the opposite side separately.

2 × [41897](cad/41897.png), 2 × [56908](cad/56908.png), 2 × [6590](cad/6590.png), 2 × [41669](cad/41669.png), 2 × [55013](cad/55013.png), 2 × [32316](cad/32316g.png) · [Assembly](cad/discovery-13.png) · camera `c` · added `0 1 2 3 4 18 19 20 21 22 25 133`

- [Detail 1](cad/discovery-13-d1.png) · camera `c` · `18 19`
- [Detail 2](cad/discovery-13-d2.png) · camera `c` · `18 19 20 21 22`
- [Detail 3](cad/discovery-13-d3.png) · camera `a` · `18 19 20 21 22 25`
- [Detail 4](cad/discovery-13-d4.png) · camera `c` · `0 1 2 3 4 133`

### discovery 14

[Original page 6](discovery/page-6.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=6) · [Four languages](_discovery.qmd#L97) · parts 340×490, detail 270×858, build 434×490

Build the medium motor module in the six small views. Attach the frame above the white crossbeam. **Check** — Check six subviews. Pair the black blocks, fit the motor and gear, add the frame, turn for the two axles, add the pins, then slide on the transverse axle and spacers.

1 × [60485](cad/60485.png), 1 × [64179](cad/64179.png), 2 × [32014](cad/32014.png), 6 × [43093](cad/43093.png), 4 × [6590](cad/6590.png), 1 × [99455](cad/99455.png), 2 × [44294](cad/44294.png), 1 × [32062](cad/32062.png), 2 × [32184](cad/32184.png), 2 × [32072](cad/32072.png), 4 × [32054](cad/32054.png), 2 × [2780](cad/2780.png) · [Assembly](cad/discovery-14.png) · camera `c` · added `31 32 33 34 35 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 68 69 70 71`

- [Detail 1](cad/discovery-14-d1.png) · camera `c` · `40 41 42 43 44 45`
- [Detail 2](cad/discovery-14-d2.png) · camera `c` · `40 41 42 43 44 45 37 38 39`
- [Detail 3](cad/discovery-14-d3.png) · camera `c` · `40 41 42 43 44 45 37 38 39 34 35 46 68 69 70 71`
- [Detail 4](cad/discovery-14-d4.png) · camera `inverted` · `40 41 42 43 44 45 37 38 39 34 35 46 68 69 70 71 31 32 47 48`
- [Detail 5](cad/discovery-14-d5.png) · camera `c` · `40 41 42 43 44 45 37 38 39 34 35 46 68 69 70 71 31 32 47 48 33 49`
- [Detail 6](cad/discovery-14-d6.png) · camera `c` · `40 41 42 43 44 45 37 38 39 34 35 46 68 69 70 71 31 32 47 48 33 49 50 51 52 53 54 55`

### discovery 15

[Original page 6](discovery/page-6.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=6) · [Four languages](_discovery.qmd#L102) · parts 142×362, detail 146×154, build 434×472

Pin the touch sensor on top of the motor module. Leave the red button facing forward. **Check** — The touch sensor sits above the module. The red switch is at the front.

1 × [95648](cad/95648.png), 1 × [4519](cad/4519.png), 2 × [6536](cad/6536.png), 2 × [2780](cad/2780.png) · [Assembly](cad/discovery-15.png) · camera `c` · added `148 149 151 152 153 154`

- [Detail 1](cad/discovery-15-d1.png) · camera `c` · `148 149 151 152 153 154`

### discovery 16

[Original page 6](discovery/page-6.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=6) · [Four languages](_discovery.qmd#L107) · parts 142×306, detail 176×126, build 434×480

Attach the gyro firmly at the rear of the brick. Match the orientation of the red markings. **Check** — The gyro sits high at the rear. Compare its arrows and the red mounting beam with the original.

1 × [99380](cad/99380.png), 1 × [32523](cad/32523r.png), 1 × [6558](cad/6558.png), 2 × [2780](cad/2780.png) · [Assembly](cad/discovery-16.png) · camera `c` · added `76 77 78 79 80`

- [Detail 1](cad/discovery-16-d1.png) · camera `d` · `76 77 78 79 80`

### discovery 17

[Original page 7](discovery/page-7.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=7) · [Four languages](_discovery.qmd#L118) · parts 178×378, detail 184×178, build 432×490

Fit the ultrasonic sensor under the front module. Both round openings should face forward. **Check** — Two circular transducers look forward below the motor module.

1 × [32523](cad/32523r.png), 1 × [4519](cad/4519.png), 2 × [6536](cad/6536.png), 2 × [6558](cad/6558.png), 1 × [95652](cad/95652.png) · [Assembly](cad/discovery-17.png) · camera `c` · added `60 61 62 63 64 65 66`

- [Detail 1](cad/discovery-17-d1.png) · camera `c` · `60 61 62 63 64 65 66`

### discovery 18

[Original page 7](discovery/page-7.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=7) · [Four languages](_discovery.qmd#L123) · parts 140×370, detail 144×182, build 434×508

Attach the first colour sensor to the end of the white beam. Aim the lens at the floor. **Check** — The first colour sensor hangs from one end of the crossbeam with its lens down.

1 × [32523](cad/32523.png), 1 × [95650](cad/95650.png), 2 × [42003](cad/42003d.png), 1 × [4519](cad/4519.png), 2 × [6558](cad/6558.png) · [Assembly](cad/discovery-18.png) · camera `c` · added `141 142 143 144 145 146 147`

- [Detail 1](cad/discovery-18-d1.png) · camera `c` · `141 142 143 144 145 146 147`

### discovery 19

[Original page 7](discovery/page-7.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=7) · [Four languages](_discovery.qmd#L128) · parts 142×370, detail 144×182, build 462×508

For the dual version, add a second colour sensor on the opposite side. Connect the pair to 1 and 3 instead of using 1 for touch. **Check** — The second downward lens is at the same height on the opposite end. Check the dual sensor wiring.

1 × [32523](cad/32523.png), 1 × [95650](cad/95650.png), 2 × [42003](cad/42003d.png), 1 × [4519](cad/4519.png), 2 × [6558](cad/6558.png) · [Assembly](cad/discovery-19.png) · camera `c` · added `134 135 136 137 138 139 140`

- [Detail 1](cad/discovery-19-d1.png) · camera `a` · `134 135 136 137 138 139 140`

### discovery 20

[Original page 8](discovery/page-8.png) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf#page=8) · [Four languages](_discovery.qmd#L139) · detail 538×578, build 482×562

Compare the finished robot from above and below. Check the sensor clearance, both tyres and the rear caster. **Check** — Compare the front and underside, including the rear ball and clearance under the two lenses. No new parts.

No new parts · [Assembly](cad/discovery-20.png) · camera `a` · added `none`

- [Detail 1](cad/discovery-20-d1.png) · camera `w` · `all`
