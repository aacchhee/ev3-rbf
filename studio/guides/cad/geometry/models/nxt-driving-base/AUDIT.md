# NXT Driving Base · assembly notes

Begin with Muhannad Al-Khodari's [original roboticarena.net guide](https://ev3lessons.com/RobotDesigns/instructions/NXTBase.pdf). Check the [parts list](../../../../lessons/ev3lessons/nxt-driving-base/25.webp) and [finished front view](../../../../lessons/ev3lessons/nxt-driving-base/24.webp).

* Build the [first motor side](../../../../lessons/ev3lessons/nxt-driving-base/7.webp). The [first motor close-up](../../../../lessons/ev3lessons/nxt-driving-base/1.webp) shows an 8L drive axle and a 4L axle above it. Lock the short axle with two yellow half bushes. The [transverse shaft](../../../../lessons/ev3lessons/nxt-driving-base/8.webp) fits [behind the blue pins](../../../../lessons/ev3lessons/nxt-driving-base/9.webp) in the rearmost holes of the uprights. Join the second side as a mirror image. The drawing shows both units in their final positions before the rear tie is added.
* The [rear beam joins the motor tails](../../../../lessons/ev3lessons/nxt-driving-base/18.webp). Check the [drive wheel locks](../../../../lessons/ev3lessons/nxt-driving-base/19.webp) and which way the [controller faces](../../../../lessons/ev3lessons/nxt-driving-base/20.webp). Use the [small pulley brackets](../../../../lessons/ev3lessons/nxt-driving-base/21.webp) as free rollers.
* The NXT motors, three-hole outer bearings and wheel assemblies share placement functions with NXT Rov3r. The longer fork beams, double-bent uprights, through shaft, wheel levers and rear supports belong to this design. The [build guide](BUILD.md) starts from loose parts.

The [model](model.ldr) uses 73 placements. The generator checks all 23 represented part families against page 25, plus the upper motor hole order and the separate bridge. Each motor shortcut includes its orange hub. Four cable ends on the parts page are omitted. The original pictures do not resolve every insertion depth, the axle stops or the small wheel locks. Verify those and the rear roller clearance against the original before use. This is a static reference without a physical fit test.

Run `python -B assemble.py` here to rebuild the complete model with [shared placement helpers](../assembly.py). +Y is down and +Z points towards the forks.

Original design by Muhannad Al-Khodari, roboticarena.net, © 2020 EV3Lessons.com. Brick Studio reconstructed the placements, drawings and stage captions under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Parts from [LDraw.org](https://library.ldraw.org/).
