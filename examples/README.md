# EV3 examples for the stock firmware

Start in the project directory with the Python environment from the
[setup guide](../README.md). The command below only compiles locally and
traces instructions in memory. It has no upload, Bluetooth or USB option.

```powershell
python -m examples
python -m examples color --steps
python -m examples ultrasonic --steps
python -m examples gyro-square --csv turns.csv
python -m examples all
```

The first command lists every name. A single example prints the simulated
display, motor requests and any timestamped CSV rows. The last command
rehearses all 135 scenarios. Every example uses fixed synthetic inputs
from [catalog.py](catalog.py). The trace checks the emitted instructions.
It does not predict the real position, stopping distance, balance, timing
or tracking accuracy of a robot.

**Offline only.** Keep these programs off hardware pending review and
supervised bench testing. Some examples start moving immediately and
operate attachments. Never test an attachment loaded. Timed actions
and measured travel finish before the next sensor read. The bounded
versions here can miss a short press or overshoot an obstacle.

## Start with an observation

In [classroom.py](classroom.py), `color` assigns one reading, logs it
and chooses a label. For something simpler, try this in a lesson.

```python
@brick_lesson
def measure(robot):
    for _ in range(8):
        mm = robot.distance_mm(4)
        robot.show("Distance in mm", mm)
        robot.log(mm)
        robot.wait(0.2)
```

For a standard LEGO build, use `python -m examples sets`. The
[model guide](../MODELS.md) adds five Core lessons and a TRACK3R
hammer variant to the 44 entries in the ev3dev2 table below. The
[EV3Lessons guide](../EV3LESSONS.md) covers 31 further exercises across
27 designs. List their wiring with `python -m examples ev3lessons`.
Try `python -m examples enterprise-range --steps`
for infrared proximity or `python -m examples discovery-dual --csv simulated-stripe.csv`
for two reflected-light readings and a steering decision per row.

The [12 Home bonus builds](../ROBOTSQUARE.md) add nine new scenarios.
DINOR3X, EV3D4 and EL3CTRIC GUITAR reuse the dinosaur, droid and guitar
programs below. List them with `python -m examples robotsquare`.

The [FLLCasts material index](../FLLCASTS.md) maps 138 complete-build
entries to 45 new shared exercises and the existing dinosaur program.
Try `python -m examples fllcasts --find Dominator` or
`python -m examples fll-1059 --steps`. These profiles use suggested
classroom wiring. The catalog counts each shared exercise once.

Use `--csv name.csv` for **simulated** readings and `--build name.rbf`
for a local image. Both require a new filename. The image reads real
inputs when eventually launched. It never embeds the simulated data.
The [transfer guide](../SENSORS.md) explains how to fetch the log after
a future run. A new logging run replaces the previous log on the EV3.

| Expression | Default input | Data |
|---|---|---|
| `hit = robot.pressed()` | 1 | EV3 or NXT touch, 0 or 1 |
| `light = robot.reflection()` | 3 | EV3 reflected light, 0 to 100 percent |
| `shade = robot.color()` | 3 | EV3 color ID from 0 through 7 |
| `r, g, b = robot.rgb()` | 3 | One EV3 sample with three raw components from 0 through 1023 |
| `mm = robot.distance_mm()` | 4 | EV3 ultrasonic in mm, 2550 indicates no echo |
| `heading = robot.angle()` | 2 | EV3 gyro degrees since initialization |
| `rate = robot.gyro_rate()` | 2 | EV3 gyro degrees per second |
| `distance = robot.proximity()` | 4 | EV3 infrared relative proximity, 0 through 100 |
| `key = robot.remote()` | 4 | IR channel 1, code 0 through 11 |
| `a, b, c, d = robot.remote_channels()` | 4 | All four IR channels from one sample |
| `robot.button(2)` | Built in | Up 1, Enter 2, Down 3, Right 4, Left 5. Back exits the lesson. |

Choose a different sensor port with a literal argument such as
`robot.color(1)`. Each port holds one physical device. The new raw modes
are EV3-specific. NXT ultrasonic and light need different definitions.
Raw readings use the [EV3 sensor modes](https://docs.ev3dev.org/projects/lego-linux-drivers/en/ev3dev-buster/sensor_data.html)
and [firmware read operation](https://github.com/mindboards/ev3sources/blob/78ebaf5b6f8fe31cc17aa5dce0f8e4916a4fc072/lms2012/c_input/source/c_input.c#L4932-L5036).
A busy sensor, a mode change or any invalid component discards the entire
sample and consumes one of the ten available attempts.

## Explore how a robot reacts

```powershell
python -m examples claw --keys 5 9 9 0 8 --steps
python -m examples web --keys 5 5 7 5 0 --csv remote.csv
python -m examples jog --port D --degrees -90 --speed 15 --steps
```

In the claw example, the two consecutive 9s cause a single closing
movement. A 0 releases the beacon. The prerecorded scenario pads unused
slots with idle codes. Try other sequences with `tracker`, `claw`,
`spinner`, `hammer`, `ball`, `droid`, `web` and `balance-remote`.
Open [remote.html](remote.html) from a local checkout in a browser to
compose up to ten commands with touch, mouse or keyboard.

| IR code | Action |
|---|---|
| 0 | Wait |
| 1, 2 | Left track forward or backward |
| 3, 4 | Right track forward or backward |
| 5, 8 | Both tracks forward or backward |
| 6, 7 | Spin right or left |
| 9 | Beacon |
| 10, 11 | Conflicting direction buttons, treated as idle |

The track examples index short integer tuples using a validated key.
Indices must be nonnegative and in range. An invalid index ends the
lesson with an arithmetic fault. The trace prints the firmware turn
sign, which changes with port order. Read the student-facing direction
in the preview from `--steps`.

## PC experiments

- **Balance.** [control.py](control.py) integrates a simplified inverted
  pendulum with ideal measurements at 100 Hz. IR commands last half a
  second. The PC simulation stops on a tilt above 30°. The brick program
  only logs gyro and IR inputs. A real balancing controller needs fast,
  continuous motor updates that these blocking commands cannot provide.
- **PID tuning.** `tune` compares gain sets using identical bends and
  starting errors, penalizing squared error and abrupt steering changes.
  The brick lesson uses illustrative fixed gains in tenths. The PC search
  never modifies a lesson or selects physical settings automatically.
- **Cube.** These commands exercise both CSV files end to end.

```powershell
python -m examples white --csv white.csv
python -m examples cube --csv stickers.csv
python -m examples cube --scan stickers.csv --white white.csv
```

The [solver](cube.py) normalizes RGB against the white point and compares
each sticker with the six face centers. The 54 rows must be indexed 0
through 53, in U R F D L B order, each face viewed from outside in row
order. Keep U at the top for the four side faces. The upper edge of U
touches B and the upper edge of D touches F. Reject ambiguous scans.
The built-in search handles solutions up to six face turns. Longer
solutions need the optional [kociemba](https://pypi.org/project/kociemba/)
package on the PC. Every returned move sequence must solve the sticker
state in a separate replay before a clamp and turntable plan is printed.
The illustrative 270 motor degrees per quarter turn assume 3:1 gearing.

## Coverage

These are original, bounded adaptations of the [official demo collection](https://github.com/ev3dev/ev3dev-lang-python-demo/tree/99eb25392ff350a2f9a3c180c3892c29d1fa5a21)
and the [library utilities](https://github.com/ev3dev/ev3dev-lang-python/tree/f84152ca9b952a7a47a3f477542f878f3b69b824/utils).
The table covers all 24 nonempty demo Python files including the TRACK3R
class module, three extensionless TRACK3R launchers and five utility
scripts. Twelve additional lessons cover selected documentation and API
examples. Links pin each snapshot. The project uses its own lesson API.
Linux services, external media, downloaded assets and the ev3dev2
runtime are outside the generated file.

### Robot and interface examples

| Lesson | Upstream | What to expect |
|---|---|---|
| [`color`](classroom.py) | [EDUCATOR/color.py](https://github.com/ev3dev/ev3dev-lang-python-demo/blob/99eb25392ff350a2f9a3c180c3892c29d1fa5a21/robots/EDUCATOR/color.py) | Read four color IDs on 3 and display their names. |
| [`square`](classroom.py) | [EDUCATOR/square.py](https://github.com/ev3dev/ev3dev-lang-python-demo/blob/99eb25392ff350a2f9a3c180c3892c29d1fa5a21/robots/EDUCATOR/square.py) | Use B+C for four timed sides with half-rotation spins. Check the actual corner angle against the wheel spacing. |
| [`gyro-square`](classroom.py) | [EDUCATOR/square-gyro.py](https://github.com/ev3dev/ev3dev-lang-python-demo/blob/99eb25392ff350a2f9a3c180c3892c29d1fa5a21/robots/EDUCATOR/square-gyro.py) | Read gyro 2 after each short spin on B+C. A turn that fails to reach 90° stops at the loop limit. |
| [`touch`](classroom.py) | [EDUCATOR/touch.py](https://github.com/ev3dev/ev3dev-lang-python-demo/blob/99eb25392ff350a2f9a3c180c3892c29d1fa5a21/robots/EDUCATOR/touch.py) | Check touch 1 between B+C steps. Back up only after contact. |
| [`ultrasonic`](classroom.py) | [EDUCATOR/ultrasonic.py](https://github.com/ev3dev/ev3dev-lang-python-demo/blob/99eb25392ff350a2f9a3c180c3892c29d1fa5a21/robots/EDUCATOR/ultrasonic.py) | Approach on B+C, detect a block at 35 mm on 4 and move A. No echo ends the approach. |
| [`distance-motor`](classroom.py) | [platform/brickpi3-motor-and-sensor.py](https://github.com/ev3dev/ev3dev-lang-python-demo/blob/99eb25392ff350a2f9a3c180c3892c29d1fa5a21/platform/brickpi3-motor-and-sensor.py) | Use EV3 ultrasonic 1 to reverse A at 500 mm. BrickPi3 port setup requires Linux. |
| [`balance-drive`](control.py) | [BALANC3R/drive.py](https://github.com/ev3dev/ev3dev-lang-python-demo/blob/99eb25392ff350a2f9a3c180c3892c29d1fa5a21/robots/BALANC3R/drive.py) | Record gyro rate 2 and IR 4. A separate PC model simulates a 12-second pattern. |
| [`balance-remote`](control.py) | [BALANC3R/remote.py](https://github.com/ev3dev/ev3dev-lang-python-demo/blob/99eb25392ff350a2f9a3c180c3892c29d1fa5a21/robots/BALANC3R/remote.py) | Record the same inputs. The PC model responds to IR codes. Neither lesson drives motors. |
| [`dinosaur`](robots.py) | [DINOR3X/dinor3x.py](https://github.com/ev3dev/ev3dev-lang-python-demo/blob/99eb25392ff350a2f9a3c180c3892c29d1fa5a21/robots/DINOR3X/dinor3x.py) | Read color 3, IR 4 and the leg switch on 1. Step B+C and operate jaw A. Verify the leg index manually. Automatic homing and speech are omitted. |
| [`guitar`](interface.py) | [EL3CTRIC_GUITAR/el3ctric_guitar.py](https://github.com/ev3dev/ev3dev-lang-python-demo/blob/99eb25392ff350a2f9a3c180c3892c29d1fa5a21/robots/EL3CTRIC_GUITAR/el3ctric_guitar.py) | Use IR 4 and touch 1 to display and log a fret zone. Silent, with no tilt or tremolo simulation. |
| [`droid`](robots.py) | [EV3D4/EV3D4RemoteControl.py](https://github.com/ev3dev/ev3dev-lang-python-demo/blob/99eb25392ff350a2f9a3c180c3892c29d1fa5a21/robots/EV3D4/EV3D4RemoteControl.py) | Channel 1 drives C+B in 200 ms increments. The beacon changes LED state. |
| [`web`](robots.py) | [EV3D4/EV3D4WebControl.py](https://github.com/ev3dev/ev3dev-lang-python-demo/blob/99eb25392ff350a2f9a3c180c3892c29d1fa5a21/robots/EV3D4/EV3D4WebControl.py) | Compose commands with the local [controller](remote.html). Replay on the PC with the same C+B program as `droid`. No server, wireless driving or embedded command sequence. |
| [`storm`](robots.py) | [EV3RSTORM/ev3rstorm.py](https://github.com/ev3dev/ev3dev-lang-python-demo/blob/99eb25392ff350a2f9a3c180c3892c29d1fa5a21/robots/EV3RSTORM/ev3rstorm.py) | IR channels 1 and 2 select drive B+C and attachment A. Touch 1 exits. The LCD substitutes for the face and voice. |
| [`explore`](robots.py) | [EXPLOR3R/auto-drive.py](https://github.com/ev3dev/ev3dev-lang-python-demo/blob/99eb25392ff350a2f9a3c180c3892c29d1fa5a21/robots/EXPLOR3R/auto-drive.py) | Use proximity 4 and bumper 1 to slow B+C, reverse and alternate turns. Enter exits. |
| [`explorer-remote`](robots.py) | [EXPLOR3R/remote-control.py](https://github.com/ev3dev/ev3dev-lang-python-demo/blob/99eb25392ff350a2f9a3c180c3892c29d1fa5a21/robots/EXPLOR3R/remote-control.py) | Use IR 4 and reverse B+C on touch 1. The paired LEDs provide feedback. |
| [`gripper`](robots.py) | [GRIPP3R/GRIPP3R.py](https://github.com/ev3dev/ev3dev-lang-python-demo/blob/99eb25392ff350a2f9a3c180c3892c29d1fa5a21/robots/GRIPP3R/GRIPP3R.py) | Use channel 1 to drive B+C and channel 4 to move A. A fresh touch on 1 closes A by one increment. No automatic homing. |
| [`white`](classroom.py) | [MINDCUB3R/calibrate_white.py](https://github.com/ev3dev/ev3dev-lang-python-demo/blob/99eb25392ff350a2f9a3c180c3892c29d1fa5a21/robots/MINDCUB3R/calibrate_white.py) | Average eight RGB samples on 3. Present a white sticker by hand. |
| [`cube`](classroom.py) | [MINDCUB3R/mindcuber.py](https://github.com/ev3dev/ev3dev-lang-python-demo/blob/99eb25392ff350a2f9a3c180c3892c29d1fa5a21/robots/MINDCUB3R/mindcuber.py) | Read 54 manually presented stickers on 3. The PC classifies colors and verifies a solution. Mechanical manipulation stays a plan. |
| [`snake`](robots.py) | [R3PTAR/r3ptar.py](https://github.com/ev3dev/ev3dev-lang-python-demo/blob/99eb25392ff350a2f9a3c180c3892c29d1fa5a21/robots/R3PTAR/r3ptar.py) | Alternate IR proximity and remote modes on 4. Move B, steer A and cycle D once per near encounter. Switching modes can delay reactions. |
| [`scorpion`](robots.py) | [SPIK3R/spik3r.py](https://github.com/ev3dev/ev3dev-lang-python-demo/blob/99eb25392ff350a2f9a3c180c3892c29d1fa5a21/robots/SPIK3R/spik3r.py) | Input 1 triggers claw A. IR 4 controls B and a single D cycle per beacon edge. |
| [`tracker`](robots.py) | [TRACK3R/TRACK3R.py](https://github.com/ev3dev/ev3dev-lang-python-demo/blob/99eb25392ff350a2f9a3c180c3892c29d1fa5a21/robots/TRACK3R/TRACK3R.py) | Use IR 4 with B+C. A reusable base class handles press, hold and release. |
| [`ball`](robots.py) | [TRACK3R/TRACK3RWithBallShooter](https://github.com/ev3dev/ev3dev-lang-python-demo/blob/99eb25392ff350a2f9a3c180c3892c29d1fa5a21/robots/TRACK3R/TRACK3RWithBallShooter) | Use the TRACK3R base and request three rotations on A for each new beacon press. Simulation only. |
| [`claw`](robots.py) | [TRACK3R/TRACK3RWithClaw](https://github.com/ev3dev/ev3dev-lang-python-demo/blob/99eb25392ff350a2f9a3c180c3892c29d1fa5a21/robots/TRACK3R/TRACK3RWithClaw) | Use the TRACK3R base and move A by opposite 75° increments on press and release. |
| [`spinner`](robots.py) | [TRACK3R/TRACK3RWithSpinner](https://github.com/ev3dev/ev3dev-lang-python-demo/blob/99eb25392ff350a2f9a3c180c3892c29d1fa5a21/robots/TRACK3R/TRACK3RWithSpinner) | Use the TRACK3R base and step A while the beacon is held. |
| [`menu`](interface.py) | [misc/console_menu.py](https://github.com/ev3dev/ev3dev-lang-python-demo/blob/99eb25392ff350a2f9a3c180c3892c29d1fa5a21/robots/misc/console_menu.py) | Use Up, Down and Enter to select white reference 3, touch 1 or a mission message. |
| [`leds`](interface.py) | [misc/leds.py](https://github.com/ev3dev/ev3dev-lang-python-demo/blob/99eb25392ff350a2f9a3c180c3892c29d1fa5a21/robots/misc/leds.py) | Cycle traffic lights, flash and pulse. Stock LED patterns affect both sides together. |
| [`signals`](interface.py) | [misc/sound.py](https://github.com/ev3dev/ev3dev-lang-python-demo/blob/99eb25392ff350a2f9a3c180c3892c29d1fa5a21/robots/misc/sound.py) | Follow the timing of visual status cues. Silent substitute for speech, music and sample playback. |

### Utilities

| Lesson | Upstream | What to expect |
|---|---|---|
| [`fonts`](interface.py) | [utils/console_fonts.py](https://github.com/ev3dev/ev3dev-lang-python/blob/f84152ca9b952a7a47a3f477542f878f3b69b824/utils/console_fonts.py) | Compare four stock fonts. Linux terminal fonts and ANSI control are outside the VM. |
| [`tune`](control.py) | [utils/line-follower-find-kp-ki-kd.py](https://github.com/ev3dev/ev3dev-lang-python/blob/f84152ca9b952a7a47a3f477542f878f3b69b824/utils/line-follower-find-kp-ki-kd.py) | Read reflection 3, run a bounded integer PID on B+C and compare 385 gain sets in a PC model. |
| [`circle`](classroom.py) | [utils/move_differential.py](https://github.com/ev3dev/ev3dev-lang-python/blob/f84152ca9b952a7a47a3f477542f878f3b69b824/utils/move_differential.py) | Use A+B and a 152.4 mm radius with the two-wheel geometry helper. |
| [`jog`](classroom.py) | [utils/move_motor.py](https://github.com/ev3dev/ev3dev-lang-python/blob/f84152ca9b952a7a47a3f477542f878f3b69b824/utils/move_motor.py) | Select one motor and signed relative travel. Normal lesson completion releases the motor. |
| [`brake`](classroom.py) | [utils/stop_all_motors.py](https://github.com/ev3dev/ev3dev-lang-python/blob/f84152ca9b952a7a47a3f477542f878f3b69b824/utils/stop_all_motors.py) | Emit an explicit brake on A through D. A lesson cannot preempt a running slot. Never rely on this example for emergency stopping. |

### Introductory and API examples

| Lesson | Upstream | What to expect |
|---|---|---|
| [`touch-led`](classroom.py) | [README.rst](https://github.com/ev3dev/ev3dev-lang-python/blob/f84152ca9b952a7a47a3f477542f878f3b69b824/README.rst) | Let touch 1 switch both LEDs between red and green. |
| [`motor`](classroom.py) | [README.rst](https://github.com/ev3dev/ev3dev-lang-python/blob/f84152ca9b952a7a47a3f477542f878f3b69b824/README.rst) | Request five rotations on A at 75%. |
| [`tank`](classroom.py) | [README.rst](https://github.com/ev3dev/ev3dev-lang-python/blob/f84152ca9b952a7a47a3f477542f878f3b69b824/README.rst) | Translate left and right speeds to the closest integer steering ratio on A+B. |
| [`welcome`](interface.py) | [README.rst](https://github.com/ev3dev/ev3dev-lang-python/blob/f84152ca9b952a7a47a3f477542f878f3b69b824/README.rst) | Show a visual welcome in place of text-to-speech. |
| [`hello`](interface.py) | [docs/console.rst](https://github.com/ev3dev/ev3dev-lang-python/blob/f84152ca9b952a7a47a3f477542f878f3b69b824/docs/console.rst) | Write a greeting in a stock font. Also covers the display text example. |
| [`hold`](classroom.py) | [docs/rpyc.rst](https://github.com/ev3dev/ev3dev-lang-python/blob/f84152ca9b952a7a47a3f477542f878f3b69b824/docs/rpyc.rst) | Read touch 1 and run A in short steps while held. Evaluated on the brick, without remote Python calls. |
| [`rpm`](classroom.py) | [docs/motors.rst](https://github.com/ev3dev/ev3dev-lang-python/blob/f84152ca9b952a7a47a3f477542f878f3b69b824/docs/motors.rst) | Convert 200 RPM to 80% using an illustrative 250 RPM maximum for motor A. The actual speed depends on the motor and load. |
| [`steering`](classroom.py) | [ev3dev2/motor.py](https://github.com/ev3dev/ev3dev-lang-python/blob/f84152ca9b952a7a47a3f477542f878f3b69b824/ev3dev2/motor.py) | Translate steering −20 to stock turn +40 on A+B. |
| [`route`](classroom.py) | [ev3dev2/motor.py](https://github.com/ev3dev/ev3dev-lang-python/blob/f84152ca9b952a7a47a3f477542f878f3b69b824/ev3dev2/motor.py) | Plan a right spin, a straight, an arc and two coordinate legs for A+B. The geometry uses planned positions without live odometry. |
| [`heading`](control.py) | [ev3dev2/motor.py](https://github.com/ev3dev/ev3dev-lang-python/blob/f84152ca9b952a7a47a3f477542f878f3b69b824/ev3dev2/motor.py) | Use gyro 2 to correct heading on A+B with bounded integer PID. Take a starting reference without recalibrating the sensor. |
| [`gyro-turn`](control.py) | [ev3dev2/motor.py](https://github.com/ev3dev/ev3dev-lang-python/blob/f84152ca9b952a7a47a3f477542f878f3b69b824/ev3dev2/motor.py) | Stop the A+B turn after a 30° change on gyro 2. |
| [`instruments`](interface.py) | [docs/console.rst](https://github.com/ev3dev/ev3dev-lang-python/blob/f84152ca9b952a7a47a3f477542f878f3b69b824/docs/console.rst) | Display angular position from 2 and light from 1 and 3. Flag dark samples with the LEDs. |

The [display tutorial](https://github.com/ev3dev/ev3dev-lang-python/blob/f84152ca9b952a7a47a3f477542f878f3b69b824/docs/display.rst)
also maps to `hello`. The line and tank examples in the motor class
documentation share the `tune` and `tank` lessons.
