from argparse import ArgumentParser
from collections import Counter, defaultdict
from pathlib import Path
import json
import re
import subprocess
import sys

from layout import assembly

HERE = Path(__file__).resolve().parent
TITLE = "DroidBot Model C"
BY = "Sanjay and Arvind Seshan / FLL Tutorials"
SOURCE = "https://flltutorials.com/en/robotgame/building/one%20kit%20build/2018/06/18/DroidBot-Model-C.html"
CC = "https://creativecommons.org/licenses/by-nc-sa/4.0/"
EYES = dict(m=[.4,-.44,-1], p=[.4,-.44,1], r=[-1,-.35,.35], f=[1,-.35,-.42],
            t=[.5,-1,-.4], a=[-.48,-1,.4], u=[.55,1,.43], v=[-.48,1,-.51])
# Ranges in a view use the stable source rows in layout.py, before the new
# build order. The LDraw file records source rows and physical PDF pages.
STOCK = {i: (page, part, colour, line)
         for i, (page, (part, colour, line)) in enumerate(
             ((p, row) for p in sorted(assembly) for row in assembly[p]), 1)}
# Approach panels show the temporary positions. The four 5L axles
# start five studs out. The other joins begin one stud from the seat.
OFFSET = {19: [("30-34", 1, -20)], 21: [("38-42", 1, -20)],
          25: [("131-133", 1, -20)], 26: [("138-140", 1, -20)],
          29: [("163", 2, -20)], 30: [("162 164", 2, 20)],
          31: [("168-170", 2, 20)],
          33: [("159-177 186-192", 1, -20)],
          34: [("178 179", 2, -100), ("180 181", 2, 100)],
          36: [("204 206", 2, -20), ("205 207", 2, 20)],
          39: [("202", 2, -20), ("203", 2, 20)]}


def refs(words):
    result = []
    for term in words.split():
        a, *b = map(int, term.split("-"))
        result.extend(range(a, (b[0] if b else a) + 1))
    assert len(set(result)) == len(result), words
    return result


def save(name, value):
    (HERE / name).write_text(value.rstrip() + "\n", encoding="utf8", newline="\n")


def physical(row):
    _, design, colour, _ = STOCK[row]
    return [(design, colour)]


def bench_rows(step):
    if 2 <= step <= 4:
        return "2-13"
    if 8 <= step <= 12:
        return "66-97"
    if 13 <= step <= 16:
        return "98-118"
    if step == 17:
        return "66-121"
    if 29 <= step <= 32:
        return "159-174 186-192"
    return ""


def generate():
    parser = ArgumentParser(description="Rebuild the v1.01 base and its offline guide.")
    parser.add_argument("library", type=Path, help="Scratch directory with the pinned ldraw-library.zip")
    parser.add_argument("--cad", type=Path, default=HERE.parents[2], help="Directory containing prepare.py")
    parser.add_argument("--data-only", action="store_true")
    parser.add_argument("--only", help="Limit rendering by filename regular expression")
    args = parser.parse_args()
    models = args.cad.resolve() / "geometry" / "models"
    sys.path.insert(0, str(models))
    import fieldguide
    from render import stages
    fieldguide.prepare.BUILD = args.library.resolve()
    stem = HERE.name + "-"
    ids = {v[1] for v in STOCK.values()} | {"99141c01", "99143"}
    names, colours = fieldguide.library(HERE, ids, stem)
    names.update({"95646": "EV3 intelligent brick with vented AA cover",
                  "4185a": "Technic pulley", "99948": "Steel ball"})
    ldr = [f"0 {TITLE}", "0 Name: model.ldr", "0 Author: ev3-rbf contributors",
           f"0 // Design by {BY} | {SOURCE}", f"0 // Adapted v1.01 base | CC BY-NC-SA 4.0 {CC}",
           "0 // Physical PDF page numbers, including the cover. See SOURCES.md and credits.json."]
    cards, source, counts, use = [], [], Counter(), defaultdict(Counter)
    for i, line in enumerate((HERE / "sequence.txt").read_text("utf8").splitlines(), 1):
        selected, pages, eye, context, label, panels, *texts = line.split("|")
        assert len(texts) == 4 and all(x.strip() for x in texts)
        fresh = refs(selected)
        assert not set(fresh).intersection(source)
        assert set(refs(context)) <= set(source)
        assert {STOCK[k][0] for k in fresh} <= set(refs(pages))
        if i > 1:
            ldr.append("0 STEP")
        ldr.extend([f"0 // {label} | PDF {pages} | layout rows {selected}", "0 // " + texts[0]])
        ldr.extend(STOCK[k][3] for k in fresh)
        tray = Counter()
        for k in fresh:
            for key in physical(k):
                tray[key] += 1
                counts[key] += 1
                use[key][i] += 1
        cards.append(dict(name=label, refs=selected, pages=pages, eye=EYES[eye],
                          detail=refs(context), panels=panels, text=texts,
                          first=len(source)+1, last=len(source)+len(fresh),
                          tray=[[n,p,c] for (p,c),n in tray.items()], views=[]))
        source.extend(fresh)
    assert len(source) == len(STOCK) == 229 and set(STOCK) == set(source)
    assert sum(counts.values()) == 229
    save("model.ldr", "\n".join(ldr))
    rows, jobs = [], []
    index = {n: i for i,n in enumerate(source)}
    for i, (card, (_, fresh)) in enumerate(zip(cards, stages(HERE / "model.ldr"), strict=True), 1):
        old = len(rows)
        rows.extend(fresh)
        assert len(rows) == card["last"]
        base = f"steps/{i:02}"
        def view(key, eye, data, pale=0, size=1120):
            file = base + ("" if key in ("full", "benchview") else "-" + key) + ".png"
            jobs.append([file, eye, data, pale, size])
            card["views"].append([file, key])
        if i == 1:
            # The 95646 shortcut places the vented lid at +90 LDU along local Y.
            # The lid is pulled clear of the battery well for the first view.
            _, _, pos, rot = rows[0]
            view("battery", EYES["v"], [["99141c01",15,pos,rot],
                 ["99143",71,[pos[0],pos[1]+150,pos[2]],rot]])
        for spec in card["panels"].split(";") if card["panels"] else []:
            key, angle, visible = spec.split(":")
            data = []
            for n in refs(visible):
                part, colour, pos, rot = rows[index[n]]
                if key in ("offset", "axles"):
                    pos = list(pos)
                    for fragment, axis, value in OFFSET[i]:
                        if n in refs(fragment):
                            pos[axis] += value
                data.append([part,colour,pos,rot])
            view(key, EYES[angle], data)
        selection = set(refs(bench_rows(i)))
        screen = [j for j in range(len(rows)) if not selection or source[j] in selection]
        focus = [j for j in range(len(rows)) if j >= old or source[j] in card["detail"]]
        if old and set(focus) != set(screen):
            eye = card["eye"].copy()
            eye[1] = .47 if eye[1] < 0 else -.46
            view("detail", eye, [rows[j] for j in focus], sum(j<old for j in focus))
        view("benchview" if selection else "full", card["eye"], [rows[j] for j in screen],
             sum(j<old for j in screen), 1340)
    for name, eye in dict(cover=[.55,-.55,-1], front=[1,-.13,-.05],
                          back=[-1,-.12,.05], underside=[.05,1,.1]).items():
        jobs.append([name + ".png",eye,rows,0,1460])
    assert len(jobs) == len(set(job[0] for job in jobs))
    save("steps.json", json.dumps(cards, indent=1, ensure_ascii=False))
    details = [f"# {TITLE} · {sum(counts.values())} pieces", "",
               "The 95646 EV3 includes its vented cover. The source does not show loose cells. "
               "No cell or cable is counted in these 229 parts. "
               "Use six leads for the large motors and four sensors. Leave the two medium motors unplugged. "
               "See [kit quantities and plug clearance](kit.md) for the limits on wiring all eight devices.", "",
               "| Qty | Part | Design | Colour | Guide step × qty |",
               "|---:|:---|:---|:---|:---|"]
    for (p,c),qty in sorted(counts.items()):
        perstep = ", ".join(f"{i} × {num}" for i,num in sorted(use[p,c].items()))
        details.append(f"| {qty} | {names[p]} | {p} | {colours[c]} ({c}) | {perstep} |")
    save("parts.md", "\n".join(details))
    text = json.loads((HERE / "labels.json").read_text("utf8"))
    intro = text.pop("intro")
    book = dict(cards=[dict(caption=intro, views=[[k+".png",k] for k in
                        ("cover","front","back","underside")], tray=[])], **text)
    for step in cards:
        for _,key in step["views"]:
            assert key in text["ui"]
        for _,pid,col in step["tray"]:
            assert pid in text["terms"] and str(col) in text["colors"], (pid, col)
        book["cards"].append(dict(caption=step["text"],refs=step["pages"],
                                  views=step["views"],tray=step["tray"]))
    page = (HERE / "template.qmd.in").read_text("utf8")
    save("guide.qmd", page.replace("@TITLE@",TITLE).replace("@CREDIT@",BY).replace(
         "@PAGE@",SOURCE).replace("@DATA@",json.dumps(book,ensure_ascii=False,indent=1)))
    print(f"{TITLE}: {len(cards)} steps, 229 pieces, {len(rows)} placements, {len(jobs)} images", flush=True)
    if args.data_only:
        return
    (HERE / "steps").mkdir(exist_ok=True)
    meta = dict(Source=SOURCE, Copyright=f"Design: {BY}. Reconstruction: ev3-rbf contributors.",
                License=f"Adaptation: CC BY-NC-SA 4.0 {CC} | LDraw parts CC BY 2.0/4.0, see credits.json",
                Description="Base v1.01. New geometry, sequence, captions and rendering. Static assembly only.")
    if args.only:
        jobs = [job for job in jobs if re.fullmatch(args.only,job[0])]
        if not jobs:
            raise ValueError("No drawings selected")
    subprocess.run(["node",str(models / "fieldplates.cjs"),str(fieldguide.prepare.BUILD / (stem+"cad.json")),
                    str(HERE)],input=json.dumps([meta,jobs]).encode(),check=True)
    for file,*_ in jobs:
        assert b"Source\0"+SOURCE.encode() in (HERE / file).read_bytes()


if __name__ == "__main__":
    generate()
