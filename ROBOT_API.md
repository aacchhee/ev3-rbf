# Choose a robot for a Python lesson

Every current build has a class you can use directly or subclass. It combines
the original mechanism commands, reusable [sensor methods](NAVIGATION.md)
for the declared wiring and a `mission()` that runs the catalog exercise.
All of these compile to the same EV3 instruction set as a handwritten lesson.
**Use offline only during review.** No device is contacted by the examples below.

```powershell
python -m examples sets
python -m examples ev3lessons
python -m examples robotsquare
python -m examples fllcasts --find gyro
python -m examples ev3dev2
python -m examples fll-554 --api
python -m examples bobb3e --api
```

```python
from models import robot_for
from robot import brick_lesson, brick_method

class Loader(robot_for("bobb3e")):
    @brick_method
    def deliver(self):
        if self.drive_until_proximity(20, timeout=2):
            self.forks(-20)
        else:
            self.show("No delivery")

@brick_lesson(robot=Loader)
def lesson(robot):
    if robot.button(2):
        robot.deliver()

print(*lesson().steps(), sep="\n")
image = lesson().compile()
```

## What fits each build

Use `robot_for("name")` or `PROFILES["name"].configure()`. Call `.api()` on
the returned class to list its lesson methods, or `.signature("reflection")`
for one signature with the correct logical default. The original classes
remain available for existing lessons. The configured class checks the
wiring and adds the behaviors below. See [four more examples](examples/profile.py)
and the [complete method implementations](behaviors.py).

| Build | Try | What the brick does |
|---|---|---|
| `driving-base`, `robot-arm` | `lift_on_contact(30)`, `at_home()` | Test a switch or both home indicators |
| `color-sorter` | `bin_number()`, `sort_if_home()` | Resolve a color to a slot and guard the feeder |
| `gripp3r`, `track3r-claw` | `grip_on_contact()`, `engage()` | Act on contact or move the selected attachment |
| `enterprise-dual`, `discovery-dual` | `follow_line_dual(2)`, `align_to_line()` | Steer on the two readings and square up |
| `sambot`, `triple-torque` | `face_nearer(60)`, `at_edge()` | Compare two ranges or check either side of the ring |
| `rac3r`, `robodoz3r` | `bend(10, 45)`, `blade(20)` | Recenter a linkage or move the blade |
| `wack3m`, `mr-b3am` | `try_paddle(2)`, `feed_until_mark()` | Check clearance or index until a dark mark |
| `plott3r` | `pen(180)`, `move_x(20)`, `move_y(20)` | Lift the pen with half a turn, move the carriage or feed the paper |
| `fll-554`, `fll-354` | `drive_until_intersection()`, `path_clear()` | Check two outside sensors or all three echoes |
| `fll-1059`, `fll-404` | `move_x(10)`, `bend(10, 45)` | Index a plate or steer and return |
| `fll-788`, `fll-748` | `scan_strip()`, `count_marks()` | Read a color sequence or count button edges |
| `explor3r`, `mindcub3r`, `balanc3r` | `path_clear()`, `scan_sticker(0)`, `vibrating()` | Test a bumper and range, log RGB or check gyro rate |

The [model inventory](studio/guides/INVENTORY.md) lists 197 catalogue entries
and 208 selectable profiles, including attachments, sensor variants and
reused control programs. The four TRACK3R attachments, two
EXPLOR3R modes, two BALANC3R modes and two MINDCUB3R modes appear under
`ev3dev2`. The existing EV3D4 web replay uses the same class as `ev3d4`.

## Wiring, drive geometry and direction

```python
SUV = robot_for("fll-554", ports={"B": "C", "C": "B", 1: 3, 3: 1},
                wheel_diameter=0.056, track_width=0.120)
print(SUV.profile.ports())

@brick_lesson(robot=SUV)
def path(robot):
    robot.reset_heading()
    robot.drive_straight(0.2, gyro=True)
    if robot.drifted(10):
        robot.show("Check heading")
    else:
        robot.drive_turn(90)
```

The example dimensions are placeholders. Supply measured values in metres.
The port map goes from logical names in your lesson to physical sockets.
Map both sides of a swap. Defaults, explicit arguments, waits, motion guards
and attachment commands all use that map. `.profile` describes the resulting
physical wiring for the device checker. Optional roles still require the
device when a program uses them. A raw `stop_all()` explicitly brakes all
four outputs wherever available. The lesson releases all four on completion
or a reported fault, including outputs it never drove.

- `drive` uses the original shaft coordinates. `move` uses body-forward
  speed on a differential chassis, with time, motor degrees or rotations.
  `drive_straight` and `drive_turn` use the effective wheel diameter.
  A signed `gear_ratio` is motor revolutions per forward wheel revolution.
  The default is 1 except Triple Torque at −3. Frankenstein and Strange
  Bot additionally reverse the left shaft for body-relative commands.
  On tracks use an effective rolling diameter and measure turn slip.
- Ready-made wheel moves and `mission()` use the sign of the configured
  gearing, including remote control, steering and sensor-triggered moves.
  Reversing the sign reverses wheel motor speeds and leaves steering
  linkages and attachments alone. Fixed travel stays in motor units.
  For example, Triple Torque's `quarter_wheel()` still requests 270 motor
  degrees, which gives a quarter wheel turn with the original 3:1 gearing.
  Calls to `drive()`, `motor()` and `motors()` in your own lessons and
  methods keep their raw motor directions.
- RAC3R uses a steering linkage and straight rear axle. Walkers and paired
  linkages retain bounded shaft commands. Stationary mechanisms expose
  their individual axes. Input-only builds reject motor and brake actions.
- `mission()` expands the existing exercise inline, preserving the tighter
  of its own and the caller's while-loop limits. A combined lesson still has
  one log schema and the existing step, loop, drive and row limits.
  The same original warnings apply to short drives and positioning.

## Limits of the offline evidence

The [catalog tests](tests/test_profiles.py) compare original and reusable
mission bytes, replay all input and output ports in reverse order, exercise
the public methods and try invalid bindings. The fixtures cannot establish
actual wire routing, home positions, clearances, calibration or stopping
distances. The PLOTT3R guide wires the carriage (X) to A, the pen lift to B and the
paper feed (Y) to C.
Confirm axis assignments before use. See [standard sets](MODELS.md),
[EV3Lessons](EV3LESSONS.md), [Robotsquare](ROBOTSQUARE.md) and
[FLLCasts](FLLCASTS.md) for the original assumptions and design credits.

Only devices represented in the profiles are supported. The passive
profiles retain their restrictions. Balance and rotor exercises use
simulation or logging. Cube scanning requires manual sticker presentation
and the PC solver. Panel stand-ins count or display inputs. There is no
automatic balancing, rotor operation, catapult actuation or powered cube
solving in this draft. NXT chassis entries require an EV3 conversion.
