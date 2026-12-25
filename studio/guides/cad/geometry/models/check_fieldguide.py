"""Validate an independent guide, optionally regenerating all plates in a clean directory."""
import argparse
from collections import Counter
from hashlib import sha256
import json
import math
from pathlib import Path
import re
import subprocess
import sys
import tempfile

from render import stages

HERE = Path(__file__).resolve().parent


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def check(key, library):
    root = HERE / key
    doc = (root / "BUILD.md").read_text("utf8")
    steps = json.loads((root / "steps.json").read_text("utf8"))
    rows = json.loads((root / "transforms.json").read_text("utf8"))
    groups = stages(root / "model.ldr")
    require([row for _, group in groups for row in group] == rows, "transform mismatch")
    expected = {"cover.png", "front.png", "back.png", "underside.png"}
    require(len(steps) == doc.count("\n## ") - 1, "stage count")
    start = 0
    for n, (info, (_, group)) in enumerate(zip(steps, groups, strict=True), 1):
        require(info["first"] == start + 1 and info["last"] == start + len(group), n)
        start += len(group)
        require(info["source"] in doc and info["source"].strip(), n)
        for lang, caption in zip(("EN", "NB", "RU", "DE"), info["text"], strict=True):
            require(caption.strip() and f"**{lang}** · {caption}" in doc, (n, lang))
        expected.add(f"steps/{n:02}.png")
        if info.get("focus"):
            expected.add(f"steps/{n:02}-detail.png")
    for part, color, pos, mat in rows:
        for i in range(3):
            for j in range(3):
                dot = math.fsum(a*b for a, b in zip(mat[i::3], mat[j::3]))
                require(abs(dot - (i == j)) < 1e-5, (part, mat))
    parts = (root / "parts.md").read_text("utf8")
    listed = {(p, int(c)): int(q) for q, c, p in
              re.findall(r"^\| (\d+) \| [^|]+ \| [^|]+ \((\d+)\) \| \x60([^\x60]+)\x60", parts, re.M)}
    require(Counter((p, c) for p, c, *_ in rows) == listed, "BOM mismatch")
    for md in root.glob("*.md"):
        for link in re.findall(r"\]\(([^)]+)\)", md.read_text("utf8")):
            if not link.startswith(("http:", "https:", "#")):
                require((root / link.split("#")[0]).is_file(), (md, link))
    require(expected == {p.relative_to(root).as_posix() for p in root.rglob("*.png")}, "plate set")
    for name in expected:
        data = (root / name).read_bytes()
        require(name in doc and all(k in data for k in (b"Copyright\0", b"Source\0", b"License\0")), name)
        require(max(int.from_bytes(data[i:i+4], "big") for i in (16, 20)) >= 750, name)
    if library:
        with tempfile.TemporaryDirectory(dir=library) as tmp:
            dest = Path(tmp)
            subprocess.run([sys.executable, "-B", str(root / "assemble.py"), str(library),
                            "--output", str(dest)], check=True)
            generated = {p.relative_to(dest) for p in dest.rglob("*") if p.is_file()}
            require(generated == {Path(name) for name in expected | {
                "model.ldr", "BUILD.md", "steps.json", "parts.md", "transforms.json",
                "credits.json", "cameras.json"}}, generated)
            for path in sorted(generated):
                require((dest / path).read_bytes() == (root / path).read_bytes(), ("stale", path))
    print(key, len(steps), "stages,", len(rows), "placements,", len(expected), "plates, model SHA256",
          sha256((root / "model.ldr").read_bytes()).hexdigest(), flush=True)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("models", nargs="+")
    cli.add_argument("--replay", type=Path, help="Scratch directory containing the pinned LDraw archive")
    args = cli.parse_args()
    for model in args.models:
        check(model, args.replay)
