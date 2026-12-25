# Sumo robot drawing inventory

## Original designs

Read each designer's entry and look at the original picture first. Open the
LXF to check parts behind the wheels, the position of the sensors and the
orientation of each motor. The numbers in backticks below identify individual
LXF `Part` references within that robot.

| Model and designer | Description | Picture | Original model |
|---|---|---|---|
| 4WD Sumo Bot · Sam Last | [EV3Lessons robot designs](https://ev3lessons.com/en/RobotDesigns.html) | [4WheelDriveSumoBot.png](https://ev3lessons.com/RobotDesigns/images/4WheelDriveSumoBot.png) | [4WheelDriveSumoBot.lxf](https://ev3lessons.com/RobotDesigns/instructions/4WheelDriveSumoBot.lxf) |
| Flipper SumoBot · David Luders | [EV3Lessons robot designs](https://ev3lessons.com/en/RobotDesigns.html) | [Flipper.png](https://ev3lessons.com/RobotDesigns/images/Flipper.png) | [Flipper.lxf](https://ev3lessons.com/RobotDesigns/instructions/Flipper.lxf) |

## 4WD Sumo Bot

[Whole model · 1440 × 1066](../../lessons/cad-sumo/four-wheel-sumo.png)

The original has 169 bricks and 171 part references. Each of its two motors
has a separately positioned housing and hub. The file has no numbered
assembly sequence. Use these checks on the finished model.

| Area | What to look for | Check against the source |
|---|---|---|
| Drive | Look behind the four large, knobbly tyres. A smaller gear links the front and rear gears on each side. | Each row has 40, 24 and 40 teeth. One row uses `99 141 10`, the other `154 157 167`. The centres are four studs apart, all at one height. The outer gears turn in the same direction. |
| Wheels | Compare both sides. Each side has a front wheel and a rear wheel. | Four separate rims `6 97 151 164` carry tyres `7 96 152 165`. The tyres hide much of the gear train in this view. |
| Body | Check the four white bent supports around the raised NXT brick. | Supports `57 65 71 84` flank brick `68`. Its orange button is at the end away from the front bar. |
| Sensors | Look for the two orange rings above the low white bar. Look underneath to find the light sensor. | Ultrasonic sensor `120` faces forward. NXT light sensor `129` faces the floor farther back. |

**Differences to keep in mind.** The classroom EV3 adaptation uses a colour
sensor and different mounting requirements. This drawing preserves the NXT
brick, motors and light sensor in Sam Last's model. The original has no
cables. The four-wheel drawing uses a slightly higher viewpoint than the
published picture so the top rails and motor housings can be seen together.

## Flipper SumoBot

The file has 114 bricks and 122 part references. The three motors each have a
separate drive hub. Five cable assemblies each contain two plug ends. The
handset is the only part in LXF step 1. Step 2 has 44 substeps. Its 121 part
references account for the whole robot, with each part introduced once.

Each row links a [guide caption](../../lessons/ev3lessons.yml) to its drawing.
The first view includes the remote. From the second view onwards, set the
remote aside and build up the robot in the recorded order. The counts include
all parts placed so far, including those hidden from the camera.

| Caption and drawing | Source milestone | Parts shown | What to build and check |
|---|---|---:|---|
| [1 · Whole model](../../lessons/cad-sumo/flipper-sumo.png) | Full model including step 1 | 122 | Find the separate infrared remote `121` beside the two black lifting arms. The robot has two tyres together on each side. |
| [2 · Motor frame](../../lessons/cad-sumo/flipper-sumo-2.png) | Step 2, substeps 1–7 | 27 | Connect the two large motors with rectangular frames `21 13`. One frame lies flat and the other stands across the front. The medium motor `65 66` sits between the drive units with its red output facing through the upright frame. |
| [3 · Brick and first wheels](../../lessons/cad-sumo/flipper-sumo-3.png) | 8–22 | 67 | Brace the frame and mount EV3 brick `3` at 17. The numbered inputs face the front. Put colour sensor `105` low beside the frame at 20 with its cable socket up. Fit rims and tyres `42 43 44 45` side by side at 21–22. The opposite drive hub remains exposed. |
| [4 · Front lever](../../lessons/cad-sumo/flipper-sumo-4.png) | 23–30 | 85 | Support the axle. Fit the small 12-tooth bevel gear `71` at 25 and the 20-tooth gear `79` at 29. The gears meet at a right angle. Check that the two black bent arms `81 82` point forward and their tips are joined by axle `83`. |
| [5 · Second wheel pair](../../lessons/cad-sumo/flipper-sumo-5.png) | 31–35 | 94 | Add the front beam and pins. Turn the robot to the opposite side and fit the second pair `35 36 37 38` at 34–35. Both pairs share the same axle line. |
| [6 · Sensors and front mounts](../../lessons/cad-sumo/flipper-sumo-6.png) | 36–44 | 121 | Add the rear brace and the small rear wheels `74 75`, then the plugs. At 42, mount infrared sensor `94` above the EV3, looking over the arms. At 43–44 add the two red mounts with upright axles `115 110`. No extra sensor sits on these mounts in the file. |

**Differences to keep in mind.** The original picture shows short cable stubs.
The LXF gives the plug positions but leaves the wire paths unspecified. The
redraw uses the LDraw plug ends and adds no wire runs. The original plugs
occupy inputs **2 and 4**. The paired plug references are `4 5` for infrared
and `10 11` for colour. The [classroom wiring](../../../../EV3LESSONS.md)
uses **3 for colour and 4 for infrared**. Choose the wiring for the program
you are using. The side view changes at caption 5 to expose the second wheel
pair. The last picture returns to the front.

## Reproduce the drawings offline

Save the two original models above as `build/ev3lessons-four-wheel-sumo.lxf`
and `build/ev3lessons-flipper-sumo.lxf`. Use the [shared CAD inputs](../README.md)
`build/ldraw-library.zip` and `build/ldraw.xml`. From the repository root, with
Python 3.11 or newer and Node.js 22.15 or newer, run

```sh
python studio/guides/cad/sumo/render.py
```

[render.py](render.py) checks the pinned files and the reference counts. It
collects the LDraw geometry and the exact nested substeps in the ignored
`build/sumo-*` files. [draw.cjs](draw.cjs) transforms each LXF part separately
and renders the seven PNGs using the [shared renderer](../renderer.cjs).
The long edge of each drawing is 1440 pixels. We use orthographic views,
light casings, tinted display windows and simplified colours. The original
material colours, logos, reflections and shadows can differ. These are visual
checks of the digital models. No physical build or hardware test was made.

## Credits

The drawings and notes adapt the models by Sam Last and David Luders,
© 2020 EV3Lessons.com, under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
Keep the designers' names, original links, changes and licence with shared
copies. See the [source credits](../../lessons/ev3lessons/CREDITS.md) and
[LDraw library licences](https://www.ldraw.org/article/227.html).
The complete list of part files by contributor is generated in
`build/sumo-cad-credits.json`. These seven images use LDraw parts by
Adriano Aicardi, Alex Taylor, Chris Dee, Donald Sutter, Franklin W. Cain,
Gerald Lasser, Guy Vivan, Ishino Keiichiro, J.C. Tchang, James Jessiman,
Jeff Boen, Jens Brühl, Jeroen Ottens, Kevin Clague, Lance Hopenwasser,
Magnus Forsberg, Marc Klein, Mark Kennedy, Massimo Maso, Max Martin Richter,
Max Murtazin, Michael Heidemann, Niels Karsdorp, Orion Pobursky,
Owen Burgoyne, Paul Easter, Philippe Hurbain, Remco Braak, Ross Crawford,
Santeri Piippo, Steffen, Steve Bliss, Tim Gould, Tore Eriksson,
Willy Tschager and PTadmin.
