# Five additional EV3 projects

The [Egg Decorator video](https://www.youtube.com/watch?v=1yc62Ku6-4I)
by Filipp Sudanov shows a 45544 adaptation. Formula EV3 Race Car, SK3TCHBOT,
SNATCH3R and LAVA R3X appear in Laurens Valk's
[The LEGO MINDSTORMS EV3 Discovery Book](https://robotsquare.com/books/ev3discovery/).
The author specifies one 31313 kit for the book projects. Refer to the
video or book for construction. This repository contains original Python
exercises. The following ports are **classroom assignments**. They are
unverified, as are every direction, limit, gear ratio and timing value.
Keep these builds offline, including all motor loops.

| Profile | Logical wiring | Exercise and current limits |
|---|---|---|
| `egg-decorator` | A pen, B spindle, C sweep | Enter gates two alternating sweeps with independent motor speeds. Log shaft rotation. Timed sweeps can drift. No clamping or contact force feedback. |
| `formula-ev3` | A steering, B+C rear, IR 4 | Read four remote codes. 1 and 3 select opposite bends, 5 and 8 straight and reverse. Return by the commanded steering travel after each bend. Centering is open loop. |
| `sk3tchbot` | B and C passive dials | Zero both software references. Draw ten connected segments and log the clipped coordinates. No powered movement or braking. |
| `snatch3r` | A grabber, B+C tracks, touch 1, IR 4 | Seek a centered beacon, stop on lost signal, test the limit and request one bounded grabber increment. No automatic full lift or claim of a successful grasp. |
| `lava-r3x` | A head, B+C legs, touch 1, IR 4 | Code 5 requests one alternating pair of leg excursions with separate interlock checks. Code 9 turns the head and shows a greeting. There is no speech, balance control or validated walking gait. |

```powershell
python -m examples builders
python -m examples sk3tchbot --api
python -m examples egg-decorator --steps
python -m examples snatch3r --steps
python -m examples lava-r3x --steps
python -m examples formula-ev3 --steps
```

## Compose a lesson

```python
from models import robot_for
from robot import brick_lesson

@brick_lesson(robot=robot_for("snatch3r"))
def beacon_meter(robot):
    for _ in range(10):
        direction, distance = robot.beacon()
        robot.log(direction, distance)
        if distance < 0:
            robot.show("Lost beacon")
            break
        robot.show("Heading and range", direction, distance)
        robot.wait(0.2)
```

`beacon()` requests the heading and relative distance from IR seek mode
on channel 1. The heading range is −25 to 25, increasing to the right.
Distance is relative, 0 to 100. We map the missing raw distance sentinel
to `(0, -1)`. Check range before interpreting direction. Invalid samples
use the standard retry budget. Confirm mode settling and sentinel behavior
on the actual sensor before a future powered trial.

`clear_screen()`, `pixel(x, y)` and `line(x1, y1, x2, y2)` draw in black
on the brick LCD. Values must be integer literals or named lesson variables.
Coordinates start at the upper left and end at (177, 127). Out-of-range
variables fault before narrowing. See the [lessons](examples/builders.py),
[reusable controls](builders.py), [tests](tests/test_builders.py) and
[independent assembly fixture](tests/reference/Sketch.lms).
