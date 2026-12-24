# From a sensor reading to a CSV file

The PC compiles the lesson. The EV3 reads the sensors, computes the values
and records them on the brick. The same program can start from the menu
without a PC connection. Reconnect afterwards to retrieve the last log.

**Status** — verified in simulation only. The line follower is an offline
example pending review and bench testing. The default lesson remains a chime.

## 1. Try it without a brick

From the project folder, use Python in the project environment.

```powershell
$py = ".\.venv\Scripts\python.exe"
& $py readings.py --demo readings --samples 60 40 20
& $py readings.py --demo line --samples 20 40 80 --out simulated-line.csv
```

The first command shows a sensor-only run. The second saves a CSV in the
current folder. Each example runs its compiled bytecode with simulated
readings. The final supplied value repeats until the end. No Bluetooth,
USB, motor or real sensor is involved. The first three rows of the second
example should look like this.

```csv
elapsed_ms,light,error,steering
0,20,-20,-40
160,40,0,0
320,80,40,60
```

The simulated clock advances in 20 ms polls, so a requested 150 ms drive
appears to take 160 ms. Physical timing, motor response, line tracking and
sensor calibration remain unverified.

## 2. Choose what to read

The [full reading table](examples/README.md#start-with-an-observation)
includes raw RGB, color ID, gyro, EV3 ultrasonic, infrared and brick
buttons. Try `python -m examples instruments --csv instruments.csv`
for a simulated gyro and two color sensors.

| Inside a decorated lesson | Reading |
|---|---|
| `light = robot.reflection(3)` | EV3 color sensor on input 3, reflected light from 0 to 100 percent |
| `hit = robot.pressed(1)` | EV3 or NXT touch sensor on input 1, 1 pressed or 0 released |
| `robot.log(light, hit)` | One timestamp and the two saved values, with those column names |

Use the actual input numbers 1–4. Read a sensor once into a variable when
both the calculation and the log should use the same reading. Calling
the sensor a second time requests a fresh sample. Missing devices and
readings that fail to settle stop the lesson. The NXT light sensor uses a
different interface and cannot replace the EV3 color sensor in this example.

The built-in [readings lesson](lesson.py) samples only the color sensor.
For a custom two-sensor lesson, put the following in `lesson.py` in place
of the decorated default function. Keep the original file if using the
built-in examples below.

```python
@brick_lesson
def lesson(robot):
    for _ in range(20):
        light = robot.reflection(3)
        hit = robot.pressed(1)
        robot.log(light, hit)
        robot.wait(0.1)
```

Each log call stores one to six named integer variables. Use distinct
ASCII names of up to 32 characters and the same columns in the same order
throughout the lesson. The first column, `elapsed_ms`, is reserved.
The compiler permits 100 rows across all repetitions and branches.
The existing 100-action limit also applies to expanded fixed repeats.

## 3. Proportional line following

The [line lesson](lesson.py) uses the same reading for the control decision
and the log. This version assumes a dark line on the left of the sensor
and bright ground on its right.

```python
@brick_lesson
def line(robot):
    target = 40
    gain = 2
    speed = 20
    for _ in range(16):
        light = robot.reflection(3)
        error = light - target
        steering = max(-60, min(60, gain * error))
        robot.log(light, error, steering)
        robot.drive(0.15, speed=speed, turn=steering)
```

A reading of 40 gives straight motion. Brighter readings turn left.
Darker readings turn right. Steering is capped at ±60. For the other
edge, reverse the sign of the error. The target and gain are illustrative.
The 16 timed commands request at most 2.4 seconds of motion. Each command
finishes before the next read. This can produce a stop-start path.
There is no continuous speed controller or automatic line-loss detection.
A logged steering value records the **request**. The row alone cannot
confirm that the wheels moved.

Use `& $py lesson.py --line` to preview the steps and build a local
`Lesson.rbf` only. It contains motor commands. Keep it off the brick
until review and supervised hardware testing. Running `& $py lesson.py`
restores the local chime if the default function is unchanged.

## 4. Future sensor-only bench check and transfer

Use the [Windows setup](README.md#transfer-from-windows), close EV3 Classroom,
and attach the EV3 color sensor to input 3. Keep the brick ID private.

1. In PowerShell, set the two variables and watch the connected sensors.
   Move a bright and a dark surface under the sensor. The inspector keeps
   the current mode, so the first display may show a color name. Stop it
   with Ctrl+C before starting a lesson.

   ```powershell
   $py = ".\.venv\Scripts\python.exe"
   $id = Read-Host "EV3 brick ID"
   & $py inspect_brick.py $id --watch
   ```

2. Check the sensor-only preview with `& $py lesson.py --readings`.
   To store the same program for an independent run, use the following
   command. It replaces `PyRBF/Lesson.rbf`. Start **File Navigation →
   PyRBF → Lesson** on the EV3 and move between the two surfaces.

   ```powershell
   & $py lesson.py --readings --upload $id
   ```

   For a PC-triggered run instead, use `& $py lesson.py --readings --live $id`.
   **Each start replaces the previous log**. Fetch it before another run.
   The lesson requests reflected-light mode and records 20 readings about
   100 ms apart, plus sensor setup and VM overhead.

3. After the lesson finishes, reconnect if necessary. Retrieve the data
   without starting another lesson or changing the brick copy.

   ```powershell
   & $py readings.py --bluetooth $id --out light.csv
   Import-Csv .\light.csv | Format-Table
   ```

   Use `--usb` in place of `--bluetooth $id` with a working USB backend.
   Omit `--out` for CSV on standard output. Existing PC files are preserved.
   Choose a fresh filename each time. To restore the original chime on the
   brick, follow the [bench guide](BENCH.md#3-compare-live-and-menu-launches).

### What the result means

| Exit code | Meaning |
|---|---|
| 0 | Complete log, including a valid run that reached no log calls. |
| 1 | No usable export. Check for a busy brick, missing file, interrupted transfer, incomplete run or existing PC file. |
| 2 | The lesson reported a fault. The CLI exported the available rows and warned on standard error. Mark the CSV as partial. |

Logging reserves a single file at startup. Rows stay in RAM until motor
release. Back, power loss or an interrupted write can leave an incomplete
file, which the reader rejects. A non-logging lesson leaves the previous
log in place. The file carries elapsed time from the logged run, with no
wall-clock timestamp. Fetch immediately after the intended run.
