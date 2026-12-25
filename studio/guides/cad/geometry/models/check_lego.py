"""Check the nine LEGO builds and seven separate Educator configurations offline.

From this directory run python -B check_lego.py with the pinned archive in build/.
No robot, source manual, external model, network or website checkout is needed.
The fastener test is a coarse screen of selected straight parts in a single pose.
It cannot check insertion order, support or moving mechanisms. The model checks
cover selected joints, mesh projections and sampled poses separately.
"""
from collections import Counter
import json
from math import ceil, dist
from pathlib import Path
import re
from runpy import run_path
import subprocess
import sys
from tempfile import TemporaryDirectory

from plates import prepare
from render import stages

HERE = Path(__file__).resolve().parent
BASE = "driving-base"
ROBOTS = (BASE, "color-sorter", "gyro-boy", "puppy", "robot-arm",
          "gripp3r", "ev3rstorm", "r3ptar", "spik3r")
OPTIONS = ("color-front", "color-down", "touch", "gyro", "ultrasonic", "medium", "cuboid")
# Length in holes. These library parts have centred origins and local X axes.
LENGTHS = {
    "3673": 2, "2780": 2, "43093": 2, "3749": 2, "32062": 2,
    "32054": 3, "6558": 3, "32556": 3, "4519": 3, "6587": 3,
    "87083": 4, "3705": 4, "32073": 5, "59426": 5.5, "3706": 6,
    "44294": 7, "55013": 8, "3707": 8, "60485": 9, "3737": 10, "3708": 12,
}


def check_samples(rows):
    """Look for nearby shaft centres at approximately one-stud intervals."""
    samples = []
    hits = set()
    seats = 0
    for n, (part, _, origin, matrix) in enumerate(rows, 1):
        if part not in LENGTHS:
            continue
        axis = matrix[::3]
        length = LENGTHS[part]
        count = ceil(length)
        for i in range(count):
            offset = (length - 1) * (i / (count - 1) - .5)
            point = [c / 20 + a * offset for c, a in zip(origin, axis)]
            for j, other, k, pos, vector in samples:
                distance = dist(point, pos)
                if distance >= .65:
                    continue
                # The bush end of a 32054 can receive a coaxial axle tip.
                paired = {part: i, other: k}
                tip = (paired.get("43093") == 1 or paired.get("87083") == 0 or
                       paired.get("32062") in (0, 1) or paired.get("4519") in (0, 2) or
                       paired.get("32073") in (0, 4))
                if (paired.get("32054") == 0 and tip and distance < 1e-5
                        and abs(sum(a*b for a, b in zip(axis, vector))) > .99999):
                    seats += 1
                    continue
                hits.add((j, other, n, part))
            samples.append((n, part, i, point, axis))
    return len(samples), seats, sorted(hits)


def check_sleeves(rows):
    """Find an aligned pin or shaft entering each sleeve, joiner or bush."""
    # Half lengths in LDU. Only the slotted sleeve uses its local X axis.
    half = {"62462": 20, "59443": 20, "3713": 10, "6590": 10,
            "32123a": 5, "32123b": 5}
    # 87082 carries a pin at each end and a transverse hole at its centre.
    spans = {**LENGTHS, "87082": 3}
    counts = Counter()
    for number, (pid, _, p, matrix) in enumerate(rows, 1):
        if pid not in half:
            continue
        slotted = pid == "62462"
        counts["sleeves" if slotted else "bushes_and_joiners"] += 1
        axis = matrix[::3] if slotted else matrix[2::3]
        for other, _, q, rot in rows:
            if other not in spans:
                continue
            if abs(sum(x*y for x, y in zip(axis, rot[::3]))) < .99999:
                continue
            along = sum((x-y)*a for x, y, a in zip(q, p, axis))
            if dist(q, [x+along*a for x, a in zip(p, axis)]) > .01:
                continue
            # Half a pitch of nominal axial overlap. This checks alignment
            # only, leaving bore profiles and insertion depth for inspection.
            if abs(along) <= half[pid]+10*spans[other]-10+.01:
                break
        else:
            raise ValueError(("Missing aligned shaft", number, pid, p))
    return counts


def check_manual(folder, count, images):
    key = folder.name
    book = (folder / "BUILD.md").read_text(encoding="utf8")
    for md in folder.glob("*.md"):
        for url in re.findall(r"\]\(([^) #]+)", md.read_text(encoding="utf8")):
            if not url.startswith(("http:", "https:")) and not (folder / url).is_file():
                raise ValueError((md, "broken reference", url))
    for view in ("front", "back", "side", "overview"):
        if not (folder / (view + ".png")).is_file():
            raise ValueError((folder, view))
    data = (folder / "assemblies.yml").read_text(encoding="utf8")
    if f"\n{key}:\n" not in data:
        raise ValueError((key, "chapter name"))
    captions = []
    for line in data.splitlines():
        field, _, value = line.strip().partition(": ")
        if field in ("- title", "text"):
            words = json.loads(value)
            if not (isinstance(words, list) and len(words) == 4 and
                    all(isinstance(w, str) and w.strip() for w in words)):
                raise ValueError((key, line))
            if field == "text":
                captions.append(words)
    plates = re.findall(r"^ +- plate: (\S+)$", data, re.M)
    numbers = [int(n) for n in re.findall(r"^### (\d+)\b", book, re.M)]
    if len(plates) != count or len(captions) != count or numbers != list(range(1, count+1)):
        raise ValueError((key, count, len(plates), len(captions), numbers))
    for i, (plate, words) in enumerate(zip(plates, captions), 1):
        prefix = "color-front" if key == "color-down" and i < 3 else key
        if (plate != f"{prefix}-{i:02}" or not images.get(plate)
                or f"steps/{plate}.png)" not in book or words[0] not in book):
            raise ValueError((key, plate, "plate or English action"))
    if key in ("color-front", "color-down"):
        shared = book.index("*Steps 1–2 are common")
        if not book.index("color-front-02.png)") < shared < book.index("### 3"):
            raise ValueError((key, "shared range"))
    return captions


def check_carrier(front, down):
    """The thin lever's origin stays on the fork as the carrier turns around X."""
    if len(front) != 4 or len(down) != 4 or front[-1][0] != "33299a":
        raise ValueError("Unexpected colour carrier inventory")
    _, _, centre, _ = front[-1]
    for (pid, colour, pos, rot), other in zip(front, down):
        x, y, z = [a-b for a, b in zip(pos, centre)]
        target = [centre[0]+x, centre[1]+z, centre[2]-y]
        # A cross axle is invariant under quarter turns around its own axis.
        matrix = rot if pid == "4519" else rot[:3] + rot[6:] + [-a for a in rot[3:6]]
        # A pitched assembly is rounded to seven decimal places on export.
        if (other[:2] != [pid, colour] or dist(target, other[2]) > 1e-6 or
                dist(matrix, other[3]) > 1e-6):
            raise ValueError(("Carrier quarter turn", pid))


def check_fit(folder):
    """Use each model's tests, including the seven Educator configurations."""
    print(f"Checking {folder.name}", flush=True)
    if folder.name in ("gyro-boy", "spik3r", "ev3rstorm"):
        checks = run_path(str(folder / "checks.py"))
        checks["verify"](folder / "model.ldr")
    else:
        # Keep local imports of assemble and guide isolated across model folders.
        script = "fit.py" if folder.name == BASE else "check_fit.py"
        subprocess.run([sys.executable, "-B", script], cwd=folder, check=True)


def main():
    folders = [HERE / key for key in ROBOTS] + [HERE / BASE / key for key in OPTIONS]
    images = {}
    counts = Counter()
    for key in ROBOTS:
        (HERE / key / "AUDIT.md").read_text(encoding="utf8")
        for image in (HERE / key).rglob("*.png"):
            counts["png"] += 1
            data = image.read_bytes()
            if not (data.startswith(b"\x89PNG\r\n\x1a\n") and b"Source\0" in data
                    and b"LDraw.org" in data and data.endswith(b"IEND\xaeB`\x82")):
                raise ValueError(image)
            if image.parent.name == "steps":
                if image.stem in images:
                    raise ValueError(("duplicate plate", image))
                images[image.stem] = image

    parts, failures, captions = set(), {}, {}
    chassis, carrier = [], []
    for folder in folders:
        key = folder.name
        groups = stages(folder / "model.ldr")
        rows = [row for _, additions in groups for row in additions]
        count = len(groups) + int(key in OPTIONS)
        captions[key] = check_manual(folder, count, images)
        parts.update(row[0] for row in rows)
        if key == BASE:
            chassis = rows
        if key == "color-front":
            carrier = rows
        if key == "color-down":
            check_carrier(carrier, rows)
        mounted = key in OPTIONS and key != "cuboid"
        scene = chassis + rows if mounted else rows
        if len({(p, *pos, *matrix) for p, _, pos, matrix in scene}) != len(scene):
            raise ValueError((key, "duplicate placement"))
        ns, seats, hits = check_samples(scene)
        if seats != {"gyro-boy": 8, "color-sorter": 6, "puppy": 4}.get(key, 0):
            raise ValueError((key, "check stop bush seating", seats))
        if hits:
            failures[key] = hits
        counts["options" if key in OPTIONS else "robots"] += len(rows)
        counts["actions"] += count
        counts["samples"] += ns
        counts["stop_contacts"] += seats
        # Count the chassis sleeves once, irrespective of the installed option.
        counts.update(check_sleeves(rows))
        print(f"{key:15s} {len(rows):3d} refs  {count:2d} actions  "
              f"{ns:3d} samples  {seats} bush contacts  {len(hits)} pairs to inspect")
    if captions["color-front"][:2] != captions["color-down"][:2]:
        raise ValueError("Different captions on the shared sensor carrier")
    if len(images) != counts["actions"] - 2:
        raise ValueError("Unexpected number of shared or unused step images")
    with TemporaryDirectory(dir=prepare.BUILD) as tmp:
        prepare.geometry(parts, prefix=Path(tmp).name + "/")
        resolved = json.loads((Path(tmp) / "cad.json").read_text(encoding="utf8"))
    print(dict(counts), len(images), "step images,", len(resolved), "library files")
    if failures:
        raise ValueError(("Inspect these reference numbers and part IDs", failures))
    for key in ROBOTS:
        check_fit(HERE / key)
    print(f"Passed all {len(ROBOTS)} model checks and {len(OPTIONS)} Educator configurations")


if __name__ == "__main__":
    main()
