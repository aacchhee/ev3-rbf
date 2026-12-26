"""Produce independent illustrated build guides from staged LDraw reference models."""
import argparse
import json
import math
from pathlib import Path
import subprocess
import sys
from manuals import inventory
from render import HERE, stages

# Model name, original booklet, designer, camera for the completed assembly
MODELS = {
    "roost3r": ("ROOST3R", "ROOST3R.pdf", "Ahmad Sahar, Tomafuwi Productions", [.72,-.42,1]),
    "driving-bas3": ("Driving Bas3", "DrivingBas3.pdf", "Ahmad Sahar, Tomafuwi Productions", [-.82,-.55,1]),
    "droidbot-jr": ("DroidBot Jr", "DroidJR.pdf", "Sanjay Seshan & Arvind Seshan · PDF by Anderson Harayashiki Moreira", [1,-.6,.78]),
    "nxt-rov3r": ("NXT Rov3r", "NXTRov3r.pdf", "Ahmad Sahar, Tomafuwi Productions", [-.82,-.55,1]),
    "nxt-driving-base": ("NXT Driving Base", "NXTBase.pdf", "Muhannad Al-Khodari, roboticarena.net", [-.82,-.65,1]),
    "simple-sugo": ("Simple SuGo Bot", "EV3SuGo.pdf", "Phil Malone, GEARS", [-.81,-.68,1]),
    "sambot": ("SamBot", "SamBot.pdf", "Anderson Harayashiki Moreira", [-.8,-.52,1]),
    "im-possible-too": ("I'm Possible Too", "impossible-too.pdf", "Stu Nicholls", [-.92,-.57,1]),
    "cor3": ("COR3", "COR3.pdf", "Michael Buss Andersen", [.85,-.57,1]),
    "homi3": ("HOMI3", "HOMI.pdf", "Markus Böge, Team SAPfinity", [.95,-.55,1]),
    "quadcopter": ("Quadcopter", "Quadcopter.pdf", "Sanjay Seshan & Arvind Seshan", [-1,-1.25,-.55]),
    "quadcopter/controller": ("Quadcopter Controller", "Controller.pdf", "Sanjay Seshan & Arvind Seshan", [1,-.55,-.6]),
    "porter": ("Porter Robot", "Porter.pdf", "Young-jun Yi, Funers", [1,-.54,.78]),
    "seesaw": ("Seesaw", "Seesaw.pdf", "Young-jun Yi, Funers", [1,-.46,.55]),
}
BASE = "https://ev3lessons.com/RobotDesigns/instructions/"
LICENCE = "https://creativecommons.org/licenses/by-nc-sa/4.0/"
LANGS = ("EN", "NB", "RU", "DE")
INTRO = (
    "Start with loose parts. Earlier parts appear pale. Check the original for hidden joints and wiring. This model has not been physically tested.",
    "Start med løse deler. Tidligere deler vises i lyse farger. Se originalen for skjulte fester og kabler. Modellen er ikke fysisk testet.",
    "Начните с отдельных деталей. Ранее установленные детали показаны бледным цветом. Сверяйте скрытые крепления и проводку с оригиналом. Сборка не проверена на практике.",
    "Beginne mit losen Teilen. Bereits montierte Teile erscheinen blass. Prüfe verdeckte Verbindungen und Kabel im Original. Der Aufbau wurde nicht praktisch getestet.",
)


def captions(values):
    return [f"**{lang}** · {text}\n" for lang, text in zip(LANGS, values, strict=True)]


def document(key):
    name, pdf, by, final_eye = MODELS[key]
    folder = HERE / key
    stem = key.replace("/", "-") + "-reference"
    groups = stages(folder / "model.ldr")
    steps = json.loads((folder / "steps.json").read_text(encoding="utf-8-sig"))
    lines = [f"# {name}", "", f"{by} · [PDF]({BASE}{pdf}) · [LDraw](model.ldr) · [Source notes](AUDIT.md)", "",
             *captions(INTRO), f"![{name}]({stem}.png)", ""]
    if key == "quadcopter":
        lines += ["**Keep unpowered · Ikke slå på strømmen · Не включайте питание · Strom ausgeschaltet lassen**", ""]
    jobs, rows = [], []
    for n, ((_, additions), step) in enumerate(zip(groups, steps, strict=True), 1):
        eye, page, text = step["eye"], step["page"], step["text"]
        if len(eye) != 3 or not math.isfinite(math.hypot(*eye)) or not (eye[0] or eye[2]):
            raise ValueError((key, n, "invalid camera"))
        if not all(isinstance(t, str) and t.strip() for t in text) or len(text) != 4:
            raise ValueError((key, n, "missing caption"))
        if key == "droidbot-jr" and n == 13 and page is None:
            source = f"[LXF]({BASE}DroidJR.lxf)"
        else:
            if type(page) is not int or page <= 0:
                raise ValueError((key, n, "page number"))
            original = "../" * (3 + len(Path(key).parts)) + f"lessons/ev3lessons/{key}/{page}.webp"
            if not (folder / original).is_file():
                raise ValueError((key, n, original))
            source = f"[{name} · {page}]({original}) · [PDF {page}]({BASE}{pdf}#page={page})"
        file = f"steps/{stem}-{n:02}.png"
        lines += [f"## {n} / {len(groups)}", "", *captions(text), inventory(additions), "",
                  f"![{name} · {n}]({file})", "", source, ""]
        rows = rows + additions
        # A close-up can start with a detached unit. Highlight that unit again at installation.
        first = step.get("first", 1)
        mount = step.get("mount", n)
        if type(first) is not int or type(mount) is not int or not 1 <= first <= mount <= n:
            raise ValueError((key, n, "assembly range"))
        skip = sum(len(parts) for _, parts in groups[:first-1])
        previous = sum(len(parts) for _, parts in groups[first-1:mount-1])
        jobs.append([f"{key}/{file}", eye, rows[skip:], previous, 850])
    owner = "© GEARS Inc." if key == "simple-sugo" else "© 2020 EV3Lessons.com"
    lines += [f"{owner} · {by}. Brick Studio · LDraw reconstruction and new instructions · "
              f"[CC BY-NC-SA 4.0]({LICENCE}) · [Parts library](https://library.ldraw.org/)."]
    jobs.append([f"{key}/{stem}.png", final_eye, rows, 0, 1100])
    print(f"{key}: {len(groups)} stages, {len(rows)} placements", flush=True)
    return "\n".join(lines) + "\n", jobs


def meshes(prepare, ids, prefix):
    """Add the local third-party sensor envelope to the standard parts library."""
    prepare.geometry(ids - {"sugoeyes"}, prefix=prefix)
    if "sugoeyes" in ids:
        file = prepare.BUILD / (prefix+"cad.json")
        data = json.loads(file.read_text(encoding="utf8"))
        board = HERE / "simple-sugo/sugoeyes.dat"
        panels = [line for line in board.read_text(encoding="ascii").splitlines() if line.startswith("4 ")]
        if not panels or any(len(line.split()) != 14 for line in panels):
            raise ValueError("Invalid SumoEyes housing")
        data["sugoeyes.dat"] = panels
        file.write_text(json.dumps(data), encoding="utf8")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("models", nargs="*", help="Model folder(s). Default: all.")
    cli.add_argument("--render", type=Path, metavar="LIBRARY_DIR")
    cli.add_argument("--write", action="store_true", help="Write BUILD.md for each selected model")
    args = cli.parse_args()
    docs, jobs = {}, []
    for key in args.models or MODELS:
        doc, plates = document(key)
        docs[HERE / key] = doc
        jobs.extend(plates)
    if args.render:
        sys.path.insert(0, str(HERE.parents[1]))
        import prepare
        prepare.BUILD = args.render.resolve()
        meshes(prepare, {part[0] for job in jobs for part in job[2]}, prefix="gallery-")
        subprocess.run(["node", str(HERE / "render.cjs"), str(prepare.BUILD / "gallery-cad.json")],
                       input=json.dumps(jobs), text=True, check=True)
    for path, *_ in jobs:
        data = (HERE / path).read_bytes()
        key = path.split("/steps/")[0] if "/steps/" in path else path.rsplit("/", 1)[0]
        source = BASE + MODELS[key][1]
        if not (data.startswith(b"\x89PNG\r\n\x1a\n") and b"License\0"+LICENCE.encode() in data
                and b"Source\0"+source.encode() in data and b"Copyright\0" in data):
            raise ValueError(("wrong source or missing credit", path))
    for folder, doc in docs.items():
        path = folder / "BUILD.md"
        if args.write:
            path.write_text(doc, encoding="utf8", newline="\n")
        if path.read_text(encoding="utf8") != doc or not (folder / "AUDIT.md").is_file():
            raise ValueError(("missing notes or stale guide", path))
    print(f"Checked {len(jobs)} credited plates and {len(docs)} manuals")


if __name__ == "__main__":
    main()
