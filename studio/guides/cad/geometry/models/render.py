"""Check six reference assemblies. Optionally render the review plates from a pinned library."""
import argparse
import json
import math
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
EYES = {
    "driving-bas3": [-.82, -.55, 1],
    "nxt-rov3r": [-.82, -.55, 1],
    "roost3r": [.72, -.42, 1],
    "east3r-bunny": [.76, -.45, 1],
    "wytch3": [.49, -.32, -1],
    "track3r": [-.65, -.5, -1],
}
TRACKED = {"wytch3": 38, "track3r": 28}
COMMON = 23


def stages(path):
    blocks = path.read_text(encoding="utf-8-sig").split("\n0 STEP\n")
    result, seen = [], set()
    for block in blocks:
        rows, text = [], []
        for line in block.splitlines():
            if not line or line.startswith("0 "):
                if line.startswith("0 // "):
                    text.append(line[5:])
                continue
            fields = line.split()
            if len(fields) != 15 or fields[0] != "1" or not re.fullmatch(r"[a-z0-9_]+(?:-[a-z0-9_]+)*\.dat", fields[-1]):
                raise ValueError((path, line))
            pid = fields[-1][:-4]
            values = list(map(float, fields[2:-1]))
            pos, rot = values[:3], values[3:]
            key = (pid, *values)
            if not all(map(math.isfinite, values)) or key in seen:
                raise ValueError((path, line))
            seen.add(key)
            # The MPD stretches only the local X of some straight rubber segments.
            cols = [rot[i::3] for i in range(3)]
            lengths = [math.hypot(*v) for v in cols]
            for i, length in enumerate(lengths):
                expected = 1.01 if pid == "53992k01" and i == 0 and length > 1.005 else 1.
                if abs(length-expected) > .001:
                    raise ValueError(("scale", path, line))
            a,b,c,d,e,f,g,h,i = rot
            det = a*(e*i-f*h) - b*(d*i-f*g) + c*(d*h-e*g)
            if abs(det-math.prod(lengths)) > 1e-5:
                raise ValueError(("skew or reflection", path, line))
            rows.append([pid, int(fields[1]), pos, rot])
        if not rows:
            raise ValueError(("empty stage", path))
        result.append((text, rows))
    return result


def pose(robot, n):
    if n <= 4:
        return [-.85, -.85, 1]
    if n <= 14:
        return [-.24, -.65, 1 if n<=9 else -1]
    if n <= 21:
        return [-.75, -.5, -1]
    if n <= 23:
        return [.9, -.5, -1]
    if robot == "track3r":
        return [.5, -.48, 1 if n == 24 else -1] if n < 26 else [-1, -.56, -1]
    if n <= 27:
        return [-.75, -.5, -1]
    if n <= 30:
        return [.28, -.36, -1]
    if n <= 34:
        return [-.36, -.74, -1]
    return [.77, -.32, -1]


def scenes():
    common = stages(HERE / "tracked-base/chassis.ldr")
    if len(common) != COMMON:
        raise ValueError("Shared chassis length changed")
    for robot, eye in EYES.items():
        groups = stages(HERE / robot / "model.ldr")
        rows = []
        if robot in TRACKED:
            if len(groups) != TRACKED[robot]:
                raise ValueError(("step count", robot))
            for n, ((_, a), (_, b)) in enumerate(zip(common, groups), 1):
                if a != b:
                    raise ValueError(("chassis differs", robot, n))
        for n, (_, additions) in enumerate(groups, 1):
            count = len(rows)
            rows.extend(additions)
            if robot not in TRACKED or (n <= COMMON and robot != "track3r"):
                continue
            sub = "tracked-base" if n <= COMMON else robot
            # Draw detached assemblies on their own until the step where they mount.
            first = next((a for a,b in ((5,8),(10,13),(16,19),(22,22),(26,27))
                          if a <= n <= b and (a < 24 or robot == "track3r")), 1)
            skip = sum(len(parts) for _, parts in groups[:first-1])
            yield [f"{sub}/steps/{robot}-reference-{n:02}.png", pose(robot,n), rows[skip:], count-skip, 800]
        print(f"{robot}: {len(rows)} placements")
        yield [f"{robot}/{robot}-reference.png", eye, rows, 0, 1000]


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--render", type=Path, metavar="LIBRARY_DIR",
                     help="Use ldraw-library.zip in this folder. Writes temporary mesh data there.")
    args = cli.parse_args()
    jobs = list(scenes())
    if args.render:
        sys.path.insert(0, str(HERE.parents[1]))
        import prepare
        prepare.BUILD = args.render.resolve()
        prepare.geometry({r[0] for job in jobs for r in job[2]}, prefix="review-")
        subprocess.run(["node", str(HERE / "render.cjs"), str(prepare.BUILD / "review-cad.json")],
                       input=json.dumps(jobs), text=True, check=True)
    for path,*_ in jobs:
        data = (HERE / path).read_bytes()
        if not data.startswith(b"\x89PNG\r\n\x1a\n") or b"License\0https://creativecommons.org/" not in data:
            raise ValueError(("invalid review plate", path))
    print(f"Checked {len(jobs)} credited plates, including {COMMON} shared stages")


if __name__ == "__main__":
    main()
