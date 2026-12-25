"""Stud-based placements and multilingual chapters for EV3 reconstructions.

Coordinates are in holes (20 LDU). The scene looks towards +Z with Y down.
No downloads and no input from third-party model files.
"""
from collections import Counter
from dataclasses import dataclass
from itertools import chain
import json
from math import cos, hypot, radians, sin
from pathlib import Path
import sys

from render import stages


@dataclass(frozen=True)
class Vec:
    x: float
    y: float
    z: float

    def __iter__(self):
        return iter((self.x, self.y, self.z))

    def __add__(self, other):
        return Vec(*(a + b for a, b in zip(self, other)))

    def __neg__(self):
        return self * -1

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, scalar):
        return Vec(*(v * scalar for v in self))

    __rmul__ = __mul__

    def cross(self, v):
        x, y, z = self
        return Vec(y*v.z - z*v.y, z*v.x - x*v.z, x*v.y - y*v.x)

    def unit(self):
        return self * (1 / hypot(*self))


X, Y, Z = Vec(1, 0, 0), Vec(0, 1, 0), Vec(0, 0, 1)
U = -Y
BLACK, BLUE, RED, YELLOW, WHITE, GREY, DARK, TAN = 0, 1, 4, 14, 15, 71, 72, 19
BEAMS = {2: 60483, 3: 32523, 5: 32316, 7: 32524, 9: 40490,
         11: 32525, 13: 41239, 15: 32278}
AXLES = {2: 32062, 3: 4519, 4: 3705, 5: 32073, 6: 3706,
         7: 44294, 8: 3707, 9: 60485, 10: 3737, 12: 3708}


def turn(axis, toward, degrees):
    theta = radians(degrees)
    return cos(theta)*axis + sin(theta)*toward


def perpendicular(axis):
    return axis.cross(X if abs(axis.x) < .8 else Z).unit()


def four(phrase):
    fields = phrase.split("|")
    if len(fields) != 4 or any(not f.strip() for f in fields):
        raise ValueError(phrase)
    return fields


class Build:
    def __init__(self, source, mission=None, *, kit=31313, title=None, manual=None,
                 intro=None, credits=None, front=(0, 0, 1)):
        self.folder = Path(source).resolve().parent
        self.robot = self.folder.name
        self.title = title or self.robot.upper()
        self.mission = mission
        self.kit, self.intro, self.credits, self.front = kit, intro, credits, front
        self.manual = manual or ("https://www.lego.com/cdn/product-assets/"
                       f"product.bi.additional.extra.pdf/31313_X_{self.title}.pdf")
        variant = f" mission {mission}" if mission else ""
        self.rows = [
            f"0 {self.title} - {kit}{variant} static study",
            "0 Name: model.ldr",
            "0 Author: ev3-rbf contributors",
            f"0 // Original design by LEGO. {self.manual}",
            "0 // Independent reconstruction. See AUDIT.md for scope and limitations.",
        ]
        self.chapters = []
        self.pages = []
        self.eyes = {}
        self.starts = {}

    def chapter(self, title):
        self.chapters.append((four(title), []))

    def step(self, pages, text, *, eye=None, start=None):
        if self.pages:
            self.rows.append("0 STEP")
        self.pages.append(pages)
        n = len(self.pages)
        captions = four(text)
        self.chapters[-1][1].append(captions)
        self.rows.append(f"0 // Pages {pages}. {captions[0]}")
        if eye is not None:
            self.eyes[n] = list(eye)
        if start is not None:
            self.starts[n] = start

    def part(self, pid, colour, pos, x=X, y=Y):
        z = x.cross(y)
        if any(abs(hypot(*v) - 1) > 1e-7 for v in (x, y, z)):
            raise ValueError((pid, pos, x, y))
        values = [*Vec(*pos)*20, *chain.from_iterable(zip(x, y, z))]
        nums = " ".join(format(round(v, 7)+0, ".10g") for v in values)
        self.rows.append(f"1 {colour} {nums} {pid}.dat")

    def pin(self, pos, axis=X, pid=2780, colour=None):
        if colour is None:
            colour = {6558: BLUE, 43093: BLUE, 32054: RED, 3673: GREY,
                      32556: TAN, 6587: TAN}.get(pid, BLACK)
        self.part(pid, colour, pos, axis, perpendicular(axis))

    def axle(self, length, pos, axis=X, colour=None):
        """Axes and straight beams use their centre, not an end hole."""
        if colour is None:
            colour = RED if length == 2 else GREY if length % 2 else BLACK
        self.pin(pos, axis, AXLES[length], colour)

    def beam(self, size, pos, direction, axis=X, colour=BLACK):
        self.part(BEAMS.get(size, size), colour, pos, axis.cross(direction), axis)

    def wheel(self, pid, colour, pos, axis=X):
        x = perpendicular(axis)
        self.part(pid, colour, pos, x, axis.cross(x))

    def finish(self):
        def save(name, lines):
            (self.folder / name).write_text("\n".join(lines)+"\n", encoding="utf8", newline="\n")

        save("model.ldr", self.rows)
        groups = stages(self.folder / "model.ldr")
        if len(groups) != len(self.pages):
            raise ValueError("Missing stage")
        variant = f" · Mission {self.mission}" if self.mission else ""
        doc = [
            f"# {self.title}{variant}", "",
            self.intro or f"Start with loose parts from {self.kit}. Follow the {len(groups)} stages in order. "
            "New parts are in colour, previous parts are pale. The parts list uses LDraw IDs. "
            "Scroll to each linked LEGO drawing to check the hole numbers, hidden joints and wiring.", "",
            "**Static reconstruction.** Read the [source record and limitations](AUDIT.md) "
            "before building. This pose has no physical fit test. Cables and decals are omitted.", "",
            f"![Assembled {self.title}](overview.png)", "",
            "[Front](front.png) · [Back](back.png) · [Side](side.png) · [LDraw](model.ldr)", "",
        ]
        yaml = ["# Captions in English, Norwegian Bokmål, Russian and German.", self.robot+":"]
        n = 0
        for title, actions in self.chapters:
            yaml.extend(["  - title: "+json.dumps(title, ensure_ascii=False), "    steps:"])
            doc.extend(["## "+title[0], ""])
            for captions in actions:
                _, rows = groups[n]
                pages = self.pages[n]
                n += 1
                key = f"{self.robot}-{n:02}"
                yaml.extend(["      - plate: "+key, "        text: "+json.dumps(captions, ensure_ascii=False)])
                counts = Counter((part, colour) for part, colour, *_ in rows)
                curve = counts.pop(("53992k02", 256), 0)
                straight = counts.pop(("53992k01", 256), 0)
                names = {0: "black", 1: "blue", 2: "green", 4: "red", 14: "yellow", 15: "white",
                         80: "metallic silver",
                         71: "grey", 72: "dark grey", 19: "tan", 28: "dark tan",
                         256: "rubber black", 47: "clear"}
                pieces = [f"{k} × {names.get(colour, colour)} `{part}`" for (part, colour), k in counts.items()]
                if curve or straight:
                    if curve % 12 or straight != 2*curve:
                        raise ValueError(("Tread", n, curve, straight))
                    pieces.append(f"{curve//12} × rubber track (53992)")
                first = pages.split("-")[0]
                doc.extend([f"### {n}", "", captions[0], "",
                            f"[LEGO pp. {pages}]({self.manual}#page={first}) · "+" · ".join(pieces), "",
                            f"![{captions[0]}](steps/{key}.png)", ""])
        if self.credits:
            doc.extend([self.credits, ""])
        save("assemblies.yml", yaml)
        save("BUILD.md", doc[:-1])
        print(self.robot, n, "stages,", sum(len(row) for _, row in groups), "placements")
        if "--render" in sys.argv:
            from plates import draw
            draw(self.folder, front=list(self.front), eyes=self.eyes, starts=self.starts)
