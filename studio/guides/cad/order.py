"""Extract recorded steps and camera directions from the two pinned LXF guides."""

from collections import Counter
import json
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from prepare import PINS, source, HERE
from drive.redraw import MODELS as DRIVE
from sumo.render import MODELS as SUMO


def frames(node, cameras, default=None):
    camera = default
    count = 0
    for child in node:
        if child.tag == "Camera":
            camera = cameras[child.get("cameraRef")]
        elif child.tag == "Step":
            count += 1
            if camera is None or not child.get("name").endswith(str(count)):
                raise ValueError(child.attrib)
            yield count, child, camera


def read(name, digest):
    filename = "ev3lessons-" + name + ".lxf"
    PINS[filename] = digest.upper()
    with ZipFile(source(filename)) as archive:
        root = ET.fromstring(archive.read("IMAGE100.LXFML"))
    cameras = {}
    for cam in root.findall("Cameras/Camera"):
        x, y, z = map(float, cam.get("transformation").split(",")[6:9])
        cameras[cam.get("refID")] = [round(v, 5) for v in (x, -y, -z)]
    node = root.find("BuildingInstructions/BuildingInstruction")
    expected = Counter(int(p.get("refID")) for p in root.iter("Part"))
    if name == "flipper-sumo":
        # The handset in Step1 is separate. Step2 is the robot.
        node = node.findall("Step")[1]
        del expected[121]
    result = []
    for n, step, eye in frames(node, cameras):
        nested = list(frames(step, cameras, eye))
        refs = [int(p.get("partRef")) for p in step.iter("PartRef")]
        if len(nested) > 1:
            for k, part, angle in nested:
                added = [int(p.get("partRef")) for p in part.iter("PartRef")]
                result.append([f"{n}.{k}", angle, added])
        result.append([str(n), eye, refs])
    if Counter(r for number, _, refs in result if "." not in number for r in refs) != expected:
        raise ValueError("Source step mismatch")
    return result


if __name__ == "__main__":
    data = {
        "triple-torque": read("triple-torque", DRIVE["triple-torque"]),
        "flipper-sumo": read("flipper-sumo", SUMO["flipper-sumo"][0]),
    }
    (HERE / "order.json").write_text("{\n" + ",\n".join(
        '  "' + key + '": [\n    ' + ",\n    ".join(json.dumps(row) for row in rows) + "\n  ]"
        for key, rows in data.items()) + "\n}\n", encoding="utf8", newline="\n")
