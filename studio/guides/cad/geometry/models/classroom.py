"""Generate or check one isolated four-language CAD guide. Use --render with a local library."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path
import re
import subprocess
import sys
from zipfile import ZipFile

from render import stages

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parents[1]))
import prepare

LANG = ("en", "nb", "ru", "de")
INTRO = (
    "Start with loose parts. Pale parts are already fitted. Check inferred joints before pressing pins home. No physical test.",
    "Begynn med løse deler. Monterte deler vises blekt. Sjekk antatte fester før du trykker pinnene helt inn. Ikke fysisk testet.",
    "Начните с отдельных деталей. Установленные детали показаны бледно. Сверьте предполагаемые крепления до полной вставки штифтов. Сборка физически не проверена.",
    "Beginne mit losen Teilen. Montierte Teile sind blass. Prüfe vermutete Verbindungen vor dem vollständigen Eindrücken der Stifte. Kein Praxistest.",
)
MODELS = ("mindcub3r", "mindcub3r/45544", "sh3ll-game", "el3ctric-guitar",
          "egg-decorator", "explor3r", "balanc3r", "domabot", "fll-3", "telegraph", "luuma")


def write(path, data, check):
    raw = (data.rstrip() + "\n").encode()
    if check:
        if path.read_bytes().replace(b"\r\n", b"\n") != raw:
            raise ValueError(f"Out of date: {path}")
    else:
        path.write_bytes(raw)


def count(rows):
    return Counter((pid, col) for pid, col, *_ in rows)


def reference(src, url):
    if "[" in src and "](" in src:
        return src
    target = url
    if url.endswith(".pdf") and (n := re.search(r"\d+", src)):
        target += "#page=" + n[0]
    elif "youtube.com" in url and (t := re.search(r"(\d{1,2}):(\d{2})", src)):
        target += f"&t={60*int(t[1])+int(t[2])}s"
    return f"[{src}]({target})"


def build(folder, library, check):
    dest = ROOT / folder
    key = folder.split("/")[0]
    prefix = folder.replace("/", "-")
    catalogue = json.loads((ROOT / "../../../catalogue.json").read_text(encoding="utf8"))
    info = next(row for row in catalogue if row["id"] == key)
    author = info["author"]
    title, url = info["profiles"][0]["name"], info["url"]
    if key == "mindcub3r":
        if "/" in folder:
            title += " · Education 45544 + 45560"
            url = info["modules"]["45544"]
        else:
            title += " · Home 31313"
    notes = json.loads((dest / "stages.json").read_text(encoding="utf8"))
    groups = stages(dest / "model.ldr")
    assert len(notes) == len(groups) > 0 and (dest / "AUDIT.md").is_file()
    jobs, rows = [], []
    for n, (note, (_, parts)) in enumerate(zip(notes, groups), 1):
        assert all(note[k].strip() for k in (*LANG, "source")), n
        first = note.get("first", 1)
        assert 1 <= first <= n
        start = sum(len(g) for _, g in groups[:first-1])
        prev = len(rows) - start
        for pid, col, _, mat in parts:
            for j in range(3):
                for k in range(3):
                    assert abs(sum(a*b for a,b in zip(mat[j::3],mat[k::3])) - int(j==k)) < 1e-5, (n,pid)
        rows.extend(parts)
        eye = note.get("eye", [.74,-.58,1])
        assert len(eye) == 3 and all(map(math.isfinite, eye)) and math.hypot(eye[0],eye[2]) > .01
        jobs.append([f"steps/{prefix}-reference-{n:02}.png", eye, rows[start:], prev, 860])
    front = notes[-1].get("front", [.4,-.42,1])
    x,y,z = front
    assert math.hypot(x,z) > .01 and y < 0 and all(map(math.isfinite, front))
    for label,eye in [("",front), ("-rear",[-x,y,-z]), ("-underside",[x,1.5,z])]:
        jobs.append([f"{prefix}{label}-reference.png",eye,rows,0,1200])
    inventory = count(rows)
    ids = sorted({pid for pid, _ in inventory})
    if library:
        prepare.BUILD = library.resolve()
        stem = "classroom-" + prefix + "-"
        prepare.geometry(ids, prefix=stem)
        with ZipFile(prepare.BUILD / "ldraw-library.zip") as archive:
            index = {p.lower():p for p in archive.namelist()}
            names = {pid:archive.read(index[f"ldraw/parts/{pid}.dat"]).decode("utf8", "replace")
                     .splitlines()[0][2:].strip() for pid in ids}
        result = subprocess.run(["node", str(ROOT/"classroom.cjs"), str(prepare.BUILD / (stem+"cad.json"))],
                                input=json.dumps(dict(jobs=jobs,author=author,url=url,title=title,folder=folder)),
                                text=True, check=True, stdout=subprocess.PIPE)
        details = result.stdout.splitlines()
        write(dest/"plates.json", json.dumps(dict(parts=names,details=details), indent=2, ensure_ascii=False), check)
    else:
        plates = json.loads((dest/"plates.json").read_text(encoding="utf8"))
        names, details = plates["parts"], plates["details"]
    assert sorted(names) == ids
    expected = {job[0] for job in jobs} | set(details)
    for path in expected:
        png = (dest/path).read_bytes()
        assert png.startswith(b"\x89PNG\r\n\x1a\n") and png.endswith(b"IEND\xaeB`\x82")
        assert b"Source\0" + url.encode() in png and author.encode("latin1") in png and b"LDraw.org" in png
    assert {p.relative_to(dest).as_posix() for p in (dest/"steps").glob(prefix+"-reference-*.png")} == {
        p for p in expected if p.startswith("steps/")}, "Remove obsolete drawings after a camera change"
    write(dest/"INVENTORY.md", "\n".join([f"# {title} · {len(rows)}", "",
          "LDraw ID | Colour / Farge / Цвет / Farbe | × | LDraw",
          "---|---|---:|---", *[f"`{pid}` | {col} | {n} | {names[pid]}" for (pid,col),n in sorted(inventory.items())]]), check)
    lines = [f"# {title}", f"{author} · [Original]({url}) · [LDraw](model.ldr) · [× {len(rows)}](INVENTORY.md) · [Notes](AUDIT.md)",
             *[f"**{k.upper()}** · {t}" for k,t in zip(LANG,INTRO)],
             f"![{title}]({jobs[-3][0]})", f"[↶ 180°]({jobs[-2][0]}) · [↑]({jobs[-1][0]})"]
    yaml = [f"{prefix}:", '  - title: ' + json.dumps([title]*4,ensure_ascii=False), "    steps:"]
    for i, (note, (_, parts), (pic, *_)) in enumerate(zip(notes,groups,jobs), 1):
        caption = [note[k] for k in LANG]
        yaml += ["      - plate: "+Path(pic).stem, "        text: "+json.dumps(caption,ensure_ascii=False)]
        lines.extend([f"## {i} / {len(groups)}", reference(note["source"],url),
                      *[f"**{k.upper()}** · {t}" for k,t in zip(LANG,caption)],
                      " · ".join(f"{n} × `{pid}` ({c})" for (pid,c),n in count(parts).items()),
                      f"![{title} · {i}]({pic})"])
        inset = pic.replace(".png","-detail.png")
        if inset in details:
            lines.append(f"![{title} · {i} +]({inset})")
    write(dest/"BUILD.md", "\n\n".join(lines), check)
    write(dest/"assemblies.yml", "\n".join(yaml), check)
    print(folder,len(rows),"references,",len(groups),"stages,",len(expected),"drawings,",len(details),"details")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("folder", choices=MODELS, nargs="+")
    cli.add_argument("--render", type=Path)
    cli.add_argument("--check", action="store_true")
    args = cli.parse_args()
    for folder in args.folder:
        build(folder, args.render, args.check)
