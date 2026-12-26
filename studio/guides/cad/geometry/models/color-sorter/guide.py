"""Write LDraw, illustrated steps and four-language chapter data from one recipe."""
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
import json
import sys


@dataclass(frozen=True)
class V:
    x: float
    y: float
    z: float

    def __iter__(self):
        return iter((self.x, self.y, self.z))

    def __neg__(self):
        return -1*self

    def __rmul__(self, k):
        return V(k*self.x, k*self.y, k*self.z)

    def __add__(self, b):
        return V(self.x+b.x, self.y+b.y, self.z+b.z)

    def __sub__(self, b):
        return self + -b

    def cross(self, b):
        return V(self.y*b.z-self.z*b.y, self.z*b.x-self.x*b.z, self.x*b.y-self.y*b.x)


X, Y, Z = V(1, 0, 0), V(0, 1, 0), V(0, 0, 1)
B, G, D, W, R, U, H, T = 0, 71, 72, 15, 4, 1, 14, 19
sides = (-1, 1)
beams = {3:32523, 5:32316, 7:32524, 9:40490, 11:32525, 13:41239, 15:32278}
axles = {2:32062, 3:4519, 4:3705, 5:32073, 6:3706, 7:44294, 8:3707, 9:60485, 10:3737}


def words(s):
    t = s.split('|')
    if len(t) != 4 or not all(t):
        raise ValueError(s)
    return t


def dump(t):
    return json.dumps(t, ensure_ascii=False)


class Guide:
    def __init__(self, file, name, pdf):
        self.root = Path(file).resolve().parent
        slug = self.root.name
        self.slug, self.pdf = slug, pdf
        self.ldr = [f"0 LEGO Education 45544 - {name} (static study)", "0 Name: model.ldr",
                    "0 Author: ev3-rbf contributors", "0 // Original design by LEGO Education."]
        self.md = [f"# {name} • 45544", "",
                   f"[Source and limitations](AUDIT.md) · [Complete view](overview.png) · [LDraw](model.ldr)", "",
                   "Begin with loose parts. Each picture highlights the additions to the current assembly. "
                   "The parts lists give quantity, LDraw colour and design ID. Page links lead to the corresponding "
                   "pictures in LEGO’s manual. Check the indicated holes and cable paths there before applying force. "
                   "This static redraw has not been tested on hardware.", ""]
        self.yml = ["# Captions in English, Norwegian Bokmål, Russian and German.", slug + ":"]
        self.eyes, self.starts, self.seen = {}, {}, set()
        self.n = 0
        self.bag = Counter()

    def chapter(self, title):
        self.close()
        self.md += ["## " + words(title)[0], ""]
        self.yml += ["  - title: " + dump(words(title)), "    steps:"]

    def close(self):
        if self.bag:
            colours = {0:'black', 1:'blue', 2:'green', 4:'red', 14:'yellow', 15:'white', 19:'tan',
                       28:'dark tan', 71:'light grey', 72:'dark grey', 80:'metallic silver', 383:'chrome silver'}
            self.md += [' · '.join(f"{n} × {colours[c]} `{pid}`" for (pid,c), n in self.bag.items()), "",
                        f"![Step {self.n}](steps/{self.slug}-{self.n:02}.png)", ""]
            self.bag.clear()

    def step(self, pages, text, start=1, eye=None):
        self.close()
        if self.n:
            self.ldr.append("0 STEP")
        self.n += 1
        self.starts[self.n] = start
        if eye is not None:
            self.eyes[self.n] = [-eye[0], eye[1], eye[2]]
        t = words(text)
        self.ldr.append("0 // " + t[0])
        self.yml += [f"      - plate: {self.slug}-{self.n:02}", "        text: " + dump(t)]
        self.md += [f"### {self.n} · [LEGO pp. {pages}]({self.pdf}#page={pages.split('-')[0]})", "", t[0], ""]
        return self.n

    def part(self, pid, colour, at, x=X, y=Y):
        # Diagram X grows toward the right as seen from the front (+Z).
        # Swap a section axis on each symmetric part to retain a proper rotation.
        at = V(*at)
        at = V(-at.x, at.y, at.z)
        x = V(-x.x, x.y, x.z)
        y = V(-y.x, y.y, y.z)
        if pid in (32348,32526,32009,32271,32140,6629,60483,60484,41669,
                   2780,6558,32054,43093,3749,3673,87083,55013,6587,44809):
            y = -y
        else:
            x = -x
        z = x.cross(y)
        for v in (x, y, z):
            if abs(sum(a*a for a in v)-1) > 1e-6:
                raise ValueError((pid, v))
        values = (*20*V(*at), *(u for row in zip(x, y, z) for u in row))
        row = " ".join(f"{round(v,7)+0:.9g}" for v in values) + f" {pid}.dat"
        if row in self.seen:
            raise ValueError(row)
        self.seen.add(row)
        self.ldr.append(f"1 {colour} {row}")
        self.bag[pid,colour] += 1

    def rod(self, pid, colour, at, axis=Z):
        normal = Y if abs(axis.y) < 1e-8 else X if abs(axis.x) < 1e-8 else Z
        self.part(pid, colour, at, axis, normal)

    def axle(self, length, at, axis=Z):
        self.rod(axles[length], R if length==2 else B if length%2==0 else G, at, axis)

    def face(self, pid, colour, at, axis=Z, up=Y):
        self.part(pid, colour, at, up.cross(axis), up)

    def beam(self, n, at, along=X, normal=Z, colour=G):
        self.face(beams[n], colour, at, along, normal)

    def save(self):
        self.close()
        for name, rows in (("model.ldr", self.ldr), ("BUILD.md", self.md), ("assemblies.yml", self.yml)):
            (self.root/name).write_text("\n".join(rows).rstrip()+"\n", encoding="utf-8", newline="\n")
        sys.path.insert(0, str(self.root.parent))
        from render import stages
        groups = stages(self.root/"model.ldr")
        if len(groups) != self.n:
            raise ValueError("Stage count mismatch")
        print(f"{self.slug}: {self.n} steps, {len(self.seen)} placements")
        if "--render" in sys.argv:
            from plates import draw
            draw(self.root, eyes=self.eyes, starts=self.starts)
