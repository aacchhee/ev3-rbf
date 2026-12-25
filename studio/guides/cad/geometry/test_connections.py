"""Exercise each geometry finding with a small synthetic placement."""

import unittest

import numpy as np

from connections import issues


class Parts:
    def title(self, part):
        return part

    def male(self, part):
        return part == "pin"

    def holes(self, part):
        if part == "Beam":
            return [(np.array([4, 0, 0]), np.array([16, 0, 0]))]
        return []

    def samples(self, part):
        if part == "Panel":
            return np.array([[i, 0, 0] for i in range(9, 14)])
        return np.array([[5, 6, 0]])

    def pin_axis(self, part):
        return np.array([[0, 0, 0], [20, 0, 0]])


def placed(part, shift=0):
    transform = np.eye(4)
    transform[1, 3] = shift
    return (1, part, transform)


class ConnectionTests(unittest.TestCase):
    def results(self, *rows):
        return {kind for kind, _, _ in issues(Parts(), rows)}

    def test_strict_findings(self):
        pin, beam, panel = placed("pin"), placed("Beam"), placed("Panel")
        self.assertEqual(self.results(pin, beam), set())
        self.assertEqual(self.results(pin, placed("Beam", 20)), {"no-hole"})
        self.assertEqual(self.results(pin, placed("Beam", 3)), {"no-hole", "crooked"})
        self.assertEqual(self.results(pin, beam, panel), {"solid-plastic"})
        self.assertEqual(self.results(beam, placed("Beam", 4)), {"overlap"})
