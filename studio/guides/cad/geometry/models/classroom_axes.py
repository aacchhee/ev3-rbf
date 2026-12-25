"""Check the centre lines of conventional straight fasteners in classroom poses.

The parts below are centred on local X. The test excludes the first and last
LDraw unit of a shaft, and accepts 1 LDU of error in the closest approach.
It cannot establish bore engagement, swept volume or structural support.
"""
from itertools import combinations
from math import dist
from pathlib import Path

from render import stages

LENGTHS = {
    "2780": 2, "6558": 3, "43093": 2, "3673": 2, "32556": 3,
    "32062": 2, "4519": 3, "3705": 4, "32073": 5, "3706": 6,
    "44294": 7, "3707": 8, "3737": 10, "3708": 12,
}


def dot(a, b):
    return sum(x*y for x,y in zip(a, b))


def inspect(file):
    rods = []
    for step, (_, parts) in enumerate(stages(file), 1):
        for pid, _, pos, rot in parts:
            if pid in LENGTHS:
                rods.append((pid, step, pos, rot[::3], LENGTHS[pid]*10))
    for (p,i,a,u,h), (q,j,b,v,k) in combinations(rods, 2):
        if dist(a,b) > h+k:
            continue
        w = [y-x for x,y in zip(a,b)]
        c = dot(u,v)
        # Closest points on a + s*u and b + t*v, with half lengths h and k.
        if abs(c) > .99999:
            offset = dot(w,u)
            if dist(w, [x*offset for x in u]) > 1 or abs(offset) > h+k-2:
                continue
        else:
            s = (dot(w,u)-c*dot(w,v))/(1-c*c)
            t = s*c-dot(w,v)
            if abs(s) > h-1 or abs(t) > k-1:
                continue
            if dist([x*s for x in u], [d+x*t for d,x in zip(w,v)]) > 1:
                continue
        raise ValueError(f"{file}: check step {i}, {p} at {a} against step {j}, {q} at {b}")
    return len(rods)


if __name__ == "__main__":
    from classroom import MODELS
    root = Path(__file__).resolve().parent
    for folder in MODELS:
        for file in sorted((root / folder).glob("*.ldr")):
            print(folder, file.name, inspect(file), "pin and axle centre lines checked")
