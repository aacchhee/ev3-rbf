# FLLCasts EV3 classroom exercises

This draft maps **138 material numbers** from the public
[FLLCasts EV3 index](https://www.fllcasts.com/materials?tag=ev3) to
45 new Python exercises and the existing DINOR3X program. The numbers
identify source entries. Related versions and repeated designs can share
an exercise. Every exercise works offline with fixed synthetic inputs.

## Find a robot and inspect a decision

```powershell
python -m examples fllcasts --find SUV
python -m examples fllcasts --find gyro
python -m examples fll-554 --steps
python -m examples fll-554 --csv simulated-alignment.csv
python -m examples fll-1059 --steps
```

Search is case insensitive and matches the name, number, device or
shared lesson. Each row includes the exact material alias and shared
exercise. `fll-554` and `fll-align` compile the same code. Example CSVs
are simulated and require a new filename. See the [sensor guide](SENSORS.md)
for the format of logs from future bench work.

Start with the [SUV](https://www.fllcasts.com/materials/554-suv-competition-box-robot-from-lego-mindstorms-ev3).
Its high-mounted sensors suit alignment at a cross-line. Look at the
sequence of left reflection, right reflection and heading change in
the CSV. The first sample requests straight travel. The second, with
20 on the left and 60 on the right, holds the left wheel while the right
advances. Both readings then fall below 35 and the lesson exits. A
heading change over 15° also ends the exercise. The gyro is relative
to the first reading.

For a second example compare [Dominator](https://www.fllcasts.com/materials/1059-dominator-x-y-box-robot)
and [Kiddo](https://www.fllcasts.com/materials/882-kiddo-the-compact-roller-coaster-box-robot-for-robotics-competitions).
Both use the X-Y exercise. A simulated Enter press tests the two centered,
empty axes in sequence. Each moves 15 motor degrees out and back. If
the first motor fails to move, the second one never starts.

## Scope and assumptions

- **Offline only.** The CLI compiles and traces the actual EV3 instructions
  in memory. No EV3 connection, upload, motion or physical validation was
  performed. These are classroom experiments. A match in the device
  inspector does not verify a physical build.
- This is a selection from the 298 entries on the first 15 public
  [index pages](https://www.fllcasts.com/materials?tag=ev3). It covers
  self-contained vehicles, competition robots, walking models and
  stationary machines. The list excludes standalone attachment frames,
  grabbers, split construction steps, partially built chassis, individual
  modules, controllers and field pieces. For example, the complete
  kinesthetic game (869) is included while its separate modules are omitted.
  The simplified Freedom tank (520) can move on its own. It uses the
  tracked exercise without the original three range sensors.
- **Ports are project choices.** Some guides require a subscription.
  The profiles use public descriptions and suggested classroom wiring.
  They cover the exercise hardware only. Some exercises require additional
  sensors. They do not establish an exact parts list, individual motor
  direction, supported travel, gear ratio or kit compatibility. Check
  against the specific instructions before any future supervised test.
- On a paired base we conventionally use B left and C right. Strange Bot
  and Frankenstein use opposite shaft directions. The steering exercises
  distinguish drive, steering and the sizes of those motors. Buttons are
  simulated once per read. Replays use no homing or mechanical feedback
  beyond the compiler's normal motor checks.
- A **motion** exercise demonstrates one part of the mechanism with
  bounded travel. A **sensor** exercise reads and logs data or makes a
  display decision while leaving outputs idle. A **panel** exercise uses
  the brick buttons as stand-ins. It needs no external devices. For example,
  Rollbar and Laboratory count manually marked intervals. They cannot read
  a wheel encoder as a ruler. The launcher and catapult examples leave
  actuators idle. Ane's cue is silent.

## Change the exercise in Python

Choose the class via a material number or import it directly. Save the
function in a Python file so the compiler can read its source.

```python
from fllcasts import FLL_MODELS
from robot import brick_lesson

@brick_lesson(robot=FLL_MODELS["fll-1059"].robot)
def inspect_plate(robot):
    if robot.button(2):
        robot.test_plate()
    else:
        robot.show("Ready")

print(*inspect_plate().steps(), sep="\n")
```

The [profile registry](fllcasts.py) gives each mechanism a class, a set
of device roles and a list of material numbers. The [lessons](examples/fllcasts.py)
define what happens and supply repeatable sensor samples. The
[tests](tests/test_fllcasts.py) check selection, wiring, stopping and
passive behavior. To adapt an exercise, change the relevant lesson
and its inputs together. A change in a shared lesson affects every
entry that uses it.

## Material index

Use `fll-` followed by the linked number, for example `fll-414`.
Links lead to FLLCasts, which hosts the original designs and credits.
Where a direct page was unavailable, the link points to its EV3 index
page. Index ordering can change. Display names below are shortened.
The repository contains no third-party build files or programs.

| Exercise | Mode | Material numbers and builds |
|---|---|---|
| `fll-drive` | Motion | [3 EasyBot](https://www.fllcasts.com/materials/3-easybot-build-with-lego-mindstorms-ev3) · [263 Easy Bot](https://www.fllcasts.com/materials/263-easy-bot-from-ev3) · [265 Five Minute Bot](https://www.fllcasts.com/materials/265-five-minute-bot) · [282 Castor Bot](https://www.fllcasts.com/materials/282-lego-mindstorms-castor-bot-building-instruction) |
| `fll-drive` | Motion | [337 Easy Bot v2](https://www.fllcasts.com/materials/337-ev3-easy-bot-v2) · [338 EasyBotEV3](https://www.fllcasts.com/materials/338-easybotev3-simplest) · [360 Inertia Bot](https://www.fllcasts.com/materials/360-inertia-bot-lego-mindstorms-robot-with-a-large-inertia-cargo) · [363 Catch Bot](https://www.fllcasts.com/materials/363-simple-catch-bot-lego-mindstorms-robot-for-catching-objects) |
| `fll-drive` | Motion | [366 Spy Bot](https://www.fllcasts.com/materials/366-spy-bot-lego-mindstorms-ev3-robot-used-as-a-spy) · [370 Three Minute Robot](https://www.fllcasts.com/materials/370-3-minute-lego-robot) · [377 Space Explorer](https://www.fllcasts.com/materials/377-space-explorer-lego-mindstorms-robot-for-exploring-the-space) · [394 Box Lookalike](https://www.fllcasts.com/materials/394-box-robot-lookalike-light-lego-mindstorms-robot-following-the-box-robot-principle) |
| `fll-drive` | Motion | [406 Drag Car](https://www.fllcasts.com/materials/406-drag-car-lego-mindstorms-ev3-car) · [412 Easy Bot v3](https://www.fllcasts.com/materials/412-easy-bot-v3-simple-two-motors-ev3-mindstorms-robot-with-gears) · [429 Talus Collector](https://www.fllcasts.com/materials/429-talus-lego-ev3-collecting-robot) · [433 Snowflake](https://www.fllcasts.com/materials/433-snowflake-a-snowmobile-vehicle-built-with-lego-mindstorms-ev3) |
| `fll-drive` | Motion | [519 Rollo](https://www.fllcasts.com/materials?page=10&tag=ev3) · [728 Hrutur](https://www.fllcasts.com/materials/728-hrutur-a-lego-mindstorms-ev3-ram-robot) · [741 Cole](https://www.fllcasts.com/materials/741-cole-lego-mindstorms-ev3-robot-base-with-a-frame) · [975 EasyBot Cup Holder](https://www.fllcasts.com/materials/975-easybot-with-a-cup-holder) |
| `fll-drive` | Motion | [1044 Five Minute Rails](https://www.fllcasts.com/materials/1044-five-minute-robot-rails) |
| `fll-competition` | Motion | [17 WRO Large Container](https://www.fllcasts.com/materials/17-wro-robot-with-large-ball-container) · [45 WRO Ping Pong Container](https://www.fllcasts.com/materials/45-wro-robot-with-a-ping-pong-balls-collecting-attachment-full) · [51 Mic Lowne Competition](https://www.fllcasts.com/materials/51-ev3-competition-robot-by-mic-lowne) · [94 Competition Light](https://www.fllcasts.com/materials/94-ev3-competition-robot-light) |
| `fll-competition` | Motion | [114 WRO Catch Light](https://www.fllcasts.com/materials/114-wro-catch-and-move-robot-light-version) · [126 WRO Catch Full](https://www.fllcasts.com/materials/126-wro-catch-and-move-robot-full-version) · [159 WRO Ping Pong Collector](https://www.fllcasts.com/materials/159-wro-better-robot-for-collecting-ping-pong-balls) · [166 WRO Chain Collector](https://www.fllcasts.com/materials/166-wro-robot-with-chains-for-pingpong) |
| `fll-competition` | Motion | [185 WRO Box Collector](https://www.fllcasts.com/materials/185-wro-box-collecting-robot) · [234 Competition Full](https://www.fllcasts.com/materials/234-ev3-competition-robot-full) · [257 Box Robot Two](https://www.fllcasts.com/materials/257-box-robot-two-for-lego-mindstorms-competitions) · [552 WRO Striker](https://www.fllcasts.com/materials/552-wro-football-striker-from-lego-mindstorms) |
| `fll-competition` | Motion | [553 WRO Goalkeeper](https://www.fllcasts.com/materials/553-wro-football-goalkeeper-from-lego-mindstorms) · [755 Carnival](https://www.fllcasts.com/materials/755-carnival-lego-mindstorms-ev3-competition-box-robot) · [756 Brazilian Son](https://fllcasts.com/materials/756-brazilian-son-lego-mindstorms-ev3-robot-following-the-box-robot-principle) |
| `fll-align` | Motion | [554 SUV Box](https://www.fllcasts.com/materials/554-suv-competition-box-robot-from-lego-mindstorms-ev3) |
| `fll-xy` | Motion | [882 Kiddo X-Y](https://www.fllcasts.com/materials/882-kiddo-the-compact-roller-coaster-box-robot-for-robotics-competitions) · [1059 Dominator X-Y](https://www.fllcasts.com/materials/1059-dominator-x-y-box-robot) |
| `fll-triple` | Motion | [327 Box Robot Three](https://www.fllcasts.com/materials/327-lego-box-robot-three-with-three-light-sensors-and-one-gyro) · [336 Box Three Large Wheels](https://www.fllcasts.com/materials/336-lego-box-robot-three-with-large-wheels-and-thee-light-sensors-and-one-gyro) · [341 Box Three NXT Wheels](https://www.fllcasts.com/materials/341-box-robot-three-with-large-nxt-wheels) |
| `fll-three-light` | Motion | [7 Competition Three Color](https://www.fllcasts.com/materials/7-ev3-competition-robot-with-3-color-sensors) |
| `fll-line` | Motion | [414 Led Line Follower](https://www.fllcasts.com/materials/414-led-simple-lego-mindstorms-ev3-line-following-robot) |
| `fll-relay` | Motion | [626 Umjaho](https://www.fllcasts.com/materials/626-umjaho-the-relay-line-following-robot-built-with-lego-mindstorms-ev3) |
| `fll-dual` | Motion | [69 WRO Elementary](https://www.fllcasts.com/materials/69-wro-robot-2014-elementary) |
| `fll-gyro` | Motion | [747 Gen](https://www.fllcasts.com/materials/747-gen-lego-mindstorms-ev3-pedalo-robot) · [750 Barco](https://www.fllcasts.com/materials/750-barco-lego-mindstorms-ev3-sailboat-robot) · [794 Competition Light Gyro](https://www.fllcasts.com/materials/794-ev3-competition-robot-light-and-gyro-sensor) |
| `fll-light-gyro` | Motion | [773 Robotics Supreme](https://www.fllcasts.com/materials/773-robotics-supreme-lego-mindstorms-ev3-yacht-robot) |
| `fll-turtle` | Motion | [393 Maze Runner](https://www.fllcasts.com/materials/393-maze-runner-lego-mindstorms-robot-for-maze-runs) · [639 Turtle](https://www.fllcasts.com/materials/639-turtle-the-direction-following-turtle-robot-built-with-lego-mindstorms-ev3) |
| `fll-reverse` | Motion | [77 Frankenstein](https://www.fllcasts.com/materials/77-frankenstein-lego-robot-with-motors-in-opposite-directions) · [361 Strange Bot](https://www.fllcasts.com/materials/361-strange-bot-lego-robot-with-two-motors-in-reverse-direction) |
| `fll-range` | Motion | [367 Spy Vehicle](https://www.fllcasts.com/materials/367-spy-vehicle-lego-mindstorms-ev3-vehicle-acting-as-a-spy) · [415 Puppy](https://www.fllcasts.com/materials/415-puppy-a-dog-like-animal-robot-built-with-lego-mindstorms-ev3) |
| `fll-three-range` | Motion | [354 Freedom](https://www.fllcasts.com/materials/354-freedom-folk-race-tank-robot-with-treads-and-three-ultrasonic-sensors) |
| `fll-tracks` | Motion | [344 Simple Tank](https://www.fllcasts.com/materials/344-simple-tank-robot-with-lego-mindstorms-ev3) · [355 Space Cleaner](https://www.fllcasts.com/materials/355-space-cleaner) · [368 Spy Bot Tank](https://www.fllcasts.com/materials/368-spy-bot-tank-lego-mindstorms-tank-with-treads) · [369 Guard Tank](https://www.fllcasts.com/materials/369-guard-tank-simple-lego-mindstorms-robot-with-treads) |
| `fll-tracks` | Motion | [465 Norbit](https://www.fllcasts.com/materials/465-norbit-a-lego-ev3-tank) · [512 Iqazator](https://www.fllcasts.com/materials/512-iqazator-ev3-tank-with-treads-and-the-strange-look-of-a-racing-car) · [520 Freedom Simplified](https://www.fllcasts.com/materials/520-modified-base-of-the-freedom-folk-race-tank-robot) |
| `fll-ring` | Motion | [345 Sumo Competition](https://www.fllcasts.com/materials/345-sumo-competition-robot-from-lego-mindstorms-ev3) · [591 Squmo](https://www.fllcasts.com/materials/591-squmo-lego-mindstorms-ev3-short-square-sumo-robot) · [951 Chester](https://www.fllcasts.com/materials/951-chester-3-kilograms-sumo-monstrosity-robot) |
| `fll-track-tool` | Motion | [365 MotoCar](https://www.fllcasts.com/materials/365-motocar-bot-lego-mindstorms-robot-that-is-kind-of-like-a-forklift) · [413 Dotty](https://www.fllcasts.com/materials/413-dotty-lego-mindstorms-ev3-kicking-robot) · [442 New Spy](https://www.fllcasts.com/materials/442-the-new-spy-lego-mindstorms-ev3-humanoid-robot) · [577 Arnold](https://www.fllcasts.com/materials/577-arnold-a-lego-mindstorms-ev3-dump-truck) |
| `fll-rack` | Motion | [403 Boomer](https://www.fllcasts.com/materials/403-boomer-car-with-two-driving-large-motors-built-with-lego-mindstorms-ev3) · [461 Clank](https://www.fllcasts.com/materials/461-clank-lego-ev3-ammo-truck) · [625 Comet](https://www.fllcasts.com/materials/625-comet-a-lego-mindstorms-ev3-formula-1-racing-car) |
| `fll-car` | Motion | [404 Small Boomer](https://www.fllcasts.com/materials/404-small-boomer-lego-mindstorms-car-with-two-wheel-drive-with-one-large-motor) · [430 Mack](https://www.fllcasts.com/materials/430-mack-truck-built-from-lego-mindstorms-ev3) · [642 SkiD00](https://www.fllcasts.com/materials/642-skid00-the-lego-mindstorms-ev3-snowmobile-robot) · [676 Capa](https://www.fllcasts.com/materials/676-capa-a-lego-mindstorms-ev3-hammer-shark-robot) |
| `fll-car` | Motion | [860 Mack](https://www.fllcasts.com/materials/860-mack-truck-built-from-lego-mindstorms-ev3) |
| `fll-diff` | Motion | [405 Francesco](https://www.fllcasts.com/materials/405-francesco-simple-lego-ev3-car-with-differential-rear-wheel-drive) · [861 Francesco 2](https://www.fllcasts.com/materials/861-francesco-2-simple-lego-ev3-car-with-differential-rear-wheel-drive) |
| `fll-small-car` | Motion | [383 Dwell](https://www.fllcasts.com/materials/383-dwell-lego-mindstorms-ev3-car-with-a-medium-motor) |
| `fll-bike` | Motion | [390 Welder](https://www.fllcasts.com/materials/390-welder-super-simple-motorcycle-built-with-lego-mindstorms-ev3) · [400 Forger](https://www.fllcasts.com/materials/400-forger-chopper-motorcycle-with-assisting-wheels-built-with-lego-mindstorms-ev3) · [401 Handlebar](https://www.fllcasts.com/materials/401-handlebar-chopper-motorcycle-built-with-lego-mindstorms-ev3) · [407 Buffalo](https://www.fllcasts.com/materials/407-buffalo-motorcycle-with-a-side-cart-built-with-lego-mindstorms-ev3) |
| `fll-bike` | Motion | [410 Rider](https://www.fllcasts.com/materials/410-rider-even-better-motorcycle-with-a-side-cart-built-with-lego-mindstorms-ev3) |
| `fll-small-bike` | Motion | [395 Shotgun](https://www.fllcasts.com/materials/395-shotgun-sports-motorcycle-with-assistant-wheels-built-with-lego-mindstorms-ev3) · [396 Ninja](https://www.fllcasts.com/materials/396-ninja-sports-motorcycle-built-with-lego-mindstorms-ev3) |
| `fll-gait` | Motion | [372 Anty](https://www.fllcasts.com/materials/372-anty-lego-mindstorms-robot-that-behaves-like-an-ant) · [373 Penguin](https://www.fllcasts.com/materials/373-penguin-lego-mindstorms-robot) · [416 Camel](https://www.fllcasts.com/materials/416-camel-built-from-lego-ev3-mindstorms) · [431 Polar Bear](https://www.fllcasts.com/materials/431-polar-bear-lego-mindstorms-ev3-robot-that-looks-like-a-polar-bear) |
| `fll-gait` | Motion | [579 Snow Walker](https://www.fllcasts.com/materials/579-the-snow-walker-lego-mindstorms-ev3-robot-with-snowshoes) · [646 Alice](https://www.fllcasts.com/materials/646-alice-the-rooster-robot-built-with-lego-mindstorms-ev3) · [647 GorillaBot](https://www.fllcasts.com/materials/647-gorillabot-a-lego-mindstorms-ev3-gorilla-robot) · [674 Elephant](https://www.fllcasts.com/materials/674-elephant-lego-mindstorms-ev3-robot-that-looks-like-an-elephant) |
| `fll-gait` | Motion | [744 Remilo](https://www.fllcasts.com/materials/744-remilo-lego-mindstorms-ev3-boat-robot) · [746 Sebastian](https://www.fllcasts.com/materials/746-sebastian-a-crab-robot-built-with-lego-mindstorms-ev3) |
| `fll-link` | Motion | [715 Antares](https://www.fllcasts.com/materials/715-antares-a-simple-lego-mindstorms-ev3-scorpion-robot) |
| `fll-crane` | Motion | [576 Cron](https://www.fllcasts.com/materials/576-cron-lego-mindstorms-ev3-crane) · [976 Cup Up and Away](https://www.fllcasts.com/materials/976-cup-up-and-away-lego-mindstorms-cup-lifting-robot) |
| `fll-touch` | Sensor | [205 Catapult Full](https://www.fllcasts.com/materials/205-catapult-full-full-catapult-from-lego-mindstorms-with-a-motor-and-a-touch-sensor) · [557 Real Steel](https://www.fllcasts.com/materials?page=7&tag=ev3) · [641 SecurityDoor](https://www.fllcasts.com/materials/641-securitydoor-robot-door-built-with-lego-mindstorms-ev3) · [644 Pressure Plate](https://www.fllcasts.com/materials/644-pressure-plate-a-lego-mindstorms-ev3-pressure-plate-robot) |
| `fll-touch` | Sensor | [662 Iftx](https://www.fllcasts.com/materials/662-iftx-a-useless-machine-built-from-lego-mindstorms-ev3) · [742 Devi](https://www.fllcasts.com/materials/742-devi-a-really-stubborn-lego-mindstorms-ev3-robot) |
| `fll-goal` | Sensor | [634 Mintonette](https://www.fllcasts.com/materials/634-mintonette-a-lego-volleyball-shooter-robot) · [726 Fint](https://www.fllcasts.com/materials/726-fint-a-lego-mindstorms-ev3-goalkeeper-robot) |
| `fll-signal` | Sensor | [417 Scorpion](https://www.fllcasts.com/materials/417-scorpion-lego-ev3-robot) · [518 Torvi](https://www.fllcasts.com/materials/518-torvi-ball-shooting-lego-machine) · [636 Mintonet](https://www.fllcasts.com/materials/636-mintonet-a-lego-volleyball-robot) |
| `fll-color-wheel` | Motion | [590 Varvilina](https://www.fllcasts.com/materials/590-varvilina-a-lego-mindstorms-ev3-color-wheel-robot) · [649 Whitiki](https://www.fllcasts.com/materials/649-whitiki-a-lego-mindstorms-ev3-plastic-sorting-robot) |
| `fll-sort` | Sensor | [418 CubeHunter](https://www.fllcasts.com/materials/418-cubehunter-lego-ev3-ball-cube-sorting-robot) |
| `fll-atm` | Motion | [737 Geldautomaat](https://www.fllcasts.com/materials/737-geldautomaat-a-lego-mindstorms-ev3-atm-robot) |
| `fll-light` | Sensor | [640 Security Plate](https://www.fllcasts.com/materials/640-security-plate-a-pressure-plate-detecting-the-weight-changes-with-light-sensor-built-with-lego-mindstorms-ev3) |
| `fll-rate` | Sensor | [717 WatchTower](https://www.fllcasts.com/materials/717-watchtower-a-lego-mindstorms-ev3-security-robot) |
| `fll-angle` | Sensor | [752 Laboratory 2.0](https://fllcasts.com/materials/752-laboratory-2-0-lego-mindstorms-ev3-robot-for-experiments) · [758 Uylam](https://www.fllcasts.com/materials/758-uylam-lego-mindstorms-ev3-steamship-simulator-robot) · [783 Scrooge McRobot](https://www.fllcasts.com/materials/783-scrooge-mcrobot-lego-mindstorms-ev3-coin-counting-robot) · [785 Yolanda](https://www.fllcasts.com/materials/785-yolanda-lego-mindstorms-ev3-sailship-robot) |
| `fll-clock` | Motion | [978 Chronos](https://www.fllcasts.com/materials/978-chronos-lego-mindstorms-ev3-clock-robot) |
| `fll-chase` | Motion | [723 Susan and Mark](https://www.fllcasts.com/materials/723-susan-and-mark-a-lego-mindstorms-ev3-t-rex-chasing-a-car) |
| `fll-barcode` | Motion | [788 Cody](https://www.fllcasts.com/materials/788-cody-the-lego-mindstorms-ev3-barcode-reader-robot) |
| `fll-memory` | Sensor | [869 Kinesthetic Game](https://www.fllcasts.com/materials/869-ev3-kinesthetic-and-memory-game) |
| `fll-lock` | Panel | [434 Safe](https://www.fllcasts.com/materials/434-safe-built-from-lego-ev3) |
| `fll-measure` | Panel | [748 Laboratory](https://www.fllcasts.com/materials/748-laboratory-a-lego-mindstorms-ev3-experiment-robot) · [757 Rollbar](https://www.fllcasts.com/materials/757-rollbar-a-lego-mindstorms-ev3-distance-measuring-robot) |
| `dinosaur` | Motion | [734 DINOR3X](https://www.fllcasts.com/materials/734-dinor3x-a-dinosaur-from-lego-mindstorms-ev3-retail) |
| `fll-panel` | Panel | [223 EV3 Catapult](https://www.fllcasts.com/materials/223-building-instructions-for-catapult-robot-from-lego-mindstorms-kit) · [371 Frog Bot](https://www.fllcasts.com/materials/371-frog-bot-lego-mindstorms-robot-that-could-jump) · [789 Iknathir](https://www.fllcasts.com/materials/789-iknathir-lego-mindstorms-ev3-aircraft-carrier-robot) |
| `fll-range-log` | Sensor | [633 Radarford](https://www.fllcasts.com/materials/633-radarford-the-traffic-police-officer-speed-radar-robot-built-with-lego-mindstorms-ev3) · [761 Voli](https://www.fllcasts.com/materials/761-voli-lego-mindstorms-ev3-robot-measuring-volume) |
| `fll-gesture` | Panel | [680 Mantissa](https://www.fllcasts.com/materials/680-mantissa-a-lego-mindstorms-ev3-mantis-robot) · [1330 Ane](https://www.fllcasts.com/materials/1330-ane-a-lego-mindstorms-musician-robot) |
