# Triple Torque and Flipper step drawings

## Read the original designs first

Open David Luders’ descriptions, pictures and LXF files. In each archive, read BuildingInstructions in IMAGE100.LXFML. List the new pieces, colours, holes and orientations before opening our drawings. Check which parts stay in place and which form a separate module.

- **Triple Torque Battlebot** · [EV3Lessons description](https://ev3lessons.com/en/RobotDesigns.html#panel15) · [Original picture](https://ev3lessons.com/RobotDesigns/images/TripleTorqueBattlebot.png) · [LXF with instructions](https://ev3lessons.com/RobotDesigns/instructions/TripleTorqueBattlebot.lxf) · [Designer’s explanation](https://www.flickr.com/photos/42988571%40N08/31909192345/)
- **Flipper SumoBot** · [EV3Lessons description](https://ev3lessons.com/en/RobotDesigns.html#panel19) · [Original picture](https://ev3lessons.com/RobotDesigns/images/Flipper.png) · [LXF with instructions](https://ev3lessons.com/RobotDesigns/instructions/Flipper.lxf) · [Designer’s explanation](https://www.flickr.com/photos/42988571%40N08/31139925151/)

## Compare each step

The LXF column opens our drawing. Whole numbers advance the main assembly. Decimal steps build a separate unit, then the next whole number attaches it. That row reuses all its references. Muted pieces were added earlier. A tray counts each motor and hub together. Plug images show cable ends. The source files do not specify how to route the cables.

Numbers in the reference column identify Part elements in the original LXF. Tray links use LDraw identifiers. A suffix after an underscore specifies a colour. Compare the [source camera directions and reference order](../../cad/order.json) with the [alternate camera directions](../../cad/cameras.json). Inspect the newly added pieces at those angles for occlusion.

Both original robots use drive ports A and D and lift port B. For the [classroom programs](../../../../EV3LESSONS.md) use B and C for drive and A for lift. Read the last [translated caption](../ev3lessons.yml) for each robot before connecting the sensors.

## Triple Torque Battlebot

Follow the 35 top-level steps. Each drive side has a 12-tooth pinion and a 36-tooth gear. David Luders uses contrasting colours in his explanation. Both gears in the LXF are black. [Overview drawings and checks](../cad-drive/AUDIT.md#triple-torque-battlebot).

The model places the colour sensors on 1 and 4 and the ultrasonic sensor on 2. The classroom lesson uses 1 and 3 for colour and 4 for ultrasound. The six pairs of plug references are 2–3, 5–6, 7–8, 9–10, 11–12 and 13–14.

### From 1

Face the colour sensor down and join its bracket and two rails to the first large motor.

| LXF | Parts to add | LXF references | Camera |
|---|---|---|---|
| [1](triple-torque-s1.png) | 1 × [2780](../cad/2780.png), 1 × [43093](../cad/43093.png), 1 × [95650](../cad/95650.png) | 105 107 106 | LXF |
| [2](triple-torque-s2.png) | 1 × [2780](../cad/2780.png), 1 × [32526](../cad/32526.png) | 103 104 | LXF |
| [3](triple-torque-s3.png) | 2 × [6558](../cad/6558.png), 1 × [95658](../cad/95658.png), 1 × [32524_0](../cad-parts/32524_0.png) | 51 52 122 110 119 | LXF |
| [4](triple-torque-s4.png) | 1 × [6558](../cad/6558.png) | 109 | LXF |
| [5](triple-torque-s5.png) | 1 × [6558](../cad/6558.png), 1 × [32524_0](../cad-parts/32524_0.png) | 108 118 | LXF |

### From 6

Put the tyre on its rim and line up the 36-tooth wheel gear with the motor pinion. Check the spacers before covering this side.

| LXF | Parts to add | LXF references | Camera |
|---|---|---|---|
| [6](triple-torque-s6.png) | 1 × [41897](../cad/41897.png), 1 × [56908](../cad/56908.png) | 116 115 | LXF |
| [7](triple-torque-s7.png) | 1 × [32498_0](../cad-parts/32498_0.png), 2 × [32123a](../cad/32123a.png) | 111 113 114 | LXF |
| [8](triple-torque-s8.png) | 1 × [32123a](../cad/32123a.png) | 117 | LXF |
| [9](triple-torque-s9.png) | 1 × [55013](../cad/55013.png) | 112 | LXF |
| [10](triple-torque-s10.png) | 1 × [3705_0](../cad-parts/3705_0.png) | 50 | LXF |
| [11](triple-torque-s11.png) | 1 × [32270_0](../cad-parts/32270_0.png) | 49 | LXF |

### From 12

Bridge the sides with the rectangular frame. Add the opposite motor and colour sensor. Keep the space between the motors open.

| LXF | Parts to add | LXF references | Camera |
|---|---|---|---|
| [12](triple-torque-s12.png) | 4 × [6558](../cad/6558.png) | 129 128 53 57 | LXF |
| [13](triple-torque-s13.png) | 1 × [6558](../cad/6558.png), 2 × [32523](../cad/32523.png), 1 × [64178](../cad/64178.png) | 55 54 48 47 | LXF |
| [14](triple-torque-s14.png) | 2 × [6558](../cad/6558.png), 1 × [95658](../cad/95658.png), 1 × [32524_0](../cad-parts/32524_0.png) | 56 46 45 100 121 | LXF |
| [15](triple-torque-s15.png) | 3 × [6558](../cad/6558.png), 1 × [32526](../cad/32526.png) | 102 87 92 91 | LXF |
| [16](triple-torque-s16.png) | 2 × [2780](../cad/2780.png), 1 × [43093](../cad/43093.png), 1 × [32524_0](../cad-parts/32524_0.png) | 101 90 89 86 | LXF |
| [17](triple-torque-s17.png) | 1 × [55013](../cad/55013.png), 1 × [95650](../cad/95650.png), 1 × [32498_0](../cad-parts/32498_0.png), 1 × [32123a](../cad/32123a.png) | 88 93 94 95 | LXF |
| [18](triple-torque-s18.png) | 2 × [6558](../cad/6558.png), 1 × [32123a](../cad/32123a.png) | 126 96 127 | LXF |

### From 19.1

Build the centre lift separately. Compare both bent arms at 19.3–19.8, align their tips and add two red axles at 19.9–19.10. Mount the whole unit at 19.

| LXF | Parts to add | LXF references | Camera |
|---|---|---|---|
| [19.1](triple-torque-s19.1.png) | 1 × [95658](../cad/95658.png) | 63 64 | LXF |
| [19.2](triple-torque-s19.2.png) | 2 × [2780](../cad/2780.png), 2 × [6558](../cad/6558.png) | 123 124 120 85 | LXF |
| [19.3](triple-torque-s19.3.png) | 1 × [2780](../cad/2780.png), 1 × [32009](../cad/32009.png), 2 × [43093](../cad/43093.png) | 34 74 62 66 | LXF |
| [19.4](triple-torque-s19.4.png) | 3 × [2780](../cad/2780.png), 1 × [32271_0](../cad-parts/32271_0.png) | 67 79 81 83 | LXF |
| [19.5](triple-torque-s19.5.png) | 1 × [40490](../cad/40490.png) | 72 | LXF |
| [19.6](triple-torque-s19.6.png) | 1 × [2780](../cad/2780.png), 1 × [32009](../cad/32009.png), 2 × [43093](../cad/43093.png) | 35 61 65 69 | LXF |
| [19.7](triple-torque-s19.7.png) | 3 × [2780](../cad/2780.png), 1 × [32271_0](../cad-parts/32271_0.png) | 70 80 82 84 | LXF |
| [19.8](triple-torque-s19.8.png) | 1 × [40490](../cad/40490.png) | 73 | LXF |
| [19.9](triple-torque-s19.9.png) | 1 × [32062](../cad/32062.png) | 68 | LXF |
| [19.10](triple-torque-s19.10.png) | 1 × [32062](../cad/32062.png) | 71 | LXF |
| [19](triple-torque-s19.png) | Attach assembled unit | 63 64 123 124 120 85 34 74 62 66 67 79 81 83 72 35 61 65 69 70 80 82 84 73 68 71 | Adjusted |

### From 20

Brace the chassis, then fit the opposite pinion, axle, wheel and retaining bush. Compare the two gear pairs.

| LXF | Parts to add | LXF references | Camera |
|---|---|---|---|
| [20](triple-torque-s20.png) | 1 × [2780](../cad/2780.png), 2 × [32140](../cad/32140.png), 1 × [41239_0](../cad-parts/41239_0.png) | 125 130 131 76 | LXF |
| [21](triple-torque-s21.png) | 4 × [2780](../cad/2780.png) | 77 78 75 58 | LXF |
| [22](triple-torque-s22.png) | 1 × [2780](../cad/2780.png), 1 × [41239_0](../cad-parts/41239_0.png), 1 × [933c01_47](../cad-parts/933c01_47.png) | 59 60 8 | LXF |

### From 23

Steps 23 and 24 seat four blue axle ends in the chassis. In steps 24 and 25, fit the hollow ends of the four red stop pins over the exposed round blue ends. The four pairs sit along the same beam.

| LXF | Parts to add | LXF references | Camera |
|---|---|---|---|
| [23](triple-torque-s23.png) | 2 × [43093](../cad/43093.png), 2 × [933c01_47](../cad-parts/933c01_47.png) | 3 6 27 22 | LXF |
| [24](triple-torque-s24.png) | 2 × [32054](../cad/32054.png), 2 × [43093](../cad/43093.png) | 29 24 26 21 | Adjusted |
| [25](triple-torque-s25.png) | 2 × [32054](../cad/32054.png), 1 × [32524_0](../cad-parts/32524_0.png), 1 × [32270_0](../cad-parts/32270_0.png) | 28 23 25 43 | Adjusted |
| [26](triple-torque-s26.png) | 1 × [3705_0](../cad-parts/3705_0.png) | 44 | Adjusted |
| [27](triple-torque-s27.png) | 1 × [41897](../cad/41897.png), 1 × [56908](../cad/56908.png) | 98 97 | LXF |
| [28](triple-torque-s28.png) | 1 × [32123a](../cad/32123a.png) | 99 | LXF |

### From 29.1

Build the ultrasonic bracket separately and check that the sensor faces forward above the lift before fitting the unit at 29.

| LXF | Parts to add | LXF references | Camera |
|---|---|---|---|
| [29.1](triple-torque-s29.1.png) | 1 × [2780](../cad/2780.png), 1 × [32526](../cad/32526.png) | 41 37 | LXF |
| [29.2](triple-torque-s29.2.png) | 2 × [2780](../cad/2780.png), 1 × [32140](../cad/32140.png), 1 × [43093](../cad/43093.png) | 36 33 38 40 | LXF |
| [29.3](triple-torque-s29.3.png) | 1 × [2780](../cad/2780.png), 1 × [95652](../cad/95652.png) | 42 39 | LXF |
| [29](triple-torque-s29.png) | Attach assembled unit | 41 37 36 33 38 40 42 39 | LXF |

### From 30

Add the two side supports. Leave access to the sockets for the cable ends.

| LXF | Parts to add | LXF references | Camera |
|---|---|---|---|
| [30](triple-torque-s30.png) | 1 × [6558](../cad/6558.png), 1 × [32526](../cad/32526.png), 1 × [63869_71](../cad-parts/63869_71.png) | 1 15 31 | LXF |
| [31](triple-torque-s31.png) | 1 × [32073](../cad/32073.png), 1 × [63869_71](../cad-parts/63869_71.png) | 32 30 | Adjusted |
| [32](triple-torque-s32.png) | 1 × [32526](../cad/32526.png) | 19 | LXF |
| [33](triple-torque-s33.png) | 3 × [6558](../cad/6558.png), 1 × [933c01_47](../cad-parts/933c01_47.png) | 17 16 20 14 | LXF |
| [34](triple-torque-s34.png) | 2 × [933c01_47](../cad-parts/933c01_47.png), 2 × [6587_28](../cad-parts/6587_28.png) | 10 0 18 12 | LXF |

### From 35.1

Match the plug groups to the two rows of EV3 sockets. Seat the brick with the numbered inputs facing forward at 35.

| LXF | Parts to add | LXF references | Camera |
|---|---|---|---|
| [35.1](triple-torque-s35.1.png) | 1 × [95646](../cad/95646.png), 3 × [933c01_47](../cad-parts/933c01_47.png) | 4 5 7 2 | LXF |
| [35.2](triple-torque-s35.2.png) | 3 × [933c01_47](../cad-parts/933c01_47.png) | 13 11 9 | LXF |
| [35](triple-torque-s35.png) | Attach assembled unit | 4 5 7 2 13 11 9 | LXF |
## Flipper SumoBot

Set aside the remote in step 1, reference 121. Each number below is a substep of the robot in step 2. For example, 7.3 is the third operation within step 2 → 7. The designer’s explanation identifies the optional sensor mounts at the front. [Overview drawings and checks](../../cad/sumo/README.md#flipper-sumobot).

The model places infrared on 2 and colour on 4. The classroom lesson uses 3 for colour and 4 for infrared. The five pairs of plug references are 1–2, 4–5, 6–7, 8–9 and 10–11.

### From 1

Join the large motors with two frames. One lies flat and the other stands upright. Leave the centre open.

| LXF | Parts to add | LXF references | Camera |
|---|---|---|---|
| [1](flipper-sumo-s1.png) | 1 × [43093](../cad/43093.png), 1 × [95658](../cad/95658.png) | 26 25 27 | LXF |
| [2](flipper-sumo-s2.png) | 1 × [2780](../cad/2780.png), 1 × [64179](../cad/64179.png) | 85 21 | LXF |
| [3](flipper-sumo-s3.png) | 2 × [2780](../cad/2780.png), 1 × [43093](../cad/43093.png), 1 × [64179](../cad/64179.png) | 86 13 47 20 | LXF |
| [4](flipper-sumo-s4.png) | 1 × [95658](../cad/95658.png) | 18 19 | LXF |
| [5](flipper-sumo-s5.png) | 2 × [2780](../cad/2780.png), 1 × [32316](../cad/32316.png), 1 × [32184_4](../cad-parts/32184_4.png) | 49 50 48 16 | LXF |
| [6](flipper-sumo-s6.png) | 1 × [4519](../cad/4519.png) | 15 | Adjusted |

### From 7.1

Build the medium motor support on a separate beam. Line up the red motor output with the opening in the upright frame when attaching it at 7.

| LXF | Parts to add | LXF references | Camera |
|---|---|---|---|
| [7.1](flipper-sumo-s7.1.png) | 1 × [41239_0](../cad-parts/41239_0.png) | 68 | LXF |
| [7.2](flipper-sumo-s7.2.png) | 2 × [6558](../cad/6558.png), 1 × [32062](../cad/32062.png), 1 × [42003](../cad/42003.png) | 54 61 57 56 | LXF |
| [7.3](flipper-sumo-s7.3.png) | 1 × [6558](../cad/6558.png), 1 × [32062](../cad/32062.png), 1 × [42003](../cad/42003.png), 1 × [95648](../cad/95648.png) | 53 52 65 66 78 | LXF |
| [7.4](flipper-sumo-s7.4.png) | 1 × [4519](../cad/4519.png) | 67 | LXF |
| [7](flipper-sumo-s7.png) | Attach assembled unit | 68 54 61 57 56 53 52 65 66 78 67 | LXF |

### From 8

Brace the frame. Check both sides for exposed pin ends and space for the brick.

| LXF | Parts to add | LXF references | Camera |
|---|---|---|---|
| [8](flipper-sumo-s8.png) | 1 × [60483_0](../cad-parts/60483_0.png) | 51 | LXF |
| [9](flipper-sumo-s9.png) | 2 × [2780](../cad/2780.png), 1 × [32316](../cad/32316.png), 1 × [32184_4](../cad-parts/32184_4.png) | 59 58 60 23 | LXF |
| [10](flipper-sumo-s10.png) | 1 × [60483_0](../cad-parts/60483_0.png) | 55 | LXF |
| [11](flipper-sumo-s11.png) | 1 × [933c01_47](../cad-parts/933c01_47.png) | 9 | Adjusted |
| [12](flipper-sumo-s12.png) | 1 × [4519](../cad/4519.png) | 22 | Adjusted |
| [13](flipper-sumo-s13.png) | 3 × [2780](../cad/2780.png), 1 × [4519](../cad/4519.png) | 24 87 28 32 | LXF |
| [14](flipper-sumo-s14.png) | 1 × [42003](../cad/42003.png), 1 × [43093](../cad/43093.png) | 100 101 | LXF |
| [15](flipper-sumo-s15.png) | 2 × [2780](../cad/2780.png), 1 × [42003](../cad/42003.png), 1 × [43093](../cad/43093.png) | 103 102 98 99 | LXF |
| [16](flipper-sumo-s16.png) | 4 × [2780](../cad/2780.png) | 119 120 118 12 | LXF |

### From 17

Seat the brick with the numbered inputs facing forward. Fit the colour sensor facing down at 20 and the first two wheels side by side at 21 and 22.

| LXF | Parts to add | LXF references | Camera |
|---|---|---|---|
| [17](flipper-sumo-s17.png) | 2 × [2780](../cad/2780.png), 1 × [95646](../cad/95646.png) | 3 0 89 | LXF |
| [18](flipper-sumo-s18.png) | 2 × [2780](../cad/2780.png), 1 × [6558](../cad/6558.png), 1 × [32009](../cad/32009.png) | 90 88 107 14 | LXF |
| [19](flipper-sumo-s19.png) | 1 × [6558](../cad/6558.png), 1 × [32054](../cad/32054.png), 1 × [32316](../cad/32316.png), 1 × [43093](../cad/43093.png) | 104 84 108 106 | LXF |
| [20](flipper-sumo-s20.png) | 1 × [44294](../cad/44294.png), 1 × [95650](../cad/95650.png), 1 × [32123a](../cad/32123a.png) | 105 41 40 | LXF |
| [21](flipper-sumo-s21.png) | 1 × [44309](../cad/44309.png), 1 × [56145](../cad/56145.png) | 43 42 | LXF |
| [22](flipper-sumo-s22.png) | 1 × [44309](../cad/44309.png), 1 × [56145](../cad/56145.png) | 45 44 | LXF |

### From 23

Support the front axle. Check the small bevel gear at 25 against the larger one at 29. Join the two arms with the cross axle at 30.

| LXF | Parts to add | LXF references | Camera |
|---|---|---|---|
| [23](flipper-sumo-s23.png) | 1 × [4519](../cad/4519.png), 1 × [32123a](../cad/32123a.png) | 46 69 | LXF |
| [24](flipper-sumo-s24.png) | 2 × [43093](../cad/43093.png), 1 × [87408_0](../cad-parts/87408_0.png) | 62 64 63 | Adjusted |
| [25](flipper-sumo-s25.png) | 1 × [6589_19](../cad-parts/6589_19.png) | 71 | LXF |
| [26](flipper-sumo-s26.png) | 1 × [4519](../cad/4519.png) | 17 | Adjusted |
| [27](flipper-sumo-s27.png) | 1 × [32054](../cad/32054.png) | 77 | LXF |
| [28](flipper-sumo-s28.png) | 1 × [2780](../cad/2780.png), 1 × [44294](../cad/44294.png), 2 × [32123a](../cad/32123a.png) | 91 34 33 70 | LXF |
| [29](flipper-sumo-s29.png) | 1 × [32073](../cad/32073.png), 1 × [32198_19](../cad-parts/32198_19.png), 2 × [32271_0](../cad-parts/32271_0.png) | 79 82 80 81 | LXF |
| [30](flipper-sumo-s30.png) | 1 × [32073](../cad/32073.png), 1 × [933c01_47](../cad-parts/933c01_47.png) | 83 11 | LXF |

### From 31

Pin on the front beam. Turn the assembly and fit the other pair of wheels at 34 and 35.

| LXF | Parts to add | LXF references | Camera |
|---|---|---|---|
| [31](flipper-sumo-s31.png) | 1 × [2780](../cad/2780.png), 1 × [40490](../cad/40490.png) | 113 117 | LXF |
| [32](flipper-sumo-s32.png) | 1 × [6558](../cad/6558.png) | 114 | LXF |
| [33](flipper-sumo-s33.png) | 1 × [2780](../cad/2780.png), 1 × [6558](../cad/6558.png) | 109 112 | LXF |
| [34](flipper-sumo-s34.png) | 1 × [44309](../cad/44309.png), 1 × [56145](../cad/56145.png) | 36 35 | LXF |
| [35](flipper-sumo-s35.png) | 1 × [44309](../cad/44309.png), 1 × [56145](../cad/56145.png) | 38 37 | LXF |

### From 36

Fit the red brace and two small rear wheels. Compare the plugs with both ends of each cable.

| LXF | Parts to add | LXF references | Camera |
|---|---|---|---|
| [36](flipper-sumo-s36.png) | 2 × [2780](../cad/2780.png), 1 × [32123a](../cad/32123a.png), 1 × [32525_4](../cad-parts/32525_4.png) | 39 31 30 29 | LXF |
| [37](flipper-sumo-s37.png) | 2 × [4185a_71](../cad-parts/4185a_71.png), 1 × [32123a](../cad/32123a.png), 1 × [6587_28](../cad-parts/6587_28.png) | 74 76 75 73 | Adjusted |
| [38](flipper-sumo-s38.png) | 1 × [32123a](../cad/32123a.png), 1 × [933c01_47](../cad-parts/933c01_47.png) | 72 7 | LXF |
| [39](flipper-sumo-s39.png) | 4 × [933c01_47](../cad-parts/933c01_47.png) | 2 6 8 1 | LXF |
| [40](flipper-sumo-s40.png) | 3 × [2780](../cad/2780.png), 1 × [933c01_47](../cad-parts/933c01_47.png) | 97 96 4 95 | LXF |
| [41](flipper-sumo-s41.png) | 1 × [933c01_47](../cad-parts/933c01_47.png) | 10 | Adjusted |

### From 42

Face the infrared sensor over the arms. The optional red axles at 43 and 44 stand upright. The LXF leaves their mounts empty.

| LXF | Parts to add | LXF references | Camera |
|---|---|---|---|
| [42](flipper-sumo-s42.png) | 1 × [32009](../cad/32009.png), 1 × [95654](../cad/95654.png), 1 × [6587_19](../cad-parts/6587_19.png), 1 × [933c01_47](../cad-parts/933c01_47.png) | 92 93 94 5 | Adjusted |
| [43](flipper-sumo-s43.png) | 1 × [32062](../cad/32062.png), 1 × [42003](../cad/42003.png) | 116 115 | LXF |
| [44](flipper-sumo-s44.png) | 1 × [32062](../cad/32062.png), 1 × [42003](../cad/42003.png) | 111 110 | LXF |

[Rebuild the drawings](../../cad/README.md) · [Design credits and CC BY-NC-SA 4.0 licence](../README.md#redrawn-views). These notes describe a digital assembly. Physical fit still needs checking.
