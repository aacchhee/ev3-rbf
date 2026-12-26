"""Map each source LXF part, including hubs, buttons and plugs, to LDraw geometry."""

from hashlib import sha256
import json
from pathlib import Path
from runpy import run_path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
BUILD = HERE.parents[3] / "build"
shared = run_path(str(HERE.parent / "prepare.py"))
MODELS = {
    "nxt-camp-bot": (52, 54, "a343b0573f8825fd8c68746d6623590c195e3d9ce4e75911cb8bb8bc6ca92c55"),
    "nxtbot": (125, 134, "98f1fbbb5b45d7e4cf4b200a035d59c50dc8be4c8cf414a60d186d967d1c9c3d"),
    "cyberbot": (109, 113, "7c7ddd504d8720c3f0003bfa37701b64d4e8232d12990792b333bb411a065a1c"),
}


def convert(name, mapping, colors, transforms):
    bricks, expected, checksum = MODELS[name]
    path = BUILD / f"ev3lessons-{name}.lxf"
    if sha256(path.read_bytes()).hexdigest() != checksum:
        raise ValueError(f"Recheck the original drawing before updating the hash for {name}")
    with ZipFile(path) as archive:
        root = ET.fromstring(archive.read("IMAGE100.LXFML"))
    if len(root.findall(".//Brick")) != bricks or len(root.find("BuildingInstructions")):
        raise ValueError(f"Unexpected structure in {name}")
    # Each separate RigidSystem in the source has its own physical assembly.
    systems = []
    for system in root.findall("./RigidSystems/RigidSystem"):
        systems.append([int(ref) for body in system.findall("Rigid")
                        for ref in body.get("boneRefs").split(",")])
    parts = {}
    for part in root.findall(".//Part"):
        ref, design = int(part.get("refID")), part.get("designID")
        file = mapping.get(design, design + ".dat")
        color = colors[part.get("materials").split(",")[0]]
        frame, = part.findall("Bone")
        pose = [float(v) for v in frame.get("transformation").split(",")]
        bone = int(frame.get("refID"))
        parts[bone] = [ref, file.removesuffix(".dat"), color, pose, transforms[file]]
    refs = [ref for system in systems for ref in system]
    if (len(parts) != expected or len({p[0] for p in parts.values()}) != expected
            or len(refs) != expected or set(refs) != set(parts)):
        raise ValueError(f"Missing or repeated LXF refs in {name}")
    if [len(s) for s in systems] != ([108, 5] if name == "cyberbot" else [expected]):
        raise ValueError(f"Unexpected assembly grouping in {name}")
    print(f"{name}: {bricks} bricks, {len(parts)} parts, assembly sizes {[len(s) for s in systems]}")
    return [[parts[bone] for bone in sorted(system)] for system in systems]


def prepare():
    xml = ET.parse(shared["source"]("ldraw.xml"))
    mapping = {t.get("lego"): t.get("ldraw") for t in xml.iter("Brick")}
    colors = {t.get("lego"): int(t.get("ldraw")) for t in xml.iter("Material")}
    transforms = {t.get("ldraw"): [float(t.get(k)) for k in "tx ty tz ax ay az angle".split()]
                  for t in xml.iter("Transformation")}
    models = {name: convert(name, mapping, colors, transforms) for name in MODELS}
    ids = {p[1] for robot in models.values() for assembly in robot for p in assembly}
    shared["geometry"](ids, prefix="nxt-")
    (BUILD / "nxt-poses.json").write_text(json.dumps(models), encoding="utf8")


if __name__ == "__main__":
    prepare()
