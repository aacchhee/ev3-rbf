"""Keep a local, offline copy of the inputs needed to reconstruct robot views.

After preparing all model families as described in the CAD guides, run
`python -B studio/guides/cad/archive.py` at the repository root. Each snapshot
under the Git-ignored cad-archive/ mirrors the original relative paths. It
includes the original LXF models, complete LDraw library and mapping, generated
geometry and poses, and hand-authored placements and camera choices. Some
photographed assemblies have only detail views, not a full digital model.

Each distinct set of inputs gets a new snapshot. A repeat checks existing
copies without replacing anything. Run with --verify to check every saved
snapshot even after cleaning build/. A complete snapshot has a manifest.json
with byte sizes and SHA-256 hashes. The script never downloads or publishes.
"""

import argparse
from hashlib import sha256
import json
from pathlib import Path
from runpy import run_path
import shutil


CAD = Path(__file__).resolve().parent
ROOT = CAD.parents[2]
ARCHIVE = ROOT / "cad-archive"
GEOMETRY = ("", "animals-", "bases-", "drive-", "droid-", "nxt-", "sumo-")
POSES = ("modeldata.json", "drive-models.json", "drive-steps.json",
         "droid-models.json", "nxt-poses.json", "sumo-robots.json")


def original_pins():
    """Reuse the same accepted source hashes as the model preparation scripts."""
    pins = dict(run_path(str(CAD / "prepare.py"))["PINS"])
    # Drive stores a hash, Sumo (hash, bricks, parts), NXT (bricks, parts, hash).
    for script, index in (("drive/redraw.py", None), ("sumo/render.py", 0), ("nxt/prepare.py", 2)):
        for name, spec in run_path(str(CAD / script))["MODELS"].items():
            pins[f"ev3lessons-{name}.lxf"] = spec if index is None else spec[index]
    # The DroidBot hash is local to drive/redraw.py's build(droid=True).
    pins["qabase-droidbot-2.lxf"] = "02390CB4FE791BC1C9B69282504F589C57889F14A374C095314D746BB47C5565"
    return pins


def fingerprint(path):
    digest = sha256()
    size = 0
    with path.open("rb") as stream:
        while chunk := stream.read(1024 * 1024):
            size += len(chunk)
            digest.update(chunk)
    return {"bytes": size, "sha256": digest.hexdigest()}


def inventory():
    pins = original_pins()
    names = [*pins, *POSES]
    for prefix in GEOMETRY:
        names.extend([prefix + "cad.json", prefix + "cad-credits.json"])
    paths = [ROOT / "build" / name for name in names]
    # Several placements live only in the drawing code, including the photo details.
    for folder in ("", "animals", "bases", "drive", "nxt", "sumo"):
        paths.extend(p for p in (CAD / folder).iterdir() if p.suffix in {".cjs", ".json", ".py", ".md"})
    lessons = CAD.parent / "lessons"
    paths.extend(lessons.glob("cad-*/*.md"))
    paths.extend([lessons / "README.md", lessons / "COVERS.md", lessons / "DRAWING-AUDIT.md", lessons / "ev3lessons/CREDITS.md"])
    files = {}
    for path in paths:
        if not path.is_file() or path.resolve() != path:
            raise ValueError(f"Missing or redirected source file: {path}")
        if path.suffix == ".json":
            json.loads(path.read_bytes())
        record = fingerprint(path)
        if path.name in pins and record["sha256"] != pins[path.name].lower():
            raise ValueError(f"Source differs from reviewed hash: {path}")
        files[path.relative_to(ROOT).as_posix()] = record
    return (json.dumps(files, sort_keys=True, indent=2) + "\n").encode()


def verify(folder):
    if folder.resolve() != folder or not (folder / "manifest.json").is_file():
        raise ValueError(f"Incomplete or redirected snapshot: {folder}")
    manifest = (folder / "manifest.json").read_bytes()
    if sha256(manifest).hexdigest()[:16] != folder.name:
        raise ValueError(f"Manifest mismatch in {folder}")
    files = json.loads(manifest)
    for relative, expected in files.items():
        path = folder / relative
        if not path.resolve().is_relative_to(folder) or fingerprint(path) != expected:
            raise ValueError(f"Archive mismatch: {path}")
    print(f"Verified {folder.name}: {len(files)} files, {sum(f['bytes'] for f in files.values()):,} bytes")


def save():
    manifest = inventory()
    folder = ARCHIVE / sha256(manifest).hexdigest()[:16]
    if folder.exists():
        verify(folder)
        return
    files = json.loads(manifest)
    needed = sum(f["bytes"] for f in files.values()) + len(manifest)
    if shutil.disk_usage(ROOT).free < needed + 1024 * 1024:
        raise OSError(f"Insufficient space for {needed:,} bytes plus filesystem overhead")
    ARCHIVE.mkdir(exist_ok=True, mode=0o700)
    folder.mkdir(mode=0o700)
    for relative, expected in files.items():
        dest = folder / relative
        dest.parent.mkdir(parents=True, exist_ok=True)
        with (ROOT / relative).open("rb") as src, dest.open("xb") as dst:
            shutil.copyfileobj(src, dst)
        if fingerprint(dest) != expected:
            raise ValueError(f"Copy differs from source inventory: {dest}")
    with (folder / "manifest.json").open("xb") as out:
        out.write(manifest)
    verify(folder)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true", help="Check saved copies without the original inputs")
    args = parser.parse_args()
    if ARCHIVE.resolve() != ARCHIVE:
        parser.error("The archive directory must not redirect elsewhere")
    if args.verify:
        snapshots = sorted(p for p in ARCHIVE.glob("*") if p.is_dir())
        if not snapshots:
            parser.error("No snapshots found")
        for snapshot in snapshots:
            verify(snapshot)
    else:
        save()
