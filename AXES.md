# Reading and positioning motors

**Offline review draft.** These are short programming examples with invented
travel and direction settings. Keep the brick disconnected. Check the
[bench plan](BENCH_PLAN.md) before future hardware sessions.

```python
from robot import brick_lesson

@brick_lesson
def axis(robot):
    robot.reset_motor_angle("A")
    robot.motor_to("A", 45, speed=15)
    angle = robot.motor_angle("A")
    robot.log(angle)
    robot.motor_to("A", 0)

@brick_lesson
def timed_pair(robot):
    robot.motors("A", "C", seconds=0.3, first_speed=-15, second_speed=25)

@brick_lesson
def switch(robot):
    robot.home_motor("A", touch=1, speed=-10, timeout=1)
    robot.motor_to("A", 30, speed=10)
```

- `motor_angle` samples a signed tachometer count in motor degrees. It adds
  no output to the motion mask. Before a reset it reports the firmware
  count. `reset_motor_angle` stores a 32-bit reference local to this lesson.
  Readings and arithmetic results outside ±32767 fault. Reset before a
  long-running measurement. Neither operation changes the firmware count.
- Before `motor_to`, call `reset_motor_angle` or `home_motor` on the same
  port on every path to the target. The lesson builder checks this before
  generating a program. `motor_to` makes one finite move toward the target,
  waits 100 ms and verifies the final reading. Within the tolerance (default
  3°, configurable 0–30°) it skips motion. A missed position faults. Choose a
  speed magnitude from 1 to 100. Commands use motor degrees before gearing.
- `home_motor` requires an actual limit switch in the requested direction.
  Specify a signed speed explicitly, magnitude 1–25, and a 0.1–5 second
  timeout. It checks the switch before starting, brakes on contact and
  confirms the level 100 ms later before taking a software zero. An already
  closed switch is treated as contact. This cannot distinguish a stuck
  switch or a hand pressing the wrong input. Never use an unrelated bumper.
  A fault or timeout prevents the next step.
- `motors` starts two independent timed moves with separate nonzero signed
  speed percentages and a shared 0.001–10 second duration. Both outputs must
  pass preflight. The VM sends the two commands consecutively without a wait.
  There is no guarantee of simultaneous physical start or synchronization.
  Each output has separate type and encoder checks. Different motor sizes
  are allowed here. Use `drive` for synchronized steering on matched motors.
  A pair counts as one timed maneuver in the preview.
- The [profile map](ROBOT_API.md) applies to all four commands. Availability
  describes the declared ports. It cannot verify that a particular pair of
  mechanisms can move together or that a switch is a suitable home reference.

See [offline motor tests](tests/test_axes.py) for missing devices, bounce,
early contact, lost cables, mixed types, missed targets and zero travel.
