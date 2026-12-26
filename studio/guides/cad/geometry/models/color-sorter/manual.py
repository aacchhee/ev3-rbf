"""Write the standalone Color Sorter guide from the staged LDraw build."""

from collections import Counter
from math import asin, atan2, cos, pi, sin
import json
import re
import sys

from render import stages


# Camera and subset for the small assembly before adjacent parts hide its pins.
# Placement numbers start at one.
LEFT = [-1, -.5, .65]
RIGHT = [1, -.5, .65]
TOP = [-.6, -1, -.45]
BACK = [1, -.55, -.8]
DETAILS = {
    1: ([1, 2, 4], RIGHT),
    2: (range(34, 39), BACK),
    3: (range(45, 48), TOP),
    4: (range(50, 56), LEFT),
    5: (range(64, 70), RIGHT),
    6: (range(73, 77), BACK),
    7: (range(87, 90), TOP),
    8: (range(99, 106), TOP),
    9: ([106, 107, 108, 110, 111], BACK),
    10: ([99, 117, 118, 119], RIGHT),
    11: ([98, 120, 121, 122, 123], LEFT),
    12: (range(129, 133), BACK),
    13: (range(133, 142), LEFT),
    14: (range(150, 160), BACK),
    15: (range(167, 173), TOP),
    16: (range(178, 192), [.55, -.92, -.7]),
    17: (range(193, 202), TOP),
    18: ([208, 209, 213, 214, 215], [1, .65, .85]),
    19: ([219, *range(220, 223), *range(226, 233)], LEFT),
    20: (range(240, 245), RIGHT),
    21: (range(250, 259), LEFT),
    22: (range(263, 272), RIGHT),
    23: (range(276, 283), RIGHT),
    24: (range(292, 300), LEFT),
    25: (range(300, 308), RIGHT),
    26: (range(308, 318), TOP),
    27: (range(323, 328), RIGHT),
    28: (range(335, 339), TOP),
    29: ([208, 213, *range(233, 240)], [.65, .7, 1]),
}


def approach_phase(flat, dx):
    """During the last part of the hand check, hinge 234 is on the drive wheel."""
    cx, cy, _ = flat[74][2]
    x, y, _ = flat[233][2]
    radius = 15/sin(pi/10)
    phase = asin((x + dx - cx)/radius)
    if abs(phase) > pi/10:
        raise ValueError("Approach outside the tooth interval of hinge 234")
    return phase, cy - radius*cos(phase) - y


def shifted(flat, numbers, dx, dy):
    for n in numbers:
        pid, colour, (x, y, z), matrix = flat[n-1]
        yield pid, colour, (x+dx, y+dy, z), matrix


def limit_pose(flat):
    """Side view at +45 LDU, the manual limit. Keep the two tray links level."""
    dx = 45
    phase, dy = approach_phase(flat, dx)
    pitch_angle = pi/5
    # The top hinge at rest is 345, two pitches ahead of 234 at +9 degrees.
    wheel, colour, centre, m = flat[74]
    a = atan2(m[3], m[0]) + 2*pitch_angle + phase - pi/20
    pose = [(wheel, colour, centre, (cos(a), -sin(a), 0, sin(a), cos(a), 0, 0, 0, 1))]
    pose.extend(shifted(flat, [208, 213, *range(234, 240)], dx, dy))
    x, y, z = pose[3][2]  # drive-side hinge of the first mounted link
    for n in (233, 345, 387, 386, 385):
        # Each link is the 30 LDU chord from this hinge to the next tooth.
        a = phase + pitch_angle/2
        x, y = x + 30*cos(a), y + 30*sin(a)
        pid, colour = flat[n-1][:2]
        pose.append((pid, colour, (x, y, z), (0, -sin(a), cos(a), 0, cos(a), sin(a), -1, 0, 0)))
        phase += pitch_angle
    return pose


def home_pose(flat):
    """Show the unloaded switch just as the stop reaches the button."""
    sensor, stop = flat[120], flat[243]
    # The sensor's nose is 80 LDU in front of its origin. The red
    # elbow presents its near cheek 10 LDU beyond its centre.
    dx = (sensor[2][0] - 80) - (stop[2][0] + 10)
    if not 30 < dx < 45:
        raise ValueError("Switch must meet the stop during the manual approach")
    _, dy = approach_phase(flat, dx)
    return [flat[119], sensor, *shifted(flat, (216, 217, 243, 244), dx, dy)]


def write(book):
    groups = stages(book.root / "model.ldr")
    flat = [row for _, rows in groups for row in rows]
    jobs = []
    captions = []
    for line in book.yml:
        if line.startswith("  - title: "):
            title = json.loads(line.split(": ", 1)[1])
        if line.startswith("        text: "):
            captions.append((title, json.loads(line.split(": ", 1)[1])))
    references = [match[1] for line in book.md
                  if (match := re.match(r"### \d+ · \[LEGO pp\. ([\d-]+)\]", line))]
    pieces = set()
    out = []
    languages = ("en", "nb", "ru", "de")
    for i, ((_, rows), (title, words), pages) in enumerate(
            zip(groups, captions, references, strict=True), 1):
        out.append(f"::::: {{#step-{i} .stage}}")
        for lang, heading, text in zip(languages, title, words, strict=True):
            out.extend(["", f"::: {{lang={lang}}}", "", f"## {i} · {heading}", "", text, "", ":::"])
        first = pages.split("-")[0]
        out.extend(["", f"[LEGO {pages}]({book.pdf}#page={first})", "", "::: {.parts}", ""])
        counts = Counter((part, colour) for part, colour, *_ in rows)
        for (part, colour), count in counts.items():
            name = f"parts/{part}-{colour}.png"
            out.append(f"[![{part}]({name}) {count} × {part}]{{.piece}}")
            pieces.add((part, colour))
        out.extend(["", ":::", "", "::: {.views}", ""])
        if i in DETAILS:
            indices, eye = DETAILS[i]
            name = f"details/{i:02}.png"
            jobs.append((name, eye, [flat[n-1] for n in indices], 0, 500))
            out.extend([f"![{i}a]({name}){{.inset}}", ""])
        out.extend([f"![{i}](steps/{book.slug}-{i:02}.png)", "", ":::", ""])
        if i == 29:
            jobs.append(("details/29b.png", [-.4, -.47, -1], home_pose(flat), 0, 600))
            jobs.append(("details/29c.png", [0, -.065, 1], limit_pose(flat), 1, 800))
            out.extend(["::: {.views}", "", "![29b](details/29b.png){.inset}", "",
                        "![29c](details/29c.png)", "", ":::", ""])
        out.extend([":::::", ""])
    (book.root / "_steps.qmd").write_text("\n".join(out), encoding="utf8", newline="\n")
    if "--render" in sys.argv:
        from plates import render_jobs
        for part, colour in sorted(pieces):
            jobs.append((f"parts/{part}-{colour}.png", [.7, -.7, 1],
                         [[part, colour]], 0, 155))
        render_jobs(book.root, jobs)
