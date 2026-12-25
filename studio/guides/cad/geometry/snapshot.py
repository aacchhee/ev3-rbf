"""Verify, extract or rebuild the source-only CAD snapshot. Python 3.11+."""
import argparse
from collections import defaultdict
from hashlib import sha256
import json
import lzma
from pathlib import Path
import subprocess
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
CAD = HERE.parent
ROOT = CAD.parents[2]
BUILD = ROOT / "build"
IMAGE = HERE / "geometry.json.xz"
MANIFEST = HERE / "manifest.json"
NOTICES = ("CAreadme.txt", "CAlicense.txt", "CAlicense4.txt")
MESHES = ("cad", "animals-cad", "bases-cad", "drive-cad", "droid-cad", "nxt-cad", "sumo-cad")
CONFIG = ("plates", "step-parts", "trays", "cameras", "order", "pages")
LIBRARY = "5aa29ab0e89f8956922eb3ccee8bdc98b99c1b51f2766ca3419315b9ad210241"
MODERN = "0 !LICENSE Licensed under CC BY 4.0 : see CAreadme.txt"
MIXED = "0 !LICENSE Licensed under CC BY 2.0 and CC BY 4.0 : see CAreadme.txt"


def check(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return sha256(data).hexdigest()


def encode(data):
    return json.dumps(data).encode("ascii")


def read(file):
    return json.loads(file.read_bytes())


def part_metadata(geometry):
    archive = BUILD / "ldraw-library.zip"
    check(digest(archive.read_bytes()) == LIBRARY, "Review the changed LDraw library first")
    notices = {}
    with ZipFile(archive) as library:
        index = {name.lower(): name for name in library.namelist()}
        for file in NOTICES:
            (HERE / file).write_bytes(library.read("ldraw/" + file))
        for part, rows in sorted(geometry.items()):
            source = next(index[p + part] for p in ("ldraw/parts/", "ldraw/p/") if p + part in index)
            raw = library.read(source)
            lines = raw.decode("utf8").splitlines()
            check(rows == [s for s in lines if s.startswith(("1 ", "3 ", "4 "))], source)
            author, = [s for s in lines if s.startswith("0 Author: ")]
            licence, = [s for s in lines if s.startswith("0 !LICENSE ")]
            check(licence in (MODERN, MIXED), f"Unreviewed licence in {source}")
            notices[part] = dict(source=source, sha256=digest(raw), title=lines[0],
                                 author=author, licence=licence,
                                 history=[s for s in lines if s.startswith("0 !HISTORY ")])
    return notices


def credits(notices):
    authors = defaultdict(list)
    for key, info in notices.items():
        authors[info["author"].removeprefix("0 Author: ")].append(key)
    result = [
        "# LDraw geometry credits", "",
        "Converted from the [official library](https://library.ldraw.org/library/updates/complete.zip). "
        "The extracted `notices.json` lists the exact path, title, author, history, licence and original "
        "SHA-256 of every part, subpart and primitive. We retained references, triangles and quads "
        "and omitted the edge and comment records from the drawing data.", "",
        "Unmarked entries use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). "
        "A dagger (†) marks mixed [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) and "
        "CC BY 4.0 entries. See [the original notice](CAreadme.txt) for the history cutoff.", ""
    ]
    for author, parts in sorted(authors.items()):
        result += ["## " + author, "", ", ".join(
            f"`{part}`" + ("†" if notices[part]["licence"] == MIXED else "") for part in sorted(parts)
        ), ""]
    return "\n".join(result).encode("utf8")


def assets(data):
    # Reconstitute the exact insertion order and whitespace of prepare.py outputs.
    for stem in MESHES:
        yield stem + ".json", encode({key: data["geometry"][key] for key in data["sets"][stem]})
        yield stem + "-credits.json", encode(data["authors"][stem])
    for key in ("geometry", "views", "notices", "drive-steps", *CONFIG):
        yield key + ".json", encode(data[key])


def build():
    merged, sets, authors = {}, {}, {}
    for stem in MESHES:
        geometry = read(BUILD / (stem + ".json"))
        sets[stem] = list(geometry)
        authors[stem] = read(BUILD / (stem + "-credits.json"))
        for part, lines in geometry.items():
            check(merged.setdefault(part, lines) == lines, f"Geometry differs for {part}")
    notices = part_metadata(merged)
    views = json.loads(subprocess.check_output(["node", HERE / "collect.cjs"], cwd=ROOT))
    gallery = CAD.parent / "lessons"
    existing = {file.relative_to(gallery).as_posix() for file in gallery.glob("cad*/*.png")}
    check(existing == set(views), f"Review changed views: {existing ^ set(views)}")
    data = dict(geometry=merged, sets=sets, authors=authors, views=views, notices=notices)
    data["drive-steps"] = read(BUILD / "drive-steps.json")
    for key in CONFIG:
        data[key] = read(CAD / (key + ".json"))
    for file, content in assets(data):
        if file.endswith(("cad.json", "cad-credits.json", "drive-steps.json")):
            check(content == (BUILD / file).read_bytes(), f"Round trip failed for {file}")
    (HERE / "AUTHORS.md").write_bytes(credits(notices))
    payload = encode(data)
    IMAGE.write_bytes(lzma.compress(payload, preset=6))
    manifest = dict(
        version=1, library_sha256=LIBRARY,
        views=len(views), parts=len(merged), json_sha256=digest(payload),
        extracted={name: digest(content) for name, content in assets(data)},
        files={f: digest((HERE / f).read_bytes()) for f in (*NOTICES, "AUTHORS.md", IMAGE.name)},
        originals={f.name: digest(f.read_bytes()) for f in sorted(BUILD.glob("*.lxf"))
                   if f.stem in ("discovery", "enterprise", "qabase-droidbot-2")
                   or f.stem.startswith("ev3lessons-")},
    )
    MANIFEST.write_bytes((json.dumps(manifest, indent=2) + "\n").encode("utf8"))


def verify():
    manifest = read(MANIFEST)
    check(manifest["version"] == 1 and manifest["library_sha256"] == LIBRARY, "Unknown snapshot")
    for file in (*NOTICES, "AUTHORS.md", IMAGE.name):
        check(digest((HERE / file).read_bytes()) == manifest["files"][file], file)
    payload = lzma.decompress(IMAGE.read_bytes())
    check(digest(payload) == manifest["json_sha256"], "Uncompressed data changed")
    data = json.loads(payload)
    check({name: digest(content) for name, content in assets(data)} == manifest["extracted"],
          "Reconstructed files differ from the manifest")
    geometry, views, notices = data["geometry"], data["views"], data["notices"]
    check(geometry.keys() == notices.keys() and len(geometry) == manifest["parts"], "Missing notices")
    check(credits(notices) == (HERE / "AUTHORS.md").read_bytes(), "Missing author attribution")
    for stem in MESHES:
        for name in data["sets"][stem]:
            info = notices[name]
            author = info["author"].removeprefix("0 Author: ")
            check(name in data["authors"][stem][author] and info["licence"] in (MODERN, MIXED), name)
    for name, lines in geometry.items():
        for line in lines:
            if line.startswith("1 "):
                check(line.split()[-1].replace("\\", "/").lower() in geometry, name)
    check(len(views) == manifest["views"], "Missing views")
    for name, view in views.items():
        for row in view["rows"]:
            check(str(row[0]) + ".dat" in geometry, f"{name}: missing {row[0]}")
            check(len(row) == 2 or len(row) in (3, 4, 5) and len(row[2]) == 3, name)
            if len(row) >= 4:
                check(len(row[3]) == 9, name)
    print(f"Verified {len(geometry)} shapes, {len(views)} views and {len(MESHES)} renderer sets.")
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("build", help="rebuild from local prepared inputs")
    commands.add_parser("verify", help="verify the checked-in snapshot offline")
    commands.add_parser("extract", help="verify and write to a new directory").add_argument("out", type=Path)
    args = parser.parse_args()
    if args.action == "build":
        build()
    data = verify()
    if args.action == "extract":
        args.out.mkdir(parents=True, exist_ok=False)
        for name, content in assets(data):
            (args.out / name).write_bytes(content)
        for name in (*NOTICES, "AUTHORS.md", "README.md", MANIFEST.name):
            (args.out / name).write_bytes((HERE / name).read_bytes())


if __name__ == "__main__":
    main()
