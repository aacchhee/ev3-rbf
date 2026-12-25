"""Extract credited placement records from the offline OMR 3D View download."""
from base64 import b64decode
from hashlib import sha256
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
SHA = "b3137281cd1b7ec69c7dc04b7c47e4909db98c876a00a876835dbc580d356f21"


def extract(file):
    data = file.read_bytes()
    if file.suffix.lower() == ".json":
        data = b64decode(json.loads(data)["31313-1_Spike3r.mpd"].split(",", 1)[1])
    if sha256(data).hexdigest() != SHA:
        raise ValueError("Different WebGL MPD. Check its licence and all row selections first.")
    out = ["# SPIK3R by Philippe Hurbain [Philo], adapted by ev3-rbf contributors.",
           "# https://library.ldraw.org/omr/sets/1018 (OMR 1215 and 1530)",
           "# CC BY 2.0 https://creativecommons.org/licenses/by/2.0/",
           "# Selected placements only. Omitted cables, sticker shapes and embedded library.",
           "# Row number within section, colour, XYZ, orientation, part or subassembly."]
    for section in data.decode("latin1").split("0 FILE ")[1:]:
        name, *lines = section.splitlines()
        if not name.endswith(".ldr") or "Cable" in name or not name.startswith("31313 - "):
            continue
        if not any(s.startswith("0 !LICENSE Redistributable under CCAL version 2.0") for s in lines):
            raise ValueError(name)
        out.extend(["", "[" + name[8:-4] + "]"])
        for n, line in enumerate(s for s in lines if s.startswith("1 ")):
            *fields, target = line.split(" ", 14)
            if "Cable" in target:
                continue
            part = target.removeprefix("31313 - ").removesuffix(".ldr").removesuffix(".dat")
            part = {"64391d01": "64391", "64683d01": "64683"}.get(part, part)
            out.append(" ".join([str(n), *fields[1:], part]))
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    (HERE / "selection.txt").write_text(extract(Path(sys.argv[1])), encoding="utf8", newline="\n")
