"""Connection checks on the serialised LDraw file, in Technic hole pitches."""
from dataclasses import dataclass
from math import hypot

from home_steps import Vec
from render import stages


def distance(a, b):
    return hypot(*(a-b))


def close(label, a, b, limit=.005):
    error = distance(a, b)
    if error > limit:
        raise ValueError(f"{label}: {error:.5f} pitch error ({a} vs {b})")


def parallel(label, a, b, limit=.002):
    if hypot(*a.unit().cross(b.unit())) > limit:
        raise ValueError(f"{label}: misaligned axes {a} and {b}")


def match(label, actual, expected, limit=.005):
    """Require one distinct near neighbour per target with no spares."""
    remaining = list(actual)
    for point in expected:
        if not remaining:
            raise ValueError(f"{label}: missing {point}")
        nearest = min(remaining, key=lambda p: distance(p, point))
        close(label, nearest, point, limit)
        remaining.remove(nearest)
    if remaining:
        raise ValueError(f"{label}: unpaired {remaining}")


@dataclass(frozen=True)
class Part:
    stage: int
    pid: str
    colour: int
    p: Vec
    x: Vec
    y: Vec
    z: Vec

    def at(self, x=0, y=0, z=0):
        return self.p + x*self.x + y*self.y + z*self.z


class Model:
    def __init__(self, path):
        self.rows = [
            Part(i, pid, col, Vec(*p)*.05, *(Vec(*rot[k::3]) for k in range(3)))
            for i, (_, rows) in enumerate(stages(path), 1)
            for pid, col, p, rot in rows
        ]

    def parts(self, pid, *steps):
        return [r for r in self.rows if r.pid == str(pid) and (not steps or r.stage in steps)]

    def one(self, pid, *steps):
        part, = self.parts(pid, *steps)
        return part
