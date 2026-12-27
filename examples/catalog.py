"""The runnable inventory. Every input is synthetic and every scenario is finite."""

from dataclasses import dataclass
from typing import Callable

from examples import classroom as c, community, control, core, cube, interface as ui, robots as r
from examples import ev3lessons as el
from examples import builders, fllcasts, workshop
from examples import robotsquare as sq
from robot import Robot


@dataclass(frozen=True)
class Demo:
    lesson: Callable[[], Robot]
    source: str
    description: str
    inputs: dict | None = None
    buttons: tuple = ()


# Remote codes run through movement, idle, a held beacon, its release and a spin.
REMOTE = (5, 1, 3, 0, 9, 9, 0, 6, 8, 0)
TOUCH = (0, 100, 100, 0, 0, 0, 0, 0, 0, 0)
REFLECT = (60, 40, 30, 25, 30, 45, 55, 40, 30, 40)
STICKERS = cube.apply(cube.SOLVED, ("R", "U", "F2", "L'", "D"))
PALETTE = dict(zip(cube.FACES, ((800, 800, 800), (700, 55, 65), (40, 650, 90),
                              (770, 700, 80), (800, 320, 35), (20, 90, 650))))
TRACK = "robots/TRACK3R/"
ED = "robots/EDUCATOR/"
READ = "README.rst"
CONSOLE = "docs/console.rst"
EV3L = "https://ev3lessons.com/en/RobotDesigns.html"
BONUS = "https://robotsquare.com/2013/08/01/lego-mindstorms-ev3-bonus-models/"
ENTERPRISE = "https://ev3lessons.com/RobotDesigns/instructions/Enterprise.pdf"
DISCOVERY = "https://ev3lessons.com/RobotDesigns/instructions/discovery.pdf"


def stripe():
    return {1: (29, (40, 20, 10, 40, 65, 80, 40, 75)),
            3: (29, (40, 30, 85, 40, 50, 15, 40, 75))}


def ir(keys=REMOTE):
    return {4: (33, keys)}


def balance_inputs(keys):
    return {2: (32, (3, 1, 0, -1, 0, 1) * 10), **ir(tuple(key for key in keys for _ in range(6)))}


DEMOS = {
    **dict(builders.cases(Demo)),
    **dict(workshop.cases(Demo)),
    **dict(fllcasts.cases(Demo)),
    "rac3r": Demo(sq.rac3r, BONUS, "Steer on A and recenter after travel", ir((1,))),
    "robodoz3r": Demo(sq.robodoz3r, BONUS, "One blade excursion", ir((9,))),
    "bobb3e": Demo(sq.bobb3e, BONUS, "Check the unloaded fork", ir((9,))),
    "ev3meg": Demo(sq.ev3meg, BONUS, "Edge following with a proximity stop",
                   {3: (29, (45, 10, 55, 85, 45)), **ir((80, 70, 50, 26, 25))}),
    "kraz3": Demo(sq.kraz3, BONUS, "Touch and red inhibit remote actions",
                  {1: (16, (0,)), 3: (29, (3,)), **ir((9,))}),
    "mr-b3am": Demo(sq.mr_b3am, BONUS, "Count feed increments for one beam",
                    {3: (29, (70, 60, 45, 15))}, (2, 2, 2)),
    "plott3r": Demo(sq.plott3r, BONUS, "Check three empty axes", buttons=(2,)),
    "wack3m": Demo(sq.wack3m, BONUS, "One center paddle and a simulated hit",
                   {1: (16, (0, 100)), **ir((80,))}, (2,)),
    "sh3ll-game": Demo(sq.sh3ll_game, BONUS, "Trace a virtual ball through two swaps", buttons=(2, 4)),
    "enterprise": Demo(community.enterprise, ENTERPRISE, "Home base, half a rotation out and back"),
    "discovery": Demo(community.discovery, DISCOVERY, "Core base, half a rotation out and back"),
    "enterprise-range": Demo(community.enterprise_range, ENTERPRISE, "Approach using infrared proximity",
                             {4: (33, (85, 60, 40, 26, 25))}),
    "discovery-range": Demo(community.discovery_range, DISCOVERY, "Approach using ultrasonic distance",
                            {4: (30, (900, 520, 350, 201, 200))}),
    "enterprise-dual": Demo(community.enterprise_dual, ENTERPRISE, "Home base with two color sensors",
                            stripe()),
    "discovery-dual": Demo(community.discovery_dual, DISCOVERY, "Core base with two color sensors",
                           stripe()),
    "droidbot-2": Demo(el.droidbot_2, EV3L, "Compare the two stripe edges", stripe()),
    "cor3": Demo(el.cor3, EV3L, "Move, dip the tool and reverse", buttons=(2,)),
    "droidbot-jr": Demo(el.droidbot_jr, EV3L, "Reverse and stop for a nearby object", ir((70, 50, 25))),
    "homi3": Demo(el.homi3, EV3L, "Follow an edge using port 1", {1: (29, (45, 30, 10, 50, 80))}),
    "endeavour": Demo(el.endeavour, EV3L, "Stop on range or bumper",
                      {1: (16, (0, 0, 100)), 4: (30, (500, 400, 300))}),
    "driving-bas3": Demo(el.driving_bas3, EV3L, "Try the front fork then reverse", buttons=(2,)),
    "compact-bot": Demo(el.compact_bot, EV3L, "Reverse and test a large attachment", buttons=(2,)),
    "cyberbot": Demo(el.cyberbot, EV3L, "Compare bumper and floor", {1: (1, (100,)), 3: (29, (60,))}),
    "nxt-rov3r": Demo(el.nxt_rov3r, EV3L, "Clear either bumper",
                      {1: (1, (0, 0, 0)), 2: (1, (0, 0, 100))}),
    "nxtbot": Demo(el.nxtbot, EV3L, "Drive away from the end that was hit", {1: (1, (100,)), 2: (16, (0,))}),
    "nxt-driving-base": Demo(el.nxt_driving_base, EV3L, "Motor travel on an NXT chassis with an EV3 brick"),
    "nxt-camp-bot": Demo(el.nxt_camp_bot, EV3L, "Nudge once on Enter", buttons=(2,)),
    "domabot": Demo(el.domabot, EV3L, "Reverse with an indicator", {1: (1, (100,))}),
    "triple-torque": Demo(el.triple_torque, EV3L, "3 to 1 reduction and edge guard",
                          {1: (29, (30,)), 3: (29, (20,)), 4: (30, (400,))}),
    "simple-sugo": Demo(el.simple_sugo, EV3L, "Retreat from a bright edge",
                        {1: (29, (20,)), 4: (29, (80,))}),
    "sambot": Demo(el.sambot, EV3L, "Face the nearer reading", {2: (30, (350,)), 4: (30, (600,))}),
    "four-wheel-sumo": Demo(el.four_wheel_sumo, EV3L, "Edge before range",
                             {3: (29, (65,)), 4: (30, (400,))}),
    "flipper-sumo": Demo(el.flipper_sumo, EV3L, "Guard the flipper with a floor reading",
                         {3: (29, (30,)), **ir((9,))}),
    "quadcopter": Demo(el.quadcopter, EV3L, "Mix pitch and roll on screen only",
                       buttons=(1, 0, 3, 0, 0, 5, 0, 0, 0, 4)),
    "wytch3": Demo(el.wytch3, EV3L, "Twirl on the beacon key", ir((9,))),
    "seesaw": Demo(el.seesaw, EV3L, "Alternate two riders", buttons=(2,)),
    "porter": Demo(el.porter, EV3L, "Step or steer the empty barrow", ir((5,))),
    "im-possible-too": Demo(el.im_possible_too, EV3L, "One step with each foot", buttons=(2,)),
    "roost3r": Demo(el.roost3r, EV3L, "Advance the linkage on proximity", ir((20,))),
    "east3r-bunny": Demo(el.east3r_bunny, EV3L, "Twitch and flex on Enter", buttons=(2,)),
    "driving-base": Demo(core.driving_base, "45544", "Drive 20 cm, turn left, drive 10 cm"),
    "color-sorter": Demo(core.color_sorter, "45544", "Route a yellow piece and check the belt",
                         {1: (16, (100, 100)), 3: (29, (4,))}, (2,)),
    "gyro-boy": Demo(core.gyro_boy, "45544", "Sensor decisions and PC-only balancing",
                     {1: (29, (5, 3, 3, 4, 2, 6, 3, 3, 3, 5, 5, 0)),
                      2: (32, (0, 3, 2, -2, -3, 0, 1, 1, -1, 0, 0, 0)),
                      4: (30, (500, 400, 310, 300, 300, 280, 250, 249, 200, 120, 400, 2550))}),
    "puppy": Demo(core.puppy, "45544", "React to a pat and a colored treat",
                  {1: (16, TOUCH), 4: (29, (0, 0, 0, 0, 5, 5, 0, 0, 0, 0))}),
    "robot-arm": Demo(core.robot_arm, "45544", "Pick from the right and return by the center",
                      {1: (16, (100, 100)), 3: (29, (50, 50, 50))}, (0, 4)),
    "hammer": Demo(r.hammer, "31313", "TRACK3R hammer on the beacon edge", ir()),
    "color": Demo(c.color, ED + "color.py", "Identify colors on the LCD", {3: (29, (1, 5, 3, 6))}),
    "square": Demo(c.square, ED + "square.py", "Timed sides and measured turns"),
    "gyro-square": Demo(c.square_gyro, ED + "square-gyro.py", "Turn until the gyro changes by 90 degrees",
                        {2: (32, tuple(-90*i - d for i in range(4) for d in (0, 40, 90)))}),
    "touch": Demo(c.touch, ED + "touch.py", "Back away from a bumper hit", {1: (16, (0, 0, 100))}),
    "ultrasonic": Demo(c.ultrasonic, ED + "ultrasonic.py", "Retrieve a block with motor A",
                       {4: (30, (180, 75, 36, 35))}),
    "distance-motor": Demo(c.distance_motor, "platform/brickpi3-motor-and-sensor.py",
                           "Select motor direction at 500 mm", {1: (30, (501, 500, 499, 70, 740, 2550))}),
    "balance-drive": Demo(control.balance_log, "robots/BALANC3R/drive.py",
                          "Gyro log and PC pattern simulation", balance_inputs((1,) + (0,)*9)),
    "balance-remote": Demo(control.balance_log, "robots/BALANC3R/remote.py",
                           "Gyro log and PC remote simulation", balance_inputs(REMOTE)),
    "dinosaur": Demo(r.dinosaur, "robots/DINOR3X/dinor3x.py", "Gait speed, jaw and leg index switch",
                     {1: (16, (100,)), 3: (29, (5, 3, 6, 0, 0, 0, 3, 5, 0, 6)),
                      **ir((5, 5, 5, 1, 9, 0, 3, 8, 4, 2))}),
    "guitar": Demo(ui.guitar, "robots/EL3CTRIC_GUITAR/el3ctric_guitar.py",
                   "Silent touch and fret indicator", {1: (16, TOUCH), **ir(REFLECT)}),
    "droid": Demo(r.droid, "robots/EV3D4/EV3D4RemoteControl.py", "IR tank on C+B", ir()),
    "web": Demo(r.droid, "robots/EV3D4/EV3D4WebControl.py",
                "Replay the local HTML controller on C+B", ir()),
    "storm": Demo(r.storm, "robots/EV3RSTORM/ev3rstorm.py", "Two-channel tank and attachment",
                  {1: (16, (0, 0, 0, 0, 100)), **ir(((5, 0, 0, 0), (0, 1, 0, 0),
                                                       (0, 2, 0, 0), (8, 0, 0, 0)))}),
    "explore": Demo(r.explore, "robots/EXPLOR3R/auto-drive.py", "Proximity speed and bumper escape",
                    {1: (16, (0, 0, 100, 0, 0, 0) * 2), **ir((90, 55, 0, 30, 60, 80)*2)}),
    "explorer-remote": Demo(r.explorer_remote, "robots/EXPLOR3R/remote-control.py",
                            "Remote with bumper override", {1: (16, TOUCH), **ir()}),
    "gripper": Demo(r.gripper, "robots/GRIPP3R/GRIPP3R.py", "Claw on touch or remote channel four",
                    {1: (16, TOUCH), **ir(tuple((k, 0, 0, a) for k, a in
                                                zip(REMOTE, (0, 0, 0, 2, 1, 2, 0, 0, 0, 0))))}),
    "white": Demo(c.white, "robots/MINDCUB3R/calibrate_white.py", "White calibration from eight samples",
                  {3: (29, ((800, 800, 800),)*8)}),
    "cube": Demo(c.scan, "robots/MINDCUB3R/mindcuber.py", "Manual sticker scan and PC solution plan",
                 {3: (29, tuple(PALETTE[f] for f in STICKERS))}),
    "snake": Demo(r.snake, "robots/R3PTAR/r3ptar.py", "Alternate proximity and remote modes",
                  ir((90, 1, 20, 0, 20, 0, 60, 2, 70, 3, 80, 4, 90, 5, 40, 0))),
    "scorpion": Demo(r.scorpion, "robots/SPIK3R/spik3r.py", "Touch claw, drive and beacon tail",
                     {1: (16, TOUCH), **ir()}),
    "tracker": Demo(r.tracker, TRACK + "TRACK3R.py", "Base class with beacon events", ir()),
    "ball": Demo(r.ball, TRACK + "TRACK3RWithBallShooter", "One attachment cycle per rising edge", ir()),
    "claw": Demo(r.claw, TRACK + "TRACK3RWithClaw", "Claw on beacon press and release", ir()),
    "spinner": Demo(r.spinner, TRACK + "TRACK3RWithSpinner", "Bounded spinner while held", ir()),
    "menu": Demo(ui.menu, "robots/misc/console_menu.py", "Up, Down and Enter select missions",
                 {1: (16, (100,))}, (0, 3, 0, 0, 0, 0, 0, 0, 2)),
    "leds": Demo(ui.leds, "robots/misc/leds.py", "Traffic lights, flash and pulse"),
    "signals": Demo(ui.signals, "robots/misc/sound.py", "Silent visual timing cues"),
    "fonts": Demo(ui.fonts, "utils/console_fonts.py", "Compare the four EV3 font IDs"),
    "tune": Demo(control.pid, "utils/line-follower-find-kp-ki-kd.py",
                 "PID line lesson and PC gain search", {3: (29, REFLECT*3)}),
    "circle": Demo(c.circle, "utils/move_differential.py", "One-foot diameter circle"),
    "jog": Demo(c.jog, "utils/move_motor.py", "Adjust one motor by relative degrees"),
    "brake": Demo(c.brake, "utils/stop_all_motors.py", "Brake all four outputs"),
    "touch-led": Demo(c.touch_led, READ, "Bumper controls both LEDs", {1: (16, TOUCH)}),
    "motor": Demo(c.one_motor, READ, "Five rotations on A"),
    "tank": Demo(c.tank, READ, "Unequal left and right speeds"),
    "welcome": Demo(ui.welcome, READ, "Visual greeting"),
    "hello": Demo(ui.hello, CONSOLE, "Write a greeting to the display"),
    "hold": Demo(c.hold, "docs/rpyc.rst", "Touch-operated single motor", {1: (16, TOUCH)}),
    "rpm": Demo(c.rpm, "docs/motors.rst", "RPM to speed percentage"),
    "steering": Demo(c.steering, "ev3dev2/motor.py", "MoveSteering conversion"),
    "route": Demo(c.route, "ev3dev2/motor.py", "Arcs and open-loop coordinates"),
    "heading": Demo(control.hold_heading, "ev3dev2/motor.py", "Follow the starting gyro angle",
                    {2: (32, (0,) + (0, 5, 12, -2, 0)*6)}),
    "gyro-turn": Demo(control.gyro_turn, "ev3dev2/motor.py", "Turn 30 degrees with gyro feedback",
                      {2: (32, (4, 12, 23, 34))}),
    "instruments": Demo(ui.instruments, CONSOLE, "Show gyro and two reflected-light readings",
                        {1: (29, REFLECT), 2: (32, tuple(range(-4, 4))), 3: (29, REFLECT[::-1])}),
}
