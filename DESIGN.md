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
| `Robot(motors="BC")` | Two distinct A–D outputs, left first. Use matching large or matching medium EV3 motors. The physical build determines forward. |
| `beep(hz=440, seconds=0.15, volume=20)` | Wait for a tone. Frequency 250–10,000 Hz, volume 0–100. |
| `wait(seconds)` | Pause on the brick. |
| `drive(2, speed=25, turn=0)` | Two seconds. Signed nonzero integer speed from −100 to 100, integer steering from −200 to 200. |
| `drive(degrees=720)`, `drive(rotations=2)` | Equivalent faster-wheel travel. Supply exactly one of seconds, degrees or rotations. Each form takes `speed` and `turn`. |
| `light = robot.reflection(3)`, `hit = robot.pressed(1)` | In a lesson, store reflected light in percent or the touch level as 0 or 1. |
| `robot.log(light, hit)` | Append a timestamped row for [CSV retrieval](SENSORS.md). |
| `TwoWheelVehicle.drive_straight(distance, speed=25)` | Signed metres, positive speed 1–100. Requires `wheel_diameter` in metres. |
| `TwoWheelVehicle.drive_turn(angle, radius=0, speed=25)` | Signed heading in degrees, positive left. Radius in metres at the axle midpoint. Requires `wheel_diameter` and `track_width`. |
| `wait_for_touch(port=1, timeout=5)` | Require release below 50%, then press at or above 50%. |
| `wait_for_reflection(port=3, below=35, timeout=5)` | First settled EV3 color reading strictly below the required `below` threshold (1–100%). |
| `steps()` | Preview numbered steps, including both arms and block ends, with an unnumbered summary for motion. |
| `compile()`, `save(path)` | Return RBF bytes or write them locally. Neither requires hardware. |
| `run_live(brick, allow_motion=False)` | Verify, launch once and monitor using an open `ev3_dc.FileSystem`. Any drive requires `allow_motion=True`. |

Use 0.001–10 seconds per timed action, rounded to milliseconds. Sensor timeouts
are 0.2–10 seconds, rounded up from milliseconds to whole 100 ms polls.
The timeout counts samples and excludes VM overhead. For instance, 0.25 s
allows three samples. Ports use the physical numbers 1–4.

Direct calls to recording methods append immutable actions and
return `None`. A normal Python loop recording four beeps creates four
steps. For decisions and loops on the EV3 use a decorated function.
A failed wait ends the whole lesson on the brick.

## Student commands and wheel geometry

`@brick_lesson(robot=Rover, ...)` creates a fresh instance of the selected
`Robot` subclass for each build. Extra keywords configure its constructor.
The reader checks the class for a plain method marked with `@command`
without invoking descriptors. The five built-in recording primitives use
the same decorator. A student can add a command without changing the parser,
bytecode emitter or monitor. See [the square example](example_vehicle.py).

The class and command bodies are trusted Python on the PC. They run at
build time, including calls in skipped branches. A command can calculate
arguments and compose other commands. Keep I/O out of these methods.
An ordinary loop in a command records copies. A loop in the lesson uses
the brick's counters. Put sensor-dependent control flow in the lesson.
Expanded primitives determine the preview, step numbers, motion opt-in,
limits and faults. There is no extra VM instruction for a method call.

[TwoWheelVehicle](vehicle.py) uses the public `drive()` primitive. Its
geometry calculation takes equal, directly driven wheels and returns signed
left and right motor degrees. A distance of one wheel circumference gives
360 degrees on each motor. For a turn through angle A, radius R, track
width T and wheel diameter D, the outside wheel travels `abs(A) * (2R + T) / D`
degrees and the inside wheel travels `abs(A) * (2R - T) / D`. A negative
inside distance reverses that wheel. A zero radius spins in place.

The [upstream controller](https://github.com/ChristophGaukel/ev3-python3/blob/b12071cd5af52767e21f67d0a5ae46b6025ad873/ev3_dc/vehicle.py)
uses a Python task to adjust progress. Here the geometry is computed once.
The stock EV3 accepts an integer steering ratio. Round 100 times the
right-minus-left difference divided by outer travel. Use that rounded
ratio to recalculate outer travel, preserving the requested heading as
closely as whole motor degrees allow. The implied radius can differ from
the request. A curve that rounds to straight is rejected. Wheel slip and
the effective track width still affect real turns.

The first configured port is left. With forward speed, positive steering
turns left. The [firmware](https://github.com/mindboards/ev3sources/blob/78ebaf5b6f8fe31cc17aa5dce0f8e4916a4fc072/lms2012/d_pwm/Linuxmod_AM1808/d_pwm.c#L2830-L2914)
uses output number order, so the compiler flips the sign when the left
output has the lower number. Steering magnitude 100 parks the inside
wheel, and 200 reverses it at full relative speed. Reject nonzero inner
ratios whose integer speed or degree target would truncate to zero.
Reject a zero step target because the firmware interprets it as unlimited
motion. The step cap also protects the signed 32-bit multiply by 100.

## Decisions and loops

`@brick_lesson` accepts a function with one robot parameter. Calling
the decorated function with no arguments creates a fresh recorder.
[The reader](logic.py) obtains the function's source with `inspect`,
parses it using `ast`, and records both paths without calling the body.
Save it in a readable Python source file. Importing the module still runs
ordinary Python outside that function, so use trusted files.

The supported statements are assignments, logging, calls to marked methods,
`if` / `elif` / `else`, fixed `for _ in range(n)`, sensor-driven `while`,
`break`, `continue` and `pass`. No index values, unmarked helper calls,
loop `else`, chained comparisons or arbitrary Python expressions are evaluated.
Rejected syntax and invalid arguments include the source line where available.

- `pressed(port=1)` tests the current EV3 or NXT touch level at 50% or
  higher. `wait_for_touch` still requires release followed by a press.
- `reflection(port=3)` compares EV3 reflected light against an integer
  0–100. Conditions compose with Python's precedence and short-circuit
  order for `not`, `and` and `or`. Each evaluated occurrence reads again.
  Readings from different ports need not be simultaneous.
- Evaluate the first valid sample immediately. Retry a busy, switched or
  invalid reading at 100 ms intervals, up to ten attempts per operand.
  Missing devices and exhausted attempts take the existing fault paths,
  even under negation. A skipped operand makes no sensor request.
- Fixed counts accept 1–100. Both `@brick_lesson` and `@brick_method`
  accept integer `max_iterations` from 1 to 500 for while loops. Python
  defaults to 100 to preserve the timing of existing lessons. Each loop
  takes the smallest enclosing lesson and method bound. A loop that
  could move a motor is further capped at 100, preserving the existing
  maximum exposure to repeated movement. An explicit larger request can
  thus extend a sensor wait in the same lesson without extending a drive.
- The recorder examines the complete loop body after method and command
  expansion. A drive in either arm, a nested loop or an unknown action
  selects the shorter bound. Every supported VM drive waits for completion
  or issues a stop before continuing. A later wait can have its own limit.
- Studio chooses 500 for **Repeat until** bodies without motor effects,
  including lights, beeps and counters. A 0.1 s wait on every pass gives
  about 50 s for classroom input. Motors, movement, broadcasts and
  unproven calls keep the 100-round bound. The compiler
  and simulator share the block analysis. It accounts for starts that
  survive a branch or a previous pass, called blocks and concurrent
  stacks. Uncertain motion selects 100. The simulator also checks running
  ports on entry. Continuous starts remain simulator-only.
- The editor, step preview and simulator warn when an input-reading
  path can return to a loop test without spending time. A positive wait,
  blocking tone or fixed move in seconds, degrees or rotations counts.
  Starting a sound or motor in the background leaves the path open.
  Analysis follows branches, nested loops and helper calls. A duration
  that cannot be proven positive keeps the warning. The simulator
  schedules a 20 ms tick for an otherwise instantaneous round. The VM
  makes no such timing guarantee. [The advisory](loop_timing.py) uses the
  same four translations for Python and both apps. It inserts no delay.
- Each entry resets its counter. After the last permitted pass a final
  false while test exits normally. A true test releases configured motors,
  reports code 11 on the loop step with port 0 and skips the rest.
  `continue` consumes a pass. `break` exits the nearest loop directly.
  The image and live monitor use the same step-specific bound for
  “Loop limit hit (500)” or the corresponding shorter message. The
  four-byte reply is unchanged.

The 100-step cap includes block starts, else and end markers. Each end
is a real VM join with a step number, preserving the monitor's final-step
check when an arm or whole loop is skipped. The source is limited to 100
sensor predicates. Along a nesting path the product of fixed and driving
loop bounds is at most 100. The product of the other while bounds is at
most 500. A 100-round driving loop can therefore enter a 500-round
sensor wait on each pass. Both factors count toward the live deadline
and log allocation. The recorded action limit of 100
counts both branches and expands fixed repeats, counting each while body
once. For motion, the additional limit of 100 drive calls counts every
possible iteration and both branches. Live duration estimates include both arms, repeated work,
retries and the extra while test. Any recorded drive requires motion opt-in
and reserves the configured pair for the whole run, even on a path that
skips it. The existing release and idle checks still apply to that pair.

The motion summary maximizes commanded milliseconds and drive calls
independently. A path with many short drives may take less time than one
long drive. Each calculation works backwards from the end, chooses the
larger reachable branch, and follows `break` and `continue` to their
destinations within the bounded repetitions. Timed drives contribute
their rounded durations and measured drives contribute their full 10 s
deadlines. Waits and fault handling affect the live deadline separately.

## Values calculated by the brick

Assign one name with `=`, or update it with `+=`, `-=`, `*=`, `//=` or `%=`.
Names must be defined on every incoming path. The [reader](logic.py)
intersects defined names at branch joins. Initialize a variable before a
loop if needed after the loop. Reading a variable reuses its value. Each
sensor call performs a fresh validated read, with up to ten attempts
included in the live deadline.

[Integer expressions](runtime.py) accept values from −32767 through 32767,
unary minus, `+`, `-`, `*`, `//`, `%`, `abs(x)`, `min(x, y)` and `max(x, y)`.
Conditions accept comparisons and bare variables, which test nonzero.
Runtime expressions use integers. Literal fractional seconds and motor
rotations still work. Each intermediate result stays within the integer
limits, so the largest product fits in signed DATA32. Division by zero
and out-of-range results use fault 12. The VM divides towards zero.
Adjust the quotient and remainder when the remainder has the opposite
sign from the divisor to match Python floor division.

All five `drive()` arguments accept expressions. Direct sensor arguments
expand to numbered reads in source order. Before narrowing speed to DATA8
or steering to DATA16 the brick checks ranges and the inner motor's speed
and travel. Calculated travel must be positive. For whole seconds the
preview budgets the full 10 s cap and the brick enforces the chosen
duration plus 500 ms grace. Other commands, including geometric paths,
still take fixed numbers.

Every calculated drive requires feedback from each moving motor by the
final poll. Steering +100 exempts the left encoder, −100 the right.
Both types are checked. An invalid parameter uses fault 13 before motion.
Both new faults use port 0 and release the pair before publication.

## Log format and retrieval

The [logger](recording.py) opens `../prjs/PyRBF/Samples.bin` for replacement
at startup and writes the ASCII header `PyRBF1 elapsed_ms,`, then comma-
separated names and LF. Each column has 100 aligned DATA32 slots. The
compiler bounds total log visits at 100 to keep the
[WRITE32 index](https://github.com/mindboards/ev3sources/blob/78ebaf5b6f8fe31cc17aa5dce0f8e4916a4fc072/lms2012/lms2012/source/c_move.c#L713-L724)
inside signed DATA8. The loop only updates RAM. After motor release, the
brick writes one row-count byte, each column's used prefix in little-endian
order, then `DONE` or `FAIL` and closes the file. The
[sensor-only reference](tests/reference/Readings.lms) shows the layout.

The [PC reader](readings.py) requires an idle user slot, bounds the file
size before reading, checks the header, marker, row count, ranges and
exact length, and transposes the columns for CSV. A previous log remains
until another logging lesson opens the file. There is no automatic history
or recovery after power loss. Simulations use an in-memory file dictionary.

## Devices used in the example catalog

The [catalog](examples/README.md) pins the upstream sources, input
assumptions and the behavior of each adaptation. The catalog CLI invokes
the compiler and the trace. The PC experiments have no connection code.

- [Raw inputs](sensors.py) use a fixed type, mode, width and domain.
  INPUT_READEXT writes each component to a separate aligned DATA32
  local. A mode change, busy state or invalid field consumes one attempt
  for the entire group. Store the target variables only after all fields
  pass. Faults 14 and 15 include the physical input number.
- The [reader](logic.py) recognizes literal tuples of one to sixteen
  bounded integers. A runtime index compiles to comparisons and a fault
  path. A negative or oversized index fails before the selected result
  can reach a motor command.
- A single motor uses OUTPUT_TIME_SPEED or OUTPUT_STEP_SPEED with
  zero ramp distances. Each motor action resets its own feedback window.
  Single motors must show encoder movement even on the last poll. Only
  motors on the current command must have matching types. The live
  preflight, final speed checks and fault release cover the union of
  all driven ports. A separate explicit stop_all action brakes A through
  D and requires the live motion opt-in.
- [Panel actions](panel.py) accept printable ASCII, literal LED patterns,
  four font IDs and up to three named values. No string interpolation or
  arbitrary bytes enter the VM. Each number uses a DATAF display scratch
  variable. Only buttons 1 through 5 are read. Back remains reserved.
- [Devices.lms](tests/reference/Devices.lms) is an encoding fixture
  without a control loop. Never transfer it. The tests compare the
  independently assembled bytes with the emitted instruction forms.

## Compilation and transfer

[Robot](robot.py) snapshots the list and emits one VMTHREAD via
[Program](rbf.py). Per-lesson locals are aligned. A basic mixed lesson uses
28 short local bytes plus one counter per active loop depth, up to four.
Siblings reuse a slot sized for the largest bound at that depth. Bounds
through 127 use signed DATA8. Larger bounds use aligned DATA32 for
initialization, the zero comparison and each decrement. A fixed loop
sharing a wide slot also compares all 32 bits on its back edge. Reusing
the existing DATA32 instructions keeps the offline interpreter and VM
on the same operations. A loop-free image reserves no counter storage.
Variables and calculation temporaries use dedicated DATA32 slots. Log
arrays reserve additional space. Starting at offset 128, the builder
emits a two-byte local index to avoid signed-byte packing in the pinned
library. The total local frame is capped at 32767 bytes.
Each drive initializes its own counts and timestamps.
Sensor waits borrow three drive locals. The timer doubles as a temporary
DATA32 outside `TIMER_WAIT` / `TIMER_READY` pairs. Each step
updates the step number in globals. Fault handlers are shared by code and
port, with separate exits for distinct loop limits. User programs include `OBJECT_END`. The firmware supplies that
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

Each drive checks both motor types and samples both initial counts.
Timed drives use `OUTPUT_TIME_SYNC` with a deadline of the requested
duration plus 500 ms. Measured drives reset the command counters before
sampling, then issue `OUTPUT_STEP_SYNC` with a 10 s deadline. Both request
braking. The firmware handles completion. The monitor checks movement
and deadlines without independently measuring final position error.

Every 20 ms plus VM overhead, the program checks both types and the
counts of wheels expected to move before testing the busy bits, including
the last poll. Both types are still required on pivots. A changed type,
an active wheel unchanged for 250 ms or a busy pair at the deadline
triggers a fault. Timers use elapsed brick time. Faults skip
normal settling and immediately issue `OUTPUT_STOP` for both motors with
brake off. The wheels can coast.

[On V1.09E](https://github.com/aacchhee/ev3-rbf/pull/3#issuecomment-7998116901),
`GET_TYPEMODE` continued to report a disconnected motor until after release.
`OUTPUT_GET_COUNT` reads the [cumulative encoder count](https://github.com/mindboards/ev3sources/blob/78ebaf5b6f8fe31cc17aa5dce0f8e4916a4fc072/lms2012/c_output/source/c_output.c#L1779-L1796).
Either direction of change resets that motor's timer. After a count
stops changing, the program releases the pair first, then rechecks both
types up to ten times at 50 ms intervals. A changed type reports
`Lost motor on B` (or the corresponding port). Otherwise the first
frozen encoder reports `No rotation on B` (or its port). Both paths
skip all later steps.

Every measured drive and every timed drive under 300 ms in a compiled
loop must show at least one count change on each moving port.
At the final poll, a last-change
time still equal to the drive start means that motor never moved in any
sample. The first sample follows a 20 ms wait. This check reuses the same
fault path before a repeat, branch, exit or later action can run. It needs
no additional locals. Each new drive starts with fresh baselines.

Very short or slow moves can report no rotation even with healthy motors.
Late losses after a count change, intermittent counts and wheel slip can
escape detection. Fixed timed drives outside compiled loops, including sequences
recorded by Python on the PC, use the original 250 ms window.

On normal completion of a lesson containing motion, the last drive’s
brake stays active while the VM samples both configured motor speeds.
It releases the pair when both report zero in one poll or at the first
poll at or beyond 300 ms of elapsed brick time, then publishes success.
Polls are 20 ms apart plus VM overhead. This check runs once, after all
actions, including any trailing sound or wait. It adds no delay between
consecutive drives. The [driver’s stop functions](https://github.com/mindboards/ev3sources/blob/78ebaf5b6f8fe31cc17aa5dce0f8e4916a4fc072/lms2012/d_pwm/Linuxmod_AM1808/d_pwm.c#L1412-L1437)
can reset the speed field, so both samples come before the release command.

The [motor driver](https://github.com/mindboards/ev3sources/blob/78ebaf5b6f8fe31cc17aa5dce0f8e4916a4fc072/lms2012/d_pwm/Linuxmod_AM1808/d_pwm.c#L2283-L2317)
motivates checking both ports and bounding the wait. Firmware detection
latency, a stalled VM and physical coasting can extend motion. This is a
software deadline, with no independent watchdog. The robot can roll after
release. Timing does not determine distance.

**A disconnected PC leaves the entire lesson on the EV3.** The live runner
polls at approximately 50 ms plus transport latency. Its deadline includes
the sum of action budgets and drive grace periods, one 500 ms allowance
for either the final brake or port rechecks in a moving lesson, 100 ms per
step, 20% slack and five extra seconds. Socket reads may outlast that
deadline. The CLI sets a five-second
Bluetooth socket timeout. Library callers must set a positive finite timeout
before opening a fresh Bluetooth connection in a `with` block. The check
reads the connected socket on pinned ev3_dc 0.9.10.2 because it exposes no
public timeout getter. USB reads can still block indefinitely.

With the default SIGINT handler on the main thread, a Bluetooth launch
captures Ctrl-C as a request. Further presses during monitoring, cancellation
and idle confirmation set the same flag. They cannot interrupt an exchange
while ev3_dc holds its lock. The prior handler is restored on exit. Custom
handlers retain their own semantics. Ctrl-C before launch cancels without
starting a lesson when detected before dispatch. A request during the
final idle check of a successful run raises `KeyboardInterrupt` after
restoring the handler. This breaks a caller's loop without sending a
redundant stop. An existing error still propagates.

On cancellation, deadline or an inconsistent terminal marker from a
recognized lesson, the PC sends one direct command. It reads user-slot
status, checks the signature and conditionally executes `PROGRAM_STOP`.
Only a running slot with signature 73 takes the stop branch. A zero signature
while running means that branch was skipped. The runner allows one more
check after 50 ms for a thread that has just started. A different signature
leaves the slot untouched. After cancellation the PC polls the stopped
slot and selected motors for up to two seconds, plus transport latency.
A clear busy flag and zero speeds confirm idle. If the slot stays stopped
but activity persists, the error reports the busy state or motion and
the last signed speed readings. A lost reply or a slot that becomes active
again leaves the stop unconfirmed. These checks send only reads. Entry
and normal completion retain the 500 ms settling window and refuse a
busy pair immediately.

A failed exchange can leave ev3_dc's lock held. Discard that connection.
There is no automatic launch replay, second stop after a lost reply or
automatic reconnection. A new connection cannot identify a specific run
by this shared signature. Check the brick directly before another launch.

## Completion and diagnostics

[Back](https://github.com/mindboards/ev3sources/blob/78ebaf5b6f8fe31cc17aa5dce0f8e4916a4fc072/lms2012/lmssrc/ui/ui.lms#L164-L175)
can lead to the [same OK result as normal termination](https://github.com/mindboards/ev3sources/blob/78ebaf5b6f8fe31cc17aa5dce0f8e4916a4fc072/lms2012/lms2012/source/lms2012.c#L1555-L1597).
[VM globals are available only while active](https://github.com/mindboards/ev3sources/blob/78ebaf5b6f8fe31cc17aa5dce0f8e4916a4fc072/lms2012/lms2012/source/lms2012.c#L4355-L4379).
The monitor therefore needs evidence from the running lesson.

| Global byte | Meaning |
| --- | --- |
| 0 | Signature 73 identifies the layout. It is the same on every run. |
| 1 | Step 1–100 |
| 2 | Port 1–4 (A–D for motors), or 0 for success and faults without a specific port |
| 3 | [Result](outcomes.py), initially 0, published last after release |

At success the brick publishes 1 and waits 800 ms. Failures publish
a distinct code for missing motor, mismatched pair, lost motor, deadline,
missing touch, touch timeout, missing color, light timeout, no rotation,
loop limit reached, arithmetic error or invalid drive parameters.
The brick draws the corresponding text, plays a 262 Hz tone for 400 ms and waits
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

## Read-only inspector

[inspect_brick.py](inspect_brick.py) uses fresh type and mode queries,
signed motor speeds and cumulative counts. A separate packet reads the
first SI value, current mode name and unit on each sensor. Both packets
fit within the pinned library's short or signed-byte global offsets. Empty
ports, unknown IDs, busy modes and non-finite values have distinct displays.
The inspector uses [TYPE_KEEP and MODE_KEEP](https://github.com/mindboards/ev3sources/blob/78ebaf5b6f8fe31cc17aa5dce0f8e4916a4fc072/lms2012/lms2012/source/bytecodes.h#L1443-L1444)
with [INPUT_READSI](https://github.com/mindboards/ev3sources/blob/78ebaf5b6f8fe31cc17aa5dce0f8e4916a4fc072/lms2012/c_input/source/c_input.c#L4722-L4740).
The [wire tests](tests/test_inspect.py) check both packets independently.
Device names from the firmware table are provisional until verified on
the actual hardware. Monitoring reads two successive snapshots and offers
no motion control.

## Bench checks

[Recorded results](README.md#what-was-verified) distinguish device telemetry
from simulation. The public firmware source can differ from V1.09E.
Keep the wheels raised, use low speed, keep a means of cutting power close
and have an operator present. Stop if any result is unexpected.

The operator verified the empty-port warning and the curved-arrow Back
button from both the menu and PC. On both runs Back stopped motion and
skipped the high tone. On the PC, a stopped slot during the drive produced
unconfirmed completion. See the [raw log](https://github.com/aacchhee/ev3-rbf/pull/3#issuecomment-7997217564).

After an initial false success, [separate B and C unplug tests](https://github.com/aacchhee/ev3-rbf/pull/3#issuecomment-7998116901)
passed from the menu. Start with both motors connected and unplug one
at the brick while the wheels are turning. Verify that the other motor
stops, the lost port is correct and the high final tone is skipped.
The operator also [compared wheel resistance and tested physical Ctrl+C](https://github.com/aacchhee/ev3-rbf/pull/3#issuecomment-7998278497).
The repeated keyboard trial recorded two handler calls and one stop.

Follow-up checks outside this raised-wheel session include the following.

1. Assess stopping distance on a clear, level floor with and without a
   trailing beep. Zero reported speed cannot prove release or distance.
2. Compare the rotation threshold across speeds, loads and motor types.
   Only large B+C motors at 15% and 25% were used with the new image.
   The connected-motor no-rotation fallback and live loss diagnostics
   have offline coverage. Physical unplug tests used menu launches.
3. Verify physical EV3 and NXT 53793 touch with a beep only. Test held at
   startup, release, press, wrong device, unplugging and timeout. Check
   EV3 reflected light with bright and dark surfaces and a mode switch.

The available Education 45544-1 and Home 31313-1 sets and extra NXT sensors
also provide future test cases. NXT light 55969, ultrasonic 53792, both
bb0802 temperature probes, EV3 ultrasonic, gyro and infrared remain outside
this API. Check the two temperature probes together and swap ports when
adding support.
