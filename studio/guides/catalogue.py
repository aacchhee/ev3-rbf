"""Build the portable index with python -m studio.guides.catalogue."""

import json
from pathlib import Path
import re

from models import PROFILES

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def sources():
    entries = {}

    def add(key, group, author, link, kind=None, **extra):
        if key in entries:
            raise ValueError(key)
        if not kind:
            path = link.split("?")[0].lower()
            kind = "pages" if path.endswith(".pdf") else "model" if path.endswith(".lxf") else "site"
        entries[key] = dict(id=key, group=group, author=author, url=link, kind=kind, **extra)

    lego = json.loads((HERE / "lego.json").read_text())
    modules = {k: v for k, v in lego.items() if k not in PROFILES}
    for key in ("driving-base", "color-sorter", "gyro-boy", "puppy", "robot-arm",
                "track3r", "gripp3r", "ev3rstorm", "r3ptar", "spik3r"):
        add(key, "LEGO", "LEGO", lego[key], **({"modules": modules} if key == "driving-base" else {}))
    for group in ("EV3Lessons", "Robotsquare"):
        for row in (ROOT / (group.upper() + ".md")).read_text(encoding="utf-8").splitlines():
            if row.startswith("| ["):
                link, author = row.split("|")[1].split(" · ")
                key = row.split("|")[2].split("`")[1]
                url = link.split("](")[1].split(")")[0]
                extra = {}
                if key == "quadcopter":
                    extra["modules"] = {"controller": re.search(r"\((https://[^)]+/Controller.pdf)\)", row)[1]}
                if key == "domabot":
                    url = "https://damienkee.com/blog/domabot-classroom-robot-design-damien-kee/"
                add(key, group, author.strip(), url, **extra)
    for number, url in re.findall(r"\[(\d+) [^\]]+\]\((https://[^)]+)\)",
                                  (ROOT / "FLLCASTS.md").read_text(encoding="utf-8")):
        add("fll-" + number, "FLLCasts", "FLLCasts", url, "subscription")
    for key in ("formula-ev3", "sk3tchbot", "snatch3r", "lava-r3x"):
        add(key, "Robotsquare", "Laurens Valk", "https://robotsquare.com/books/ev3discovery/", "book")
    add("explor3r", "Robotsquare", "Laurens Valk",
        "https://robotsquare.com/2015/10/06/explor3r-building-instructions/")
    add("balanc3r", "Robotsquare", "Laurens Valk",
        "https://robotsquare.com/2014/06/23/tutorial-building-balanc3r/")
    base = "https://mindcuber.com/mindcub3r/MindCub3r-"
    add("mindcub3r", "MindCuber", "David Gilday", base + "v1p0.pdf",
        modules={"45544": base + "Ed-v1p1.pdf"})
    for key, video in (("telegraph", "dIgSKPzLC9g"), ("luuma", "6xCd55oSgO4"), ("egg-decorator", "1yc62Ku6-4I")):
        add(key, "YouTube", "Filipp Sudanov" if key == "egg-decorator" else "Jason Allemann",
            "https://www.youtube.com/watch?v=" + video, "video")
    return entries


def catalogue():
    entries = sources()
    for key, profile in PROFILES.items():
        parent = key if key in entries else key.rsplit("-", 1)[0]
        item = entries[parent]
        item.setdefault("profiles", []).append(dict(id=key, name=profile.name, kit=profile.kit,
                lesson=profile.lesson, ports=profile.wiring, optional=profile.optional))
    for item in entries.values():
        item["profiles"].sort(key=lambda p: p["id"] != item["id"])
    return list(entries.values())


def snapshot():
    return "[\n" + ",\n".join(json.dumps(row, ensure_ascii=False) for row in catalogue()) + "\n]\n"


if __name__ == "__main__":
    (HERE / "catalogue.json").write_text(snapshot(), encoding="utf-8", newline="\n")
