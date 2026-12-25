"""Export the eleven cover assemblies from geometry.json.xz, or compare with --check.

Run with Python 3.11+. No converter or installed parts library is needed to export.
The resulting LDraw models reference parts from the official LDraw library.
"""
import argparse
from decimal import Decimal
from hashlib import sha256
import json
import lzma
from math import isfinite
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
SOURCE = "https://ev3lessons.com/RobotDesigns/instructions/"
SESHANS = "Sanjay Seshan and Arvind Seshan"
# Catalogue ID -> original name, designer, LXF filename, reference count, cover notes.
MODELS = {
    "enterprise": ("Enterprise", SESHANS, "enterprise.lxf", 117,
                   "The EV3 motors and switch use complete LDraw assemblies."),
    "discovery": ("Discovery", SESHANS, "discovery.lxf", 153,
                  "The medium motor uses a separate hub turned 45 degrees to follow the axle."),
    "endeavour": ("Endeavour", SESHANS, "Endeavour.lxf", 88,
                  "The source has a caster socket without a metal ball."),
    "compact-bot": ("Compact Bot", "Brian Wheeler, Hoosier Girlz", "compact-bot_ball-caster.lxf", 108,
                    "The ball-caster variant includes a socket without the ball and eight plug ends."),
    "triple-torque": ("Triple Torque Battlebot", "David Luders", "TripleTorqueBattlebot.lxf", 132,
                      "Both gear sizes are black. The centre motor hub and twelve plugs retain their source poses."),
    "droidbot-2": ("DroidBot 2.0", SESHANS, "droidbot2.lxf", 218,
                   "The gyro stays in place. We moved the caster one stud rearward and added a pin.\n"
                   "Check the pin type against XCode Monks' photographs on pages 106-110.\n"
                   + SOURCE + "droidbot2instructions.pdf#page=106"),
    "nxt-camp-bot": ("NXT Camp Bot", "Sam Last", "campbotNXT.lxf", 54,
                     "The two red feet retain a height difference of 2 LDraw units. Check for rocking."),
    "nxtbot": ("NXTBot", "Tim, Team Cassapeia", "NXTBot.lxf", 134,
               "Includes the ten NXT plug ends. LDraw flags touch button 55968 as 'Needs Work'."),
    "cyberbot": ("Cyberbot", SESHANS, "cyberbot.lxf", 108,
                 "The loose five-part colour sensor module has no recorded attachment and is omitted.\n"
                 "LDraw flags NXT touch button 55968 as 'Needs Work'."),
    "four-wheel-sumo": ("4WD Sumo Bot", "Sam Last", "4WheelDriveSumoBot.lxf", 171,
                        "Preserves the NXT controller, light sensor and separate motor hubs."),
    "flipper-sumo": ("Flipper SumoBot", "David Luders", "Flipper.lxf", 121,
                     "The loose handset is omitted. Plug positions follow the original wiring.\n"
                     "The official 32198.dat redirects to 32198a.dat."),
}


def snapshot():
    folder = HERE.parent
    manifest = json.loads((folder / "manifest.json").read_bytes())
    archive = folder / "geometry.json.xz"
    packed = archive.read_bytes()
    if sha256(packed).hexdigest() != manifest["files"][archive.name]:
        raise ValueError("Geometry archive differs from its manifest")
    payload = lzma.decompress(packed)
    if sha256(payload).hexdigest() != manifest["json_sha256"]:
        raise ValueError("Unpacked geometry differs from its manifest")
    data = json.loads(payload, parse_float=Decimal)
    covers = {p: scene for p, scene in data["views"].items() if p.startswith("cad-covers/")}
    if covers.keys() != {f"cad-covers/{key}.png" for key in MODELS}:
        raise ValueError("Review changed cover inventory")
    return covers, data["notices"]


def rotation(matrix):
    """The LXF rotations include rounding in the fourth decimal place."""
    a, b, c, d, e, f, g, h, i = matrix
    det = a*(e*i-f*h) - b*(d*i-f*g) + c*(d*h-e*g)
    tolerance = Decimal("0.0001")
    if abs(det - 1) > tolerance:
        return False
    return all(abs(sum(matrix[3*r+k]*matrix[3*s+k] for k in range(3)) - int(r == s))
               <= tolerance for r in range(3) for s in range(r, 3))


def model(key, scene, notices):
    title, author, file, count, notes = MODELS[key]
    rows = scene["rows"]
    if len(rows) != count:
        raise ValueError(f"{key} should contain {count} references")
    lines = [
        f"0 {title} - Brick Studio cover assembly",
        "0 Name: model.ldr",
        f"0 Author: Brick Studio, after {author}",
        "0 // Original design (c) 2020 EV3Lessons.com",
        "0 // " + SOURCE + file,
        "0 // Adaptation under CC BY-NC-SA 4.0 https://creativecommons.org/licenses/by-nc-sa/4.0/",
        f"0 // LXF placements converted to LDraw for cad-covers/{key}.png with simplified colours.",
        "0 // Part shapes remain under the LDraw library terms https://library.ldraw.org/",
        "0 // Reference pose only. No flexible cable runs or physical fit verification.",
        *("0 // " + line for line in notes.splitlines()),
    ]
    seen = set()
    for n, (part, colour, origin, matrix, *_) in enumerate(rows, 1):
        name = f"{part}.dat"
        if (not re.fullmatch(r"[0-9a-z]+\.dat", name)
                or notices[name]["source"].lower() != "ldraw/parts/" + name
                or type(colour) is not int or colour < 0 or len(origin) != 3
                or not all(map(isfinite, (*origin, *matrix))) or not rotation(matrix)):
            raise ValueError(f"{key} has an invalid placement at row {n}")
        identifier = (name, *origin)
        if identifier in seen:
            raise ValueError(f"{key} repeats {name} at {origin}")
        seen.add(identifier)
        # Preserve the snapshot decimals, even for small values written with an exponent.
        pose = " ".join(format(Decimal(x), "f") for x in (*origin, *matrix))
        lines.append(f"1 {colour} {pose} {name}")
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="report missing or stale models without writing")
    args = parser.parse_args()
    covers, notices = snapshot()
    outputs = {HERE / key / "model.ldr": model(key, covers[f"cad-covers/{key}.png"], notices)
               for key in MODELS}
    if args.check:
        stale = [str(path.relative_to(HERE)) for path, content in outputs.items()
                 if not path.is_file() or path.read_text(encoding="utf8") != content]
        if stale:
            raise SystemExit("Missing or changed exports: " + ", ".join(stale))
    else:
        for path, content in outputs.items():
            path.parent.mkdir(exist_ok=True)
            path.write_text(content, encoding="utf8", newline="\n")
    count = sum(len(scene["rows"]) for scene in covers.values())
    print(f"{'Verified' if args.check else 'Exported'} {len(outputs)} cover models, {count} references.")


if __name__ == "__main__":
    main()
