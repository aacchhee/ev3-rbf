"""Turn a manual 54-sticker scan into a checked face-turn plan on the PC."""

import csv
from math import dist

FACES = "URFDLB"
SOLVED = "".join(face * 9 for face in FACES)
# Outside normal, right and down as seen by a person facing each side.
X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)


def neg(v):
    return tuple(-x for x in v)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def clockwise(v, n):
    x, y, z = v
    a, b, c = n
    t = dot(v, n)
    return (a*t + y*c - z*b, b*t + z*a - x*c, c*t + x*b - y*a)


def moves():
    frames = [(Y, X, Z), (X, neg(Z), neg(Y)), (Z, X, neg(Y)),
              (neg(Y), X, neg(Z)), (neg(X), Z, neg(Y)), (neg(Z), neg(X), neg(Y))]
    slots = []
    for normal, right, down in frames:
        for row in (-1, 0, 1):
            for col in (-1, 0, 1):
                position = tuple(n + col*r + row*d for n, r, d in zip(normal, right, down))
                slots.append((position, normal))
    for face, (axis, _, _) in zip(FACES, frames):
        sources = list(range(54))
        for i, (p, n) in enumerate(slots):
            if dot(p, axis) == 1:
                sources[slots.index((clockwise(p, axis), clockwise(n, axis)))] = i
        permutation = list(range(54))
        for suffix in ("", "2", "'"):
            permutation = [permutation[i] for i in sources]
            yield face + suffix, permutation


MOVES = dict(moves())


def apply(state, turns):
    for turn in turns:
        if turn not in MOVES:
            raise ValueError("expected face turns in URFDLB notation")
        state = "".join(map(state.__getitem__, MOVES[turn]))
    return state


def _nearby(state):
    paths = {state: ()}
    layer = [state]
    for _ in range(3):
        following = []
        for here in layer:
            for step in MOVES:
                other = apply(here, (step,))
                if other not in paths:
                    paths[other] = paths[here] + (step,)
                    following.append(other)
        layer = following
    return paths


def solve(state):
    """Meet in the middle for short scrambles. Use optional Kociemba for longer ones."""
    if (len(state) != 54 or state[4::9] != FACES or any(state.count(f) != 9 for f in FACES)):
        raise ValueError("need nine stickers per face and centers in URFDLB order")
    start, goal = _nearby(state), _nearby(SOLVED)
    common = start.keys() & goal.keys()
    if common:
        join = min(common, key=lambda s: (len(start[s]) + len(goal[s]), s))
        reverse = tuple(t[0] + {"": "'", "'": "", "2": "2"}[t[1:]] for t in reversed(goal[join]))
        turns = start[join] + reverse
    else:
        try:
            import kociemba
        except ImportError:
            raise ValueError("check the scan or install optional kociemba for deeper scrambles") from None
        turns = tuple(kociemba.solve(state).split())
    if apply(state, turns) != SOLVED:
        raise ValueError("solution does not match the scanned state")
    return turns


def plan(turns):
    """Orient the specified face down before each twist. No actuator calibration assumed."""
    orientation = "UDFLBR"
    for turn in turns:
        if turn not in MOVES:
            raise ValueError("unknown face turn")
        actions = (("flip", "flip"), (), ("half", "flip"), ("left", "flip"),
                   ("flip",), ("right", "flip"))[orientation.index(turn[0])]
        for action in actions:
            if action == "flip":
                orientation = "".join(orientation[i] for i in (2, 4, 1, 3, 0, 5))
            else:
                for _ in range({"left": 1, "right": 3, "half": 2}[action]):
                    orientation = "".join(orientation[i] for i in (0, 1, 5, 2, 3, 4))
        if orientation[1] != turn[0]:
            raise ValueError("unexpected face on turntable")
        yield turn, actions, {"": -270, "2": 540, "'": 270}[turn[1:]]


def _rgb(path, length):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    try:
        if len(rows) != length or any(int(row["n"]) != i for i, row in enumerate(rows)
                                     if length > 1):
            raise ValueError("missing or out of order stickers")
        result = [tuple(int(row[key]) for key in ("red", "green", "blue")) for row in rows]
    except (KeyError, TypeError, ValueError):
        raise ValueError("check the row count, sticker indices and RGB columns") from None
    if any(not 0 <= x <= 1023 for sample in result for x in sample):
        raise ValueError("RGB outside the EV3 raw range")
    return result


def classify(scan, white):
    """Normalize raw colors using the white point, then compare to face centers."""
    reference = _rgb(white, 1)[0]
    if not all(reference):
        raise ValueError("invalid white point")
    samples = [tuple(v / scale for v, scale in zip(row, reference)) for row in _rgb(scan, 54)]
    centers = samples[4::9]
    result = []
    for color in samples:
        nearest = sorted((dist(color, center), face) for center, face in zip(centers, FACES))
        if nearest[0][0] >= 0.9 * nearest[1][0]:
            raise ValueError("ambiguous sticker. Check lighting and repeat the scan")
        result.append(nearest[0][1])
    return "".join(result)
