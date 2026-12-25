# Checking the NXT drawings

## Start with the designer’s model

Read the description, open the original picture and rotate the LXF model to check the hidden side. Use the table before comparing the drawings below.

| Model and designer | Original material from EV3Lessons |
| --- | --- |
| NXT Camp Bot · Sam Last | [Description](https://ev3lessons.com/en/RobotDesigns.html#panel13) · [Picture](https://ev3lessons.com/RobotDesigns/images/campbotNXT.jpg) · [LXF](https://ev3lessons.com/RobotDesigns/instructions/campbotNXT.lxf) |
| NXTBot · Tim, Team Cassapeia | [Description](https://ev3lessons.com/en/RobotDesigns.html#panel11) · [Picture](https://ev3lessons.com/RobotDesigns/images/NXTBot.png) · [LXF](https://ev3lessons.com/RobotDesigns/instructions/NXTBot.lxf) |
| Cyberbot · Sanjay Seshan and Arvind Seshan | [Description](https://ev3lessons.com/en/RobotDesigns.html#panel9) · [Picture](https://ev3lessons.com/RobotDesigns/images/cyberbot.png) · [LXF](https://ev3lessons.com/RobotDesigns/instructions/cyberbot.lxf) |

All three LXF files have empty `BuildingInstructions` sections. The numbered checks below describe how to inspect each completed NXT model. They are our interpretation. The [four-language captions](../ev3lessons.yml) also discuss EV3 substitutions. The drawings preserve the NXT hardware in the source files. No physical build or wiring test was performed.

Numbers in backticks identify individual LXF `Part refID` values. A single LXF brick may contain multiple parts, such as a motor housing and its moving hub.

## NXT Camp Bot

[Original view](../ev3lessons/nxt-camp-bot/1.webp) · [New drawing](nxt-camp-bot.png) · 52 bricks, 54 parts

1. Face the two motor sockets toward you. Check that the pair of motor bodies and orange hubs (`0–1` and `9–10`) sit on opposite sides of the open frames (`7` and `16`).
2. Follow each axle from the hub out through its bush and wheel. Both tyres sit outside the motor bodies. Check the two bent side braces (`18` and `48`) against the sides of the NXT brick (`24`).
3. Find the pale 11-hole beam (`27`) below the motor sockets. The two short vertical beams (`25–26`) sit between the sockets. At each end of the crossbeam, look for a yellow half bush, black round brick and red sliding foot (`35–37` and `42–44`).

**Source discrepancy.** The LXF places the two red feet 2 LDraw units apart in height, one tenth of the spacing between adjacent Technic holes. The drawing preserves this small difference. On a physical build, check that both feet touch a flat surface without rocking. The source includes no cables.

## NXTBot

[Original view](../ev3lessons/nxtbot/1.webp) · [New drawing](nxtbot.png) · 125 bricks, 134 parts

1. Follow the low perimeter frame around both drive tyres (`32` and `36`). Check the four bent corners and the two long rails that pass outside the tyres. Look underneath for the small support wheel (`126`).
2. Trace the vertical supports up to the NXT brick (`40`). The orange touch buttons (`88` and `133`) face opposite ends of the frame. The colour sensor (`113`) points down alongside the switch at the drive-wheel end.
3. Inspect the five cable assemblies in the model. The two motors, two switches and colour sensor each have a plug. The other five plugs fit into the NXT brick. Verify the port choices separately before adapting the robot.

**Drawing difference.** The published picture shows long black cable stubs. The LXF records ten plug positions. The LDraw plug has a shorter tail, so the redraw shows short ends and leaves the paths between them unspecified.

## Cyberbot

[Original view](../ev3lessons/cyberbot/1.webp) · [New drawing](cyberbot.png) · [Separate colour sensor assembly](cyberbot-color-module.png) · 109 bricks, 113 parts

1. Start at the tall handle above the NXT brick. Follow its uprights (`94` and `98`) down to the side supports. Locate the two treaded driving wheels (`16` and `32`) and the narrow support wheel at the other end (`47`).
2. At the front, find the orange touch button (`79`) and the two round openings of the ultrasonic sensor (`80`). Both face forward. The third motor (`90–91`) stands upright above them with the orange hub at the top.
3. Inspect the loose module separately. Two blue pins (`109–110`) join the colour sensor (`108`) to a pair of dark grey angled beams (`111–112`). The lens faces down.

**Source discrepancy.** The picture shows the robot alone. The LXF contains two separate `RigidSystem` groups. The first contains the robot’s 108 parts. The second contains the five parts of the loose module. The two drawings preserve this separation. The model gives no attachment point for that module or cable routing.

## Reproduce the drawings

Use Python 3.11 or newer and Node.js 22.15 or newer. Save the three LXF downloads linked above in the repository's ignored `build/` folder as `ev3lessons-nxt-camp-bot.lxf`, `ev3lessons-nxtbot.lxf` and `ev3lessons-cyberbot.lxf`. Add the [official LDraw library](https://library.ldraw.org/library/updates/complete.zip) as `ldraw-library.zip` and Sylvain Sauvage’s [LDD mapping](http://slswww.free.fr/ldraw.xml) as `ldraw.xml`. Run these commands from the repository root.

```sh
python studio/guides/cad/nxt/prepare.py
node studio/guides/cad/nxt/render.cjs
```

The [converter](../../cad/nxt/prepare.py) verifies input hashes, counts and assignment of every bone to a single assembly. It uses the [shared LDraw loader](../../cad/prepare.py) and keeps extracted geometry and contributor records under `build/nxt-*`. The [drawing script](../../cad/nxt/render.cjs) converts the LXF positions at 25 LDraw units per source unit. It uses a separate camera for each model and the [shared renderer](../../cad/renderer.cjs). Each robot has a 1440 px long edge. The separate module has a 900 px long edge. Transparent surfaces are drawn opaque, with the display cover tinted to match the LCD.

## Credits

The designs above are credited to their contributors at © 2020 EV3Lessons.com. The new views and written checks are adaptations under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). See the [project's source credits](../ev3lessons/CREDITS.md). The [LDraw library licences](https://www.ldraw.org/article/227.html) apply to the underlying part geometry. Only rendered images are included here.

The LDraw contributors for these models are Alex Taylor [anathema], Chris Dee [cwdee], Donald Sutter [technog], Evert-Jan Boer [ejboer], Franklin W. Cain [fwcain], Gerald Lasser [GeraldLasser], Guy Vivan [guyvivan], J.C. Tchang [tchang], James Jessiman, Joerg Sommerer [Brickaneer], Jonathan P. Brown, Kevin Clague [kclague], Magnus Forsberg [MagFors], Marc Klein [marckl], Mark Kennedy [mkennedy], Massimo Maso [Sirio], Max Martin Richter [MMR1988], Max Murtazin [SwampKryakwa], Michael Heidemann [mikeheide], Niels Karsdorp [nielsk], Orion Pobursky [OrionP], Owen Burgoyne [C3POwen], Paul Easter [pneaster], Philippe Hurbain [Philo], Ross Crawford [rosco], Santeri Piippo [arezey], Steffen [Steffen], Steve Bliss [sbliss], Tim Gould [timgould], Tore Eriksson [Tore_Eriksson], Willy Tschager [Holly-Wood] and [PTadmin].
