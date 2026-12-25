# Model inventory

All guide sections have English, Norwegian Bokmål, Russian and German text. Translations cover our captions and checks. The source images, external manuals and Python identifiers retain their original language. Each entry links to its source below.

| Collection | Models | Profiles | Guide sections | With pictures | With redraws | Profile and method pairs |
|---|---:|---:|---:|---:|---:|---:|
| [LEGO](#lego) | 10 | 14 | 17 | 1 | 1 | 438 |
| [EV3Lessons](#ev3lessons) | 27 | 31 | 28 | 26 | 16 | 981 |
| [Robotsquare](#robotsquare) | 18 | 20 | 18 | 0 | 0 | 562 |
| [FLLCasts](#fllcasts) | 138 | 138 | 138 | 0 | 0 | 3031 |
| [MindCuber](#mindcuber) | 1 | 2 | 2 | 0 | 0 | 32 |
| [YouTube](#youtube) | 3 | 3 | 3 | 0 | 0 | 68 |
| **Total** | 197 | 208 | 206 | 27 | 17 | 5112 |

## How to read the table

- A profile is a wiring or mechanism variant. The guide count includes the seven Robot Educator modules, the Quadcopter controller and the Education edition of MINDCUB3R.
- The picture count below includes original pages, covers and model views. In total there are 1243 source images. The 344 [new drawings](lessons/DRAWING-AUDIT.md) include 71 reusable part images and 12 separate CAD covers. Count the 23 views used by both tracked builds once. The other 15 illustrated cards show a framed view of a source page. The table describes views inside each guide. The [credits](lessons/README.md#redrawn-views) distinguish the 315 EV3Lessons adaptations from the 29 TRACK3R views.
- Companion guides provide setup checks and a link. Books, videos, private manuals and subscriptions may require separate access. A blank picture count means no bundled pictures for that design.
- Each profile ID is followed by its method count. Across the [Python API](../../ROBOT_API.md) there are 199 distinct names. Every profile has a mission. Try `python -m examples enterprise --api` or `robot_for("enterprise").api()`. These are offline programming options. The [browser hardware path](../../classroom/README.md) accepts only sounds and waits. See [test coverage](../../API_COVERAGE.md) and the [bench plan](../../BENCH_PLAN.md).

## LEGO

| Model and original source | Guide | Source images | New illustrations | Python profiles and method counts |
|---|---|---:|---|---|
| [Robot Educator](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltc8481dd2666822ff/5f8801e3f4f4cf0fa39d2fef/ev3-rem-driving-base.pdf?locale=en-us) | Companion and seven modules |  |  | `driving-base` (43) |
| [Color Sorter](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltc07cd1e69ab4c867/5f8801f31e95ad78fa1e8bac/ev3-model-core-set-color-sorter.pdf?locale=en-us) | Companion |  |  | `color-sorter` (27) |
| [Gyro Boy](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt9b683d3a8c4c4078/5f8801eba0ee6b216678e013/ev3-model-core-set-gyro-boy.pdf?locale=en-us) | Companion |  |  | `gyro-boy` (23) |
| [Puppy](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt074d025a1a1eccd9/5f8801e41189001a2dc76d4d/ev3-model-core-set-puppy.pdf?locale=en-us) | Companion |  |  | `puppy` (28) |
| [Robot Arm H25](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt1462fd6a67d57cc5/5f8801e9722f2a15c7ba2511/ev3-model-core-set-robot-arm-h25.pdf?locale=en-us) | Companion |  |  | `robot-arm` (30) |
| [TRACK3R](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_TRACK3R.pdf) | Spinner build and notes for alternatives |  | 23 base stages, 5 panel and spinner stages | `track3r` (32)<br>`track3r-ball` (31)<br>`track3r-claw` (31)<br>`track3r-hammer` (32)<br>`track3r-spinner` (31) |
| [GRIPP3R](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_GRIPP3R.pdf) | Companion |  |  | `gripp3r` (35) |
| [EV3RSTORM](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_EV3RSTORM.pdf) | Companion |  |  | `ev3rstorm` (42) |
| [R3PTAR](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_R3PTAR.pdf) | Companion |  |  | `r3ptar` (25) |
| [SPIK3R](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_SPIK3R.pdf) | Companion |  |  | `spik3r` (28) |

## EV3Lessons

| Model and original source | Guide | Source images | New illustrations | Python profiles and method counts |
|---|---|---:|---|---|
| [DroidBot 2.0](https://ev3lessons.com/RobotDesigns/instructions/droidbot2instructions.pdf) | Manual with milestones | 138 | 12 details and final view | `droidbot-2` (43) |
| [COR3](https://ev3lessons.com/RobotDesigns/instructions/COR3.pdf) | Manual with milestones | 50 |  | `cor3` (22) |
| [DroidBot Jr](https://ev3lessons.com/RobotDesigns/instructions/DroidJR.pdf) | Manual with milestones | 63 |  | `droidbot-jr` (46) |
| [HOMI3](https://ev3lessons.com/RobotDesigns/instructions/HOMI.pdf) | Manual with milestones | 64 |  | `homi3` (30) |
| [Enterprise](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf) | Illustrated steps | 8 | 24 steps and details | `enterprise` (46)<br>`enterprise-range` (46)<br>`enterprise-dual` (46) |
| [Endeavour](https://ev3lessons.com/RobotDesigns/instructions/Endeavour.lxf) | Model views | 1 | Final view | `endeavour` (43) |
| [Driving Bas3](https://ev3lessons.com/RobotDesigns/instructions/DrivingBas3.pdf) | Manual with milestones | 132 | 5 details | `driving-bas3` (23) |
| [Discovery](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf) | Illustrated steps | 8 | 20 steps and details | `discovery` (43)<br>`discovery-range` (43)<br>`discovery-dual` (43) |
| [Compact Bot](https://ev3lessons.com/RobotDesigns/instructions/compact-bot_ball-caster.lxf) | Model views | 1 | Final view | `compact-bot` (27) |
| [Cyberbot](https://ev3lessons.com/RobotDesigns/instructions/cyberbot.lxf) | Model views | 1 | Robot and sensor module | `cyberbot` (38) |
| [NXT Rov3r](https://ev3lessons.com/RobotDesigns/instructions/NXTRov3r.pdf) | Manual with milestones | 109 | 7 details | `nxt-rov3r` (26) |
| [NXTBot](https://ev3lessons.com/RobotDesigns/instructions/NXTBot.lxf) | Model views | 1 | Final view | `nxtbot` (35) |
| [NXT Driving Base](https://ev3lessons.com/RobotDesigns/instructions/NXTBase.pdf) | Manual with milestones | 25 |  | `nxt-driving-base` (21) |
| [NXT Camp Bot](https://ev3lessons.com/RobotDesigns/instructions/campbotNXT.lxf) | Model views | 1 | Final view | `nxt-camp-bot` (22) |
| [DomaBot](https://damienkee.com/blog/domabot-classroom-robot-design-damien-kee/) | Companion |  |  | `domabot` (26) |
| [4WD Sumo Bot](https://ev3lessons.com/RobotDesigns/instructions/4WheelDriveSumoBot.lxf) | Model views | 1 | Final view | `four-wheel-sumo` (34) |
| [Triple Torque Battlebot](https://ev3lessons.com/RobotDesigns/instructions/TripleTorqueBattlebot.lxf) | Model views | 1 | 6 overviews and 50 steps | `triple-torque` (39) |
| [Simple SuGo Bot](https://ev3lessons.com/RobotDesigns/instructions/EV3SuGo.pdf) | Manual with milestones | 12 |  | `simple-sugo` (34) |
| [SamBot](https://ev3lessons.com/RobotDesigns/instructions/SamBot.pdf) | Manual with milestones | 51 |  | `sambot` (27) |
| [Flipper SumoBot](https://ev3lessons.com/RobotDesigns/instructions/Flipper.lxf) | Model views | 1 | 6 overviews and 48 steps | `flipper-sumo` (37) |
| [Quadcopter](https://ev3lessons.com/RobotDesigns/instructions/Quadcopter.pdf) | Manual with milestones and controller | 65 |  | `quadcopter` (11) |
| [Wytch3](https://ev3lessons.com/RobotDesigns/instructions/wytch3.pdf) | Manual with milestones | 97 | 23 shared base stages, 4 details | `wytch3` (29) |
| [Seesaw](https://ev3lessons.com/RobotDesigns/instructions/Seesaw.pdf) | Manual with milestones | 16 |  | `seesaw` (18) |
| [Porter Robot](https://ev3lessons.com/RobotDesigns/instructions/Porter.pdf) | Manual with milestones | 18 |  | `porter` (24) |
| [I'm Possible Too](https://ev3lessons.com/RobotDesigns/instructions/impossible-too.pdf) | Manual with milestones | 60 |  | `im-possible-too` (17) |
| [Roost3r](https://ev3lessons.com/RobotDesigns/instructions/ROOST3R.pdf) | Manual with milestones | 187 | 4 details | `roost3r` (22) |
| [East3r Bunny](https://ev3lessons.com/RobotDesigns/instructions/EAST3RBUNNY.pdf) | Manual with milestones | 132 | 4 details | `east3r-bunny` (20) |

## Robotsquare

| Model and original source | Guide | Source images | New illustrations | Python profiles and method counts |
|---|---|---:|---|---|
| [RAC3R](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_RAC3%20TRUCK.pdf) | Companion |  |  | `rac3r` (27) |
| [ROBODOZ3R](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_ROBODOZ3R.pdf) | Companion |  |  | `robodoz3r` (30) |
| [BOBB3E](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_BOBB3E.pdf) | Companion |  |  | `bobb3e` (30) |
| [DINOR3X](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_DINOREX.pdf) | Companion |  |  | `dinor3x` (33) |
| [EV3D4](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_EV3D4.pdf) | Companion |  |  | `ev3d4` (45) |
| [EV3MEG](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_EV3MEG.pdf) | Companion |  |  | `ev3meg` (36) |
| [KRAZ3](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_KRAZ3.pdf) | Companion |  |  | `kraz3` (42) |
| [MR. B3AM](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_MR%20B3AM.pdf) | Companion |  |  | `mr-b3am` (22) |
| [PLOTT3R](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_BANNER%20PRINT3R.pdf) | Companion |  |  | `plott3r` (20) |
| [WACK3M](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_WACK3M.pdf) | Companion |  |  | `wack3m` (26) |
| [SH3LL Game](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_EV3%20GAME.pdf) | Companion |  |  | `sh3ll-game` (20) |
| [EL3CTRIC GUITAR](https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_EL3CTRIC%20GUITAR.pdf) | Companion |  |  | `el3ctric-guitar` (18) |
| [Formula EV3 Race Car](https://robotsquare.com/books/ev3discovery/) | Companion |  |  | `formula-ev3` (28) |
| [SK3TCHBOT](https://robotsquare.com/books/ev3discovery/) | Companion |  |  | `sk3tchbot` (15) |
| [SNATCH3R](https://robotsquare.com/books/ev3discovery/) | Companion |  |  | `snatch3r` (34) |
| [LAVA R3X](https://robotsquare.com/books/ev3discovery/) | Companion |  |  | `lava-r3x` (28) |
| [EXPLOR3R](https://robotsquare.com/2015/10/06/explor3r-building-instructions/) | Companion |  |  | `explor3r` (34)<br>`explor3r-remote` (34) |
| [BALANC3R](https://robotsquare.com/2014/06/23/tutorial-building-balanc3r/) | Companion |  |  | `balanc3r` (20)<br>`balanc3r-remote` (20) |

## FLLCasts

| Model and original source | Guide | Source images | New illustrations | Python profiles and method counts |
|---|---|---:|---|---|
| [EasyBot](https://www.fllcasts.com/materials/3-easybot-build-with-lego-mindstorms-ev3) | Companion |  |  | `fll-3` (23) |
| [Easy Bot](https://www.fllcasts.com/materials/263-easy-bot-from-ev3) | Companion |  |  | `fll-263` (23) |
| [Five Minute Bot](https://www.fllcasts.com/materials/265-five-minute-bot) | Companion |  |  | `fll-265` (23) |
| [Castor Bot](https://www.fllcasts.com/materials/282-lego-mindstorms-castor-bot-building-instruction) | Companion |  |  | `fll-282` (23) |
| [Easy Bot v2](https://www.fllcasts.com/materials/337-ev3-easy-bot-v2) | Companion |  |  | `fll-337` (23) |
| [EasyBotEV3](https://www.fllcasts.com/materials/338-easybotev3-simplest) | Companion |  |  | `fll-338` (23) |
| [Inertia Bot](https://www.fllcasts.com/materials/360-inertia-bot-lego-mindstorms-robot-with-a-large-inertia-cargo) | Companion |  |  | `fll-360` (23) |
| [Catch Bot](https://www.fllcasts.com/materials/363-simple-catch-bot-lego-mindstorms-robot-for-catching-objects) | Companion |  |  | `fll-363` (23) |
| [Spy Bot](https://www.fllcasts.com/materials/366-spy-bot-lego-mindstorms-ev3-robot-used-as-a-spy) | Companion |  |  | `fll-366` (23) |
| [Three Minute Robot](https://www.fllcasts.com/materials/370-3-minute-lego-robot) | Companion |  |  | `fll-370` (23) |
| [Space Explorer](https://www.fllcasts.com/materials/377-space-explorer-lego-mindstorms-robot-for-exploring-the-space) | Companion |  |  | `fll-377` (23) |
| [Box Lookalike](https://www.fllcasts.com/materials/394-box-robot-lookalike-light-lego-mindstorms-robot-following-the-box-robot-principle) | Companion |  |  | `fll-394` (23) |
| [Drag Car](https://www.fllcasts.com/materials/406-drag-car-lego-mindstorms-ev3-car) | Companion |  |  | `fll-406` (23) |
| [Easy Bot v3](https://www.fllcasts.com/materials/412-easy-bot-v3-simple-two-motors-ev3-mindstorms-robot-with-gears) | Companion |  |  | `fll-412` (23) |
| [Talus Collector](https://www.fllcasts.com/materials/429-talus-lego-ev3-collecting-robot) | Companion |  |  | `fll-429` (23) |
| [Snowflake](https://www.fllcasts.com/materials/433-snowflake-a-snowmobile-vehicle-built-with-lego-mindstorms-ev3) | Companion |  |  | `fll-433` (23) |
| [Rollo](https://www.fllcasts.com/materials?page=10&tag=ev3) | Companion |  |  | `fll-519` (23) |
| [Hrutur](https://www.fllcasts.com/materials/728-hrutur-a-lego-mindstorms-ev3-ram-robot) | Companion |  |  | `fll-728` (23) |
| [Cole](https://www.fllcasts.com/materials/741-cole-lego-mindstorms-ev3-robot-base-with-a-frame) | Companion |  |  | `fll-741` (23) |
| [EasyBot Cup Holder](https://www.fllcasts.com/materials/975-easybot-with-a-cup-holder) | Companion |  |  | `fll-975` (23) |
| [Five Minute Rails](https://www.fllcasts.com/materials/1044-five-minute-robot-rails) | Companion |  |  | `fll-1044` (23) |
| [WRO Large Container](https://www.fllcasts.com/materials/17-wro-robot-with-large-ball-container) | Companion |  |  | `fll-17` (24) |
| [WRO Ping Pong Container](https://www.fllcasts.com/materials/45-wro-robot-with-a-ping-pong-balls-collecting-attachment-full) | Companion |  |  | `fll-45` (24) |
| [Mic Lowne Competition](https://www.fllcasts.com/materials/51-ev3-competition-robot-by-mic-lowne) | Companion |  |  | `fll-51` (24) |
| [Competition Light](https://www.fllcasts.com/materials/94-ev3-competition-robot-light) | Companion |  |  | `fll-94` (24) |
| [WRO Catch Light](https://www.fllcasts.com/materials/114-wro-catch-and-move-robot-light-version) | Companion |  |  | `fll-114` (24) |
| [WRO Catch Full](https://www.fllcasts.com/materials/126-wro-catch-and-move-robot-full-version) | Companion |  |  | `fll-126` (24) |
| [WRO Ping Pong Collector](https://www.fllcasts.com/materials/159-wro-better-robot-for-collecting-ping-pong-balls) | Companion |  |  | `fll-159` (24) |
| [WRO Chain Collector](https://www.fllcasts.com/materials/166-wro-robot-with-chains-for-pingpong) | Companion |  |  | `fll-166` (24) |
| [WRO Box Collector](https://www.fllcasts.com/materials/185-wro-box-collecting-robot) | Companion |  |  | `fll-185` (24) |
| [Competition Full](https://www.fllcasts.com/materials/234-ev3-competition-robot-full) | Companion |  |  | `fll-234` (24) |
| [Box Robot Two](https://www.fllcasts.com/materials/257-box-robot-two-for-lego-mindstorms-competitions) | Companion |  |  | `fll-257` (24) |
| [WRO Striker](https://www.fllcasts.com/materials/552-wro-football-striker-from-lego-mindstorms) | Companion |  |  | `fll-552` (24) |
| [WRO Goalkeeper](https://www.fllcasts.com/materials/553-wro-football-goalkeeper-from-lego-mindstorms) | Companion |  |  | `fll-553` (24) |
| [Carnival](https://www.fllcasts.com/materials/755-carnival-lego-mindstorms-ev3-competition-box-robot) | Companion |  |  | `fll-755` (24) |
| [Brazilian Son](https://fllcasts.com/materials/756-brazilian-son-lego-mindstorms-ev3-robot-following-the-box-robot-principle) | Companion |  |  | `fll-756` (24) |
| [SUV Box](https://www.fllcasts.com/materials/554-suv-competition-box-robot-from-lego-mindstorms-ev3) | Companion |  |  | `fll-554` (40) |
| [Kiddo X-Y](https://www.fllcasts.com/materials/882-kiddo-the-compact-roller-coaster-box-robot-for-robotics-competitions) | Companion |  |  | `fll-882` (25) |
| [Dominator X-Y](https://www.fllcasts.com/materials/1059-dominator-x-y-box-robot) | Companion |  |  | `fll-1059` (25) |
| [Box Robot Three](https://www.fllcasts.com/materials/327-lego-box-robot-three-with-three-light-sensors-and-one-gyro) | Companion |  |  | `fll-327` (40) |
| [Box Three Large Wheels](https://www.fllcasts.com/materials/336-lego-box-robot-three-with-large-wheels-and-thee-light-sensors-and-one-gyro) | Companion |  |  | `fll-336` (40) |
| [Box Three NXT Wheels](https://www.fllcasts.com/materials/341-box-robot-three-with-large-nxt-wheels) | Companion |  |  | `fll-341` (40) |
| [Competition Three Color](https://www.fllcasts.com/materials/7-ev3-competition-robot-with-3-color-sensors) | Companion |  |  | `fll-7` (35) |
| [Led Line Follower](https://www.fllcasts.com/materials/414-led-simple-lego-mindstorms-ev3-line-following-robot) | Companion |  |  | `fll-414` (31) |
| [Umjaho](https://www.fllcasts.com/materials/626-umjaho-the-relay-line-following-robot-built-with-lego-mindstorms-ev3) | Companion |  |  | `fll-626` (39) |
| [WRO Elementary](https://www.fllcasts.com/materials/69-wro-robot-2014-elementary) | Companion |  |  | `fll-69` (35) |
| [Gen](https://www.fllcasts.com/materials/747-gen-lego-mindstorms-ev3-pedalo-robot) | Companion |  |  | `fll-747` (28) |
| [Barco](https://www.fllcasts.com/materials/750-barco-lego-mindstorms-ev3-sailboat-robot) | Companion |  |  | `fll-750` (28) |
| [Competition Light Gyro](https://www.fllcasts.com/materials/794-ev3-competition-robot-light-and-gyro-sensor) | Companion |  |  | `fll-794` (28) |
| [Robotics Supreme](https://www.fllcasts.com/materials/773-robotics-supreme-lego-mindstorms-ev3-yacht-robot) | Companion |  |  | `fll-773` (36) |
| [Maze Runner](https://www.fllcasts.com/materials/393-maze-runner-lego-mindstorms-robot-for-maze-runs) | Companion |  |  | `fll-393` (32) |
| [Turtle](https://www.fllcasts.com/materials/639-turtle-the-direction-following-turtle-robot-built-with-lego-mindstorms-ev3) | Companion |  |  | `fll-639` (32) |
| [Frankenstein](https://www.fllcasts.com/materials/77-frankenstein-lego-robot-with-motors-in-opposite-directions) | Companion |  |  | `fll-77` (22) |
| [Strange Bot](https://www.fllcasts.com/materials/361-strange-bot-lego-robot-with-two-motors-in-reverse-direction) | Companion |  |  | `fll-361` (22) |
| [Spy Vehicle](https://www.fllcasts.com/materials/367-spy-vehicle-lego-mindstorms-ev3-vehicle-acting-as-a-spy) | Companion |  |  | `fll-367` (27) |
| [Puppy](https://www.fllcasts.com/materials/415-puppy-a-dog-like-animal-robot-built-with-lego-mindstorms-ev3) | Companion |  |  | `fll-415` (27) |
| [Freedom](https://www.fllcasts.com/materials/354-freedom-folk-race-tank-robot-with-treads-and-three-ultrasonic-sensors) | Companion |  |  | `fll-354` (27) |
| [Simple Tank](https://www.fllcasts.com/materials/344-simple-tank-robot-with-lego-mindstorms-ev3) | Companion |  |  | `fll-344` (23) |
| [Space Cleaner](https://www.fllcasts.com/materials/355-space-cleaner) | Companion |  |  | `fll-355` (23) |
| [Spy Bot Tank](https://www.fllcasts.com/materials/368-spy-bot-tank-lego-mindstorms-tank-with-treads) | Companion |  |  | `fll-368` (23) |
| [Guard Tank](https://www.fllcasts.com/materials/369-guard-tank-simple-lego-mindstorms-robot-with-treads) | Companion |  |  | `fll-369` (23) |
| [Norbit](https://www.fllcasts.com/materials/465-norbit-a-lego-ev3-tank) | Companion |  |  | `fll-465` (23) |
| [Iqazator](https://www.fllcasts.com/materials/512-iqazator-ev3-tank-with-treads-and-the-strange-look-of-a-racing-car) | Companion |  |  | `fll-512` (23) |
| [Freedom Simplified](https://www.fllcasts.com/materials/520-modified-base-of-the-freedom-folk-race-tank-robot) | Companion |  |  | `fll-520` (23) |
| [Sumo Competition](https://www.fllcasts.com/materials/345-sumo-competition-robot-from-lego-mindstorms-ev3) | Companion |  |  | `fll-345` (31) |
| [Squmo](https://www.fllcasts.com/materials/591-squmo-lego-mindstorms-ev3-short-square-sumo-robot) | Companion |  |  | `fll-591` (31) |
| [Chester](https://www.fllcasts.com/materials/951-chester-3-kilograms-sumo-monstrosity-robot) | Companion |  |  | `fll-951` (31) |
| [MotoCar](https://www.fllcasts.com/materials/365-motocar-bot-lego-mindstorms-robot-that-is-kind-of-like-a-forklift) | Companion |  |  | `fll-365` (24) |
| [Dotty](https://www.fllcasts.com/materials/413-dotty-lego-mindstorms-ev3-kicking-robot) | Companion |  |  | `fll-413` (24) |
| [New Spy](https://www.fllcasts.com/materials/442-the-new-spy-lego-mindstorms-ev3-humanoid-robot) | Companion |  |  | `fll-442` (24) |
| [Arnold](https://www.fllcasts.com/materials/577-arnold-a-lego-mindstorms-ev3-dump-truck) | Companion |  |  | `fll-577` (24) |
| [Boomer](https://www.fllcasts.com/materials/403-boomer-car-with-two-driving-large-motors-built-with-lego-mindstorms-ev3) | Companion |  |  | `fll-403` (24) |
| [Clank](https://www.fllcasts.com/materials/461-clank-lego-ev3-ammo-truck) | Companion |  |  | `fll-461` (24) |
| [Comet](https://www.fllcasts.com/materials/625-comet-a-lego-mindstorms-ev3-formula-1-racing-car) | Companion |  |  | `fll-625` (24) |
| [Small Boomer](https://www.fllcasts.com/materials/404-small-boomer-lego-mindstorms-car-with-two-wheel-drive-with-one-large-motor) | Companion |  |  | `fll-404` (21) |
| [Mack](https://www.fllcasts.com/materials/430-mack-truck-built-from-lego-mindstorms-ev3) | Companion |  |  | `fll-430` (21) |
| [SkiD00](https://www.fllcasts.com/materials/642-skid00-the-lego-mindstorms-ev3-snowmobile-robot) | Companion |  |  | `fll-642` (21) |
| [Capa](https://www.fllcasts.com/materials/676-capa-a-lego-mindstorms-ev3-hammer-shark-robot) | Companion |  |  | `fll-676` (21) |
| [Mack](https://www.fllcasts.com/materials/860-mack-truck-built-from-lego-mindstorms-ev3) | Companion |  |  | `fll-860` (21) |
| [Francesco](https://www.fllcasts.com/materials/405-francesco-simple-lego-ev3-car-with-differential-rear-wheel-drive) | Companion |  |  | `fll-405` (21) |
| [Francesco 2](https://www.fllcasts.com/materials/861-francesco-2-simple-lego-ev3-car-with-differential-rear-wheel-drive) | Companion |  |  | `fll-861` (21) |
| [Dwell](https://www.fllcasts.com/materials/383-dwell-lego-mindstorms-ev3-car-with-a-medium-motor) | Companion |  |  | `fll-383` (21) |
| [Welder](https://www.fllcasts.com/materials/390-welder-super-simple-motorcycle-built-with-lego-mindstorms-ev3) | Companion |  |  | `fll-390` (21) |
| [Forger](https://www.fllcasts.com/materials/400-forger-chopper-motorcycle-with-assisting-wheels-built-with-lego-mindstorms-ev3) | Companion |  |  | `fll-400` (21) |
| [Handlebar](https://www.fllcasts.com/materials/401-handlebar-chopper-motorcycle-built-with-lego-mindstorms-ev3) | Companion |  |  | `fll-401` (21) |
| [Buffalo](https://www.fllcasts.com/materials/407-buffalo-motorcycle-with-a-side-cart-built-with-lego-mindstorms-ev3) | Companion |  |  | `fll-407` (21) |
| [Rider](https://www.fllcasts.com/materials/410-rider-even-better-motorcycle-with-a-side-cart-built-with-lego-mindstorms-ev3) | Companion |  |  | `fll-410` (21) |
| [Shotgun](https://www.fllcasts.com/materials/395-shotgun-sports-motorcycle-with-assistant-wheels-built-with-lego-mindstorms-ev3) | Companion |  |  | `fll-395` (21) |
| [Ninja](https://www.fllcasts.com/materials/396-ninja-sports-motorcycle-built-with-lego-mindstorms-ev3) | Companion |  |  | `fll-396` (21) |
| [Anty](https://www.fllcasts.com/materials/372-anty-lego-mindstorms-robot-that-behaves-like-an-ant) | Companion |  |  | `fll-372` (20) |
| [Penguin](https://www.fllcasts.com/materials/373-penguin-lego-mindstorms-robot) | Companion |  |  | `fll-373` (20) |
| [Camel](https://www.fllcasts.com/materials/416-camel-built-from-lego-ev3-mindstorms) | Companion |  |  | `fll-416` (20) |
| [Polar Bear](https://www.fllcasts.com/materials/431-polar-bear-lego-mindstorms-ev3-robot-that-looks-like-a-polar-bear) | Companion |  |  | `fll-431` (20) |
| [Snow Walker](https://www.fllcasts.com/materials/579-the-snow-walker-lego-mindstorms-ev3-robot-with-snowshoes) | Companion |  |  | `fll-579` (20) |
| [Alice](https://www.fllcasts.com/materials/646-alice-the-rooster-robot-built-with-lego-mindstorms-ev3) | Companion |  |  | `fll-646` (20) |
| [GorillaBot](https://www.fllcasts.com/materials/647-gorillabot-a-lego-mindstorms-ev3-gorilla-robot) | Companion |  |  | `fll-647` (20) |
| [Elephant](https://www.fllcasts.com/materials/674-elephant-lego-mindstorms-ev3-robot-that-looks-like-an-elephant) | Companion |  |  | `fll-674` (20) |
| [Remilo](https://www.fllcasts.com/materials/744-remilo-lego-mindstorms-ev3-boat-robot) | Companion |  |  | `fll-744` (20) |
| [Sebastian](https://www.fllcasts.com/materials/746-sebastian-a-crab-robot-built-with-lego-mindstorms-ev3) | Companion |  |  | `fll-746` (20) |
| [Antares](https://www.fllcasts.com/materials/715-antares-a-simple-lego-mindstorms-ev3-scorpion-robot) | Companion |  |  | `fll-715` (17) |
| [Cron](https://www.fllcasts.com/materials/576-cron-lego-mindstorms-ev3-crane) | Companion |  |  | `fll-576` (17) |
| [Cup Up and Away](https://www.fllcasts.com/materials/976-cup-up-and-away-lego-mindstorms-cup-lifting-robot) | Companion |  |  | `fll-976` (17) |
| [Catapult Full](https://www.fllcasts.com/materials/205-catapult-full-full-catapult-from-lego-mindstorms-with-a-motor-and-a-touch-sensor) | Companion |  |  | `fll-205` (13) |
| [Real Steel](https://www.fllcasts.com/materials?page=7&tag=ev3) | Companion |  |  | `fll-557` (13) |
| [SecurityDoor](https://www.fllcasts.com/materials/641-securitydoor-robot-door-built-with-lego-mindstorms-ev3) | Companion |  |  | `fll-641` (13) |
| [Pressure Plate](https://www.fllcasts.com/materials/644-pressure-plate-a-lego-mindstorms-ev3-pressure-plate-robot) | Companion |  |  | `fll-644` (13) |
| [Iftx](https://www.fllcasts.com/materials/662-iftx-a-useless-machine-built-from-lego-mindstorms-ev3) | Companion |  |  | `fll-662` (13) |
| [Devi](https://www.fllcasts.com/materials/742-devi-a-really-stubborn-lego-mindstorms-ev3-robot) | Companion |  |  | `fll-742` (13) |
| [Mintonette](https://www.fllcasts.com/materials/634-mintonette-a-lego-volleyball-shooter-robot) | Companion |  |  | `fll-634` (13) |
| [Fint](https://www.fllcasts.com/materials/726-fint-a-lego-mindstorms-ev3-goalkeeper-robot) | Companion |  |  | `fll-726` (13) |
| [Scorpion](https://www.fllcasts.com/materials/417-scorpion-lego-ev3-robot) | Companion |  |  | `fll-417` (13) |
| [Torvi](https://www.fllcasts.com/materials/518-torvi-ball-shooting-lego-machine) | Companion |  |  | `fll-518` (13) |
| [Mintonet](https://www.fllcasts.com/materials/636-mintonet-a-lego-volleyball-robot) | Companion |  |  | `fll-636` (13) |
| [Varvilina](https://www.fllcasts.com/materials/590-varvilina-a-lego-mindstorms-ev3-color-wheel-robot) | Companion |  |  | `fll-590` (22) |
| [Whitiki](https://www.fllcasts.com/materials/649-whitiki-a-lego-mindstorms-ev3-plastic-sorting-robot) | Companion |  |  | `fll-649` (22) |
| [CubeHunter](https://www.fllcasts.com/materials/418-cubehunter-lego-ev3-ball-cube-sorting-robot) | Companion |  |  | `fll-418` (18) |
| [Geldautomaat](https://www.fllcasts.com/materials/737-geldautomaat-a-lego-mindstorms-ev3-atm-robot) | Companion |  |  | `fll-737` (25) |
| [Security Plate](https://www.fllcasts.com/materials/640-security-plate-a-pressure-plate-detecting-the-weight-changes-with-light-sensor-built-with-lego-mindstorms-ev3) | Companion |  |  | `fll-640` (16) |
| [WatchTower](https://www.fllcasts.com/materials/717-watchtower-a-lego-mindstorms-ev3-security-robot) | Companion |  |  | `fll-717` (15) |
| [Laboratory 2.0](https://fllcasts.com/materials/752-laboratory-2-0-lego-mindstorms-ev3-robot-for-experiments) | Companion |  |  | `fll-752` (15) |
| [Uylam](https://www.fllcasts.com/materials/758-uylam-lego-mindstorms-ev3-steamship-simulator-robot) | Companion |  |  | `fll-758` (15) |
| [Scrooge McRobot](https://www.fllcasts.com/materials/783-scrooge-mcrobot-lego-mindstorms-ev3-coin-counting-robot) | Companion |  |  | `fll-783` (15) |
| [Yolanda](https://www.fllcasts.com/materials/785-yolanda-lego-mindstorms-ev3-sailship-robot) | Companion |  |  | `fll-785` (15) |
| [Chronos](https://www.fllcasts.com/materials/978-chronos-lego-mindstorms-ev3-clock-robot) | Companion |  |  | `fll-978` (17) |
| [Susan and Mark](https://www.fllcasts.com/materials/723-susan-and-mark-a-lego-mindstorms-ev3-t-rex-chasing-a-car) | Companion |  |  | `fll-723` (17) |
| [Cody](https://www.fllcasts.com/materials/788-cody-the-lego-mindstorms-ev3-barcode-reader-robot) | Companion |  |  | `fll-788` (21) |
| [Kinesthetic Game](https://www.fllcasts.com/materials/869-ev3-kinesthetic-and-memory-game) | Companion |  |  | `fll-869` (18) |
| [Safe](https://www.fllcasts.com/materials/434-safe-built-from-lego-ev3) | Companion |  |  | `fll-434` (11) |
| [Laboratory](https://www.fllcasts.com/materials/748-laboratory-a-lego-mindstorms-ev3-experiment-robot) | Companion |  |  | `fll-748` (11) |
| [Rollbar](https://www.fllcasts.com/materials/757-rollbar-a-lego-mindstorms-ev3-distance-measuring-robot) | Companion |  |  | `fll-757` (11) |
| [DINOR3X](https://www.fllcasts.com/materials/734-dinor3x-a-dinosaur-from-lego-mindstorms-ev3-retail) | Companion |  |  | `fll-734` (33) |
| [EV3 Catapult](https://www.fllcasts.com/materials/223-building-instructions-for-catapult-robot-from-lego-mindstorms-kit) | Companion |  |  | `fll-223` (11) |
| [Frog Bot](https://www.fllcasts.com/materials/371-frog-bot-lego-mindstorms-robot-that-could-jump) | Companion |  |  | `fll-371` (11) |
| [Iknathir](https://www.fllcasts.com/materials/789-iknathir-lego-mindstorms-ev3-aircraft-carrier-robot) | Companion |  |  | `fll-789` (11) |
| [Radarford](https://www.fllcasts.com/materials/633-radarford-the-traffic-police-officer-speed-radar-robot-built-with-lego-mindstorms-ev3) | Companion |  |  | `fll-633` (13) |
| [Voli](https://www.fllcasts.com/materials/761-voli-lego-mindstorms-ev3-robot-measuring-volume) | Companion |  |  | `fll-761` (13) |
| [Mantissa](https://www.fllcasts.com/materials/680-mantissa-a-lego-mindstorms-ev3-mantis-robot) | Companion |  |  | `fll-680` (11) |
| [Ane](https://www.fllcasts.com/materials/1330-ane-a-lego-mindstorms-musician-robot) | Companion |  |  | `fll-1330` (11) |

## MindCuber

| Model and original source | Guide | Source images | New illustrations | Python profiles and method counts |
|---|---|---:|---|---|
| [MINDCUB3R](https://mindcuber.com/mindcub3r/MindCub3r-v1p0.pdf) | Companion and Education edition |  |  | `mindcub3r` (16)<br>`mindcub3r-white` (16) |

## YouTube

| Model and original source | Guide | Source images | New illustrations | Python profiles and method counts |
|---|---|---:|---|---|
| [Telegraph and Printer](https://www.youtube.com/watch?v=dIgSKPzLC9g) | Companion |  |  | `telegraph` (25) |
| [LuuMa EV3](https://www.youtube.com/watch?v=6xCd55oSgO4) | Companion |  |  | `luuma` (23) |
| [Egg Decorator](https://www.youtube.com/watch?v=1yc62Ku6-4I) | Companion |  |  | `egg-decorator` (20) |
