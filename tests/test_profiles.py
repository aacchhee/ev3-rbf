"""Check every advertised lesson method and every catalog wiring, offline only."""

from contextlib import redirect_stdout
from io import StringIO
import inspect
from itertools import repeat
from unittest import TestCase
from unittest.mock import patch

from examples import profile as examples
from examples.__main__ import main
from examples.catalog import DEMOS
from models import KINDS, PROFILES, robot_for
from outcomes import Result
from robot import brick_lesson
from tests.test_devices import simulate
from tests.test_models import moves


def settings(model):
    cls = model.configure()
    if cls.chassis in ("steered pair", "differential"):
        return dict(wheel_diameter=0.056, track_width=0.12 if cls.chassis == "differential" else None)
    return {}


def types(model):
    return {"ABCD".index(p): KINDS[k][0] for p, k in model.wiring.items() if p in "ABCD"}


# Supply a different piece of source to the same parser, without executing generated code.
def snippet(cls, lines):
    def example(r):
        pass
    source = "def example(r):\n" + "".join("    " + line + "\n" for line in lines)
    original = inspect.getsourcelines
    def read(fn):
        return (source.splitlines(True), 1) if fn is example else original(fn)
    with patch("logic.inspect.getsourcelines", read):
        return brick_lesson(example, robot=cls)()


ARGS = {
    "button": "2", "cycle_tool": "1", "drive": "0.3", "drive_straight": "0.05",
    "drive_turn": "90", "drive_until_color": "5", "drive_until_distance": "200",
    "elbow": "10", "follow_line": "0.2", "follow_line_dual": "0.2",
    "led": '"orange"', "matches": "5", "move": "0.3", "paddle": "2",
    "scan_sticker": "1", "show": '"Test"', "sort_bin": "1", "steer": "10",
    "swivel": "20", "tool": "10", "turn_to": "0", "wait": "0.2",
    "wait_for_reflection": "below=35", "letter_number": "5", "print_letter": "1",
    "line": "0, 0, 177, 127", "pixel": "0, 0",
}
VALUES = set("""
    across_stripe angle at_edge at_home at_intersection bin_number bumped button clear_ahead
    color count_marks direction distance_mm drifted fret gyro_rate has_piece heading line_error
    matches nearest_mm obstacle_ahead on_line path_clear pressed proximity read_card ready
    read_code letter_number seek dial_x dial_y
    reflection remote score_side tipping unlocked vibrating
""".split())


def method_source(cls, name):
    lines = ["r.reset_heading()"] if name in ("drifted", "heading", "turn_to") else []
    args = ARGS.get(name, "")
    ports = [p for p in cls.connections if p in "ABCD"]
    if name == "motor_to":
        lines.append(f'r.reset_motor_angle("{ports[0]}")')
    if name in ("motor", "motor_angle", "reset_motor_angle", "home_motor", "motor_to"):
        args = f'"{ports[0]}"' + {"motor": ", degrees=30", "home_motor": ", speed=10",
                                 "motor_to": ", 0"}.get(name, "")
    if name == "motors":
        args = f'"{ports[0]}", "{ports[1]}", seconds=0.2, first_speed=15, second_speed=-10'
    if name == "log":
        return ["sample = 1", "r.log(sample)"]
    target = {"rgb": "red, green, blue = ", "remote_channels": "a, b, c, d = ",
              "beacon": "heading, distance = "}.get(name, "")
    if name in VALUES or name == "motor_angle":
        target = "value = "
    lines.append(f"{target}r.{name}({args})")
    return lines


def fixture(cls, name):
    inputs = {}
    for p, kind in cls.profile.wiring.items():
        if p in "ABCD":
            continue
        value = {"touch": 100, "gyro": 0, "color": 5, "ultrasonic": 125, "infrared": 5}[kind]
        if name == "wait_for_touch":
            samples = [0, 100]
        elif name in ("scan_sticker", "rgb"):
            samples = repeat((500, 400, 300))
        elif name == "remote_channels":
            samples = repeat((5, 0, 0, 0))
        elif name in ("beacon", "seek"):
            samples = repeat((0, 10))
        else:
            samples = repeat(value)
        inputs[int(p)] = (KINDS[kind][0], samples)
    return dict(inputs=inputs, buttons=repeat(2), motor_types=types(cls.profile))


@patch("ev3_dc.FileSystem", side_effect=AssertionError("unexpected connection"))
class Catalog(TestCase):
    def test_all_missions_and_port_permutations(self, connection):
        self.assertEqual(len(PROFILES), 208)
        for alias, model in PROFILES.items():
            with self.subTest(alias=alias):
                demo = DEMOS[model.lesson]
                cls = robot_for(alias)
                lesson = brick_lesson(examples.mission, robot=cls)()
                self.assertEqual(lesson.compile(), demo.lesson().compile())
                original = simulate(lesson, inputs=demo.inputs, buttons=demo.buttons, motor_types=types(model))
                self.assertEqual(original[1][-1], Result.DONE)
                # Reverse all output numbers and all inputs. Keep logical left/right order.
                ports = {p: dict(zip("ABCD1234", "DCBA4321"))[p] for p in model.wiring}
                wired = model.configure(ports=ports)
                copy = brick_lesson(examples.mission, robot=wired)()
                inputs = {int(ports[str(p)]): data for p, data in (demo.inputs or {}).items()}
                events, status, data = simulate(copy, inputs=inputs, buttons=demo.buttons,
                                                motor_types=types(wired.profile))
                self.assertEqual(status, original[1])
                self.assertEqual(data, original[2])
                self.assertEqual([(int(f"{mask:04b}"[::-1], 2), speed, amount)
                                  for mask, speed, amount in moves(original[0])], moves(events))
                self.assertEqual([e[4] for e in events if e[0] in ("sync", "step_sync")],
                                 [-e[4] for e in original[0] if e[0] in ("sync", "step_sync")])
        connection.assert_not_called()

    def test_every_public_method_per_profile(self, connection):
        for alias, model in PROFILES.items():
            cls = robot_for(alias, **settings(model))
            self.assertIn("mission", cls.api())
            for name in cls.api():
                if name == "mission":
                    continue
                with self.subTest(alias=alias, name=name):
                    lesson = snippet(cls, method_source(cls, name))
                    events, status, _ = simulate(lesson, **fixture(cls, name))
                    self.assertEqual(status[-1], Result.DONE)
                    if cls.passive:
                        self.assertFalse(moves(events))
                        self.assertFalse(any(e[0] == "stop" for e in events))
        connection.assert_not_called()

    def test_each_input_only_profile_refuses_motion(self, connection):
        for alias, model in PROFILES.items():
            cls = model.configure()
            if cls.passive:
                for code in ('r.motor("A", degrees=10)', "r.stop_all()", "r.drive(1)",
                             'r.home_motor("A", speed=-10)', 'r.motor_to("B", 20)',
                             'r.motors("B", "C", seconds=0.3, first_speed=10, second_speed=20)',
                             "r.drive_until_obstacle()", "r.turn_to(90)"):
                    with self.subTest(alias=alias, code=code), self.assertRaises(ValueError):
                        snippet(cls, [code])
        connection.assert_not_called()

    def test_api_command(self, connection):
        with patch("sys.argv", ["examples", "homi3", "--api"]), redirect_stdout(StringIO()) as output:
            main()
        self.assertIn("robot.reflection(port: int = 1)", output.getvalue())
        self.assertIn("robot.follow_line(", output.getvalue())
        self.assertNotIn("follow_line_dual", output.getvalue())
        self.assertNotIn("robot.proximity", output.getvalue())
        connection.assert_not_called()


class Mechanics(TestCase):
    def test_reject_invalid_roles_and_wiring(self):
        for remap in ({"A": "C"}, {"B": "1"}, {"D": "A"}, {1: 3}, {3: 4},
                      {1: 1, "1": 2}, {1: 5}, {3: True}):
            with self.subTest(remap=remap), self.assertRaises(ValueError):
                robot_for("discovery", ports=remap)
        for alias, line in (("fll-788", "r.check_linkage()"), ("fll-3", "x = r.distance_mm()"),
                            ("fll-554", "r.drive_until_touch()"), ("rac3r", "r.drive_turn(90)"),
                            ("fll-3", 'r.motor("A", degrees=90)'), ("plott3r", "r.drive(1)"),
                            ("puppy", "r.drive_turn(20)")):
            with self.subTest(alias=alias, line=line), self.assertRaises(ValueError):
                snippet(robot_for(alias), [line])
        with self.assertRaises(ValueError):
            robot_for("fll-3", gear_ratio=0)
        with self.assertRaises(ValueError):
            robot_for("fll-434", wheel_diameter=0.05)

    def test_gearing_and_opposed_motor(self):
        for alias, sign, turn, degrees in (("fll-3", 1, 0, 205), ("triple-torque", -1, 0, 614),
                                           ("fll-77", 1, -200, 205)):
            cls = robot_for(alias, wheel_diameter=0.056, track_width=0.12)
            lesson = snippet(cls, ["r.drive_straight(0.1)", "r.drive_turn(90)", "r.drive_turn(-90)"])
            events, _, _ = simulate(lesson)
            steps = [e for e in events if e[0] == "step_sync"]
            self.assertEqual(steps[0][3:6], (25 * sign, turn, degrees))
            if alias == "fll-77":
                self.assertEqual([s[3:5] for s in steps[1:]], [(25, 0), (-25, 0)])
            else:
                self.assertEqual([s[4] for s in steps[1:]], [-200, 200])

    def test_plotter_pen_turns_at_most_half_way(self):
        # The rod under the carriage lifts the pen at 180 degrees. See check_fit.py of the model.
        cls = robot_for("plott3r")
        events, _, _ = simulate(snippet(cls, ["r.pen()", "r.pen(-180)", "r.move_x()", "r.move_y(-30)"]))
        self.assertEqual(moves(events), [(2, 15, 180), (2, -15, 180), (1, 15, 20), (4, -15, 30)])
        for line in ("r.pen(181)", "r.pen(-181)", "r.pen(0)", "r.move_x(26)", "r.move_y(31)"):
            with self.subTest(line=line), self.assertRaises(ValueError):
                snippet(cls, [line])

    def test_feedback_with_remapped_sensors_and_tools(self):
        events, status, log = simulate(examples.crossing(), buttons=[2], inputs={
            1: (29, [60, 20]), 3: (29, [60, 20]), 2: (32, [25, 22])})
        self.assertEqual(log.rows, ((20, 3),))
        self.assertEqual(status[-1], Result.DONE)
        for alias in ("enterprise", "discovery", "droidbot-2", "fll-554"):
            cls = robot_for(alias, ports={2: 3, 3: 2}, wheel_diameter=0.056)
            run = snippet(cls, ["r.drive_straight(0.1, gyro=True)"])
            events, _, _ = simulate(run, inputs={3: (32, [0, 0, 2, 5, 0])})
            self.assertEqual([e[4] for e in events if e[0] == "step_sync"], [0, -4, -10, 0])
        for readings, expected in (([70, 10], [(6, 20, 2000), (1, -15, 20)]),
                                   ([10], [(1, -15, 20)]), (repeat(75), [(6, 20, 2000)])):
            events, _, _ = simulate(examples.unload(), inputs={4: (33, readings)})
            self.assertEqual(moves(events), expected)

    def test_real_decisions_from_synthetic_samples(self):
        for color, travel in ((0, 0), (2, 10), (3, 132), (4, 360), (5, 530), (6, 0)):
            events, _, _ = simulate(examples.sort(), buttons=[2], inputs={1: (16, [100]), 3: (29, [color])})
            self.assertEqual([m[2] for m in moves(events) if m[0] == 8], [travel]*2 if travel else [])
        for left, right, turns in ((200, 400, [-100]), (400, 250, [100]), (170, 210, []),
                                   (100, 500, []), (2550, 200, [])):
            events, _, _ = simulate(examples.aim(), inputs={2: (30, [left]), 4: (30, [right])})
            self.assertEqual([e[4] for e in events if e[0] == "sync"], turns)
