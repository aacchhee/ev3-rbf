"""Generate the complete static SPIK3R book and model offline. See AUDIT.md."""
from pathlib import Path
import sys
from layout import layout
from home_steps import Build

HERE = Path(__file__).resolve().parent
CREDIT = ("Original SPIK3R LDraw assembly by [Philippe Hurbain (Philo)]"
          "(https://library.ldraw.org/omr/sets/1018). Regrouped, corrected and illustrated "
          "by ev3-rbf contributors under [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/).")
INTRO = ("Start with loose parts from 31313 and four 25 cm cables. Build the tail and base "
         "separately, then join them in stage 34. Stages 43–45 make the separate beacon bug. "
         "New parts retain their colours. Earlier parts appear pale. Each list uses LDraw IDs. "
         "The two motor references in stage 1 describe one large motor with its hub. "
         "Leave the EV3 off. Never point the launcher at anyone.")


def outer_leg_parts(rows):
    upright = [1, 0, 0, 0, 1, 0, 0, 0, 1]
    across = [0, 0, 1, 0, 1, 0, -1, 0, 0]
    blade_side = [0, -1, 0, 1, 0, 0, 0, 0, 1]
    positions = [
        ([-110, 0, -100], across),
        ([125, 0, -120], upright),
        ([125, 0, -70], upright),
        ([125, 0, -20], upright),
        ([125, 0, 35], upright),
        ([125, 0, 90], upright),
        ([65, 0, 125], blade_side),
        ([-110, 0, 0], across),
    ]
    return [[pid, colour, origin, axes]
            for (pid, colour, _, _), (origin, axes) in zip(rows, positions, strict=True)]


class Scorpion(Build):
    def __init__(self):
        super().__init__(__file__, 5, front=(0, 0, -1), intro=INTRO, credits=CREDIT)
        self.rows[2:] = [
            "0 Author: Philippe Hurbain [Philo] and ev3-rbf contributors",
            "0 !LICENSE Redistributable under CCAL version 2.0 : see CAreadme.txt",
            "0 // https://creativecommons.org/licenses/by/2.0/",
            "0 // Original design by LEGO. LDraw model https://library.ldraw.org/omr/sets/1018",
            "0 // Modified battery cover, pivots, linkage, ball spacing, fairings and order.",
            "0 // No wires or stickers.",
        ]
        self.script = {}
        title = None
        for line in (HERE / "instructions.txt").read_text(encoding="utf8").splitlines():
            if not line:
                continue
            if line.startswith("# "):
                title = line[2:]
            else:
                number, pages, captions = line.split(" ", 2)
                if int(number) != len(self.script) + 1:
                    raise ValueError(line)
                self.script[int(number)] = title, pages, captions
                title = None

    def step(self, number, eye, start=1):
        if number != len(self.pages) + 1:
            raise ValueError(number)
        title, pages, captions = self.script[number]
        if title:
            self.chapter(title)
        super().step(pages, captions, eye=eye, start=start)


if __name__ == "__main__":
    book = Scorpion()
    layout(book)
    if len(book.pages) != len(book.script) or sum(r.startswith("1 ") for r in book.rows) != 389:
        raise ValueError("Check the static placement list and captions")
    book.finish()
    from checks import verify
    verify(HERE / "model.ldr")
    path = HERE / "BUILD.md"
    text = path.read_text(encoding="utf8")
    text = text.replace("### 23\n", "### 23\n\n![Crank up](crank-1.png) ![Crank down](crank-2.png)\n")
    text = text.replace("### 32\n", "### 32\n\n![Four walking links from above](links.png)\n")
    for n in (35, 36):
        text = text.replace(f"### {n}\n", f"### {n}\n\n![Inner face and pins](pins-{n}.png)\n")
    text = text.replace("### 29\n", "### 29\n\n![Parts for one outer leg](outer-leg-parts.png)\n\n"
                        "![Fasteners before closing the leg](outer-leg-fasteners.png)\n")
    text = text.replace("## Separate beacon bug", "![Sensor on the front crossbar](mounted.png)\n\n## Separate beacon bug")
    path.write_text(text, encoding="utf8", newline="\n")
    from manual import write_manual
    write_manual(book, text)
    if "--render" in sys.argv:
        from plates import render_jobs
        from render import stages
        groups = stages(HERE / "model.ldr")
        # Keep the separate beacon out of the orthographic views of the claws.
        robot = [r for _, rows in groups[:42] for r in rows]
        jobs = [[key + ".png", eye, robot, 0, 1000] for key, eye in (
            ("front", [0, 0, -1]), ("back", [0, 0, 1]), ("side", [-1, 0, 0]))]
        links = [r for _, rows in groups[12:32] for r in rows]
        jobs.append(["links.png", [.002, -1, 0], links, len(links)-12, 950])
        cranks = groups[22][1]
        for i, side in enumerate((1, -1)):
            jobs.append([f"crank-{i+1}.png", [side, 0, 0], cranks[3*i:3*i+3], 0, 320])
        for n, x in ((35, -1), (36, 1)):
            jobs.append([f"pins-{n}.png", [x, .52, -.45], groups[n-1][1], 0, 680])
        jobs.append(["outer-leg-fasteners.png", [1, -.6, 1], groups[28][1][:6], 0, 800])
        jobs.append(["outer-leg-parts.png", [.002, -1, 0], outer_leg_parts(groups[28][1]), 0, 800])
        jobs.append(["mounted.png", [.44, -.34, -1], robot, len(robot)-20, 900])
        render_jobs(HERE, jobs)
