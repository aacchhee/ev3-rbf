"""Write the standalone Puppy guide from the staged LDraw build."""

from collections import Counter
import json
import re
import sys

from render import stages


# Camera and subset for the small assembly before adjacent parts hide its pins.
# Placement numbers start at one. The mirrored back plates use eight short pins.
LEFT = [-1, -.5, .65]
RIGHT = [1, -.5, .65]
TOP = [-.6, -1, -.45]
BACK = [1, -.55, -.8]
DETAILS = {
    1: (range(2, 6), TOP),
    2: (range(18, 24), RIGHT),
    3: (range(28, 31), LEFT),
    4: (range(40, 45), TOP),
    5: (range(46, 50), BACK),
    6: ([54, 55, 56, 57, 60, 61, 62], LEFT),
    7: (range(63, 67), LEFT),
    8: ([67, 69, 70, 74], LEFT),
    9: (range(76, 83), RIGHT),
    10: (range(92, 98), LEFT),
    11: ([86, 98, 99], BACK),
    12: (range(105, 110), TOP),
    13: ([73, 105, 110, 111], BACK),
    14: (range(116, 122), RIGHT),
    15: ([63, 65, *range(124, 128)], TOP),
    16: (range(128, 135), LEFT),
    17: (range(140, 147), RIGHT),
    18: (range(152, 157), LEFT),
    19: (range(165, 172), RIGHT),
    20: (range(173, 176), [1, .9, .8]),
    21: (range(176, 181), RIGHT),
    22: (range(189, 196), LEFT),
    23: (range(197, 204), LEFT),
    24: ([204, 209, 210], RIGHT),
    25: ([214, 215], RIGHT),
    26: (range(216, 223), RIGHT),
    27: ([223, 228, 229], LEFT),
    28: ([233, 234], LEFT),
    29: (range(244, 249), BACK),
    30: ([254, *range(255, 260)], TOP),
    31: ([235, 236, 260], LEFT),
    32: (range(275, 280), BACK),
    33: ([265, *range(281, 285)], TOP),
    34: ([*range(244, 254), *range(270, 280)], LEFT),
    35: (range(286, 290), LEFT),
    36: (range(290, 294), RIGHT),
    37: (range(294, 298), RIGHT),
    38: (range(298, 302), LEFT),
}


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
        out.extend([f"![{i}](steps/{book.slug}-{i:02}.png)", "", ":::", "", ":::::", ""])
    (book.root / "_steps.qmd").write_text("\n".join(out), encoding="utf8", newline="\n")
    if "--render" in sys.argv:
        from plates import render_jobs
        for part, colour in sorted(pieces):
            jobs.append((f"parts/{part}-{colour}.png", [.7, -.7, 1],
                         [[part, colour]], 0, 155))
        render_jobs(book.root, jobs)
