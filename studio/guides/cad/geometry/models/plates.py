"""Render a staged LEGO build using the pinned official library and Node.js."""
import argparse
import json
import math
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from render import stages

HERE = Path(__file__).resolve().parent
CAD = HERE.parents[1]
sys.path.insert(0, str(CAD))
import prepare


def render_jobs(folder, jobs, *, library=None):
    """Render (relative path, eye, placements, previous count, long edge) jobs."""
    folder = Path(folder).resolve()
    name = folder.relative_to(HERE).parts[0]
    entry = next(e for e in json.loads((CAD.parent / "catalogue.json").read_text(encoding="utf8"))
                 if e["id"] == name and e["group"] == "LEGO")
    source = entry.get("modules", {}).get(folder.name, entry["url"])
    jobs = list(jobs)
    outputs = set()
    for path, eye, rows, old, size in jobs:
        target = (folder / path).resolve()
        if not target.is_relative_to(folder) or target.suffix != ".png" or target in outputs:
            raise ValueError(path)
        if not 0 <= old < len(rows) or len(eye) != 3 or not math.hypot(eye[0], eye[2]):
            raise ValueError((path, eye, old))
        outputs.add(target)

    original = prepare.BUILD
    try:
        if library:
            prepare.BUILD = Path(library).resolve()
        with TemporaryDirectory(dir=prepare.BUILD) as tmp:
            prepare.geometry({r[0] for job in jobs for r in job[2]}, prefix=Path(tmp).name + "/")
            subprocess.run(["node", str(HERE / "plates.cjs"), str(Path(tmp) / "cad.json"),
                            str(folder), name, source], input=json.dumps(jobs), text=True, check=True)
    finally:
        prepare.BUILD = original
    for path in outputs:
        data = path.read_bytes()
        if not data.startswith(b"\x89PNG\r\n\x1a\n") or b"Source\0" not in data or b"LDraw.org" not in data:
            raise ValueError(path)


def draw(folder, front=(0, 0, 1), eyes=None, starts=None, *, library=None):
    """One-based camera and first-visible-stage overrides for detached subassemblies."""
    folder = Path(folder).resolve()
    groups = stages(folder / "model.ldr")
    x, _, z = front
    iso = [x - .74*z, -.57, z + .74*x]
    rows, offsets, jobs = [], {}, []
    for n, (_, new) in enumerate(groups, 1):
        offsets[n] = len(rows)
        skip = offsets[(starts or {}).get(n, 1)]
        eye = (eyes or {}).get(n, iso)
        old = len(rows) - skip
        rows.extend(new)
        jobs.append([f"steps/{folder.name}-{n:02}.png", eye, rows[skip:], old, 800])
    for title, eye in (("front", front), ("back", [-x, 0, -z]),
                       ("side", [z, 0, -x]), ("overview", iso)):
        jobs.append([title + ".png", eye, rows, 0, 1000])
    render_jobs(folder, jobs, library=library)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--library", type=Path, help="Directory containing ldraw-library.zip")
    args = parser.parse_args()
    draw(args.folder, library=args.library)
