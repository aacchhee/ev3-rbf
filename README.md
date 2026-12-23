# One Python lesson, two ways to run it on the EV3

Edit `lesson()` in [lesson.py](lesson.py). Each call **records a step**.
Python runs loops on the computer and copies the steps into the lesson.
The brick executes those steps when you launch it. The limit is 100 steps.

```python
from robot import Robot

robot = Robot()
robot.beep(523)
robot.wait(0.1)
robot.beep(784, seconds=0.25)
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

## Try a sensor or a drive

Replace the three recorded steps inside `lesson()`, keeping `return robot`.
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

If either motor's rotation count stays unchanged for 250 ms during a drive,
the brick releases both motors and skips later steps. Check the named cable
for “Lost motor” and look for a jam or a loose plug for “No rotation”.
The step preview flags drives shorter than 0.3 seconds. Each drive restarts
the 250 ms timer, so even a series of short drives can miss a stall or a
disconnected motor. A disconnect near the end of a longer drive can also
go undetected.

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

See the [API and failure rules](DESIGN.md), [bench checks](DESIGN.md#bench-checks)
and [Claude review request](CLAUDE_AUDIT.md).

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

Open this repository in [GitHub Codespaces](https://codespaces.new/aacchhee/ev3-rbf).
The [dev container](.devcontainer/devcontainer.json) installs dependencies. In any
other Python 3.10+ environment, first run `python -m pip install -r requirements.txt`.

```sh
python lesson.py
python build.py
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

`info` is read-only. The reference uploader checks the local build, creates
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

All four [reference assemblies](tests/reference/) matched EV3Basic byte for
byte. Tests include an [instruction trace](tests/test_programs.py), [live
protocol checks](tests/test_robot.py) and [file transfers](tests/test_upload.py)
over simulated channels. See [DESIGN.md](DESIGN.md) for their limits.

## How it works

[rbf.py](rbf.py) uses `ev3_dc` opcodes, `LCX` constants and `LVX` local operands.
It writes a 16-byte image header and one 12-byte VMTHREAD header, resolves
relative jumps from the end of each displacement, and appends `OBJECT_END`.
The builder supports one thread and 32 bytes of locals. Ordinary Python loops
run at build time. Use `label` and `jump` to make the brick itself loop.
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
