# One Python lesson, two ways to run it on the EV3

Edit [lesson.py](lesson.py) to start. The same sequence runs live over
Bluetooth or becomes a standalone file for the stock EV3 firmware.

```python
from robot import Robot

robot = Robot()                  # drive motors on B and C
robot.beep(523)
robot.wait(0.1)
robot.beep(784, seconds=0.25)
robot.save("Lesson.rbf")
```

To try a moving lesson, replace the three sound and wait lines with
`robot.drive(seconds=2, speed=25)`. For a touch start, put
`robot.wait_for_touch(port=1, timeout=5)` before the drive. Leave the
button released for at least one sample, then press it. The new sensor action
accepts EV3 and NXT touch sensors on an EV3 brick. Both are simulated so far.

With dependencies installed, run `python lesson.py` anywhere to save
`Lesson.rbf`. For Bluetooth, use the Windows setup below and choose one command.

```powershell
# Run the lesson directly without uploading a file
.\.venv\Scripts\python.exe lesson.py --live $id

# Or store it in PyRBF and start it yourself from File Navigation
.\.venv\Scripts\python.exe lesson.py --upload $id
```

Live motion requires adding `--drive` after clearing the path. A drive already
sent to the brick may finish even if the PC disconnects. In live mode the PC
waits for each action's reply before sending the next action. Bluetooth adds
time between actions. The standalone file runs the entire sequence locally.

Read the [API design and limitations](DESIGN.md) and the
[pre-development review prompt](CLAUDE_AUDIT.md).

## Original reference programs

Generate a LEGO `.rbf` executable with [ev3_dc](https://github.com/ChristophGaukel/ev3-python3).
Python builds the file on your computer or in the cloud. The stock EV3 virtual
machine runs the stored instructions, including timing and branches. After
transfer, you can disconnect and start the program from the brick. No firmware
change or microSD card is needed.

| Program | What happens | Hardware |
| --- | --- | --- |
| [Chime](programs/Chime.rbf) | Three ascending tones | Brick only |
| [Drive2s](programs/Drive2s.rbf) | Drives straight for 2 seconds at 25% with braking requested. A low tone indicates a missing motor. | B and C, tested with two EV3 large motors |
| [TouchTurn](programs/TouchTurn.rbf) | After the beep, release and press the sensor within about 10 seconds. Motor B turns once. A 4-second timeout stops a stalled motor. | EV3 touch sensor on 1, motor on B |

**First drive** — lift the wheels clear of the surface. Forward assumes both
motors drive the robot forward at positive speed. If both wheels run backwards,
change the default speed in [build.py](build.py) to `-25` and rebuild.

## Build and test in the cloud

Open this repository in [GitHub Codespaces](https://codespaces.new/aacchhee/ev3-rbf).
The [dev container](.devcontainer/devcontainer.json) installs dependencies. In any
other Python 3.10+ environment, first run `python -m pip install -r requirements.txt`.

```sh
python build.py
python -m unittest discover -s tests -v
```

The build writes the three binaries in [programs/](programs/). It never connects
to hardware. Commit any changed binaries alongside the source so a local
checkout can upload the same files. The tests pin the original examples to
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

`info` is read-only. Uploads check the local build, create `../prjs/PyRBF` if
needed, read each file back and compare its bytes. The uploader leaves an
existing different file untouched. Rename or remove the previous copy on
the brick before replacing it. Uploading never starts a program.
An optional `--usb` flag requires a working [PyUSB backend](https://ev3-dc.readthedocs.io/en/latest/examples_ev3.html).

**Run without the PC** — close the connection, open **File Navigation → PyRBF**
on the brick, select **Chime** or **Drive2s**, and press the center button.

## Optional Bluetooth launch of stored reference programs

[run_demo.py](run_demo.py) checks the stored file against the tested image,
launches it once and polls for completion. Only the original Chime and Drive2s
images are accepted. Remote driving also checks for two large motors and
requires an explicit movement flag. Clear the path before running the second
command. Disconnecting Bluetooth will not cancel a running program.

```powershell
.\.venv\Scripts\python.exe run_demo.py Chime $id
.\.venv\Scripts\python.exe run_demo.py Drive2s $id --drive
```

## What was verified

* The new [two-note lesson](lesson.py) ran live on firmware **V1.09E**.
  The brick acknowledged two tones and a pause, and the operator heard them.
  Its 55-byte standalone file matched EV3Basic's assembly offline. Live driving
  and touch handling through the new API still need hardware tests.
* On an EV3 running **V1.09E**, both Chime and Drive2s were uploaded over
  Bluetooth and read back byte for byte. The stored programs were launched
  remotely. The operator heard the chime and saw the robot move. B and C
  reported about 25% speed during the drive, the VM reported success by
  2.09 seconds and both motors settled at zero. Travel distance was not measured.
* The Bluetooth tests used the same EV3 load and start operations now in
  `run_demo.py`. A disconnected launch from the brick menu, USB transfer,
  Codespaces startup and physical TouchTurn operation have not been tested.
* All three images matched the output of EV3Basic's LMSAssembler byte for
  byte. [Reference assembly](tests/reference/) and a small [instruction
  trace](tests/test_programs.py) cover branches, timing, missing hardware
  and a simulated stall. [Transfer tests](tests/test_upload.py) use a mock connection.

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
