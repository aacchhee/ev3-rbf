"""Replay public-design exercises with synthetic EV3 inputs only."""

from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import re
from unittest import TestCase
from unittest.mock import patch

from examples.__main__ import main, replay
from examples.catalog import DEMOS
from fllcasts import FAMILIES, FLL_MODELS, Observe
from inspect_brick import snapshot
from outcomes import Result
from tests.test_devices import simulate
from tests.test_inspect import INPUTS, MOTORS, brick
from tests.test_models import moves


def sample(number, **kwargs):
    model = FLL_MODELS[f"fll-{number}"]
    robot = DEMOS[model.lesson].lesson()
    return simulate(robot, **kwargs)


class MaterialInventory(TestCase):
    def test_source_guide_covers_exactly_the_published_profiles(self):
        guide = Path(__file__).resolve().parents[1] / "FLLCASTS.md"
        entries = {}
        for row in guide.read_text(encoding="utf-8").splitlines():
            if not row.startswith("| `"):
                continue
            lesson = row.split("`")[1]
            for number, name, url in re.findall(r"\[(\d+) ([^\]]+)\]\((https://[^)]+)\)", row):
                alias = "fll-" + number
                self.assertNotIn(alias, entries)
                self.assertRegex(url, r"^https://(?:www\.)?fllcasts\.com/materials(?:/" +
                                 number + r"-|\?page=)")
                entries[alias] = (name, lesson)
        self.assertEqual(entries, {k: (v.name, v.lesson) for k, v in FLL_MODELS.items()})

    def test_distinct_builds_and_reused_lessons(self):
        ids = [n for group in FAMILIES.values() for n in group.builds] + [734]
        self.assertEqual((len(ids), len(set(ids))), (138, 138))
        self.assertEqual(set(FLL_MODELS), {f"fll-{n}" for n in ids})
        self.assertEqual({f"fll-{key}" for key in FAMILIES},
                         {k for k in DEMOS if k.startswith("fll-")})
        self.assertEqual(replay("fll-734").image, replay("dinor3x").image)
        self.assertEqual(replay("fll-1059").image, replay("fll-882").image)
        for part in (240, 245, 271, 330, 532, 638, 870, 876, 969):
            self.assertNotIn(f"fll-{part}", FLL_MODELS)

    @patch("ev3_dc.EV3", side_effect=AssertionError("unexpected connection"))
    def test_collection_search(self, connect):
        for query, expected in (("SuV", "fll-554"), ("1059", "Dominator X-Y"),
                                ("gyro", "WatchTower"), ("absent", "No matching")):
            with patch("sys.argv", ["examples", "fllcasts", "--find", query]), \
                    redirect_stdout(StringIO()) as output:
                main()
            self.assertIn(expected, output.getvalue())
            self.assertIn("OFFLINE", output.getvalue())
        connect.assert_not_called()

    def test_observation_only_has_no_outputs_in_either_branch(self):
        for key, family in FAMILIES.items():
            if family.robot is Observe:
                with self.subTest(key=key):
                    name = "fll-" + key
                    self.assertEqual(DEMOS[name].lesson().motor_mask, 0)
                    run = replay(name)
                    self.assertFalse(moves(run.events))
                    self.assertFalse(any(event[0] == "stop" for event in run.events))
        for method, args in ((Observe().drive, (0.2,)), (Observe().motor, ("A",)),
                             (Observe().stop_all, ())):
            with self.assertRaises(ValueError):
                method(*args)
        summary = snapshot(brick(MOTORS, INPUTS), FLL_MODELS["fll-789"])
        self.assertIn("No external devices to compare", summary)


class Decisions(TestCase):
    def test_alignment_both_sides_and_relative_heading(self):
        for left, right, expected in ((20, 20, []), (20, 60, [-100]), (60, 20, [100]), (60, 60, [0])):
            readings = {1: (29, [left, 20]), 3: (29, [right, 20]), 2: (32, [100, 100, 101])}
            events, _, log = sample(554, inputs=readings)
            self.assertEqual([e[4] for e in events if e[0] == "sync"], expected)
            self.assertEqual(log.rows[0][-1], 0)
        readings = {1: (29, [60]), 3: (29, [60]), 2: (32, [100, 116])}
        self.assertFalse(moves(sample(554, inputs=readings)[0]))

    def test_all_three_light_inputs_required(self):
        readings = {1: (29, [25]), 2: (32, [5, 5]), 3: (29, [25]), 4: (29, [25])}
        self.assertFalse(moves(sample(327, inputs=readings)[0]))
        for port in readings:
            events, status, data = sample(327, inputs={**readings, port: (126, [])})
            self.assertEqual(status[2], port)
            self.assertFalse(moves(events) or data.complete)

    def test_three_ranges_and_relay_inhibit_motion(self):
        for left, right, front, expected in ((500, 400, 600, [-40]), (400, 500, 600, [40]),
                                             (400, 500, 200, []), (2550, 400, 600, [])):
            inputs = {1: (30, [left]), 2: (30, [right]), 4: (30, [front])}
            events, _, _ = sample(354, inputs=inputs)
            self.assertEqual([e[4] for e in events if e[0] == "sync"], expected)
        for contact, mm in ((0, 700), (100, 2550), (100, 200)):
            inputs = {1: (16, [contact]), 3: (29, [50]), 4: (30, [mm])}
            self.assertFalse(moves(sample(626, inputs=inputs)[0]))

    def test_mirrored_mount_and_car_motor_roles(self):
        self.assertIn(("step_sync", 0, 6, 15, -200, 60, 1), replay("fll-361").events)
        for number, a, b in ((860, 8, 7), (861, 7, 8), (383, 8, 8)):
            profile = FLL_MODELS[f"fll-{number}"]
            self.assertFalse(profile.mismatches({"A": a, "B": b}))
            for keys, expected in (([2], [1, 1]), ([0, 1], [2]), ([0, 0], [])):
                events, _, _ = sample(number, buttons=keys, motor_types={0: a, 1: b})
                self.assertEqual([m[0] for m in moves(events)], expected)

    def test_failed_x_axis_never_drives_y(self):
        events, status, _ = sample(1059, buttons=[2], counts=lambda i, t: 0)
        self.assertEqual(status[2:], [1, Result.NO_ROTATION])
        self.assertEqual(moves(events), [(1, 15, 15)])
        self.assertIn(("stop", 0, 9, 0), events)
        self.assertFalse(moves(sample(882, buttons=[0])[0]))

    def test_card_barcode_and_manual_measurement(self):
        for pressed, shade, button in ((0, 5, 2), (100, 0, 2), (100, 5, 0)):
            inputs = {1: (16, [pressed]), 3: (29, [shade])}
            self.assertFalse(moves(sample(737, inputs=inputs, buttons=[button])[0]))
        self.assertEqual(moves(replay("fll-788").events), [(2, 15, 20)] * 4)
        self.assertEqual([row[-1] for row in replay("fll-757").data.rows], [0, 1, 1, 1, 2, 2, 3, 3])

    def test_indicators_and_range_history(self):
        self.assertIn(("show", "Vibration", 0, -15), replay("fll-717").events)
        self.assertIn(("show", "Match", 0), replay("fll-869").events)
        self.assertIn(("show", "Plate changed", 0), replay("fll-640").events)
        self.assertEqual(replay("fll-633").data.rows[-1][-1], 200)
        events, _, _ = sample(633, inputs={4: (30, [2550] * 6)})
        self.assertIn(("show", "No echo", 0), events)
