"""Regenerate the multi-language builds in an isolated scratch folder."""
import argparse
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from guides import HERE, MODELS, stages

COUNTS = {
    "roost3r": (84, 302),
    "driving-bas3": (37, 128),
    "droidbot-jr": (13, 150),
    "nxt-rov3r": (39, 150),
    "nxt-driving-base": (9, 73),
    "simple-sugo": (10, 97),
    "sambot": (13, 140),
    "im-possible-too": (16, 231),
    "cor3": (11, 174),
    "homi3": (45, 226),
    "quadcopter": (19, 185),
    "quadcopter/controller": (8, 51),
    "porter": (47, 225),
    "seesaw": (10, 182),
}


def verify(destination, inputs):
    """Only local model sources and the pinned DroidBot Jr inputs are required."""
    assert set(COUNTS) == set(MODELS)
    models = destination / "cad/geometry/models"
    models.mkdir(parents=True)
    shutil.copy(HERE / "assembly.py", models)
    shutil.copy(HERE.parents[1] / "prepare.py", models.parents[1])
    total, links = 0, 0
    for key in MODELS:
        src, out = HERE/key, models/key
        out.mkdir(exist_ok=True, parents=True)
        for name in ("assemble.py", "model.py", "board.py", "steps.json"):
            if (src/name).is_file():
                shutil.copy(src/name, out)
        command = [sys.executable, "-B", "model.py" if key == "roost3r" else "assemble.py"]
        if key == "droidbot-jr":
            command.append(str(inputs))
        subprocess.run(command, cwd=out, check=True)
        for name in ("model.ldr", "sugoeyes.dat", "steps.json"):
            if not (src/name).is_file():
                continue
            # A Git checkout may use CRLF. Compare the actual UTF-8 bytes after normalizing it.
            def content(p):
                return (p/name).read_bytes().replace(b"\r\n", b"\n")
            if content(src) != content(out):
                raise ValueError(("regeneration mismatch", key, name))
        groups = stages(out / "model.ldr")
        count = sum(len(parts) for _, parts in groups)
        assert (len(groups), count) == COUNTS[key], (key, count)
        total += count
        for page in ["BUILD.md", "AUDIT.md"]:
            for target in re.findall(r"\]\(([^)]*)\)", (src/page).read_text(encoding="utf8")):
                if target.startswith(("https://", "http://", "#")):
                    continue
                if not (src / target.split("#")[0]).is_file():
                    raise ValueError(("bad relative link", key, page, target))
                links += 1
    print(f"Verified {total} placements, {links} local links")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path, help="Directory with DroidJR.lxf and ldraw.xml")
    args = parser.parse_args()
    with TemporaryDirectory() as tmp:
        verify(Path(tmp), args.inputs.resolve())
