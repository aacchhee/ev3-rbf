"""Independent inventories and branch checks for the EV3Lessons collection."""

from unittest import TestCase

from ev3lessons import COMMUNITY_MODELS, COMMUNITY_PROFILES, Quadcopter
from examples import ev3lessons as e
from examples.__main__ import COLLECTIONS, replay
from examples.catalog import DEMOS
from models import robot_for
from outcomes import Result
from tests.test_devices import simulate
from tests.test_models import moves
from tests.test_profiles import snippet


class Designs(TestCase):
    def test_inventory_and_motor_masks(self):
        expected = {
            0: "quadcopter",
            1: "im-possible-too",
            2: "roost3r",
            6: ("enterprise discovery droidbot-2 droidbot-jr homi3 endeavour cyberbot nxt-rov3r "
                "nxtbot nxt-driving-base nxt-camp-bot domabot sambot four-wheel-sumo "
                "wytch3 seesaw"),
            7: "cor3 driving-bas3 compact-bot triple-torque flipper-sumo east3r-bunny",
            9: "simple-sugo porter",
        }
        masks = {name: mask for mask, names in expected.items() for name in names.split()}
        self.assertEqual(set(masks), set(COMMUNITY_MODELS))
        self.assertEqual(len(masks), 27)
        self.assertEqual(len(COMMUNITY_PROFILES), 31)
        self.assertEqual(COLLECTIONS["ev3lessons"], COMMUNITY_PROFILES)
        for name, mask in masks.items():
            self.assertEqual(DEMOS[name].lesson().motor_mask, mask, name)
        self.assertEqual(sum(m.kit == "NXT+EV3" for m in COMMUNITY_MODELS.values()), 7)
        self.assertEqual(replay("droidbot-2").image, replay("discovery-dual").image)

    def test_enter_interlocks(self):
        for name in ("cor3", "driving-bas3", "compact-bot", "nxt-camp-bot",
                     "seesaw", "east3r-bunny", "im-possible-too"):
            with self.subTest(name=name):
                self.assertTrue(moves(replay(name).events))
                self.assertFalse(moves(simulate(DEMOS[name].lesson(), buttons=[0])[0]))

    def test_seesaw_legs_stay_between_their_stops(self):
        # By calculation a leg swings from 10° to 65° below level. The guide leaves it at 12°.
        # Forward power pushes it down.
        tilt = snippet(robot_for("seesaw"), ["r.tilt()", "r.tilt(20)", "r.tilt(-20)", "r.tilt(-15)"])
        for events in (replay("seesaw").events, simulate(tilt)[0]):
            legs = {2: 12, 4: 12}
            for port, speed, degrees in moves(events):
                legs[port] += degrees if speed > 0 else -degrees
                self.assertTrue(10 < legs[port] < 65, (port, legs))
            self.assertEqual(legs, {2: 12, 4: 12})
        self.assertEqual([m[0] for m in moves(simulate(tilt)[0])], [2, 2, 2, 2, 4, 4, 4, 4])

    def test_single_remote_sample_and_idle(self):
        for name in ("wytch3", "porter", "flipper-sumo"):
            self.assertFalse(moves(replay(name, keys=[0]).events))
            with self.assertRaisesRegex(ValueError, "one remote"):
                replay(name, keys=[5, 9])
        self.assertEqual(moves(replay("porter", keys=[9]).events), [(1, 15, 15), (1, -15, 15)])
        self.assertEqual(moves(replay("porter", keys=[5]).events), [(8, 15, 90)])
        self.assertEqual(moves(replay("flipper-sumo", keys=[5]).events), [(6, 15, 45)])

    def test_balance_of_mixer_and_no_motor_commands(self):
        run = replay("quadcopter")
        self.assertFalse(any(e[0] in ("stop", "step", "time", "step_sync", "sync") for e in run.events))
        self.assertEqual([row[1:3] for row in run.data.rows], [(5, 0), (-5, 0), (0, 5), (0, -5), (0, 0)])
        for row in run.data.rows:
            self.assertEqual((sum(row[3:5]), sum(row[5:])), (40, 40))
        with self.assertRaises(ValueError):
            Quadcopter().drive(0.1)
        with self.assertRaises(ValueError):
            Quadcopter().motor("A", seconds=0.1)

    def test_independent_bumpers_and_sensor_substitution(self):
        for front, rear, speeds in ((0, 0, []), (0, 100, [15]), (100, 0, [-15]), (100, 100, [])):
            events, _, data = simulate(e.nxtbot(), inputs={1: (1, [front]), 2: (16, [rear])})
            self.assertEqual([m[1] for m in moves(events)], speeds)  # away from the end that was hit
            self.assertEqual(data.rows[0][1:], (front // 100, rear // 100))
        events, status, data = simulate(e.cyberbot(), inputs={1: (1, [0]), 3: (2, [40])})
        self.assertFalse(moves(events))
        self.assertEqual(status[2:], [3, Result.NO_COLOR])
        self.assertFalse(data.complete)

    def test_stopping_and_line_direction(self):
        self.assertEqual([r[-1] for r in replay("homi3").data.rows], [0, 30, 55, -10, -55])
        for contact, mm in ((100, 300), (0, 2550), (0, 200)):
            events, _, _ = simulate(e.endeavour(), inputs={1: (16, [contact]), 4: (30, [mm])})
            self.assertFalse(moves(events))
        self.assertFalse(moves(simulate(e.droidbot_jr(), inputs={4: (33, [25])})[0]))
        self.assertEqual([m[1] for m in moves(replay("droidbot-jr").events)], [-15, -15])  # the sensor looks backwards
        self.assertFalse(moves(simulate(e.roost3r(), inputs={4: (33, [26])})[0]))

    def test_ring_edge_precedes_tool_and_motion(self):
        self.assertEqual(moves(replay("triple-torque").events), [(6, -15, 270)])
        for a, b, mm, button, masks in ((60, 30, 100, 2, []), (30, 60, 100, 2, []),
                                        (30, 30, 2550, 2, []), (30, 30, 100, 0, []),
                                        (30, 30, 100, 2, [1, 1])):
            inputs = {1: (29, [a]), 3: (29, [b]), 4: (30, [mm])}
            events, _, _ = simulate(e.triple_torque(), inputs=inputs, buttons=[button])
            self.assertEqual([m[0] for m in moves(events)], masks)
        events, _, _ = simulate(e.flipper_sumo(), inputs={3: (29, [60]), 4: (33, [9])})
        self.assertEqual(moves(events), [(6, -15, 45)])
        self.assertEqual(moves(replay("simple-sugo").events), [(9, -15, 60)])
        self.assertEqual(moves(replay("four-wheel-sumo").events), [(6, -15, 45)])

    def test_paired_ultrasonic_deadband_and_no_echo(self):
        for left, right, expected in ((400, 400, []), (350, 400, []), (149, 400, []),
                                      (2550, 400, []), (400, 2550, []),
                                      (349, 400, [-100]), (400, 349, [100])):
            events, _, _ = simulate(e.sambot(), inputs={2: (30, [left]), 4: (30, [right])})
            self.assertEqual([event[4] for event in events if event[0] == "sync"], expected)
