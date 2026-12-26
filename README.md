# One Python lesson, two ways to run it on the EV3

**[Open Brick Studio in your browser](https://aacchhee.github.io/ev3-rbf/)**.
Choose **Build guides** for Enterprise and Discovery. Both include offline
step-by-step drawings and wiring tables. See the [classroom guide](classroom/README.md) for
first use and [Brick Studio](STUDIO.md) for Android, Windows and VS Code.

Edit the decorated function in [lesson.py](lesson.py). The PC compiles it
into a program. The EV3 reads the sensors, makes decisions and repeats
steps, even after Bluetooth disconnects. Both launch modes use the same file.

For Enterprise and Discovery, see [reusable methods, sensor-guided drives
and PC data export](NAVIGATION.md). These additions are for offline testing.

For every existing robot, see the [catalog Python API](ROBOT_API.md).
Try `python -m examples fll-554 --api` for one build's methods and wiring.
See [motor encoders, positioning, homing and independent outputs](AXES.md)
and the [future bench plan](BENCH_PLAN.md).
The [workshop projects](WORKSHOP.md) include a Morse printer and LuuMa.
Explore [five more builds](BUILDERS.md) and the
[classroom API coverage and gaps](API_COVERAGE.md).

```python
from robot import Robot, brick_lesson

@brick_lesson
def lesson(robot: Robot):
    robot.beep(523)
    robot.wait(0.1)
    robot.beep(784, seconds=0.25)

robot = lesson()
print(*robot.steps(), sep="\n")
robot.save("Lesson.rbf")
```

`python lesson.py` saves the file offline. For Bluetooth, follow the
[Windows setup](#transfer-from-windows) below, then choose one command.

```powershell
# Upload, verify, start once and watch the result on the computer
.\.venv\Scripts\python.exe lesson.py --live $id

# Upload and verify only. Start it later from File Navigation → PyRBF → Lesson
.\.venv\Scripts\python.exe lesson.py --upload $id
```

Both commands own **PyRBF/Lesson.rbf**. They replace an edited lesson
automatically and skip an identical copy. Save anything you want to keep
under another name. An interrupted write can leave a partial file. After
a transfer error, upload again and verify before using the brick menu.

## Choose an EV3 robot

Run `python -m examples sets` to see the [ten robot profiles](MODELS.md)
for the Education Core 45544 and Home 31313 sets. Try
`python -m examples puppy --steps` or `python -m examples gripp3r --steps`.
These are offline exercises. Gyro Boy uses a PC balance model and
a sensor-only brick program.

Run `python -m examples ev3lessons` to list [all 27 EV3Lessons builds](EV3LESSONS.md).
Seven NXT designs use an EV3 conversion. For the
[Enterprise and Discovery builds](MODELS.md#enterprise-and-discovery), start with the bare
chassis, add a range sensor or compare two color readings with
`python -m examples discovery-dual --csv simulated-stripe.csv`.

Run `python -m examples robotsquare` for [12 Home bonus models](ROBOTSQUARE.md).
Try `python -m examples rac3r --keys 1 --steps` to preview rack steering.

Search [FLLCasts robot exercises](FLLCASTS.md) by name or material number
with `python -m examples fllcasts --find SUV`. Try
`python -m examples fll-554 --csv simulated-alignment.csv` to compare
two reflected-light readings with a gyro heading change. Wiring in this
draft is provisional.

## Explore the examples offline

Start with `python -m examples` for the [catalog of 135 scenarios](examples/README.md).
Each runs in memory with simulated inputs. These commands never connect
to a brick.

```powershell
python -m examples color --steps
python -m examples ultrasonic --steps
python -m examples heading --csv simulated-heading.csv
python -m examples all
```

The catalog maps the upstream scripts to original classroom lessons and
explains which features use a PC model or a visual substitute. Keep the
motor and attachment examples off hardware pending review and bench tests.

## Read a sensor and bring the data back to the PC

Assign a reading to a variable to reuse the same sample. The brick adds
`elapsed_ms` to every row of `robot.log()`.

```python
@brick_lesson
def readings(robot):
    for _ in range(20):
        light = robot.reflection(3)
        robot.log(light)
        robot.wait(0.1)
```

Try the whole path offline with `python readings.py --demo readings`.
For the proportional line follower, run
`python readings.py --demo line --out simulated-line.csv`.
These commands use simulated inputs and an in-memory brick file.

The [sensor and CSV guide](SENSORS.md) covers the two examples, the
read-only inspector, and retrieval after a PC or menu launch. A logging
lesson replaces **PyRBF/Samples.bin** when it starts. Fetch results before
starting another logging run. The new examples have only been tested offline.

## Decisions and loops on the brick

**No brick nearby?** Run `python rehearse.py` for 14 simulated cases.
For a custom example, try `python rehearse.py buttons --samples 0 100 0`.
You should see three notes at 440, 880 and 440 Hz. The tool displays the
expected sounds and messages without playing audio, saving files or
connecting to an EV3. See the [sensor bench guide](BENCH.md) for the
corresponding physical checks.

Plug an EV3 or NXT touch sensor into input 1. Run `python lesson.py --buttons`
to build this example offline. It saves `Lesson.rbf` and shows both branches.
Add `--live $id` to play it or `--upload $id` to store it for a menu launch.

```python
@brick_lesson
def buttons(robot: Robot):
    for _ in range(3):
        if robot.pressed(1):
            robot.beep(880)
        else:
            robot.beep(440)
        robot.wait(0.5)
```

Each pass checks the button again. A held button gives a high tone.
Try this second lesson by replacing the decorated `lesson` function and
running the same commands without `--buttons`.

```python
@brick_lesson
def lesson(robot: Robot):
    while not robot.pressed(1):
        if robot.reflection(3) < 35 and not robot.pressed(2):
            robot.beep(660)
        robot.wait(0.25)
    robot.beep(880)
```

This uses two touch sensors and an EV3 color sensor. Press button 1 to
finish. Button 2 silences the dark-surface tone. Conditions read left to
right and skip unnecessary readings. A missing required sensor or a
reading that stays invalid stops the lesson with a diagnostic.

- Use `if`, `elif`, `else`, `and`, `or`, `not`, `break` and `continue`.
  Compare `robot.reflection(3)` with an integer percentage using
  `<`, `<=`, `==`, `!=`, `>=` or `>`.
- `for _ in range(3)` repeats a block three times. Fixed counts stay at 1–100.
  A Python `while` checks before each pass and defaults to **100 passes**.
  Use `@brick_lesson(max_iterations=500)` to allow more time to wait for
  input. With a 0.1 s wait per round, 500 rounds give a student about
  50 seconds to press a button. See [Brick Studio](STUDIO.md) for blocks.
- Choose an integer from 1 to 500. A smaller lesson or `@brick_method`
  limit wins. A loop that could move a motor always gets at most 100
  rounds, even if the move is in a method or a branch. This preserves
  the existing motion budget. After the final allowed round, the condition
  gets one last check. If it is still true, the lesson stops and displays
  the actual limit, for example “Loop limit hit (500)”.
- Keep decorated lessons in readable `.py` files. Use integer variables
  and calculations for decisions and `drive()` parameters. Use
  `show("Heading", angle)` to display a named value, or
  `motor("A", degrees=90, speed=20)` for a single output. Use literal
  motor settings and port names. Put reusable sequences in a
  [robot command](#build-your-own-robot-class). Loop indices are unavailable.
- A preview includes both branches and numbered block ends. There are
  limits of 100 preview steps and 100 drive calls across all repetitions.
  For example, with two drives per pass, use `max_iterations=50` or less.
  For lessons with motors, the last line shows the maximum total driving
  time and drive count. A 10 s drive in a loop of 100 can request 1000 s
  of motion. Waits, braking and coasting are outside that total.
  See the [full limits](DESIGN.md#decisions-and-loops).

The original `robot = Robot()` recording API also works. Ordinary Python
outside a decorated function runs on the PC. Use it to calculate arguments
or generate a fixed sequence of actions.

## Try a sensor or a drive

Replace the three recorded steps inside `lesson(robot)`.
Try a beep after a fresh touch on input 1. Leave the button released for
at least one sample, then press it.

```python
robot.wait_for_touch(port=1, timeout=5)
robot.beep(880)
```

For reflected light, try `robot.wait_for_reflection(port=3, below=35, timeout=5)`
with an EV3 color sensor. It triggers on the first valid reading below 35%.
These sensor paths still need physical sensor tests. Sensor waits act on the
brick and return `None` in Python. Put the next step directly after the wait.
A missing sensor or timeout skips later steps and requests a message and low tone.

For a drive, use `robot.drive(2, speed=25)` with matching EV3 motors on B and C.
Add `--drive` to the `--live` command to allow motion. The flag applies only
to a PC launch. Starting a stored lesson on the brick can move it immediately.

If a motor expected to move shows no rotation for 250 ms during a drive,
the brick releases both motors and skips later steps. Check the named cable
for “Lost motor” and look for a jam or a loose plug for “No rotation”.
The preview flags drives shorter than 0.3 seconds. Each such drive in a
`@brick_lesson` loop must see movement on each active wheel before it
can finish successfully. The same check applies to every drive with
calculated parameters. Very short or slow moves can
therefore report “No rotation” even with both cables connected. A loss
after the last observed movement can still go undetected. Short drives
recorded outside a brick loop each restart the 250 ms timer.

**Raise the wheels for first tests. The entire lesson can continue after
Bluetooth disconnects**, including later drives. Use one controller. Keep a
clear path and stay close to the brick. To stop from the brick, press the
**curved-arrow Back button** at the upper left below the display. On a
healthy Bluetooth link, Ctrl-C requests a stop. Repeated presses share
that request. The PC allows up to two seconds for the motors to settle
after cancellation. A late Ctrl-C during the final idle check interrupts
a Python loop before it can launch another lesson. Keep a way to cut
power within reach.
The motors are released at the end, so the robot can roll on a slope.
If a launch or result is uncertain, check the brick before running again.

See the [API and failure rules](DESIGN.md) and [bench checks](DESIGN.md#bench-checks).

## Steering, distance and turns

**Offline examples.** Steering, measured travel and motor loops still
need hardware verification. Use `python example_vehicle.py` to see a
preview without connecting, uploading or starting a program.

Start with `Robot(motors="BC")`. The first output drives the left wheel.
Choose one measure of travel per call.

```python
robot.drive(2, speed=30, turn=50)           # Two seconds on a left curve
robot.drive(degrees=180, speed=30, turn=100)  # Right wheel turns half a rotation
robot.drive(rotations=1, speed=30, turn=200) # Wheels turn in opposite directions
```

For forward motion, positive steering turns left and negative turns right.
Use 0 for straight, ±100 to pivot around a stationary wheel and ±200 to
spin in place. Negative speed reverses the wheel directions. Degrees and
rotations measure the faster **motor**. A full motor rotation rarely
turns the **robot** through 360 degrees.

To specify the path instead, use [TwoWheelVehicle](vehicle.py). Measure
the diameter of one wheel and the distance between the wheel centres in
metres. The example assumes equal, directly driven wheels.

```python
from robot import brick_lesson
from vehicle import TwoWheelVehicle

@brick_lesson(robot=TwoWheelVehicle, wheel_diameter=0.056, track_width=0.112)
def lesson(robot):
    robot.drive_straight(0.5)      # Half a metre forward
    robot.drive_turn(90, 0)        # Turn left in place
    robot.drive_turn(-90, 0.2)     # Turn right on a 20 cm radius
    robot.drive_straight(-0.1)     # Reverse 10 cm
```

Radius describes the path of the midpoint between the wheels. A radius
of half the track width gives a pivot. The EV3 rounds steering and motor
degrees, so the radius and final heading are approximate. The preview
shows the resulting motor commands. Each measured move contributes its
**10 second deadline** to the maximum time. A long or slow move can reach
that deadline before covering the requested distance.

## Build your own robot class

Start with `Robot` or extend `TwoWheelVehicle`. Mark a method with
`@command` to use it inside a lesson. Here is the idea behind
[example_vehicle.py](example_vehicle.py).

```python
from robot import brick_lesson, command
from vehicle import TwoWheelVehicle

class Rover(TwoWheelVehicle):
    @command
    def corner(self, side):
        self.drive_straight(side)
        self.drive_turn(90, 0)

@brick_lesson(robot=Rover, wheel_diameter=0.056, track_width=0.112)
def square(robot):
    for _ in range(4):
        robot.corner(0.25)
```

The PC expands `corner()` into two drives once. The EV3 repeats the pair
four times. Put sensor decisions such as `if robot.pressed(1):` in the
lesson so the brick can make them when it runs. Command methods are
ordinary trusted Python and execute while building **both** branches.
Keep them free of device access and other side effects.

## Reference programs

Python and [ev3_dc](https://github.com/ChristophGaukel/ev3-python3) build stock
EV3 executables. Timing, branches and device checks run in the brick's VM.
No firmware change or microSD card is needed.

| Program | What happens | Hardware |
| --- | --- | --- |
| [Chime](programs/Chime.rbf) | Original three ascending tones | Brick only |
| [Drive2s](programs/Drive2s.rbf) | 2 s at 25%, bounded drive and release | B and C, tested with two large EV3 motors |
| [TouchTurn](programs/TouchTurn.rbf) | Separate low-level demo. After a fresh press, motor B turns once. A stalled turn times out after 40 polls. | EV3 touch sensor on 1, motor on B |

## Build and test in the cloud

[GitHub Actions](.github/workflows/ci.yml) rebuilds the examples, checks
the tracked binaries and runs both test modes on pushes and pull requests.
The matrix covers Python 3.10–3.14 on Linux and 3.12 on Windows.

Open this repository in [GitHub Codespaces](https://codespaces.new/aacchhee/ev3-rbf).
The [dev container](.devcontainer/devcontainer.json) installs dependencies. In any
other Python 3.10+ environment, first run `python -m pip install -r requirements.txt`.

```sh
python lesson.py
python build.py
python rehearse.py
python -m unittest discover -s tests -v
python -O -m unittest discover -s tests -v
```

The build writes the three binaries in [programs/](programs/). It never connects
to hardware. Commit any changed binaries alongside the source so a local
checkout can upload the same files. The tests pin the examples to
independently assembled binaries. If you intentionally change an example,
update its reference assembly and verify the new output before changing the
expected digest.

## Transfer from Windows

Bluetooth and USB require a computer near the brick. On that computer, clone
or pull this repository. In PowerShell from the repository directory, set up
the virtual environment once.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Pair the EV3 in Windows, disable the EV3's iPhone/iPad mode and close EV3
Classroom so it releases the connection. Use **Settings → Brick Info → ID**
on the EV3 to find its 12-digit hexadecimal ID. The first command below
prompts for the ID so it stays out of the repository.

```powershell
$id = Read-Host "EV3 brick ID"
.\.venv\Scripts\python.exe upload.py info $id
.\.venv\Scripts\python.exe upload.py Chime $id
.\.venv\Scripts\python.exe upload.py Drive2s $id
```

`info` is read-only. For a more detailed inspection, use one of these commands.

```powershell
.\.venv\Scripts\python.exe inspect_brick.py $id
.\.venv\Scripts\python.exe inspect_brick.py $id --watch
```

Omit the ID to be prompted or add `--usb` for USB. The inspector refreshes
the device list, signed motor speeds and rotation counts. For each sensor it
shows the current mode, first value and unit supplied by the brick. For
example, a color sensor in reflected-light mode shows a percentage. It shows
a color name in color mode. The inspector leaves modes alone and never
starts a lesson. `--watch` repeats once per second plus transport time.
Ctrl+C ends monitoring. Use one controller at a time. Seeing a device here
does not imply it has a lesson API.

The reference uploader checks the local build, creates
`../prjs/PyRBF` if needed and reads each file back. A different reference
file is preserved. Move the old copy before uploading a new one. An older
Drive2s may still have the unbounded motor wait. Retire it before testing.
The optional `--usb` flag on `upload.py` needs a working
[PyUSB backend](https://ev3-dc.readthedocs.io/en/latest/examples_ev3.html).

To run without the PC, disconnect and use **File Navigation → PyRBF**.
The optional reference launcher checks the stored file against the exact
hardware-tested bytes. Chime confirms startup only, since the original
image has no completion marker. Drive2s requires large motors on B+C and
uses the live monitor. Only the 779-byte Drive2s matches the new digest.
The 464-byte and 516-byte versions lack encoder monitoring.

```powershell
.\.venv\Scripts\python.exe run_demo.py Chime $id
# Only with the wheels raised and the rebuilt Drive2s already uploaded
.\.venv\Scripts\python.exe run_demo.py Drive2s $id --drive
```

## What was verified

The new decision and loop instructions have been tested offline. A comparison
against ordinary Python exercised 1,000 sets of simulated inputs. The Buttons
lesson and inspector still need physical tests. The earlier hardware results
below cover the original actions and runner.

Tests on a stock **V1.09E** brick with large motors on B and C used
Bluetooth and raised wheels. Only `PyRBF/Lesson.rbf` was replaced.
The [motor loss logs](https://github.com/aacchhee/ev3-rbf/pull/3#issuecomment-7998116901)
and [keyboard, release and Drive2s logs](https://github.com/aacchhee/ev3-rbf/pull/3#issuecomment-7998278497)
include timestamps and the exact image digests.

* The original menu unplug test falsely succeeded while the brick still
  reported both motors connected. With encoder monitoring, unplugging
  B and C separately stopped the other motor, showed the correct lost
  port and played the low tone. Both runs skipped the high final beep.
* After a normal three-second drive at 15%, the operator felt similar
  wheel resistance after menu and PC launches. Motor B felt about the
  same with its cable unplugged.
* Two real Ctrl+C events 298 ms apart during a drive resulted in one
  guarded stop. The runner confirmed idle 532 ms after the stop reply
  and restored the previous handler. The first attempt recorded only
  one event. Both runs stopped early and skipped the high tone.
* The **779-byte Drive2s** ran at about 25%. The last two active speed
  samples were −6/−7% and −5/−6%. Both readings were zero at the first
  success sample. Bluetooth samples cannot establish floor stopping
  distance or which exit the brick took from the 300 ms brake check.
  The 84-byte sound-only Lesson was restored and verified.

Earlier checks on this draft used the previous compiler.

* Two software-generated SIGINT events in one sound-only monitor reply,
  and another pair across the monitor and stop replies during a 15%
  drive, each resulted in one guarded stop. The prior handler was restored after each run.
  In the drive test the runner confirmed idle and zero speeds 0.58 s after
  the first signal. These tests used Python’s `signal.raise_signal`.
* The operator saw “No touch on port 1” and heard the low tone from both
  the menu and PC launches with input 1 empty.

The operator verified that the curved-arrow **Back** button stopped a
three-second 15% drive early and skipped the high final beep from both
the menu and PC. The PC observed the slot stop during step 5 and reported
unconfirmed completion. A separate check confirmed both speeds reached zero.
The initial runs used another button. The repeat used identical program
bytes. See the [timestamped readings](https://github.com/aacchhee/ev3-rbf/pull/3#issuecomment-7997217564)
and the [remaining bench checks](DESIGN.md#bench-checks).

Earlier checks on the [previous build](https://github.com/aacchhee/ev3-rbf/pull/2)
included 20 successful consecutive-drive trials, a missing-motor report
on A+D, a two-note sound lesson and an identical upload with no extra write.
The original Chime is unchanged.

All seven [reference assemblies](tests/reference/) matched EV3Basic byte for
byte. Tests include an [instruction trace](vm_trace.py), [live
protocol checks](tests/test_robot.py) and [file transfers](tests/test_upload.py)
over simulated channels. See [DESIGN.md](DESIGN.md) for their limits.

## How it works

[rbf.py](rbf.py) uses `ev3_dc` opcodes, `LCX` constants and `LVX` local operands.
It writes a 16-byte image header and one 12-byte VMTHREAD header, resolves
relative jumps from the end of each displacement, and appends `OBJECT_END`.
The builder supports one thread with aligned short and extended locals.
[The lesson reader](logic.py)
recognizes selected Python syntax and [the compiler](robot.py) emits
labels, comparisons, jumps and loop counters for that thread.
Arbitrary Python source and libraries cannot run inside this VM.

* [LEGO Firmware Developer Kit](https://www.lego.com/cdn/cs/set/assets/blt77bd61c3ac436ea3/LEGO_MINDSTORMS_EV3_Firmware_Developer_Kit.pdf)
  defines the image format and the motor instructions.
* [EV3Basic LMSAssembler](https://github.com/c0pperdragon/EV3Basic/tree/762f3638324f66a0ee6d4fb0f9e095683b742e4c/LMSAssembler)
  provided the independent reference, bytecode version 104 and fixed-width forward jump convention.
* [ev3dev lmsasm](https://github.com/ev3dev/lmsasm/tree/e24a1139bb58b1686673f38bbd3a7a52bb09074e)
  provided a second check on operand order, branch sizing and label offsets.
* [ev3_dc file operations](https://ev3-dc.readthedocs.io/en/latest/examples_filesystem.html)
  and [starting programs](https://ev3-dc.readthedocs.io/en/latest/examples_ev3.html)
  document the transfer and launch interfaces. The dependency is
  [GPL-3.0-or-later](https://github.com/ChristophGaukel/ev3-python3/blob/master/LICENSE).

## License

Original ev3-rbf code is available under the [GNU General Public License,
version 3](LICENSE) or, at your option, any later version (GPL-3.0-or-later).
The [model inventory](studio/guides/INVENTORY.md) lists each guide, its illustrations and its Python profiles.
All new [building guide drawings](studio/guides/lessons/README.md#redrawn-views)
use [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), matching the EV3Lessons source designs.
Third-party components and linked building instructions retain their own
licenses. See the [classroom credits](classroom/README.md).
