"""Build independent, static LEGO 31313 review manuals from local placements."""
from collections import Counter
from hashlib import sha256
import argparse
import json
import math
from pathlib import Path
import re
import runpy
import subprocess
import sys
from tempfile import TemporaryDirectory

from render import stages

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
import prepare

PAGES = dict(zip("rac3r robodoz3r bobb3e dinor3x ev3d4 ev3meg kraz3 mr-b3am plott3r wack3m".split(),
                 [32, 63, 72, 125, 128, 118, 124, 88, 59, 123]))
LANG = ("EN", "NB", "RU", "DE")
INTRO = (
    "Start with loose parts. Earlier parts appear pale. Open the linked pages for hidden joints and wiring. This reconstruction has not been physically tested.",
    "Start med løse deler. Tidligere monterte deler er blasse. Åpne de lenkede sidene for skjulte fester og kabler. Modellen er ikke fysisk testet.",
    "Начните с отдельных деталей. Ранее установленные детали показаны бледным цветом. Сверяйте скрытые соединения и проводку со страницами по ссылкам. Сборка не проверена на практике.",
    "Beginne mit losen Teilen. Bereits montierte Teile erscheinen blass. Prüfe verdeckte Verbindungen und Kabel auf den verlinkten Seiten. Der Aufbau wurde nicht praktisch getestet.")
LIBRARY = "https://library.ldraw.org/documentation/licenses-and-legal/legal-information"
COLLECTION = "https://robotsquare.com/2013/08/01/lego-mindstorms-ev3-bonus-models/"


def captions(texts):
    return "\n\n".join(f"**{k}** · {v}" for k,v in zip(LANG, texts))


def bill(parts):
    counts = Counter((pid, color) for pid, color, *_ in parts)
    return " · ".join(f"{n} × `{pid}:{col}`" for (pid, col), n in sorted(counts.items()))


def camera(eye):
    if len(eye) != 3 or not all(map(math.isfinite, eye)) or math.hypot(eye[0], eye[2]) < .01:
        raise ValueError(("camera", eye))
    return eye


def generate(robot, tmp, library, check):
    folder = HERE / robot
    catalogue = json.loads((HERE.parents[2] / "catalogue.json").read_text(encoding="utf8"))
    item = next(i for i in catalogue if i["id"] == robot and i["group"] == "Robotsquare")
    url, author, title = item["url"], item["author"], item["profiles"][0]["name"]
    source = runpy.run_path(str(folder / "assemble.py"))
    steps, eye, digest = source["STEPS"], camera(source["EYE"]), source["SHA256"].lower()
    if not re.fullmatch("[0-9a-f]{64}", digest):
        raise ValueError("Missing PDF digest")
    lines = [f"0 {title} | LEGO MINDSTORMS EV3 31313 | static review",
             "0 Name: model.ldr", f"0 // Design by {author}", f"0 // {url}",
             f"0 // PDF SHA256 {digest}", "0 // See AUDIT.md for scope and inferences."]
    covered = set()
    for n,(first,last,words,rows,*view) in enumerate(steps,1):
        if not 1 <= first <= last <= PAGES[robot] or not rows or len(view)>1:
            raise ValueError(("pages, view or parts", n))
        if len(words)!=4 or len(set(words))<3 or any(not w.strip() or "\n" in w for w in words):
            raise ValueError(("captions", n))
        covered.update(range(first,last+1))
        if n>1:
            lines.append("0 STEP")
        lines.extend([f"0 // {n} | PDF {first}-{last} | {words[0]}", *rows])
    if gaps := set(range(min(covered),max(covered)+1)) - covered:
        raise ValueError(("unmapped pages", sorted(gaps)))
    model = tmp / "model.ldr"
    model.write_bytes(("\n".join(lines)+"\n").encode())
    groups = stages(model)
    if len(groups) != len(steps):
        raise ValueError("LDraw step count")
    jobs, parts = [], []
    for n,((_,rows),step) in enumerate(zip(groups,steps),1):
        prior = len(parts)
        parts.extend(rows)
        for pid,col,pos,m in rows:
            cols = [m[i::3] for i in range(3)]
            if any(abs(sum(a*b for a,b in zip(u,v)) - int(i==j)) > .00001
                   for i,u in enumerate(cols) for j,v in enumerate(cols)):
                raise ValueError(("non-rigid",n,pid))
        # Show a standalone accessory at its own scale, without the completed robot.
        start = source.get("FOCUS", {}).get(n, 1)
        if not 1 <= start <= n:
            raise ValueError(("first visible step", n, start))
        skip = sum(len(group[1]) for group in groups[:start-1])
        jobs.append([f"steps/{robot}-{n:02}.png",camera(step[4] if len(step)>4 else eye),
                     parts[skip:],prior-skip,800,step[0]])
    x,y,z = eye
    for label,view in (("reference",eye),("rear",[-x,y,-z]),("underside",[x,1.6,z])):
        jobs.append([f"{robot}-{label}.png",view,parts,0,1080,1])
    images = tmp if library else folder
    if library:
        prepare.BUILD = tmp
        # Only read the pinned parts cache. All intermediate data is unique to this run.
        (tmp / "ldraw-library.zip").write_bytes((library / "ldraw-library.zip").read_bytes())
        prepare.geometry({r[0] for r in parts},prefix=robot+"-")
        data = dict(mesh=str(tmp / (robot+"-cad.json")),dest=str(tmp),author=author,url=url,jobs=jobs)
        subprocess.run(["node",str(HERE / "bonus.cjs")],input=json.dumps(data),text=True,check=True)
        authors = json.loads((tmp / (robot+"-cad-credits.json")).read_text(encoding="utf8"))
        (tmp / "PARTS.md").write_bytes(("# LDraw credits · "+title+"\n\n[Library terms]("+LIBRARY+
            ") · Original parts and primitives used in the drawings. Colours and world transforms come from the model.\n\n"+
            "\n".join(f"- {a} — "+", ".join(f"`{p}`" for p in authors[a]) for a in sorted(authors))+"\n").encode())
    if check or library:
        for name,_,_,_,_,page in jobs:
            png = (images / name).read_bytes()
            if not all(key in png for key in [b"\x89PNG\r\n\x1a\n", (url+f"#page={page}").encode(),
                                               author.encode("latin1"), LIBRARY.encode()]):
                raise ValueError(("missing credit",name))
    md = [f"# {title}", f"LEGO MINDSTORMS EV3 · 31313 · {author} · [PDF]({url}) · "
          "[LDraw](model.ldr) · [Notes](AUDIT.md) · [Parts](PARTS.md)", captions(INTRO),
          f"![{title}]({robot}-reference.png)",
          f"[Rear · Bakfra · Сзади · Rückseite]({robot}-rear.png) · "
          f"[Underside · Underside · Снизу · Unterseite]({robot}-underside.png)",
          f"**{len(parts)}** × LDraw · ID : [Colour / Farge / Цвет / Farbe](https://library.ldraw.org/colours)"]
    chapter = [f"{robot}:", "  - title: "+json.dumps([title]*4), "    steps:"]
    for n,((first,last,words,rows,*_),(_,refs),job) in enumerate(zip(steps,groups,jobs),1):
        name = job[0]
        detail = name.replace(".png","-detail.png")
        pages = str(first) if first==last else f"{first}–{last}"
        md.extend([f"## {n} / {len(steps)}", f"[PDF {pages}]({url}#page={first}) · {bill(refs)}",
                   captions(words),f"![{title} · {n}]({name})"])
        if (images / detail).is_file():
            md.append(f"![+ {n}]({detail})")
        chapter.extend([f"      - plate: {Path(name).stem}", "        text: "+json.dumps(words,ensure_ascii=False)])
    md.extend(["## Inventory · Deleliste · Детали · Teileliste",bill(parts),
               f"[Design]({COLLECTION}) © {author} · [Instructions]({url}) © The LEGO Group · [LDraw]({LIBRARY})",
               f"PDF SHA-256 `{digest}` · [Reproduction](../BONUS.md)"])
    (tmp / "BUILD.md").write_bytes(("\n\n".join(md)+"\n").encode())
    (tmp / "assemblies.yml").write_bytes(("\n".join(chapter)+"\n").encode())
    files = ["model.ldr","BUILD.md","assemblies.yml"]
    if library:
        files.extend(["PARTS.md",*(f.relative_to(tmp) for f in tmp.rglob("*.png"))])
        stale = set((folder / "steps").glob(robot+"-*.png"))-{folder / f for f in files}
        if stale and check:
            raise ValueError(("stale drawings",stale))
        for path in stale:
            if re.fullmatch(re.escape(robot)+r"-\d+-detail.png",path.name):
                path.unlink()
    if check and not (folder / "AUDIT.md").is_file():
        raise ValueError("Missing source notes")
    for file in files:
        target = folder / file
        if check:
            expected = (tmp / file).read_bytes()
            actual = target.read_bytes()
            if target.suffix in (".ldr", ".md", ".yml"):
                actual = actual.replace(b"\r\n", b"\n")
            if expected != actual:
                raise ValueError(("regeneration differs",target))
        else:
            target.parent.mkdir(parents=True,exist_ok=True)
            target.write_bytes((tmp / file).read_bytes())
    print(robot,len(parts),"references,",len(steps),"stages,",len(jobs),"main views,",len(files),"files")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("robot",choices=PAGES)
    cli.add_argument("--render",type=Path,metavar="LIBRARY_DIR")
    cli.add_argument("--check",action="store_true")
    opt = cli.parse_args()
    with TemporaryDirectory(prefix="bonus-"+opt.robot+"-") as temp:
        generate(opt.robot,Path(temp),opt.render,opt.check)
