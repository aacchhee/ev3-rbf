"""Known Morse vectors, printer raster and release-to-rearm behavior."""

from unittest import TestCase

from examples import workshop
from examples.__main__ import replay
from outcomes import Result
from tests.test_devices import simulate
from tests.test_models import moves


MORSE = (".- -... -.-. -.. . ..-. --. .... .. .--- -.- .-.. -- -. --- .--. --.- .-. ... "
         "- ..- ...- .-- -..- -.-- --..").split()


def send(symbols, enter=True):
    key = []
    for symbol in symbols:
        key.extend([100] * (2 if symbol == "." else 4))
        key.append(0)
    return simulate(workshop.telegraph(), inputs={1: (16, key+[0]*6)}, buttons=[2 if enter else 0])


class Workshop(TestCase):
    def test_every_letter_has_a_distinct_bounded_raster(self):
        letters = set()
        for n, code in enumerate(MORSE, 1):
            events, status, data = send(code)
            self.assertEqual(status[-1], Result.DONE)
            self.assertEqual(data.rows[0][-1], n)
            x = y = pen = 0
            marks = []
            for mask, speed, amount in moves(events):
                delta = amount if speed > 0 else -amount
                if mask == 1:
                    pen += delta
                    if pen:
                        marks.append((x, y))
                elif mask == 2:
                    self.assertEqual(pen, 0)
                    x += delta
                else:
                    self.assertEqual(pen, 0)
                    y += delta
            self.assertTrue(all(0 <= x <= 20 and 0 <= y <= 40 for x, y in marks))
            self.assertEqual((x, y, pen), (0, 50, 0))
            letters.add(tuple(marks))
        self.assertEqual(len(letters), 26)

    def test_invalid_no_enter_or_unreleased_key_does_not_print(self):
        self.assertFalse(moves(send(".-", enter=False)[0]))
        for code in (".....", "----", "..--"):
            self.assertFalse(moves(send(code)[0]))
        for key in (0, 100):
            events, status, data = simulate(workshop.telegraph(), inputs={1: (16, [key]*40)})
            self.assertEqual(status[-1], Result.DONE)
            self.assertEqual(data.rows[0][-1], 0)
            self.assertFalse(moves(events))

    def test_luuma_single_trigger_and_six_releases(self):
        events, _, data = simulate(workshop.luuma(), inputs={1: (16, [100]*12)})
        self.assertEqual(len(moves(events)), 4)
        self.assertEqual(data.rows[-1][-1], 1)
        run = replay("luuma")
        self.assertEqual(run.data.rows[-1][-1], 6)
        for axis in (1, 2, 4):
            self.assertEqual(sum(n if speed > 0 else -n for m, speed, n in moves(run.events)
                                 if m == axis), 0)
        self.assertEqual([v for m, v, n in moves(run.events) if m == 4], [15, -15, -15, 15])

    def test_stalled_carriage_prevents_pen_drop(self):
        events, status, _ = simulate(workshop.telegraph(), inputs={1: (16, [100, 0, 100, 100, 100, 100]+[0]*6)},
                                     buttons=[2], counts=lambda i, ms: 0)
        self.assertEqual(status[2:], [2, Result.NO_ROTATION])
        self.assertEqual(moves(events), [(2, 15, 10)])
