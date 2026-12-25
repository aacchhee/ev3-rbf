# Enterprise and Discovery in Python

**Offline draft.** The examples compile locally. Keep motor loops off the
brick pending review and merge of #6. Steering sign, braking distance,
geometry, gyro mounting, sensor thresholds and timing still need bench checks.

Save your code in a readable `.py` file. Both launch paths use the same
`.compile()` output. The brick takes every sample and chooses each branch.

```python
from ev3lessons import Discovery, Enterprise
from robot import brick_lesson, brick_method

class Collector(Discovery):
    @brick_method
    def collect(self, distance=150):
        if self.drive_until_distance(distance, speed=15, timeout=3):
            self.tool(90)
        else:
            self.show("Object not found")

@brick_lesson(robot=Collector)
def lesson(robot):
    if robot.button(2):
        robot.collect()
        mm = robot.distance_mm()
        robot.log(mm)

print(*lesson().steps(), sep="\n")
image = lesson().compile()
```

See [working lessons](examples/navigation.py) for pickup, shared obstacle
detection, a crossing and a gyro corner. Run `python -m unittest tests.test_guidance
tests.test_methods` for offline input and failure traces.

## Wiring and units

The project defaults are left B, right C, optional tool A, touch 1, gyro 2,
color 3, range 4. Enterprise uses relative infrared proximity (0–100).
Discovery uses ultrasound in millimetres. `2550` means no echo. A missing or
wrong sensor faults the program when read. Specify `None` to remove an
optional device. Use measured dimensions for the wheels and axle spacing
in metres. The numbers below only illustrate the syntax.

```python
home = Enterprise.configure(left_color=1, right_color=3, gyro=2, infrared=4)
school = Discovery.configure(left_motor="C", right_motor="B", tool_motor="D",
                             touch=1, gyro=2, color=3, ultrasonic=4,
                             wheel_diameter=0.056, track_width=0.120)

@brick_lesson(robot=home)
def stripe(robot):
    robot.follow_line_dual(seconds=2, speed=20)
    if robot.align_to_line(speed=15, timeout=3):
        robot.show("Aligned")
```

A dual configuration replaces the default touch and single color roles.
Specify both colors in left-to-right order. A single color call defaults
to the first configured sensor. Explicit input ports must match the role.
The tool takes signed motor degrees up to 180. The normal `motor`, `drive`
(seconds, degrees or rotations), `drive_straight` and `drive_turn` rules
still apply. Positive steering bends left. A pivot uses ±100, a spin ±200.

## Reusable decisions

| Call | Meaning |
|---|---|
| `pressed()`, `reflection()`, `color()`, `rgb()` | Current switch level, light percentage, color ID or RGB tuple |
| `proximity()`, `remote()`, `remote_channels()` | Enterprise relative range and infrared controls |
| `distance_mm()` | Discovery raw range including the no-echo sentinel |
| `angle()`, `gyro_rate()` | Raw gyro readings |
| `obstacle_ahead()` | At most 25 relative or 200 mm by default. No echo is false |
| `on_line(below=35)`, `at_intersection(below=35)` | One dark reading or both sensors dark |
| `drive_until_touch()`, `drive_until_dark(35)`, `drive_until_color(5)` | Seek a pressed switch, light below 35 or red |
| `drive_until_obstacle()`, `drive_until_proximity(25)`, `drive_until_distance(150)` | Shared approach or an explicit unit-specific threshold |
| `drive_until_intersection()` | Seek two dark samples in the same polling pass |
| `follow_line(seconds=2, speed=25, target=45, kp=2)` | Steer by gain times target minus light |
| `follow_line_dual(seconds=2, speed=25, kp=2)` | Steer by gain times right minus left |
| `align_to_line()` | Advance or pivot about the dark side and recheck both sensors |
| `reset_heading()`, `heading()` | Save software zero, read relative heading in degrees, positive left |
| `turn_to(90, speed=15, timeout=5, tolerance=3)` | Turn to an absolute heading relative to that zero. A crossing outside tolerance is a miss |
| `drive_straight(0.3, gyro=True)` | Correct drift from the start of this leg in segments of at most 60 motor degrees |

`drive_until_*`, `align_to_line` and `turn_to` return a flag in an assignment
or a direct `if` test. A miss, timeout or missing echo stops the approach
and yields zero. A standalone call faults on a miss so later actions such
as closing a claw cannot run. Sensor faults and motor faults end either form.
`drive_until_*` defaults to speed 20 and timeout 5 seconds. A guard primes
sensor modes before motion, then checks each motor poll (nominally 20 ms).
An invalid or busy sample in motion faults immediately. A very early hit
can fault conservatively if an encoder has yet to move. The motor timeout
bounds commanded motion. Mode setup, polling, braking and VM scheduling add time.
The target must be observed before the timeout while the motor is still
busy. The runner's grace period never extends the detection window.

Line following uses 100–200 ms braked pulses with steering limited to ±60.
Use a negative gain for the other edge. Alignment uses up to 100 short pulses,
rounding each pulse down to stay inside its time budget. These controllers
consume the lesson's 100-drive budget. Gyro corrections preserve faster-wheel
travel and approximate centre distance. There is no automatic drift calibration
or angle wrapping. The gyro must read positive clockwise for the example.

## Writing a method

`@brick_method` expands a normal public method from source. Use the same
checked assignments, branches, loops, actions and sensor expressions as in
a lesson. Parameters are read-only. Each invocation gets its own locals.
A single final `return` can yield a numeric expression, predicate or guarded
motion result. Put a method with statements directly in an assignment or
`if`, or call it as a statement if it has no return. Inside a compound
condition or `while`, use a single-expression predicate with literal or
variable arguments to preserve short-circuit evaluation. Assign complex
arguments first. Recursion, closures, arbitrary calls and early returns are
unsupported. Use `@command` for trusted build-time calculations only.
Keep actuator settings literal except where `drive` accepts expressions.

## Data on the PC

`robot.log(mm)` stores a timestamp and named values. All calls in one
lesson share the same schema, including calls in helpers. Up to 100 rows
and six values fit. A later logging lesson replaces the brick log.
The [readings guide](SENSORS.md) covers the CLI. With an existing idle
`ev3_dc.FileSystem` connection after a future approved run, the PC code is

```python
from readings import download_data

data = download_data(brick)
if data.complete:
    data.to_csv("experiment.csv")
    data.plot("experiment.svg", x="elapsed_ms", y="mm")
```

Both exports create new files. Inspect `data.complete` before treating rows
as a successful run. Download does not launch a lesson or delete the file.
