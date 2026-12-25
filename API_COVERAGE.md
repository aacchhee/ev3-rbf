# What students can program offline

Coverage is measured against classroom tasks and the devices declared in
the project. The inventory has 208 selectable profiles, including variants
and shared designs, and 142 example programs. `robot_for(name).api()`
lists the supported calls. `python -m examples NAME --api` shows signatures.
The [profile matrix](tests/test_profiles.py) builds and simulates 5,112
profile/method combinations across 199 distinct method names. The matrix
supplies synthetic wheel dimensions for geometry methods. Set measured
dimensions on real builds before using those calls. The matrix also
replays every mission after swapping input and motor ports. It checks
one basic scenario per method, with targeted failure tests elsewhere.
This evidence cannot prove every combination or physical behavior.

| Coding idea | Available approach | Where to check |
|---|---|---|
| Start with a sequence, then introduce decisions | Source-backed Python `if`, `elif`, `else` and short-circuit Boolean tests | [Logic](tests/test_logic.py) |
| Repeat or wait for an event | `for`, bounded `while`, break, continue, level and edge detection | [Reusable methods](tests/test_methods.py) |
| Build a student robot class | Subclass `robot_for(...)` or an existing build, use `@brick_method` for brick decisions and `@command` for trusted recording | [Examples](examples/profile.py) |
| Fuse sensors and log the result | Named integer variables, grouped samples, arithmetic, small lookup tables, LCD, LEDs and logs | [Input and display tests](tests/test_devices.py) |
| Compare PC and standalone | Both launch paths compile the same image. Build and inspect it locally | [Compiler and runner tests](tests/test_robot.py) |
| Follow a line, stop at a color or distance, align or turn | 33 line followers, 11 dual layouts, 39 obstacle approaches and 21 gyro-turn layouts | [Navigation](NAVIGATION.md) |
| Operate a tool, position an axis, compare motors | 171 powered profiles, 161 with at least two motors, 30 with a touch input and motor. Physical suitability for homing requires separate verification | [Axes](AXES.md) |
| Use the brick for interaction or data collection | Display graphics, remote input, beacon seeking, passive knobs, Morse decoding and timestamped logs | [Builders](BUILDERS.md) and [workshop](WORKSHOP.md) |
| Export a class experiment | `download_data`, CSV and SVG. Preserve the latest log before another logging run | [Readings](readings.py) |
| Handle faults | Guarded results, preflight checks, encoder monitoring, bounded commands, failed-log marker and live cancellation | [Motion tests](tests/test_axes.py) and [feedback tests](tests/test_guidance.py) |

## Boundaries and remaining work

- The language is a checked subset. Save readable source. Use integer
  runtime values (±32767), literal configuration, a single final method
  return and a single consistent log schema. Runtime floats, arbitrary
  imports, dynamically allocated collections, recursion, event threads
  and unrestricted Python on the brick are outside this compiler.
- At most 100 recorded steps, 100 possible drives and 100 logged rows.
  Python while loops default to 100 rounds. Non-driving loops can request
  up to 500. See [nested bounds](DESIGN.md#decisions-and-loops). The VM runs a single lesson
  thread. Independent motor pairs share a duration. There is no general
  parallel scheduler, multi-brick messaging or continuous PC streaming.
- The profiles cover declared EV3 sensors and EV3/NXT touch. Separate NXT
  light, temperature and ultrasonic drivers remain open. Infrared beacon
  seeking currently selects channel 1. Sensor choice, timing and mode
  switching need hardware measurements.
- No calibrated mechanism limits, verified gait or autonomous self-balancing.
  Rotor, passive game and cube examples retain their stated restrictions.
  Synthetic replay cannot validate stopping distance, motor polarity,
  mechanical clearance or actual sensor timing. Use the [bench plan](BENCH_PLAN.md)
  in a future approved session. Keep all motor loops offline pending #6.
