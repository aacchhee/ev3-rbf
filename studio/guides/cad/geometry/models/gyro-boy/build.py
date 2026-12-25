"""Generate the Gyro Boy model and build chapters offline. See AUDIT.md."""
from math import dist
from pathlib import Path

import layout
from home_steps import Build

MANUAL = ("https://assets.education.lego.com/v3/assets/blt293eea581807678a/"
          "blt9b683d3a8c4c4078/5f8801eba0ee6b216678e013/"
          "ev3-model-core-set-gyro-boy.pdf?locale=en-us")
INTRO = ("Start with loose parts from 45544 and its rechargeable pack. Reserve four 25 cm, "
         "two 35 cm and one 50 cm cable. Work with the EV3 off and support the body throughout. "
         "Build the separate stand first. New parts appear in colour, earlier parts in pale grey. "
         "Each list gives LDraw IDs. L counts holes on a beam or studs along an axle. "
         "Follow each linked LEGO drawing for the insertion order and cable paths.")


class GyroBoy(Build):
    def __init__(self):
        super().__init__(__file__, kit=45544, title="Gyro Boy", manual=MANUAL, intro=INTRO)
        self.script = {}
        title = None
        lines = Path(__file__).with_name("instructions.txt").read_text(encoding="utf8").splitlines()
        for line in lines:
            if not line:
                continue
            if line.startswith("# "):
                title = line[2:]
            else:
                number, pages, text = line.split(" ", 2)
                if int(number) != len(self.script) + 1:
                    raise ValueError(line)
                self.script[int(number)] = title, pages, text
                title = None

    def stage(self, number, eye, start=1):
        if number != len(self.pages) + 1:
            raise ValueError(number)
        title, pages, text = self.script[number]
        if title:
            self.chapter(title)
        self.step(pages, text, eye=eye, start=start)


def check_fasteners(rows):
    """Sample one centre per stud of selected straight fasteners in this pose."""
    lengths = {
        "3673": 2, "2780": 2, "43093": 2, "3749": 2, "32054": 3, "6558": 3,
        "87083": 4, "3705": 4, "4519": 3, "32062": 2, "32073": 5,
        "44294": 7, "55013": 8, "60485": 9,
    }
    points = []
    contacts = 0
    for line in rows:
        if not line.startswith("1 "):
            continue
        fields = line.split()
        part = fields[-1].removesuffix(".dat")
        if part not in lengths:
            continue
        length = lengths[part]
        centre = layout.V(*map(float, fields[2:5])) * .05
        axis = layout.V(*map(float, fields[5:14:3]))
        for k in range(length):
            pos = centre + axis * (k - (length - 1) / 2)
            for old, index, other, direction in points:
                if dist(pos, other) >= .7:
                    continue
                # Steps 16 and 25 insert axles into the bush ends of stop pins.
                pair = {old: index, part: k}
                if (pair.get("32054") == 0 and
                        (pair.get("43093") == 1 or pair.get("4519") in (0, 2)) and
                        dist(pos, other) < 1e-6 and dist(axis.cross(direction), (0, 0, 0)) < 1e-6):
                    contacts += 1
                    continue
                raise ValueError(f"Check {part} against {old} near {pos}")
            points.append((part, k, pos, axis))
    if contacts != 8:
        raise ValueError(f"Expected eight axle ends in stop bushes, found {contacts}")


def main():
    book = GyroBoy()
    for assemble in (layout.stand, layout.drive, layout.gyro, layout.motor, layout.head, layout.arms):
        assemble(book)
    if len(book.pages) != len(book.script):
        raise ValueError("Unexpected number of stages")
    check_fasteners(book.rows)
    book.finish()
    from checks import verify
    verify(Path(__file__).with_name("model.ldr"))
    from manual import write
    write(book)


if __name__ == "__main__":
    main()
