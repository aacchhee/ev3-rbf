"""Compile static, independently numbered guides from local placements and the pinned LDraw archive."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path
import re
import subprocess
import sys
from zipfile import ZipFile

from book_parts import DISCOVERY, labels, physical
from render import stages

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
import prepare

LANG = ("EN", "NB", "RU", "DE")
INTRO = (
    "Start with loose parts. Pale pieces are already in place. Detail views show selected pieces only. Check the proposed joints before closing the frame. No physical test.",
    "Begynn med løse deler. Lyse deler er allerede montert. Detaljbilder viser utvalgte deler. Kontroller de foreslåtte festene før du lukker rammen. Ikke fysisk testet.",
    "Начните с отдельных деталей. Уже установленные детали показаны бледнее. На крупных планах видны только выбранные детали. Проверьте предложенные крепления, прежде чем закрывать раму. Физических испытаний не было.",
    "Beginne mit losen Teilen. Bereits eingebaute Teile sind blass. Detailbilder zeigen nur ausgewählte Teile. Prüfe die vorgeschlagenen Verbindungen vor dem Schließen des Rahmens. Kein Praxistest.",
)
DESIGNS = {
    "fll-1044": (
        "Build the carriage and rail fixture separately. Let the carriage rise as the teeth roll.",
        "Bygg vogn og skinner hver for seg. La vognen heve seg når tennene ruller.",
        "Соберите тележку и рельсы отдельно. Дайте тележке приподниматься при перекатывании зубьев.",
        "Baue Wagen und Schienen getrennt. Lass den Wagen beim Abrollen der Zähne etwas ansteigen.",
    ),
    "fll-263": (
        "Separate roller axles keep both ends visible.",
        "Separate rulleaksler lar deg se begge endene.",
        "Раздельные оси роликов оставляют оба конца на виду.",
        "Getrennte Rollenachsen lassen beide Enden sichtbar.",
    ),
    "fll-265": (
        "Build the caster off the chassis. Check both pin depths before fitting it.",
        "Bygg kulestøtten separat. Sjekk begge stiftdybdene før montering.",
        "Соберите опору отдельно. До установки проверьте глубину обеих пар штифтов.",
        "Baue den Kugelhalter separat. Prüfe vor dem Einbau beide Einstecktiefen.",
    ),
    "fll-282": (
        "Two cross rails carry the rear assembly. Keep the socket accessible from below.",
        "To tverrbjelker bærer bakparten. Hold kulefestet tilgjengelig nedenfra.",
        "Заднюю опору несут две поперечины. Оставьте доступ к гнезду снизу.",
        "Zwei Querträger tragen das Heck. Halte die Kugelaufnahme von unten zugänglich.",
    ),
    "fll-337": (
        "The small wheels set the ride height. Check the extra pair before starting.",
        "De små hjulene bestemmer høyden. Sjekk det ekstra hjulparet før du begynner.",
        "Высота зависит от малых колёс. Сначала проверьте дополнительную пару.",
        "Die kleinen Räder bestimmen die Höhe. Prüfe zuerst das zusätzliche Radpaar.",
    ),
    "fll-414": (
        "The skids set the tilt. Check lens clearance with both skids down.",
        "Meiene bestemmer helningen. Sjekk klaringen under linsen med begge meiene nede.",
        "Наклон задают полозья. Проверьте просвет под линзой при опоре на оба полоза.",
        "Die Kufen bestimmen die Neigung. Prüfe den Abstand der Linse, wenn beide Kufen aufliegen.",
    ),
}
LICENCES = {"2.0": "https://creativecommons.org/licenses/by/2.0/",
            "4.0": "https://creativecommons.org/licenses/by/4.0/"}


def save(path, data):
    path.write_text(data.rstrip() + "\n", encoding="utf8", newline="\n")


def dump(path, value):
    save(path, json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False))


def library(folder, ids, prefix):
    prepare.geometry(ids, prefix=prefix)
    authors = json.loads((prepare.BUILD / (prefix + "cad-credits.json")).read_text("utf8"))
    names = {}
    refs = json.loads((prepare.BUILD / (prefix + "cad.json")).read_text("utf8"))
    credit = {}
    with ZipFile(prepare.BUILD / "ldraw-library.zip") as archive:
        index = {name.lower(): name for name in archive.namelist()}
        config = archive.read(index["ldraw/ldconfig.ldr"]).decode("utf8", "replace")
        colors = {int(code): label.replace("_", " ") for label, code in
                  re.findall(r"!COLOUR\s+(\S+)\s+CODE\s+(\d+)", config)}
        for name in sorted(refs):
            key = next(index[p + name] for p in ("ldraw/parts/", "ldraw/p/") if p + name in index)
            hdr = archive.read(key).decode("utf8", "replace").splitlines()
            notice = next((s[11:] for s in hdr if s.startswith("0 !LICENSE ")), "")
            if "CC BY" not in notice or not any(k in notice for k in LICENCES):
                raise ValueError((key, notice))
            credit.setdefault(notice, []).append(name)
            names[name[:-4]] = " ".join(hdr[0][2:].lstrip("~_=").split()).replace("|", "/")
    dump(folder / "credits.json", dict(library="https://library.ldraw.org/", licenses=LICENCES,
                                        notices=credit, authors=authors))
    return names, colors


def count(rows):
    return Counter((p, c) for p, c, *_ in physical(rows))


def captions(values):
    if len(values) != 4 or any(not isinstance(s, str) or not s.strip() for s in values):
        raise ValueError(values)
    return [f"**{lang}** · {value}\n" for lang, value in zip(LANG, values, strict=True)]


def build(script, title, by, source_url, steps, cover=(1, -.6, 1), front=(.05, -.12, 1),
          back=(-.05, -.12, -1), underside=(.15, 1, .25), intro=None, finish=None):
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("library", type=Path, help="Scratch directory containing ldraw-library.zip")
    cli.add_argument("--output", type=Path, help="Write a fresh build here")
    cli.add_argument("--data-only", action="store_true", help="Skip drawing while editing")
    opts = cli.parse_args()
    prepare.BUILD = opts.library.resolve()
    root = Path(script).resolve().parent
    folder = (opts.output or root).resolve()
    (folder / "steps").mkdir(exist_ok=True, parents=True)
    prefix = root.name + "-"
    ids = {str(row[0]).lower().removesuffix(".dat") for step in steps for row in step["parts"]}
    ids.update(p for step in steps for p, _ in count(step["parts"]))
    names, colors = library(folder, ids, prefix)
    ldr = [f"0 {title}", "0 Name: model.ldr", "0 Author: ev3-rbf contributors",
           f"0 // Independent build inspired by {by} - {source_url}", "0 // Static design by ev3-rbf contributors. See SOURCES.md and credits.json."]
    for n, step in enumerate(steps, 1):
        if n > 1:
            ldr.append("0 STEP")
        if not step["source"].strip() or not step["parts"]:
            raise ValueError(n)
        ldr.append("0 // " + step["text"][0])
        for part, col, x, y, z, rotation in step["parts"]:
            pid = str(part).lower().removesuffix(".dat")
            if col not in colors or col in (16, 24):
                raise ValueError((pid, col))
            nums = " ".join(f"{a:.9f}".rstrip("0").rstrip(".") if a else "0" for a in (x, y, z, *rotation))
            ldr.append(f"1 {col} {nums} {pid}.dat")
    save(folder / "model.ldr", "\n".join(ldr))
    groups = stages(folder / "model.ldr")
    views = dict(cover=cover, front=front, back=back, underside=underside)
    dump(folder / "cameras.json", views)
    rows, jobs, data = [], [], []
    lines = [f"# {title}", "", f"Inspired by {by} · [Inspiration]({source_url}) · [Sources and fit checks](SOURCES.md) · "
             "[Parts](parts.md) · [LDraw](model.ldr)", "", "![Complete assembly](cover.png)", "",
             "[Front](front.png) · [Back](back.png) · [Underside](underside.png)", "", *captions([f"{purpose} {note}" for purpose, note in zip(intro or DESIGNS[root.name], INTRO, strict=True)])]

    def plate(filename, eye, indices, start, size):
        if len(eye) != 3 or not math.isfinite(math.hypot(*eye)) or not (eye[0] or eye[2]):
            raise ValueError(eye)
        indices = sorted(set(indices))
        if not indices or min(indices) < 0 or max(indices) >= len(rows) or max(indices) < start:
            raise ValueError((filename, indices))
        jobs.append([filename, eye, [rows[i] for i in indices], sum(i < start for i in indices), size])

    for n, (step, (_, new)) in enumerate(zip(steps, groups, strict=True), 1):
        if len(new) != len(step["parts"]):
            raise ValueError(n)
        old = len(rows)
        rows.extend(new)
        info = {k: v for k, v in step.items() if k != "parts"}
        data.append(dict(info, first=old + 1, last=len(rows)))
        filename = f"steps/{n:02}.png"
        plate(filename, step["eye"], range(len(rows)), old, 960)
        lines += [f"## {n} / {len(steps)}", "", *captions(step["text"])]
        for (pid, color), qty in count(new).items():
            desc = " / ".join(labels(pid, color)) if intro else f"{names[pid]} · {colors[color]}"
            lines.append(f"- **{qty} ×** {desc} · \x60{pid}\x60")
        lines += ["", f"![{title} · {n}]({filename})", ""]
        if step.get("focus"):
            detail = f"steps/{n:02}-detail.png"
            plate(detail, step.get("detail_eye", step["eye"]), step["focus"], old, 760)
            lines += [f"![Detail · {n}]({detail})", ""]
        lines += [step["source"], ""]
    for view, eye in views.items():
        plate(view + ".png", eye, range(len(rows)), 0, 1160)
    if finish:
        data[-1]["finish"] = finish
        lines += ["### Final checks · Sluttkontroll · Проверка · Abschlussprüfung", "", *captions(finish)]
    dump(folder / "steps.json", data)
    dump(folder / "transforms.json", rows)
    bom = [f"# {title} · {sum(count(rows).values())} {'parts' if intro else 'placements'}", "",
           "One row per part and colour. Count each complete motor, sensor or EV3 unit once. "
           "See [source notes](SOURCES.md) for cables, groups and accessories.", "",
           "| Count | Part | Colour | LDraw | Steps |", "|---:|---|---|---|---|"]
    if intro:
        cables = DISCOVERY[root.name][3]
        bom[2:2] = [f"Add {cables} EV3 leads and six AA cells separately. "
                    "A motor case and its drive hub are one unit. Keep them together.", ""]
        lines[8:8] = captions((
            f"{cables} EV3 leads and six AA cells, counted separately.",
            f"{cables} EV3-kabler og seks AA-batterier kommer i tillegg.",
            f"Отдельно нужны кабели EV3 ({cables} шт.) и шесть батареек AA.",
            f"Zusätzlich brauchst du {cables} EV3-Kabel und sechs AA-Batterien.",
        ))
    for (p, c), qty in sorted(count(rows).items()):
        uses = ", ".join(f"{i} × {k}" for i, (_, grp) in enumerate(groups, 1) if (k := count(grp)[p, c]))
        bom.append(f"| {qty} | {names[p]} | {colors[c]} ({c}) | \x60{p}\x60 | {uses} |")
    save(folder / "parts.md", "\n".join(bom))
    lines += ["## Credits", "", f"Inspired by {by}. Independent design, assembly sequence and drawings by "
              "ev3-rbf contributors. [LDraw.org](https://library.ldraw.org/) geometry rendered in colour with "
              "assembly highlights. [Part authors and notices](credits.json) · "
              "[CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) · "
              "[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)."]
    save(folder / "BUILD.md", "\n".join(lines))
    print(f"{root.name}: {len(groups)} steps, {len(rows)} references, {len(jobs)} plates", flush=True)
    if opts.data_only:
        return
    metadata = dict(Source=source_url, Copyright=f"Inspired by {by}. Design and drawings: ev3-rbf contributors.",
                    License="LDraw parts: CC BY 2.0 / CC BY 4.0 as specified in credits.json",
                    Description="Independent static drawing with parts from LDraw.org. See SOURCES.md.")
    subprocess.run(["node", str(HERE / "fieldplates.cjs"), str(prepare.BUILD / (prefix + "cad.json")), str(folder)],
                   input=json.dumps([metadata, jobs]).encode(), check=True)
    for name, *_ in jobs:
        image = (folder / name).read_bytes()
        if not image.startswith(b"\x89PNG") or b"Source\0" + source_url.encode() not in image:
            raise ValueError(name)
