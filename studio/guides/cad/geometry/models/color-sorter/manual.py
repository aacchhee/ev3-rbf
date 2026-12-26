"""Write the standalone Color Sorter guide from the staged LDraw build."""

from collections import Counter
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


def home_pose(flat):
    """Show the unloaded switch just as the stop reaches the button."""
    sensor, stop = flat[120], flat[243]
    # The sensor's nose is 80 LDU in front of its origin. The red
    # elbow presents its near cheek 10 LDU beyond its centre.
    dx = (sensor[2][0] - 80) - (stop[2][0] + 10)
    if not 30 < dx < 45:
        raise ValueError("Switch must meet the stop during the manual approach")
    pose = [flat[119], sensor]
    for n in (216, 217, 243, 244):
        pid, colour, (x, y, z), matrix = flat[n-1]
        pose.append((pid, colour, (x+dx, y, z), matrix))
    return pose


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
            out.extend(["::: {.views}", "", "![29b](details/29b.png){.inset}", "", ":::", ""])
        out.extend([":::::", ""])
    (book.root / "_steps.qmd").write_text("\n".join(out), encoding="utf8", newline="\n")
    if "--render" in sys.argv:
        from plates import render_jobs
        for part, colour in sorted(pieces):
            jobs.append((f"parts/{part}-{colour}.png", [.7, -.7, 1],
                         [[part, colour]], 0, 155))
        render_jobs(book.root, jobs)
