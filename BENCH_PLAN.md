# EV3 bench checks

Use this plan after review, with someone beside the brick. **Start with
A–D unplugged. Run one command at a time.** These are proposed checks.
The [offline tests](tests/test_bench_plan.py) exercise the programs in a
simulator. Only a person at the brick can verify the physical results.

## Prepare once

Use Windows PowerShell at the repository root on the revision containing
[this plan's lessons](tests/bench_cases.py). Use the [Windows setup](README.md#transfer-from-windows)
if the virtual environment or Bluetooth pairing is missing. Close EV3
Classroom, disable iPhone/iPad mode and keep the brick at its menu.

```powershell
$py = '.\.venv\Scripts\python.exe'
git rev-parse --short HEAD
& $py -m unittest tests.test_bench_plan
& $py rehearse.py
$id = Read-Host 'Brick Info ID'
& $py inspect_brick.py $id
```

Expect passing tests, matched rehearsal outcomes, LEGO1's firmware and
battery, empty A–D and the sensors actually attached. Stop on a failed
command, wrong brick, low battery, unknown device or wrong port. **Repeat
`& $py inspect_brick.py $id` after every wiring change** with the brick idle.
Record the commit, firmware, battery, ports, sensor versions and mounting.
Keep the ID private.

### How to run each row

1. **Preview first.** Omit `--live $id` and `--drive` from the row's command.
   For example, `& $py -m tests.bench_cases --singleb` must show only B at
   15% for 0.6 s. Previewing replaces local `Lesson.rbf`. Stop if any
   port, direction, duration, target or extra action surprises you.
2. Run the displayed command once. A live launch replaces and starts
   `PyRBF/Lesson.rbf` on the brick. Keep personal files elsewhere. Expect
   `Lesson completed` on normal completion. Observe the screen and sounds.
3. For rows marked **log**, wait for the menu, then use
   `& $py readings.py --bluetooth $id`. Expect complete CSV with the named
   values and elapsed milliseconds. To keep a copy add `--out gyro-live.csv`
   with a **fresh filename per run**. Read before the next logging launch,
   which replaces `PyRBF/Samples.bin`. Stop on partial, missing or inconsistent
   data. Never use an older file as evidence for a cancelled run.
4. Repeat the same setup from **File Navigation → PyRBF → Lesson** before
   replacing the file. Recheck clearance before each launch. Fetch the menu
   log separately. Expect the same outcome and comparable readings in both
   modes. Stop on any unexplained difference. For the floor test, first do
   both launches raised and only one on the floor.

**Stop rule throughout.** If movement is unexpected, press the small
curved-arrow **Back** button at the upper left below the display immediately.
Keep a way to disconnect power within reach if motion continues. Bluetooth
loss does not stop the program. Keep clear until everything is still. On
any unexpected fault, missing indication or uncertain launch, do not retry
or advance until you know what happened.

## 1. Sensors only

Leave all four outputs unplugged. Use one sensor per indicated port.
For touch, run each row with the EV3 sensor and repeat with NXT 53793 on
input 1. Use EV3 sensors for color, gyro, ultrasound and IR. Swap the last
two on input 4 between runs. The NXT light and temperature sensors are
outside these checks.

| Command | Action and expected result | Stop if |
|---|---|---|
| `& $py lesson.py --buttons --live $id` | On 1, stay released for one run and pressed for another. Expect three 440 Hz tones released, three 880 Hz held. | Tones are reversed, mixed or missing. |
| `& $py lesson.py --touch --live $id` | Start held. After the low tone, release and press again within 5 s. The high tone follows the fresh press. Repeat held throughout for the expected `Touch timeout on 1` and fault tone. | Holding alone succeeds, the fresh press fails or the fault differs. |
| `& $py lesson.py --readings --live $id` **log** | On 3, move from a light to dark patch at constant height. Fetch 20 `light` readings with increasing timestamps. Reflection should fall. | Patches are indistinguishable, numbers leave 0–100 or rows are missing. |
| `& $py lesson.py --light --live $id` | Use patches confirmed above and below 35%. After the first tone, move from bright to dark within 5 s. Expect the high tone below 35%. | It succeeds on bright or times out over a confirmed dark patch. |
| `& $py -m tests.bench_cases --shade --live $id` **log** | Hold a known red brick under 3. Expect `Color ID` and `shade` equal to 5. | A stable red sample is misidentified. |
| `& $py -m tests.bench_cases --sonar --live $id` **log** | On 4, use a broad flat target at 300 then 600 mm, measured from the sensor. Run once per position. Expect `mm` near each ruler reading. Aim into open space for a separate no-echo attempt. 2550 indicates no echo. | Distance does not increase, a nearby target reads 2550 or the ruler comparison is implausible. Record no echo as unconfirmed if another surface reflects sound. |
| `& $py -m tests.bench_cases --infrared --live $id` **log** | With IR on 4, move the same target from near to farther away between runs. `proximity` should increase in relative units, 0–100. | It stays pinned, runs backward or faults. |

### Does reading gyro rate disturb heading?

This is the [open question from #14](https://github.com/aacchhee/ev3-rbf/pull/14#pullrequestreview-6505307721).
Keep heading and rate separate in navigation lessons until verified on
your sensor and firmware. Connect the EV3 gyro to 2, hold it still during
initialization and mark its starting position and a 45° left turn.

```powershell
& $py -m tests.bench_cases --gyro --live $id
```

- **Control run.** Leave the gyro still through both tones. Expect `Still`
  near zero and little drift. Fetch the log. Stop if it wanders, faults or
  the rate is appreciable while stationary.
- **Turn run.** Repeat the command. At 440 Hz, turn the gyro left by hand
  about 45° in its sensing plane. Finish before 660 Hz four seconds later.
  Keep it motionless through the end. Fetch the log, then repeat from the menu.
- **Interpret the six logged values.** `start` is the raw angle just
  before software zero. `before` and `control` are heading readings a
  second apart, both before the rate read. Expect about +45° on a left
  turn. `rate` should be near zero. `after` and `settled` are the headings
  immediately after returning to angle mode and one second later. The
  last screen compares `control`, `after` and `settled`.
- **Decision.** Use 5° as a suggested bench tolerance. It is a screening threshold for this experiment. If `before` and `control` disagree by more than this,
  the reference is unstable. If both later headings match `control` within
  that tolerance, no reset was observed. A jump toward `start` suggests a
  raw angle reset because heading is software zero minus raw angle. With
  `start` near zero, +45° becoming 0° is the clearest case. If `control`
  is already close to `start`, repeat with a different turn. Stop on a
  jump, transient, ambiguous result or fault. Post the complete rows and
  keep mixed-mode navigation on hold.

## 2. One motor at a time, wheels raised

Secure the chassis on a stable stand with wheels free, attachments removed,
Back and power accessible. Connect **only the specified motor**. Keep
hands, hair, leads and clothing clear. Only `hand` and `remap` ask you to
turn an unpowered shaft. For powered rows expect a warning tone, one
second of quiet, the listed action and a high completion tone except
during cancellation. After the menu returns, check zero speed with the
inspector. Compare gentle resistance with the unplugged baseline. Stop on
extra holding force, continuing motion or a turn in the wrong direction.

| Command | Action and expected result | Stop if |
|---|---|---|
| `& $py -m tests.bench_cases --hand --live $id` **log** | B only. After the first beep gently turn the unloaded motor shaft about a quarter turn within 4 s. Expect about 90 motor degrees in magnitude. Repeat in reverse for the opposite sign. | The shaft powers itself, binds, reads zero or gives inconsistent signs. Never force it. |
| `& $py -m tests.bench_cases --remap --live $id` **log** | Move that cable from B to D. Repeat the same hand turn. Expect the same sign and magnitude. Return the cable to B afterward. | The reading follows the wrong port or changes unexpectedly. |
| `& $py -m tests.bench_cases --singleb --live $id --drive` **log** | B alone runs at +15% for 0.6 s. Expect a positive `travel` in motor degrees and release at exit. Record the wheel's physical direction. | The count is zero or negative, or the wheel turns away from intended forward. |
| `& $py -m tests.bench_cases --cancel --live $id --drive` | B only. Press **Back** just as rotation starts. Expect an early stop before the 2 s limit and no high beep. Live may report unconfirmed completion. Check actual stop and idle status. | It continues, restarts or gives the final beep. |
| `& $py -m tests.bench_cases --home --live $id --drive` **log** | B only, unloaded. Use a loose touch switch on 1 well away from the wheel. Hold it before launch for no motion and `zero` near 0. Repeat released, then press and hold during the +10% approach, within 1.5 s. Expect prompt stop, confirmed contact and a new zero. | It moves when already pressed, ignores contact, hits the timeout or loses contact. Never try this against a mechanical stop. |
| `& $py -m tests.bench_cases --target --live $id --drive` **log** | B only. This run sets a fresh zero. Expect one +45° motor move at 15% and a reading within 3° of 45. | It reverses, overshoots, makes another move or faults. |
| `& $py -m tests.bench_cases --singlec --live $id --drive` **log** | Disconnect B, connect C. Expect only C at +15% for 0.6 s with positive `travel` and the same physical forward direction as B. | It disagrees with B or remains held. |

These are unloaded checks. A real homing mechanism needs a separate travel,
switch placement and clearance review before power is applied.

## 3. Paired motors and driving

Connect matched large motors on B and C. Keep A and D empty. These
cases use raw positive speeds on a standard B+C base. If either wheel
requires a different sign for forward, **do not put this program on the
floor**. Keep both wheels raised through the first three rows.

| Command | Action and expected result | Stop if |
|---|---|---|
| `& $py -m tests.bench_cases --pair --live $id --drive` | Independent B and C commands, both +15% for 0.6 s. Both should move forward and release. | One stalls, reverses or keeps running. |
| `& $py -m tests.bench_cases --straight --live $id --drive` | Synchronized B+C at +15% for 0.6 s. Check both launch modes on the stand. | Wheels disagree, bind, coast excessively or fail to release. |
| `& $py -m tests.bench_cases --bumper --live $id --drive` | Loose touch switch on 1, clear of wheels. Run separately with switch held from the start (no rotation), pressed during the drive (early stop), then untouched (1.5 s at +15%, `Target not reached`, low fault tone, no high beep). | Either wheel ignores the switch, the timeout reports success or the live and screen messages differ. |
| `& $py -m tests.bench_cases --straight --live $id --drive` | **Floor only after all raised checks pass.** Use clear, level floor away from edges. Preview `--straight` again. A preview leaves the bumper program on the brick, so launch once from the PC only. Expect short straight travel and release. Record distance, start delay, drift and coast. | It veers, reverses, approaches an obstacle or continues to drive past the short pulse. Use Back immediately. |

After the brick is still, unplug motors. Preview `& $py lesson.py`.
If it shows only the original two-note chime and wait, run
`& $py lesson.py --upload $id`. Expect `Verified` and no launch.
Stop if the preview includes movement or the transfer is uncertain.
Leave loaded tools, gyro steering and multi-step controllers for separate review.

## 4. Lessons from Brick Studio

These lessons use the larger compiler and have never run on an EV3. Paste each one in the Python
view, check the simulation, then use **Run on robot** with the wheels raised.

| Lesson | Action and expected result | Stop if |
| --- | --- | --- |
| **A loop that never ends.** `robot.start_drive(0, 15)`, then `while not robot.pressed(1):` with `robot.wait(0.01)` inside, and `robot.beep(523, 0.1)` after it. | Do not press the touch sensor. After about 10 s press **Back**. Both wheels stop at once, the menu returns and no tone plays. Run it again and press the sensor instead: one tone, then the wheels stop. | A wheel still turns after **Back** |
| **Back in a busy loop.** `robot.start_drive(0, 15)`, then `n = 0` and `while True:` with `n += 1` inside. | Press **Back** after 5 s. The loop has no pause, so this shows whether the menu still gets its turn. Same result. | **Back** needs more than about a second |
| **Print and functions.** `def double(n):` with `return 2 * n`, then `for i in range(15):` with `print("Line", double(i))`. | The screen scrolls and ends with `Line 28`. | Text is cut or the screen stays empty |

## Record on GitHub

Post one row per run on the follow-up PR. Attach the gyro and sensor CSVs
without identifying the brick by its Bluetooth ID. Mark anything you did
not observe as unknown.

| Commit / firmware / battery | Case / wiring | Live or menu | Display, tones, readings | Motion, release and timing | Pass, stop reason or unknown |
|---|---|---|---|---|---|
| | | | | | |
