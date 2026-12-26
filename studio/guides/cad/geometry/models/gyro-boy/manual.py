"""Write the standalone Quarto step sequence from the same staged model."""

from collections import Counter
import sys

from render import stages


# Each inset shows the exposed fasteners before the next part covers them.
# Indices count LDraw placements from 1, across all stages.
DETAILS = {
    1: ([2, 3, 4], [.95, -.65, .75]),
    2: (range(8, 12), [.7, -.55, 1]),
    3: (range(24, 28), [1, -.55, .7]),
    4: (range(24, 33), [-1, -.55, .7]),
    5: (range(34, 37), [1, -.65, .7]),
    6: (range(42, 47), [-1, -.55, .7]),
    7: ([49, 50, 51, 53, 54, 55, 56, 57], [1, -.5, .7]),
    8: (range(62, 66), [1, -.4, .7]),
    9: ([49, *range(66, 71)], [-.65, -1, .48]),
    10: ([73, 74, 75, 77, 78, 79, 80, 81], [-1, -.5, .7]),
    11: (range(86, 90), [-1, -.4, .7]),
    12: ([73, *range(90, 95)], [.65, -1, .48]),
    13: ([49, 71, 72, *range(95, 99)], [-1, -.6, .65]),
    14: (range(103, 110), [-.6, -.6, -1]),
    15: (range(111, 118), [.6, -.6, -1]),
    16: (range(103, 123), [.25, -.55, -1]),
    17: ([126, 127, 129, 131], [-.55, -.5, 1]),
    18: ([130, 132, 133, 136], [-1, -.55, -.6]),
    19: (range(137, 141), [-1, -.6, .8]),
    20: (range(143, 146), [.8, -.6, -.85]),
    21: ([128, 151, 152, 153, 157, 158, 159], [-.4, -1, -.65]),
    22: (range(160, 170), [.6, -1, -.45]),
    23: (range(170, 177), [-1, -.45, -.4]),
    24: (range(177, 182), [1, -.45, -.65]),
    25: (range(182, 188), [-.4, -.7, 1]),
    26: (range(188, 195), [1, -.45, -.4]),
    27: (range(195, 205), [-.7, -.5, .8]),
    29: ([205, 206, 207, 208, 209], [-1, -.7, .65]),
}
for stage_offset, offset, sign in ((0, 0, 1), (7, 36, -1)):
    for stage, start, stop in ((30, 211, 216), (31, 215, 222), (32, 217, 227),
                               (33, 228, 231), (34, 228, 235), (35, 240, 244),
                               (36, 228, 247)):
        DETAILS[stage + stage_offset] = (
            range(start + offset, stop + offset), [sign, -.75, .85])

# Expose the end of each red 2L axle before the angle connector covers it.
DETAILS[31] = ([157, 159, 219], [1, -.85, .6])
DETAILS[38] = ([151, 153, 255], [-1, -.85, .6])


def write(book):
    groups = stages(book.folder / "model.ldr")
    flat = [row for _, rows in groups for row in rows]
    jobs = []
    captions = [(title, words) for title, actions in book.chapters for words in actions]
    pieces = set()
    out = []
    languages = ("en", "nb", "ru", "de")
    for i, ((_, rows), (title, words), pages) in enumerate(
            zip(groups, captions, book.pages, strict=True), 1):
        out.append(f"::::: {{#step-{i} .stage}}")
        for lang, heading, text in zip(languages, title, words, strict=True):
            out.extend(["", f"::: {{lang={lang}}}", "", f"## {i} · {heading}", "", text, "", ":::"])
        first = pages.split("-")[0]
        out.extend(["", f"[LEGO {pages}]({book.manual}#page={first})", "", "::: {.parts}", ""])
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
        out.extend([f"![{i}](steps/gyro-boy-{i:02}.png)", "", ":::", "", ":::::", ""])
    (book.folder / "_steps.qmd").write_text("\n".join(out), encoding="utf8", newline="\n")
    if "--render" in sys.argv:
        from plates import render_jobs
        for part, colour in sorted(pieces):
            jobs.append((f"parts/{part}-{colour}.png", [.7, -.7, 1],
                         [[part, colour]], 0, 155))
        render_jobs(book.folder, jobs)
