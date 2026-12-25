"""Helpers for offline pin, axle and bore checks in LDraw coordinates."""
from math import dist


def point(part, *offset):
    """Absolute coordinates of a local point. Omitted components are zero."""
    _, _, origin, matrix = part
    return tuple(origin[i] + sum(matrix[3*i+j]*v for j, v in enumerate(offset)) for i in range(3))


def axis(part, column):
    """Signed world direction of local axis X, Y or Z (columns 0, 1, 2)."""
    return tuple(part[3][column::3])


def find(parts, number, x, y, z):
    matches = [p for p in parts if p[0] == str(number) and dist(p[2], (x, y, z)) < .001]
    assert len(matches) == 1, (number, x, y, z)
    return matches[0]


def mate(a, offset, col, b, other, second):
    """Compare centres and directions of a joint, allowing reversed axes."""
    assert dist(point(a, *offset), point(b, *other)) < .001, (a, b)
    u, v = axis(a, col), axis(b, second)
    assert min(dist(u, v), dist(u, tuple(-x for x in v))) < .00001, (a, b)
