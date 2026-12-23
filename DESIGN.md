# How one Python lesson runs on a stock EV3

The [recorded decisions](https://github.com/aacchhee/ev3-rbf/pull/1#issuecomment-7995397176)
and [follow-up decisions](https://github.com/aacchhee/ev3-rbf/pull/1#issuecomment-7995457873)
choose one executable for menu and live launches. Both run in the EV3 user
slot. The PC records actions, builds the image and optionally monitors it.

## Public contract

```python
from robot import Robot

robot = Robot(motors="BC")
robot.beep()
robot.wait_for_touch(port=1, timeout=5)
robot.drive(2, speed=25)
robot.wait(0.5)
robot.beep(880)
print(*robot.steps(), sep="\n")
robot.save("Start.rbf")
```

| Call | Meaning |
| --- | --- |
| `Robot(motors="BC")` | Two distinct A–D outputs. Use matching large or matching medium EV3 motors. The physical build determines forward. |
| `beep(hz=440, seconds=0.15, volume=20)` | Wait for a tone. Frequency 250–10,000 Hz, volume 0–100. |
| `wait(seconds)` | Pause on the brick. |
| `drive(seconds, speed=25)` | Straight synchronized motion. Use keyword `speed` with a signed, nonzero integer percentage from −100 to 100. |
| `wait_for_touch(port=1, timeout=5)` | Require release below 50%, then press at or above 50%. |
| `wait_for_reflection(port=3, below=35, timeout=5)` | First settled EV3 color reading strictly below the required `below` threshold (1–100%). |
| `steps()` | Return numbered descriptions in execution order. |
| `compile()`, `save(path)` | Return RBF bytes or write them locally. Neither requires hardware. |
| `run_live(brick, allow_motion=False)` | Verify, launch once and monitor using an open `ev3_dc.FileSystem`. Any drive requires `allow_motion=True`. |

Use 0.001–10 seconds per timed action, rounded to milliseconds. Sensor timeouts
are 0.2–10 seconds, rounded up from milliseconds to whole 100 ms polls.
The timeout counts samples and excludes VM overhead. For instance, 0.25 s
allows three samples. Ports use the physical numbers 1–4.

Calls append immutable steps and return `None`. Python functions and loops
run immediately. A loop recording four beeps creates four steps. An
unbounded recording loop raises at step 101. This limit cannot interrupt
arbitrary Python that never records another step. A wait cannot supply a
Python `if` condition. A failed wait ends the whole lesson on the brick.

## Compilation and transfer

[Robot](robot.py) snapshots the list and emits one VMTHREAD via
[Program](rbf.py). Per-lesson locals are reused and aligned. Each step
updates the step number in globals. Fault handlers are shared by code and
port. User programs include `OBJECT_END`. The firmware supplies that
terminator for the short control commands.

The live runner checks the user slot and [transfers](transfer.py) exactly
the image produced by the offline compiler.
Only `../prjs/PyRBF/Lesson.rbf` can be overwritten. Existing identical files
are read and reused. New writes use `check=False` to avoid ev3_dc's
content-based shortcut, then compare the exact path byte for byte. A failed
or interrupted write prevents launch. Replacement is in place and has no
rollback. The reference programs keep their own names and are protected.

Before launch, [runner.py](runner.py) checks the slot again, checks the
configured pair's busy mask and allows up to 500 ms for either sign of
residual speed to settle. There is no PC speed check between drives.
One short direct command loads the verified file, checks its length, requests
a single start and reads the slot state. Use a single controller throughout.
These checks cannot reserve the slot or file against another client.

## Motion and cancellation

Each drive reads the motor type at both ports before issuing
`OUTPUT_TIME_SYNC` with steering zero and braking requested. Every 20 ms
plus VM overhead, the program rechecks both types and tests the pair's busy
bits. A changed type or a busy pair at or beyond requested duration + 500 ms
jumps to a fault. The deadline uses elapsed brick time. The program issues
`OUTPUT_STOP` for both motors with brake off before reporting any fault or
finishing normally. A brake can remain applied between steps.

The [motor driver](https://github.com/mindboards/ev3sources/blob/78ebaf5b6f8fe31cc17aa5dce0f8e4916a4fc072/lms2012/d_pwm/Linuxmod_AM1808/d_pwm.c#L2283-L2317)
motivates checking both ports and bounding the wait. Firmware detection
latency, a stalled VM and physical coasting can extend motion. This is a
software deadline, with no independent watchdog. The robot can roll after
release. Timing does not determine distance.

**A disconnected PC leaves the entire lesson on the EV3.** The live runner
polls at approximately 50 ms plus transport latency. Its deadline includes
the sum of action budgets and drive grace periods, 100 ms per step, 20%
slack and five extra seconds. Socket reads may outlast that deadline.
The CLI sets a five-second Bluetooth socket timeout. Library callers should
set a finite timeout before opening a fresh connection in a `with` block.
The live path is tested over Bluetooth. USB reads in the pinned ev3_dc
release can block indefinitely.

On deadline or Ctrl-C with a healthy link, the PC checks for a running
lesson, requests `PROGRAM_STOP` and checks the slot and selected motors
for idle. With the default signal handler on the main thread, the first
Ctrl-C during a Bluetooth command waits for the reply so ev3_dc can release
its lock. A second interrupt can abort the exchange. On a transport error,
discard the connection. A failed read can leave ev3_dc's lock held.
There is no automatic retry or stop on that connection. Check the brick
directly before another launch.

## Completion and diagnostics

[Back](https://github.com/mindboards/ev3sources/blob/78ebaf5b6f8fe31cc17aa5dce0f8e4916a4fc072/lms2012/lmssrc/ui/ui.lms#L164-L175)
can lead to the [same OK result as normal termination](https://github.com/mindboards/ev3sources/blob/78ebaf5b6f8fe31cc17aa5dce0f8e4916a4fc072/lms2012/lms2012/source/lms2012.c#L1555-L1597).
[VM globals are available only while active](https://github.com/mindboards/ev3sources/blob/78ebaf5b6f8fe31cc17aa5dce0f8e4916a4fc072/lms2012/lms2012/source/lms2012.c#L4355-L4379).
The monitor therefore needs evidence from the running lesson.

| Global byte | Meaning |
| --- | --- |
| 0 | Signature 73 identifies the layout. It is the same on every run. |
| 1 | Step 1–100 |
| 2 | Port 1–4 (A–D for motors), or 0 for the pair or success |
| 3 | [Result](outcomes.py), initially 0, published last after release |

At success the brick publishes 1 and waits 800 ms. Failures publish
a distinct code for missing motor, mismatched pair, lost motor, deadline,
missing touch, touch timeout, missing color or light timeout. The brick
draws the corresponding text, plays a 262 Hz tone for 400 ms and waits
two seconds. These intervals also apply to a standalone launch.

The PC reports success only after observing the final step's success
marker while running, followed by a stopped slot with OK and idle selected
motors. A recorded fault reports the step and the same text as the brick.
Missing the terminal interval, including an early Back or a long Bluetooth
delay, leaves completion unconfirmed. Back after publication can shorten
the display interval after all lesson actions have finished.

## Sensor scope

[Sensor descriptions](sensors.py) select type IDs, mode, units, valid range,
poll interval and failure codes. Both current waits use `INPUT_READ` in
mode 0, with type 0 in the read to preserve the detected type. Ignore the
sample on a mode change, while the port reports busy, or outside 0–100%.
The firmware [type table](https://github.com/mindboards/ev3sources/blob/78ebaf5b6f8fe31cc17aa5dce0f8e4916a4fc072/lms2012/lms2012/Linux_AM1808/sys/settings/typedata.rcf)
shows NXT touch (1) and EV3 touch (16) have opposite raw polarities.
Percentage mode normalizes them. The EV3 color sensor (29) uses reflected
light. Brief changes between samples can be missed. These are experimental
paths for peripherals plugged into an EV3.

## Bench checks

[Recorded results](README.md#what-was-verified) distinguish device telemetry
from simulation. The public firmware source can differ from V1.09E.
Keep the wheels raised, use low speed, keep a means of cutting power close
and have an operator present. Stop if any result is unexpected.

1. Confirm on-screen text for an empty port, then verify physical touch
   on EV3 and NXT 53793 with a beep only. Test held at startup, release,
   press, wrong device, unplugging and timeout. Test reflected light
   with bright and dark surfaces, including a switch from another mode.
2. Test Back during an active step from both a menu and PC launch. Verify
   actual motion stops, later steps are skipped and the PC reports uncertainty.
3. Check loss of each motor separately in a supervised stored test. Check
   that both motors stop and the other motor cannot keep running. Repeat
   live only after the stored tests pass.
4. Compare free wheel rotation after both launch modes. The 20 live
   consecutive-drive trials passed on raised wheels. Zero speed alone
   does not establish whether a brake remains applied.

The available Education 45544-1 and Home 31313-1 sets and extra NXT sensors
also provide future test cases. NXT light 55969, ultrasonic 53792, both
bb0802 temperature probes, EV3 ultrasonic, gyro and infrared remain outside
this API. Check the two temperature probes together and swap ports when
adding support.
