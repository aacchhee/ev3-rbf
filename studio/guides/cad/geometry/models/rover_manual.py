"""Rebuild a standalone, multilingual classroom guide and its loose-part drawings.

Run the corresponding assemble.py first, using the same scratch path.
Quarto reads only local assets. The optional --render uses a fresh directory.
"""
import argparse
from collections import Counter
from html import escape
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

from PIL import Image

HERE = Path(__file__).resolve().parent
LANG = ("en", "nb", "ru", "de")
TEXT = {
    "parts": "Parts|Deler|Детали|Teile",
    "step": "Step|Trinn|Шаг|Schritt",
    "finish": "Check|Kontroll|Проверка|Prüfung",
    "back": "Previous|Forrige|Назад|Zurück",
    "next": "Next|Neste|Далее|Weiter",
    "front": "Front|Foran|Спереди|Vorne",
    "rear": "Rear|Bak|Сзади|Hinten",
    "under": "Underside|Underside|Снизу|Unterseite",
    "zoom": "Detail|Detalj|Крупный план|Detail",
    "use": "Pick out|Finn fram|Подготовьте|Bereitlegen",
    "reference": "Assembly|Montering|Сборка|Aufbau",
    "notes": "Design and illustrations|Design og illustrasjoner|Конструкция и иллюстрации|Entwurf und Abbildungen",
    "intro": ("Start with loose parts. Pale parts are already in place. Close-ups show selected joints. "
              "Tap a drawing to enlarge it. Checked in CAD only.|"
              "Begynn med løse deler. Lyse deler er montert fra før. Detaljbildene viser utvalgte fester. "
              "Trykk på et bilde for å forstørre det. Bare testet i CAD.|"
              "Начните с отдельных деталей. Уже установленные детали показаны бледнее. На крупных планах видны выбранные соединения. "
              "Нажмите на рисунок, чтобы увеличить его. Проверено только в САПР.|"
              "Beginne mit losen Teilen. Blasse Teile sind bereits montiert. Nahaufnahmen zeigen einzelne Verbindungen. "
              "Tippe auf ein Bild, um es zu vergrößern. Nur im CAD geprüft."),
    "cables": ("Also set aside two 35 cm EV3 leads. Leads are outside the parts count.|"
               "Legg også fram to EV3-kabler på 35 cm. De er ikke med i deletallet.|"
               "Подготовьте ещё два кабеля EV3 длиной 35 см. Они не входят в число деталей.|"
               "Lege außerdem zwei 35 cm lange EV3-Kabel bereit. Sie sind separat gezählt."),
    "test": ("With the EV3 off, connect B to the left motor and C to the right, looking towards the drive wheels. "
             "Keep the leads above moving parts. Lift the wheels and run both motors slowly. Check for rubbing before trying a short straight run and a turn.|"
             "Slå av EV3-en. Se mot drivhjulene. Koble B til venstre motor og C til høyre. "
             "Hold kablene over bevegelige deler. Løft hjulene og kjør motorene sakte. Se etter gnissing før du prøver å kjøre litt rett fram og svinge.|"
             "Выключите EV3. Глядя в сторону ведущих колёс, подключите левый мотор к B, правый к C. "
             "Проложите кабели выше подвижных деталей. Поднимите колёса и включите моторы на малой скорости. Убедитесь, что ничего не задевает. Проедьте немного прямо и поверните.|"
             "Schalte den EV3 aus. Blicke in Richtung der Antriebsräder. Verbinde B mit dem linken und C mit dem rechten Motor. "
             "Führe die Kabel über den beweglichen Teilen entlang. Hebe die Räder an und lasse die Motoren langsam laufen. Prüfe auf Reibung und teste dann eine kurze Gerade und eine Kurve."),
}


def tr(value):
    texts = TEXT.get(value, value).split("|") if isinstance(value, str) else value
    return "".join(f'<span lang="{lang}">{escape(s)}</span>' for lang, s in zip(LANG, texts, strict=True))


def counts(rows):
    return Counter((p, int(c)) for p, c, *_ in rows)


def label(key):
    return f"{key[0]}-{key[1]}"


def draw_parts(folder, scratch, source, keys):
    jobs = []
    for part, colour in keys:
        eye = (.45, -.85, .8) if part in {"32278", "32524", "32316"} else (.72, -.65, 1)
        row = [part, colour, [0]*3, [1, 0, 0, 0, 1, 0, 0, 0, 1]]
        jobs.append([label((part, colour)) + ".png", eye, [row], 0, 260])
    metadata = dict(Source=source, Copyright="ev3-rbf contributors and LDraw.org authors",
                    License="CC BY 2.0 / CC BY 4.0 as specified in credits.json")
    (folder / "loose").mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=scratch) as temp:
        subprocess.run(["node", str(HERE / "fieldplates.cjs"), str(scratch / (folder.name + "-cad.json")),
                        temp], input=json.dumps([metadata, jobs]).encode(), check=True)
        for name, *_ in jobs:
            with Image.open(Path(temp) / name) as drawing:
                drawing.save(folder / "loose" / (Path(name).stem + ".webp"), lossless=True, method=6)


def tiles(rows):
    entries = []
    for key, qty in counts(rows).items():
        part = escape(key[0])
        src = f"loose/{label(key)}.webp"
        entries.append(f'<li><img src="{src}" alt="{part}"><b>{qty} ×</b> <code>{part}</code></li>')
    return '<ul class="tiles">' + "".join(entries) + "</ul>"


def view(src, caption):
    return f'<figure><img src="{src}.png" alt="{escape(src)}"><figcaption>{tr(caption)}</figcaption></figure>'


def build(key, scratch, render):
    model = HERE / key
    steps, rows, credits, notes = [json.loads((model / f"{name}.json").read_text(encoding="utf-8"))
                                    for name in ("steps", "transforms", "credits", "classroom")]
    ldr = (model / "model.ldr").read_text(encoding="utf-8").splitlines()
    title, source = escape(ldr[0][2:]), escape(ldr[3].split(" - ")[-1])
    draw_parts(model, scratch, source, counts(rows))
    out = [f'''---
pagetitle: "{title}"
format:
  html:
    theme: none
    embed-resources: true
    toc: false
    include-in-header: ../rover-head.html
    include-after-body: ../rover-controls.html
---

~~~{{=html}}
<section id="rover">
<header><b>{title}</b><div id="langs">''' + "".join(
        f'<button type="button" data-lang="{lang}">{lang.upper()}</button>' for lang in LANG) + f'''</div></header>
<nav><button id="prev">‹ {tr("back")}</button>
<select id="jump" data-labels="{TEXT["parts"]}~{TEXT["step"]}~{TEXT["finish"]}" aria-label="Step"></select>
<button id="next">{tr("next")} ›</button></nav>
<article><h1>{tr("parts")} · {len(rows)}</h1>
<div class="lead"><img src="cover.png" alt="{title}">
<div><p><strong>{tr(notes["variant"])}</strong></p><p>{tr("intro")}</p><p>{tr("cables")}</p></div></div>
{tiles(rows)}</article>''']
    for n, step in enumerate(steps, 1):
        before, end = step["first"]-1, step["last"]
        detail = view(f"steps/{n:02}-detail", "zoom") if step.get("focus") else ""
        out.append(f'''<article>
<h1>{tr("step")} {n} / {len(steps)}</h1><p class="action">{tr(step["text"])}</p>
<div class="row"><b>{tr("use")}</b>{tiles(rows[before:end])}</div>
<div class="views">{view(f"steps/{n:02}", "reference")}{detail}</div></article>''')
    attribution = " · ".join(escape(name) for name in sorted(credits["authors"]))
    out.append(f'''<article><h1>{tr("finish")}</h1>
<p class="action">{tr(notes["check"])}</p><p>{tr("test")}</p>
<div class="views end">{view("front", "front")}{view("back", "rear")}{view("underside", "under")}</div>
<details><summary>{tr("notes")}</summary>
<p><a href="{source}">FLLCasts</a> · 45544 variant &amp; CAD © ev3-rbf contributors ·
<a href="{credits["library"]}">LDraw.org</a> · <a href="{credits["licenses"]["2.0"]}">CC BY 2.0</a> /
<a href="{credits["licenses"]["4.0"]}">CC BY 4.0</a>.</p>
<p>{attribution}</p></details></article>
<dialog><button aria-label="Close" id="close">×</button><img alt=""></dialog>
</section>
~~~''')
    doc = "\n".join(out).replace("~~~", chr(96)*3) + "\n"
    (model / "guide.qmd").write_text(doc, encoding="utf8", newline="\n")
    if render:
        dest = scratch / "rover-manuals" / key
        dest.mkdir(parents=True, exist_ok=True)
        for file in ("rover-controls.html", "rover-head.html"):
            shutil.copyfile(HERE / file, dest.parent / file)
        for item in ("guide.qmd", "front.png", "back.png", "cover.png", "underside.png"):
            shutil.copyfile(model / item, dest / item)
        for tree in ("loose", "steps"):
            shutil.copytree(model / tree, dest / tree, dirs_exist_ok=True)
        subprocess.run([shutil.which("quarto"), "render", "guide.qmd"], cwd=dest, check=True)
        print(dest / "guide.html", flush=True)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("scratch", type=Path)
    cli.add_argument("models", nargs="+")
    cli.add_argument("--render", action="store_true")
    args = cli.parse_args()
    for key in args.models:
        build(key, args.scratch.resolve(), args.render)
