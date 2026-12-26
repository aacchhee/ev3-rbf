"""Prepare trusted, separately downloaded source geometry in the ignored build folder."""

from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
BUILD = HERE.parents[2] / "build"
PINS = {
    "discovery.lxf": "4D1126BC182790EB426ED2B62E5DEE7E0B3F336173228F0F0CBF8F4071B40EEF",
    "enterprise.lxf": "AB0214EB6AC32CC4D64E0AB34D467E27DBDDF71D6842347B60D4C60CD060FC0F",
    "ldraw-library.zip": "5AA29AB0E89F8956922EB3CCEE8BDC98B99C1B51F2766CA3419315B9AD210241",
    "ldraw.xml": "3C7F9113D8FB50705BE52784A38A799516C3C8D3209DBDF1CD7DEA3F3E422753",
}


def source(name):
    path = BUILD / name
    if sha256(path.read_bytes()).hexdigest().upper() != PINS[name]:
        raise ValueError(f"Review the changed geometry before updating the pin for {name}")
    return path


def read_robot(name):
    with ZipFile(source(name + ".lxf")) as archive:
        model = ET.fromstring(archive.read("IMAGE100.LXFML"))
    rows = []
    for part in model.findall(".//Part"):
        frame = list(map(float, part.find("Bone").get("transformation").split(",")))
        rows.append([int(part.get("refID")), part.get("designID"), part.get("materials").split(",")[0],
                     [round(v * 25, 2) for v in frame[9:]], [round(v, 4) for v in frame[:9]]])
    return rows


def geometry(ids, *, prefix=""):
    sources = {}
    authors = defaultdict(set)
    with ZipFile(source("ldraw-library.zip")) as archive:
        index = {path.lower(): path for path in archive.namelist()}

        def visit(name):
            name = name.replace("\\", "/").lower()
            if name in sources:
                return
            path = next(index[root + name] for root in ("ldraw/parts/", "ldraw/p/") if root + name in index)
            lines = archive.read(path).decode("utf8", "replace").splitlines()
            sources[name] = [line for line in lines if line.startswith(("1 ", "3 ", "4 "))]
            for line in lines:
                if line.startswith("0 Author: "):
                    authors[line[10:].strip()].add(name)
                if line.startswith("1 "):
                    visit(line.split()[-1])

        for part in sorted(ids):
            visit(part + ".dat")
    (BUILD / f"{prefix}cad.json").write_text(json.dumps(sources), encoding="utf8")
    (BUILD / f"{prefix}cad-credits.json").write_text(json.dumps({k: sorted(v) for k, v in authors.items()}), encoding="utf8")


if __name__ == "__main__":
    parts = json.loads((HERE / "step-parts.json").read_text(encoding="utf8"))
    data = {name: read_robot(name) for name in parts}
    data["t"] = {t.get("ldraw").removesuffix(".dat"): [float(t.get(k)) for k in "tx ty tz ax ay az angle".split()]
                 for t in ET.parse(source("ldraw.xml")).iter("Transformation")}
    (BUILD / "modeldata.json").write_text(json.dumps(data), encoding="utf8")
    geometry({p.split(":")[0].rstrip("gwrd") for rows in parts.values() for row in rows for p in row.split()})
