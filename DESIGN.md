# Python API prototype for stock EV3

The first goal is a short robotics lesson someone can read aloud and try
without knowing about Bluetooth packets, VM slots or motor masks. The second
is to preserve the lesson when the robot leaves the computer.

## Public contract

```python
from robot import Robot

robot = Robot(motors="BC")
robot.beep()
robot.wait_for_touch(port=1, timeout=5)
robot.drive(seconds=2, speed=25)
robot.wait(0.5)
robot.beep(880)

# Pick one destination. Saving is always offline.
robot.save("Start.rbf")
# robot.run_live(brick, allow_motion=True)  # caller supplies an open ev3_dc.EV3
```

| Call | Meaning |
| --- | --- |
| `Robot(motors="BC")` | Two distinct output letters A–D. The physical build determines forward direction. |
| `beep(hz=440, seconds=0.15, volume=20)` | Play a tone to completion. Frequency 250–10,000 Hz, volume 0–100. |
| `wait(seconds)` | Delay on the brick. |
| `drive(seconds=2, speed=25)` | Time is required. A signed integer speed of 1–100% selects direction. Run the two motors together with zero steering and request braking. |
| `wait_for_touch(port=1, timeout=5)` | Poll every 100 ms until a released sample is followed by a pressed one. Ports 1–4. Timeout 0.2–10 s, rounded up to a poll interval. |
| `compile()`, `save(path)` | Return bytes or write an RBF file locally. |
| `run_live(brick, allow_motion=False)` | Block while the host sends each action once. Require explicit consent for any motor action. |

Times use seconds rounded to milliseconds. The prototype accepts 0.001–10 s
per timed action except for the touch minimum. These are API choices. The
CLI uses a 15 s Bluetooth socket timeout. Callers providing their own connection
control its timeout. The touch timeout counts samples and excludes VM overhead.

## Where decisions happen

1. Calls record a list of immutable action values. No connection is opened.
   Python variables, functions and `for` loops build this list immediately.
   A sensor wait runs later on the EV3. The API has no Python boolean sensor
   value to use in `if`, or general-purpose compiler for arbitrary Python.
2. Both targets take a snapshot and use [one emitter](robot.py). Stored mode
   resolves branches across the whole sequence. [Program](rbf.py) adds a
   single VMTHREAD header and OBJECT_END. Existing Chime and Drive2s retain
   their original bytes. TouchTurn remains a separate low-level example.
3. Live mode prepares a small VM snippet per action before sending any of
   them. Each snippet gets fresh locals. The firmware appends OBJECT_END.
   The PC sends the next action only after an explicit success reply. No
   program file is written. This is different from starting an uploaded file
   with [run_demo.py](run_demo.py).

The targets aim for the same ordered actions and device checks. They differ
in transport latency, when subsequent actions become independent of the PC,
and the extra idle checks performed by the live runner. Sensor sampling and
wall-clock results can therefore differ. A single packet for a whole lesson
would remove the round trips but also commit all subsequent movement to the
brick before the host got any feedback.

## Failure and motion

* Missing or incompatible hardware and touch timeout jump to a low tone and
  skip the rest of the sequence. Live reply byte 0 reports this failure,
  1 means completion and 2 indicates a busy user program or motor. The stored
  program ends normally even after the error tone.
* Live drives also check the selected motor busy bits and speeds. These
  checks do not reserve the motors. A second controller can still interfere,
  and residual speed can block a closely spaced second drive. Use one
  controller. A timed command limits the requested motion, not travel distance.
* No automatic retries. An exception or malformed reply ends host sequencing.
  A lost reply leaves the last action's outcome uncertain. Disconnecting is
  not an emergency stop. A stalled VM or a missing reply can outlast the
  requested action duration. The prototype has no independent watchdog.

## Hardware scope and next decision

The host is always a stock EV3. Its [firmware type table](https://github.com/mindboards/ev3sources/blob/master/lms2012/lms2012/Linux_AM1808/sys/settings/typedata.rcf)
defines NXT touch as type 1 and EV3 touch as 16. Mode 0 normalizes opposite
raw polarities to 0–100. A value of at least 50 means pressed. Invalid
negative samples do not count as a release. Very short presses can be missed.
Only simulated traces cover these sensor paths. A physical check must include
startup while held, release, press, wrong device, unplugging and timeout
for each type. Start with a sound as the response.

Before adding color, distance, gyro, third-party devices or multiple bricks,
decide how a device declares its type IDs, modes, units, invalid samples,
settling time and support on each target. An NXT peripheral on an EV3 and
programming an NXT brick are different tasks. Only the former is in scope.

## Evidence

* [Hardware notes](README.md#what-was-verified) separate hardware runs from simulations.
* [Communication kit, page 4](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt09ac3101d9df2051/5f88037a69efd81ab4debf2e/lego-mindstorms-ev3-communication-developer-kit.pdf#page=4)
  and [firmware direct command handling](https://github.com/mindboards/ev3sources/blob/master/lms2012/c_com/source/c_com.c)
  describe the direct slot and reply memory. Source snapshots can differ
  from V1.09E.
* [Parity tests](tests/test_robot.py) run the two encodings through the same
  small instruction interpreter. They can miss shared errors. EV3Basic's
  assembler independently checked the four programs with reference assembly.
