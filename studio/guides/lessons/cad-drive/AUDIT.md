# EV3 drive models · drawing audit

## Compare the originals first

Open each designer's description and illustration before consulting the new drawings. Use the linked LXF to inspect the hidden side. Match the front of the robot, wheel centres, sensor locations and brick orientation. The numbers below refer to LXF **Part refIDs**. Each moving motor hub has its own reference.

| Original design | Original illustration | Original model |
|---|---|---|
| [Endeavour · Sanjay and Arvind Seshan](https://ev3lessons.com/en/RobotDesigns.html#panel5) | [Picture](https://ev3lessons.com/RobotDesigns/images/Endeavour.png) · [local copy](../ev3lessons/endeavour/1.webp) | [Endeavour.lxf](https://ev3lessons.com/RobotDesigns/instructions/Endeavour.lxf) |
| [Compact Bot · Brian Wheeler, Hoosier Girlz](https://ev3lessons.com/en/RobotDesigns.html#panel8) | [Picture](https://ev3lessons.com/RobotDesigns/images/compact-bot.png) · [local copy](../ev3lessons/compact-bot/1.webp) | [Ball-caster variant](https://ev3lessons.com/RobotDesigns/instructions/compact-bot_ball-caster.lxf) |
| [Triple Torque Battlebot · David Luders](https://ev3lessons.com/en/RobotDesigns.html#panel15) | [Picture](https://ev3lessons.com/RobotDesigns/images/TripleTorqueBattlebot.png) · [local copy](../ev3lessons/triple-torque/1.webp) | [TripleTorqueBattlebot.lxf](https://ev3lessons.com/RobotDesigns/instructions/TripleTorqueBattlebot.lxf) |
| [DroidBot 2.0 · Sanjay and Arvind Seshan](https://ev3lessons.com/en/RobotDesigns.html) | [XCode Monks instructions, page 138](https://ev3lessons.com/RobotDesigns/instructions/droidbot2instructions.pdf#page=138) · [local copy](../ev3lessons/droidbot-2/138.webp) | [droidbot2.lxf](https://ev3lessons.com/RobotDesigns/instructions/droidbot2.lxf) |

## Compare the redraws

The [source image measurements](../ev3lessons/quality.csv) estimate the rectangle containing the robot. The [four-language captions](../ev3lessons.yml) for the first two models describe assembly checks. Their files record only the finished build.

### [Endeavour](endeavour.png)

The robot occupies about 485 × 479 pixels in the source. The new view measures 1440 × 1437 and uses all 88 component references from 84 assemblies and individual pieces.

1. Place the large motors under the brick. Check hubs `17` and `27` against wheel rims `21` and `31`. The caster socket `38` sits at the rear.
2. Face the row marked D, C, B, A toward the sensors. The touch button projects to the viewer's left of the ultrasonic pair. The colour sensor `53` sits underneath.
3. Compare the outer modules. Gyro `75` appears on the left of the picture. The medium motor casing `50` is on the right, above the near tyre.

The source leaves the wiring unspecified. The model includes the caster socket only. No metal ball or cable geometry was added.

### [Compact Bot](compact-bot.png)

The source content measures about 966 × 824 pixels. The new view measures 1440 × 1171 and includes all 108 references from 101 assemblies and individual pieces.

1. Line up the drive hubs `4` and `45`. The third hub `53` projects beyond the front crossbar `59`, to the left in the drawing.
2. Compare the angled side braces and high-mounted gyro `35`. Check the straight bumper and the rear caster socket `107` from underneath in the LXF.
3. Preserve clearance between the tyres and the side beams. Check the extra large motor against the parts available in your kit.

The LXF records a socket without its metal ball. The original picture shows projecting cable stubs. The redraw shows the eight plug ends at the recorded locations. No cable runs were inferred.

### Triple Torque Battlebot

The source content measures about 1069 × 860 pixels. The [finished view](triple-torque.png) measures 1440 × 1137 and includes all 132 references from 123 assemblies and individual pieces. The LXF contains 35 top-level steps. Each view below includes all components up to and including the indicated step. Camera direction changes to expose the new parts.

| LXF steps | Cumulative references | Comparison |
|---|---:|---|
| [1–5](triple-torque-5.png) | 13 | Pin colour sensor `105` to its bracket and join the two rail beams to the first drive motor. The lens faces down. |
| [6–11](triple-torque-11.png) | 22 | Look from the inner side. Align 12-tooth pinion `49` with 36-tooth gear `111`. The wheel sits behind the larger gear. |
| [12–18](triple-torque-18.png) | 50 | Bridge the two drive motors with frame `54`. Check the second colour sensor and the exposed wheel axle. Leave the middle space open. |
| [19](triple-torque-19.png) | 76 | Install the centre motor and the two parallel lifting arms. This view includes all ten nested steps. Check the tilted hub `63` against the arm angle. |
| [20–28](triple-torque-28.png) | 103 | Add the braces, second pinion `43` and second wheel. The four red pins above the rear crossbar remain visible. |
| [29–35](triple-torque.png) | 132 | Mount ultrasonic sensor `39` above the arms. Seat the brick with its numbered sockets facing forward. The two floor sensors remain outside the arms. |

The website description uses contrasting gear colours to explain the ratio. The LXF uses black for both gears. The original picture leaves the upper sockets open. The LXF includes twelve plug ends. The drawing places those plugs without assuming a cable path.

### [DroidBot 2.0](droidbot-2.png)

Compare the [original photographs](../ev3lessons/photos-base.md) with this front three-quarter view. The drawing measures 1440 × 1241 and includes all 217 component references from 213 assemblies and individual pieces plus one photographed caster pin. The model records only the finished robot.

1. Face the numbered sockets forward. Compare the space between the two drive wheels and the white outer rails on pages 132 and 138.
2. Find the downward-facing colour sensors `126` and `202` behind the front bar. The ultrasonic sensor `20` faces forward between them. Check the green marker and its red pin on page 135.
3. The file includes gyro `36` in the position marked on page 6. At the rear, compare the ball `215` and socket `216` with page 108.

The [source LXF](https://ev3lessons.com/RobotDesigns/instructions/droidbot2.lxf) positions the caster over the gap between two beams. Check [the loose pin](../ev3lessons/droidbot-2/106.webp), [the socket](../ev3lessons/droidbot-2/107.webp) and [the installed caster](../ev3lessons/droidbot-2/110.webp) first. The [shared correction](../../cad/drive/droidbot-caster.cjs) moves the ball and socket one stud towards the rear onto the centre of white beam `91` and adds the black pin there. The photographs establish the mounting hole, though the exact pin mould is uncertain. See the [photo milestone record](DROIDBOT-STEPS.md) for the coordinates and other assembly views.

The file omits all cable routes. Use the original photographs for wiring and sensor substitutions. This drawing supplements the finished view.

## Scope and attribution

The drawings use orthographic views with simplified colours, outlines and lighting. Angles and cropping differ slightly from the original illustrations. The [build script and checks](../../cad/drive/README.md) verify reference counts, motor hub alignment, wheel positions and gear spacing. Physical clearances and wiring have not been bench-tested.

The original designs are credited above via [EV3Lessons](https://ev3lessons.com/en/RobotDesigns.html) © 2020. These new views and annotations are adaptations under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). See the [source terms](../ev3lessons/CREDITS.md) and [LDraw geometry credits](../README.md#redrawn-views).
