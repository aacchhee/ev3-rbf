# Robots for the two standard EV3 sets

The five entries for 45544 cover the [LEGO Education Core Set models
and Robot Educator](https://education.lego.com/en-us/product-resources/mindstorms-ev3/downloads/building-instructions/).
The five entries for 31313 are the [main Home set builds](https://www.lego.com/en-gb/product/lego-mindstorms-ev3-31313).
See the [27 EV3Lessons designs](EV3LESSONS.md) for additional builds,
including [Enterprise and Discovery](#enterprise-and-discovery), or open
the [example catalog](examples/README.md).

**Offline development.** Every command in this section compiles a lesson
with Python and feeds simulated inputs to its EV3 instructions. Nothing
connects to the brick. The sensor and motor layouts have not been checked
on a physical build. Keep every motor and attachment lesson off the
brick pending review and supervised testing.

```powershell
python -m examples sets
python -m examples ev3lessons
python -m examples robotsquare
python -m examples fllcasts --find gyro
python -m examples puppy --steps
python -m examples gripp3r --steps
python -m examples color-sorter --csv simulated-sort.csv
python -m examples gyro-boy --csv simulated-balance.csv
```

Use the name in the first column with `python -m examples`. The
[standard classes](models.py) and [EV3Lessons classes](ev3lessons.py)
can also be used in your own decorated lessons.
Read the roles on the wiring table before choosing a program. A motor
on A can be a gripper, a leg or a steering mechanism.

## Education Core · 45544-1

| Name and class | Motor roles | Inputs | What the lesson demonstrates |
|---|---|---|---|
| `driving-base` · `DrivingBase` | B left, C right, optional A lift | Optional 1 touch, 2 gyro, 3 color, 4 ultrasonic | Straight segments and a 90° turn using wheel geometry. |
| `color-sorter` · `ColorSorter` | A feeder, D belt | 1 home switch, 3 color | Identify one item, route blue, green, yellow or red to bins 1–4, return and check the switch. |
| `gyro-boy` · `GyroBoy` | D left, A right, C arms | 1 color, 2 gyro, 4 ultrasonic | Record decisions for a PC balance simulation. The brick lesson leaves every motor idle. |
| `puppy` · `Puppy` | D left leg, A right leg, C head | 1 touch, 4 color | Stretch on a new pat and nod on a new colored treat. |
| `robot-arm` · `RobotArmH25` | A gripper, B elbow, C base | 1 base switch, 3 reflected light | Choose left or right, perform one empty pick and return via the center. |

The [five lessons](examples/core.py) use these starting assumptions.

- **Driving Base.** Start from [55.5 mm wheels and a 104 mm track](https://pybricks.com/ev3-micropython/examples/robot_educator_basic.html).
  Override `wheel_diameter` and `track_width` in metres for your build.
  Use `touch` for the bumper, `gyro-square` for the gyro, `color` with
  the forward-facing color sensor, `tune` with the downward-facing sensor
  and `ultrasonic` for the medium-motor and cuboid exercise.
- **[Color Sorter](https://pybricks.com/ev3-micropython/examples/color_sorter.html).**
  Start with the carriage on its switch and the feeder indexed by hand.
  The example checks for Enter once after reading the color. The replay
  simulates a held Enter. Missing references or an unknown color skip
  movement. The bin offsets are illustrative motor degrees.
- **[Gyro Boy](https://pybricks.com/ev3-micropython/examples/gyro_boy.html).**
  Use the support stand. The sensor lesson logs angular rate, color,
  distance and a command every half second. Red or no echo requests
  stop. A nearby obstacle requests reverse. Green requests forward,
  blue right, yellow left and white reverse. The PC feeds the requests
  to a [simplified balance model](examples/control.py) with its own
  simulated tilt and rate. The measured gyro values are for inspection.
  **This cannot balance a physical Gyro Boy.** Real balancing requires
  continuous wheel feedback and fast motor updates. Normal lessons wait
  for motor actions to finish before reading sensors again.
- **[Puppy](https://pybricks.com/ev3-micropython/examples/puppy.html).**
  The short gestures assume a lying puppy with a raised head. The nod
  converts five head degrees through the 72-to-1 gearing. No hard-stop
  homing, speech, or full behavior simulation is attempted.
- **[Robot Arm H25](https://pybricks.com/ev3-micropython/examples/robot_arm.html).**
  Start empty with the gripper open, the base switch pressed and the elbow
  raised over its white reference. The example samples Left and Right
  once. Exactly one selection and at least 32% reflection are required.
  Recheck reflection before each return swivel. The example uses relative
  moves with 3-to-1 base and 5-to-1 elbow transmission. The threshold,
  directions and linkage limits still need bench validation. Motor
  release can allow the arm to drop. Do not rely on it to hold a load.

## Home · 31313-1

| Name and class | Motor roles | Inputs | What the lesson demonstrates |
|---|---|---|---|
| `track3r` · `Track3r` | B+C tracks, optional A attachment | 4 infrared | Steering and beacon events. Try `claw`, `spinner`, `hammer` or `ball` for A. |
| `gripp3r` · `Gripp3r` | B+C tracks, A claw | 1 touch, 4 infrared | Drive on channel 1, open or close on channel 4, close by one increment on contact. |
| `ev3rstorm` · `Ev3rstorm` | B+C tracks, A tool | 1 touch, 3 color, 4 infrared | Drive and tool channels with a touch exit. Color is part of the profile and unused in this lesson. |
| `r3ptar` · `R3ptar` | A steering, B drive, D strike | 4 infrared | Steer, move and react once per approach. Switching sensor modes adds delay. |
| `spik3r` · `Spik3r` | A claw, B drive, D tail | 1 touch, 4 infrared | React to a touch or beacon press, then return the tail. |

These are [bounded adaptations](examples/robots.py) of the corresponding
[ev3dev examples](https://github.com/ev3dev/ev3dev-lang-python-demo/tree/99eb25392ff350a2f9a3c180c3892c29d1fa5a21/robots).
They use the port conventions shown above. Some build stages omit
equipment. The names `tracker`, `gripper`, `storm`, `snake` and `scorpion`
still work. Attachment motions are uncalibrated. Keep launchers empty.
Try `python -m examples hammer --keys 5 9 9 0 --steps` to inspect a
forward request followed by a single hammer cycle on a held beacon.

## Enterprise and Discovery

Sanjay and Arvind Seshan designed these modular bases. See the
[EV3Lessons parts notes](https://ev3lessons.com/en/RobotDesigns.html)
and the assembly guides below. The [six Python lessons](examples/community.py)
are original exercises for those builds.

| Kit and assembly guide | Bare base | With forward sensor on 4 | With two downward color sensors |
|---|---|---|---|
| 31313 · [Enterprise PDF](https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf) | `enterprise` | `enterprise-range` · infrared | `enterprise-dual` |
| 45544 · [Discovery PDF](https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf) | `discovery` | `discovery-range` · ultrasonic | `discovery-dual` |

**Project wiring.** The guides show the attachments and leave the cable
routing open. We use large motors on B (left) and C (right), looking
forward from the driver's position. On Enterprise the ports A to D face
the rear with C to the left of B, so these two cables cross. Optional connections are A for a
medium tool motor, 1 for touch, 2 for gyro, 3 for color and 4 for range.
The dual setup replaces touch on 1 with the **left** color sensor and
uses 3 for the **right** one. Each set supplies one color sensor, so
borrow the second from the other set for this exercise. A gyro on
Enterprise would also be an extra part. No lesson here needs the gyro
or tool.

```powershell
python -m examples enterprise --steps
python -m examples enterprise-range --csv simulated-ir.csv
python -m examples discovery-range --csv simulated-distance.csv
python -m examples discovery-dual --csv simulated-stripe.csv
```

1. **Bare base.** Both classes use the same Python function. Drive half
   a wheel rotation at 20%, pause for 0.3 seconds, reverse half a rotation.
   Wheel diameter and track width are deliberately unset. Supply a measured
   `wheel_diameter` in metres for `drive_straight` and also a measured
   `track_width` for `drive_turn`. The optional `robot.tool(degrees)`
   uses signed whole motor degrees from −180 to 180, excluding zero.
2. **Approach.** Sample and log before each of at most eight 0.2-second
   moves at 15%. Enterprise stops at infrared proximity 25 or lower.
   This is a relative scale. Discovery stops at 200 mm or closer, or on
   the ultrasonic no-echo reading of 2550 mm. Each move finishes before
   the next sample, so an object can be missed between readings.
3. **Follow a dark stripe.** Place the sensors near opposite edges of a
   broad stripe. Both classes share a proportional controller. A darker
   left reading calls for a left turn. For example, left 20 and right 30
   give steering +20. The controller limits steering to ±60 and requests
   at most eight 0.15-second moves at 20%. Two readings at or below 20,
   or two at or above 70, end the lesson with a `Check stripe` message.
   The last row then records zero speed and steering. No new move starts.

Open the simulated stripe CSV to compare `elapsed_ms,left,right,speed,steering`.
The last two fields are requests. The trace cannot verify the actual
path. Wheel direction, tool travel, stripe width and sensor thresholds
need calibration on each build. Keep these lessons offline for now.

## Write a class-based lesson

```python
from models import Puppy
from robot import brick_lesson

@brick_lesson(robot=Puppy)
def greet(robot):
    pet = robot.pressed(1)
    robot.log(pet)
    if pet:
        robot.stretch()
    else:
        robot.show("Waiting")

print(*greet().steps(), sep="\n")
```

The student chooses what happens with ordinary decisions. A class
method such as `stretch()` records several low-level actions at build
time. Use literal arguments for those commands. Hardware input decisions
belong in the decorated lesson. Each additional motor contributes to the
preview, feedback checks and release mask.

## Future read-only wiring check

The inspector accepts the ten standard names, all 31 EV3Lessons
lesson names, the [12 Home bonus builds](ROBOTSQUARE.md) and
[FLLCasts exercise identifiers](FLLCASTS.md) such as `fll-554`.
For example, `discovery` requires only B and C, while
`discovery-dual` also requires color sensors on 1 and 3. After the
offline phase, with the project environment active and the brick ID in
`$id`, `python inspect_brick.py $id --model puppy` would compare current
device types with the Puppy profile using the existing two read requests.
It never launches a program or changes modes. Optional attachments are
marked with an asterisk. Missing optional devices are allowed. A wrong
device on an optional port is reported. NXT touch is compatible in a
touch position. The sorter profile accepts either EV3 motor size.

Device types cannot establish orientation, cable swaps between identical
motors, sensor alignment, gearing or mechanism position. The inspector
is advisory. Compiled commands retain their own device checks. No
automatic model selection, upload or physical validation takes place.

## More designs

The [FLLCasts guide](FLLCASTS.md) lists selected complete robots by
material number and explains which mechanisms share a lesson. Check
each parts list for expansion pieces. The [Robotsquare guide](ROBOTSQUARE.md)
covers all twelve Home bonus models and their offline exercises.
