"""Render the two EV3Lessons sumo models from local files. No network access."""
import json
import subprocess
import sys
from collections import Counter
from hashlib import sha256
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parent))
from prepare import BUILD, geometry, source

# Each tuple specifies the LXF hash, number of bricks and number of individual parts.
MODELS = {
    "four-wheel-sumo": ("dda887f39aa139eb45f073399d44ff6f5ffb80b10af0657013cdc8474c16c581", 169, 171),
    "flipper-sumo": ("07e25135cf7680b9e4682387d4bb4ef2c4cc36e7228e42222c728d03ff6e2009", 114, 122),
}
# Map the outer material to the renderer palette. The individual LDraw files
# provide the other colours of the electronic assemblies.
COLOURS = {1: 15, 5: 19, 21: 4, 23: 1, 24: 14, 26: 0, 40: 47, 106: 25, 138: 28,
           194: 71, 199: 72, 208: 151}
WHITE_SHELL = {"74042", "74043", "95650", "95654"}


def read_model(name, aliases, transforms):
    path = BUILD / f"ev3lessons-{name}.lxf"
    digest, bricks, parts = MODELS[name]
    if sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f"Review the changed model before updating its hash: {name}")
    with ZipFile(path) as archive:
        root = ET.fromstring(archive.read("IMAGE100.LXFML"))
    parts_in_file = root.findall("./Bricks/Brick/Part")
    rows = {}
    for part in parts_in_file:
        ref = int(part.attrib["refID"])
        design = part.attrib["designID"]
        mapped = aliases.get(design, design)
        # LDD shares the output drive between NXT and EV3. Use the hub
        # from LDraw's 95658 assembly on EV3 and its original LDD pose.
        shape = "99617c01" if name == "flipper-sumo" and design == "54725" else mapped
        colour = 15 if design in WHITE_SHELL else COLOURS[int(part.attrib["materials"].split(",")[0])]
        bone, = part.findall("Bone")
        pose = [float(v) for v in bone.attrib["transformation"].split(",")]
        rows[ref] = [shape, colour, pose, transforms[mapped]]
    if (len(root.findall("./Bricks/Brick")) != bricks or len(parts_in_file) != parts
            or sorted(rows) != list(range(parts))):
        raise ValueError(f"Missing or duplicate parts in {name}")
    stages = []
    steps = root.findall("./BuildingInstructions/BuildingInstruction/Step")
    if name == "flipper-sumo":
        used = Counter(int(n.attrib["partRef"]) for n in root.iter("PartRef"))
        if used != Counter(rows.keys()) or len(steps) != 2 or len(steps[1].findall("Step")) != 44:
            raise ValueError("Flipper assembly steps changed")
        if steps[0].find("PartRef").attrib["partRef"] != "121" or rows[121][0] != "72156":
            raise ValueError("Expected the remote handset in step 1")
        for i, step in enumerate(steps[1].findall("Step"), 1):
            if step.get("name") != f"Step2Substep{i}":
                raise ValueError("Flipper substeps out of order")
            stages.append([int(n.attrib["partRef"]) for n in step.iter("PartRef")])
        if sorted(ref for stage in stages for ref in stage) != list(range(121)):
            raise ValueError("The robot must use every part except the remote")
    elif steps:
        raise ValueError("Review the new 4WD assembly sequence")
    return {"rows": [rows[i] for i in range(parts)], "stages": stages}


def main():
    mapping = ET.parse(source("ldraw.xml"))
    # Export rules use the last Brick entry for each LEGO ID. Keep motor
    # cases, shafts and hubs separate so their source rotations are preserved.
    aliases = {n.attrib["lego"]: n.attrib["ldraw"].removesuffix(".dat")
               for n in mapping.iter("Brick")}
    transforms = {
        n.attrib["ldraw"].removesuffix(".dat"): [float(n.attrib[k]) for k in "tx ty tz ax ay az angle".split()]
        for n in mapping.iter("Transformation")
    }
    robots = {name: read_model(name, aliases, transforms) for name in MODELS}
    geometry({row[0] for robot in robots.values() for row in robot["rows"]}, prefix="sumo-")
    (BUILD / "sumo-robots.json").write_text(json.dumps(robots), encoding="utf8")
    subprocess.run(["node", str(HERE / "draw.cjs")], check=True)


if __name__ == "__main__":
    main()
