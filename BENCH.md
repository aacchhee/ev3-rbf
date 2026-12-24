# First sensor checks

Start with sound only. The three built-in lessons use the EV3 display and
speaker. None issues motor commands. The earlier `TouchTurn` demo **does**
move a motor and is outside these checks.

## 1. Rehearse without a brick

```sh
python rehearse.py
python rehearse.py buttons --samples 0 100 0
python rehearse.py touch --nxt --samples 100 0 100
python rehearse.py light --samples 70 35 34
```

Each number is a percentage for one sensor read. The last number repeats
until the lesson ends. For example, `light --samples 35` times out and
`light --samples 35 34` succeeds. With no arguments, the tool compares
15 scripted cases against expected pitches, note durations, total simulated
wait time and outcomes, including faults. Durations follow the pitches in
order. The wait total includes pauses, sensor polling and the final success
or fault delay. Note durations are separate. A mismatch exits nonzero and
shows both results. A custom run only displays the simulated result.

The busy `buttons` case discards the first reading and retries after 100 ms.
It plays the same three notes as the ready case, with 2400 ms of waits
instead of 2300 ms.

[The offline trace](vm_trace.py) follows instructions in the actual compiled
file in memory. The digest identifies the bytes to compare with the build.
This simulation does not measure sensor calibration, physical timing,
Bluetooth behavior or screen and speaker output.

## 2. Prepare the brick when available

Use [the Windows setup](README.md#transfer-from-windows). Set `$id` locally.
Keep EV3 Classroom disconnected. Before testing, check that the intended
sensor appears on the right input.

```powershell
.\.venv\Scripts\python.exe inspect_brick.py $id --watch
```

Move the button or change the surface. Note the reported type, mode and
value. The inspector preserves the current mode, so a color sensor may
initially display a color name. Stop watching with Ctrl+C before launching
a lesson. The light lesson requests reflected-light mode.

## 3. Compare live and menu launches

```powershell
.\.venv\Scripts\python.exe lesson.py --buttons --live $id
```

After the PC reports completion, repeat from **File Navigation → PyRBF →
Lesson**. For the other rows substitute `--touch` or `--light`. To store a
lesson without starting it use `--upload $id` in place of `--live $id`.
Each transfer uses the same replaceable `PyRBF/Lesson.rbf`. Keep other
work under a different name.

| Lesson | Hardware | Try | Expected result |
| --- | --- | --- | --- |
| `--buttons` | EV3 touch on 1, then NXT touch 53793 on 1 | Keep released for one run and held for another | Three 440 Hz notes when released, three 880 Hz notes when held |
| `--touch` | Each touch sensor on 1 | Start held, release, then press again within five seconds | 440 Hz, then 880 Hz only after the new press |
| `--touch` | Either touch sensor on 1 | Stay held or released throughout | 440 Hz, then a low 262 Hz tone and “Touch timeout on 1” |
| `--touch` | Port 1 empty | Run once | 440 Hz, then 262 Hz and “No touch on port 1” |
| `--light` | EV3 color on 3 | Start bright, then move over a dark surface | 440 Hz, then 880 Hz when the value falls below 35% |
| `--light` | EV3 color on 3 | Keep readings at or above 35% | 440 Hz, then 262 Hz and “Light timeout on 3” |

A fault should give the same message on the brick and in live output.
The NXT light sensor 55969 uses a different interface and is outside the
light lesson. Keep the two temperature probes and other unimplemented
sensors to inspection only.

Restore the default two-note lesson after testing if `lesson()` is still
the original chime. Check the preview before uploading any edited copy.

```powershell
.\.venv\Scripts\python.exe lesson.py --upload $id
```

## Record actual results on the PR

Copy one row for each observation. Do not include the Bluetooth ID.
Keep simulated outcomes separate from physical observations.

| Commit / lesson digest | Firmware | Sensor and port | Live result | Menu result | Notes |
| --- | --- | --- | --- | --- | --- |
| | | | | | |
