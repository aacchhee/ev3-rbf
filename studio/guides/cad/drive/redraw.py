"""Build complete robot views from verified EV3Lessons LXF and LDraw files."""

import json
import argparse
from pathlib import Path
import subprocess
import sys
from xml.etree import ElementTree as ET
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import prepare  # noqa: E402

MODELS = {
    "endeavour": "33E96C36BADEE57228B3426B07C887F081F44F866E5BE3EE7975B9A87C35321F",
    "compact-bot": "6917A0D711539021141568BFFD9074A55A1B764D34868474EC6859E4D81F5EA5",
    "triple-torque": "43B29E57CA5F2A12842629F9AA2C716C4781F9B8C25E929CDB3E34F2715A9710",
}
# The external EV3 housings use the current colour in the LDraw shortcuts.
WHITE_HOUSINGS = {"95646", "95650", "95652", "99380", "74042", "74043", "74665"}


def milestones():
    """Keep each component in its original top-level LXF instruction step."""
    with ZipFile(prepare.source("ev3lessons-triple-torque.lxf")) as archive:
        model = ET.fromstring(archive.read("IMAGE100.LXFML"))
    steps = model.findall("BuildingInstructions/BuildingInstruction/Step")
    order = {}
    for number, step in enumerate(steps, 1):
        if step.get("name") != f"Step{number}":
            raise ValueError(f"Unexpected step name at {number}")
        for part in step.iter("PartRef"):
            ref = int(part.get("partRef"))
            if ref in order:
                raise ValueError(f"Duplicate part reference {ref}")
            order[ref] = number
    if len(steps) != 35 or set(order) != {int(p.get("refID")) for p in model.iter("Part")}:
        raise ValueError("Incomplete assembly sequence")
    return order


def build(droid=False):
    if droid:
        models = {"droidbot-2": "02390CB4FE791BC1C9B69282504F589C57889F14A374C095314D746BB47C5565"}
        input_prefix, prefix = "qabase-", "droid-"
    else:
        models, input_prefix, prefix = MODELS, "ev3lessons-", "drive-"
    prepare.PINS.update({f"{input_prefix}{key}.lxf": pin for key, pin in models.items()})
    mapping = ET.parse(prepare.source("ldraw.xml"))
    aliases = {b.get("lego"): b.get("ldraw").removesuffix(".dat") for b in mapping.iter("Brick")}
    colours = {m.get("lego"): int(m.get("ldraw")) for m in mapping.iter("Material")}
    # The teaching palette's 28 is green. Use the tan swatch for dark tan.
    colours["138"] = 19
    transforms = {t.get("ldraw").removesuffix(".dat"): [
        float(t.get(k)) for k in "tx ty tz ax ay az angle".split()
    ] for t in mapping.iter("Transformation")}

    parts = set()
    data = {}
    for key in models:
        rows = []
        for ref, design, material, position, rotation in prepare.read_robot(input_prefix + key):
            mapped = aliases.get(design, design)
            # LDD shares part 54725 between NXT and EV3. Retain its placement
            # but use the EV3 hub specified by LDraw assembly 95658.
            mesh = "99617c01" if design == "54725" else mapped
            colour = 15 if design in WHITE_HOUSINGS else colours[material]
            rows.append([ref, mesh, colour, position, rotation, transforms[mapped]])
            parts.add(mesh)
        data[key] = rows

    prepare.geometry(parts, prefix=prefix)
    if not droid:
        order = milestones()
        (prepare.BUILD / "drive-steps.json").write_text(json.dumps(order), encoding="utf8")
    (prepare.BUILD / f"{prefix}models.json").write_text(json.dumps(data), encoding="utf8")
    subprocess.run(["node", str(HERE / "render.cjs"), *(["--droid"] if droid else [])], check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--droid", action="store_true", help="Render only the DroidBot 2 comparison")
    build(parser.parse_args().droid)
