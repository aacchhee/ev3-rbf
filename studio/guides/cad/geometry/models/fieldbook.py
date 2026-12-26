"""Export an independent design as a stand-alone Quarto field guide."""
import argparse
from collections import Counter
from html import escape
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

from book_parts import DISCOVERY, labels as part_labels, physical
from check_fieldguide import check

ROOT = Path(__file__).resolve().parent
LANG = ("en", "nb", "ru", "de")
GUIDES = ("fll-263", "fll-265", "fll-282", "fll-337", "fll-414", "fll-1044") + tuple(DISCOVERY)


def inspiration(key):
    return "Laurens Valk · The EV3 Discovery Book" if key in DISCOVERY else "FLLCasts"

# One set of pictures for all four languages. Fragment links and the language
# switch work from a file URL, with no scripts or remote resources.
STYLE = """
body{margin:auto;max-width:72rem;background:#f3f6fa;color:#152843;font:17px/1.45 system-ui}
main{padding:1rem;overflow-wrap:anywhere}a{color:#074998}header,footer{padding:.75rem 0}
h1{font-size:1.4rem;margin:0 0 .5rem}h2{margin:.5rem 0;font-size:1.2rem}
label,nav a,.moves a{padding:.55rem .85rem;background:white;display:inline-block;
border:1px solid #9eb3cb;border-radius:.5rem;font-weight:600;color:#154780;text-decoration:none}
input{position:absolute;opacity:0}label{cursor:pointer;margin-right:.35rem}
input:focus-visible+label,a:focus-visible{outline:3px solid #cc5800}
input:checked+label,nav a[aria-current]{color:white;background:#154780}
nav,.moves{display:flex;flex-wrap:wrap;gap:.3rem;align-items:center}
.moves{justify-content:space-between;padding:.45rem 0}
article,.caption{display:none}
article:target,main:not(:has(article:target)) #start{display:block}
figure{margin:0;background:white;border-radius:.6rem;padding:.55rem}
img{width:100%;height:auto;display:block}figcaption{color:#305071;font-size:.9rem}
.panels{display:grid;gap:1rem;align-items:start;margin-top:1rem}
details{margin-top:1rem}summary{cursor:pointer;font-weight:700}
pre{white-space:pre-wrap;overflow-wrap:anywhere}li{margin:.3rem 0}
@media(min-width:56rem){.panels{grid-template-columns:minmax(0,2fr) minmax(0,3fr)}}
@media print{article,.panels{display:block!important}article{break-before:page}
nav,.moves,input,label{display:none}figure{break-inside:avoid}img{max-height:40vh;object-fit:contain}}
""" + "".join(f"#{lang}:checked~article .{lang}{{display:inline}}" for lang in LANG)


def local(text):
    return "".join(f'<span class="caption {lang}" lang="{lang}">{escape(value)}</span>'
                   for lang, value in zip(LANG, text, strict=True))


def page(folder, work):
    def read(name):
        return (folder / name).read_text(encoding="utf8")

    def picture(file, labels):
        shutil.copyfile(folder / file, work / Path(file).name)
        return (f'<figure><img src="{Path(file).name}" alt="{escape(title)} · {labels[0]}">'
                f'<figcaption>{local(labels)}</figcaption></figure>')

    def parts(rows):
        items = []
        for (part, color), qty in Counter(physical(rows)).items():
            items.append(f'<li><b>{qty} ×</b> {descriptions[part, color]} · <code>{part}</code></li>')
        return "<ul>" + "".join(items) + "</ul>"

    doc = read("BUILD.md")
    title = doc.splitlines()[0].removeprefix("# ")
    source = re.search(r"\[Inspiration\]\((https://[^)]+)\)", doc)[1]
    steps = json.loads(read("steps.json"))
    rows = json.loads(read("transforms.json"))
    descriptions = {}
    discovery = folder.name in DISCOVERY
    author = inspiration(folder.name)
    for line in read("parts.md").splitlines():
        if re.match(r"^\| \d+ ", line):
            _, _, name, tone, part, *_ = (x.strip() for x in line.split("|"))
            color = int(tone.rsplit("(", 1)[1].rstrip(")"))
            pid = part.strip(chr(96))
            descriptions[pid, color] = local(part_labels(pid, color)) if discovery else escape(f"{name} · {tone}")
    intro = [re.findall(rf"\*\*{lang.upper()}\*\* · (.+)", doc.split("\n## ")[0])[-1] for lang in LANG]
    body = [f"<style>{STYLE}</style><main><header><h1>{escape(title)}</h1>"
            f'<a href="{escape(source)}">Inspired by {author} ↗</a> · ev3-rbf</header>']
    for lang in LANG:
        default = " checked" if lang == "en" else ""
        body.append(f'<input type="radio" name="lang" id="{lang}"{default}>'
                    f'<label for="{lang}">{lang.upper()}</label>')

    ids = ["start", *(f"step-{i}" for i in range(1, len(steps)+1)), "views"]
    heading = local(("Step", "Trinn", "Шаг", "Schritt"))
    inventory = local(("Parts", "Deler", "Детали", "Teile"))
    cables = DISCOVERY[folder.name][3] if discovery else (3 if folder.name == "fll-414" else 2)
    cable_note = local(("Flexible leads", "Kabler", "Кабели", "Kabel"))
    if discovery:
        cable_note = "6 × AA · " + cable_note
    for index, key in enumerate(ids):
        body.append(f'<article id="{key}"><div class="moves">')
        if index:
            body.append(f'<a rel="prev" href="#{ids[index-1]}">← {local(("Back","Tilbake","Назад","Zurück"))}</a>')
        if index < len(ids)-1:
            body.append(f'<a rel="next" href="#{ids[index+1]}">{local(("Next","Neste","Далее","Weiter"))} →</a>')
        body.append('</div><nav>')
        for i, target in enumerate(ids):
            mark = ' aria-current="step"' if index == i else ""
            name = inventory if not i else (str(i) if i <= len(steps) else local(("Views","Visninger","Виды","Ansichten")))
            body.append(f'<a href="#{target}"{mark}>{name}</a>')
        body.append('</nav>')
        if not index:
            body.append(f'<p>{local(intro)}</p><p>{cable_note} · {cables}</p><div class="panels"><div><h2>{inventory} · {sum(Counter(physical(rows)).values())}</h2>'
                        + parts(rows) + '</div>' + picture("cover.png", ("Model","Modell","Модель","Modell")) + '</div>')
        elif key == "views":
            if discovery:
                body.append(f'<p class="finish">{local(steps[-1]["finish"])}</p>')
            body.append('<div class="panels">')
            for file, labels in [("front", ("Front","Foran","Спереди","Vorne")),
                                 ("back", ("Back","Bak","Сзади","Hinten")),
                                 ("underside", ("Underside","Underside","Снизу","Unterseite"))]:
                body.append(picture(file + ".png", labels))
            body.append('</div>')
        else:
            info = steps[index-1]
            body.append(f'<div class="panels"><div><h2>{heading} {index} / {len(steps)}</h2>'
                        f'<p class="instruction">{local(info["text"])}</p>'
                        + parts(rows[info["first"]-1:info["last"]]) + '</div><div>')
            body.append(picture(f"steps/{index:02}.png", ("Assembly","Montering","Сборка","Montage")))
            if info.get("focus"):
                body.append(picture(f"steps/{index:02}-detail.png", ("Detail","Detalj","Деталь","Detail")))
            body.append('</div></div>')
        body.append("</article>")
    body.append(f'<footer>Inspired by {author}. Independent design, steps and drawings '
                'by ev3-rbf contributors using <a href="https://library.ldraw.org/">LDraw</a>. '
                '<details><summary>Credits · CC BY 2.0 / 4.0</summary><pre>'
                + escape(read("credits.json")) + '</pre></details></footer></main>')
    return "\n".join(body)



def export(key, output):
    check(key, None)
    with tempfile.TemporaryDirectory() as scratch:
        work = Path(scratch)
        source = work / f"{key}.qmd"
        html = page(ROOT / key, work)
        header = f"""---
pagetitle: "{key} · Inspired by {inspiration(key)}"
format:
  html:
    minimal: true
    theme: none
    embed-resources: true
    html-math-method: plain
---

"""
        source.write_text(header + "```{=html}\n" + html + "\n```\n", encoding="utf8")
        subprocess.run(["quarto", "render", source.name], check=True, cwd=work)
        rendered = source.with_suffix(".html")
        result = rendered.read_text(encoding="utf8")
        if result.count("data:image/png;base64,") != html.count("<img "):
            raise ValueError(f"{key} contains a missing or unembedded drawing")
        output.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(rendered, output / rendered.name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Destination outside the source checkout")
    parser.add_argument("models", nargs="+", choices=GUIDES)
    args = parser.parse_args()
    for model in args.models:
        export(model, args.output)
