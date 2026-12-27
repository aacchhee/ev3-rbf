"""Check the 31313 bonus model wiring and student-visible outcomes in memory."""

from contextlib import redirect_stdout
from io import StringIO
from unittest import TestCase
from unittest.mock import patch

from examples import robotsquare as sq
from examples.__main__ import main, replay
from examples.catalog import DEMOS
from outcomes import Result
from robotsquare import BONUS_MODELS, El3ctricGuitar, Rac3r, Wack3m
from tests.test_devices import simulate
from tests.test_models import moves


class BonusBuilds(TestCase):
    def test_collection_and_output_masks(self):
        expected = {0: "el3ctric-guitar", 1: "mr-b3am wack3m",
                    6: "ev3d4 ev3meg sh3ll-game",
                    7: "rac3r robodoz3r bobb3e dinor3x kraz3 plott3r"}
        masks = {name: mask for mask, names in expected.items() for name in names.split()}
        self.assertEqual(set(masks), set(BONUS_MODELS))
        with patch("sys.argv", ["examples", "robotsquare"]), redirect_stdout(StringIO()) as out:
            main()
        listing = out.getvalue()
        self.assertIn("OFFLINE", listing)
        self.assertEqual(listing.count("31313"), 12)
        for name, model in BONUS_MODELS.items():
            self.assertIn(name, listing)
            self.assertEqual(DEMOS[model.lesson].lesson().motor_mask, masks[name])
        for name, alias in (("dinor3x", "dinosaur"), ("el3ctric-guitar", "guitar"), ("ev3d4", "droid")):
            self.assertEqual(replay(name).image, replay(alias).image)
        with self.assertRaises(ValueError):
            El3ctricGuitar().motor("D", degrees=15)

    def test_rack_steering_and_stall(self):
        for key, speed in ((1, 15), (3, -15)):
            run = replay("rac3r", keys=[key])
            self.assertEqual(moves(run.events), [(1, speed, 10), (6, 15, 200), (1, -speed, 10)])
        with self.assertRaises(ValueError):
            Rac3r().steer(-16)
        with self.assertRaises(TypeError):
            Rac3r().drive(0.2, turn=50)
        events, status, data = simulate(sq.rac3r(), inputs={4: (33, [1])}, counts=lambda i, t: 0)
        self.assertEqual(status[2:], [1, Result.NO_ROTATION])
        self.assertEqual(moves(events), [(1, 15, 10)])
        self.assertIn(("stop", 0, 7, 0), events)
        self.assertFalse(data.complete)

    def test_vehicle_keys(self):
        for name, angle in (("robodoz3r", 15), ("bobb3e", 40)):
            self.assertEqual(moves(replay(name, keys=[9]).events), [(1, 15, angle), (1, -15, angle)])
            self.assertEqual(moves(replay(name, keys=[8]).events), [(6, -15, 200)])
        for name in ("robodoz3r", "bobb3e", "rac3r", "kraz3"):
            self.assertFalse(moves(replay(name, keys=[0]).events))
        for hit, shade in ((100, 3), (0, 5)):
            inputs = {1: (16, [hit]), 3: (29, [shade]), 4: (33, [9])}
            self.assertFalse(moves(simulate(sq.kraz3(), inputs=inputs)[0]))

    def test_proximity_overrides_turn_and_bad_reading_stops(self):
        run = replay("ev3meg")
        self.assertEqual([e[4] for e in run.events if e[0] == "sync"], [0, 60, -20, -60])
        self.assertIn(("show", "Obstacle", 0, 25), run.events)
        events, status, data = simulate(sq.ev3meg(), inputs={3: (29, [30]), 4: (30, [500])})
        self.assertFalse(moves(events))
        self.assertEqual(status[2:], [4, Result.WRONG_SENSOR])
        self.assertFalse(data.complete)

    def test_beam_count_and_bounded_feed(self):
        for values, buttons, count, label in (([39], [2], 0, "Feed steps"),
                                               ([40], [0], 0, "Paused"),
                                               ([50, 50, 10], [2, 2], 2, "Feed steps"),
                                               ([60] * 17, [2] * 17, 17, "Check feed")):
            events, _, data = simulate(sq.mr_b3am(), inputs={3: (29, values)}, buttons=buttons)
            self.assertEqual(moves(events), [(1, 15, 106)] * count)
            self.assertEqual([e[1] for e in events if e[0] == "show"], [label])
            self.assertEqual([row[-1] for row in data.rows], list(range(len(values))))

    def test_target_clear_and_individual_paddles(self):
        for near, held in ((25, 0), (60, 100)):
            inputs = {4: (33, [near]), 1: (16, [held])}
            events, _, _ = simulate(sq.wack3m(), inputs=inputs, buttons=[2])
            self.assertFalse(moves(events))
        run = replay("wack3m")
        self.assertIn(("show", "Hit", 0), run.events)
        self.assertEqual(moves(run.events), [(1, 15, 90), (1, -15, 90)])
        for slot, (mask, angle) in enumerate(((4, 25), (1, 90), (2, 25)), 1):
            bank = Wack3m()
            bank.paddle(slot)
            self.assertEqual(bank.motor_mask, mask)
            self.assertIn(f"for {angle} motor deg", bank.steps()[0])
        with self.assertRaises(ValueError):
            Wack3m().paddle(0)

    def test_assembly_interlocks_and_virtual_ball(self):
        for lesson in (sq.plott3r, sq.sh3ll_game):
            self.assertFalse(moves(simulate(lesson(), buttons=[0])[0]))
        shell = replay("sh3ll-game")
        self.assertEqual([row[1] for row in shell.data.rows], [1, 2, 3])
        self.assertEqual(moves(shell.events), [(2, 15, 180), (4, 15, 180)])
        self.assertIn(("show", "Found", 0, 3), shell.events)
        axes = moves(replay("plott3r").events)
        for i, mask in enumerate((1, 2, 4)):
            start, end = axes[i*2:i*2+2]
            self.assertEqual(start[0], mask)
            self.assertEqual(end, (mask, -start[1], start[2]))
