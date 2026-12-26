"""Build a self-contained Quarto field manual from the same steps as BUILD.md.

Run after guides.py --write --render LIBRARY_DIR MODEL. The meshes remain in
the scratch directory. No book project, network download or robot is needed.
"""
import argparse
from collections import Counter
from html import escape
import json
from pathlib import Path
import subprocess

from guides import BASE, HERE, INTRO, LANGS, LICENCE, MODELS, document, stages

LABELS = (
    ("English", "Assembly", "Step", "Back", "Next", "Parts", "Original", "Keep unpowered"),
    ("Bokmål", "Modell", "Trinn", "Tilbake", "Neste", "Deler", "Original", "La strømmen være av"),
    ("Русский", "Модель", "Шаг", "Назад", "Далее", "Детали", "Оригинал", "Не включайте питание"),
    ("Deutsch", "Modell", "Schritt", "Zurück", "Weiter", "Teile", "Original", "Strom ausgeschaltet lassen"),
)

STYLE = """
* {box-sizing:border-box}
body {margin:auto; max-width:68rem; padding:1rem; font:1rem/1.45 system-ui,sans-serif; color:#182939}
h1 {font-size:1.6rem; margin:0}
h2 {font-size:1.15rem; margin:.5rem 0}
header, nav, .tray {display:flex; align-items:center; gap:.5rem; flex-wrap:wrap}
nav {background:#f1f6f8; padding:.5rem; margin:.8rem 0; border-radius:.5rem}
button, select {font:inherit; color:#173e60; background:white; min-height:44px;
  padding:.45rem .75rem; border:1px solid #7393a8; border-radius:.4rem}
button:disabled {opacity:.45}
a {color:#115885}
.plate {width:100%; max-height:52vh; object-fit:contain}
.tray span {display:inline-grid; text-align:center; gap:.25rem; font-size:.84rem; padding:.2rem}
.tray img {width:5rem; height:4.4rem; object-fit:contain}
footer {border-top:1px solid #c5d5dc; font-size:.85rem; padding-top:.5rem}
@media(min-width:960px) {
  .panel {display:grid; grid-template-columns: 54% 1fr; align-items:start; gap:1rem}
  .plate {max-height:65vh}
}
@media print {nav {display:none} article {display:block!important;break-after:page}}
"""

SCRIPT = """
const lang = document.querySelector('#language');
const picker = document.querySelector('#page');
const pages = [...document.querySelectorAll('article')];
const prev = document.querySelector('#prev'), next = document.querySelector('#next');
function show(i) {
  i = Math.max(0, Math.min(pages.length - 1, i || 0));
  document.documentElement.lang = lang.value;
  document.querySelectorAll('[data-lang]').forEach(el => el.hidden = el.dataset.lang !== lang.value);
  pages.forEach((p,n) => p.hidden = n !== i);
  const t = labels[lang.selectedIndex];
  prev.textContent = '‹ ' + t[3];
  next.textContent = t[4] + ' ›';
  prev.disabled = i === 0;
  next.disabled = i === pages.length - 1;
  [...picker.options].forEach((option,n) =>
    option.textContent = n ? t[2]+' '+n+' / '+(pages.length-1) : t[1]);
  picker.selectedIndex = i;
  history.replaceState(null, '', '#' + lang.value + '-' + i);
}
prev.onclick = () => show(picker.selectedIndex-1);
next.onclick = () => show(picker.selectedIndex+1);
lang.onchange = picker.onchange = () => show(picker.selectedIndex);
const match = location.hash.match(/^#(en|nb|ru|de)-(\\d+)$/);
if (match) lang.value = match[1];
show(match ? Number(match[2]) : 0);
"""


def translated(texts):
    return ''.join(f'<span data-lang="{lang.lower()}" lang="{lang.lower()}">{escape(t)}</span>'
                   for lang, t in zip(LANGS, texts, strict=True))


def labels(index):
    return translated([row[index] for row in LABELS])


def make(key, scratch, render):
    folder = HERE / key
    name, pdf, author, _ = MODELS[key]
    stem = key.replace('/', '-') + '-reference'
    original = BASE + pdf
    guide, _ = document(key)
    if (folder / 'BUILD.md').read_text(encoding='utf8') != guide:
        raise ValueError('Regenerate the model guide before building the manual')
    groups = stages(folder / 'model.ldr')
    steps = json.loads((folder / 'steps.json').read_text(encoding='utf-8-sig'))
    parts = Counter((pid, colour) for _, rows in groups for pid, colour, *_ in rows)

    def icon(pid, colour):
        return f'parts/{stem}-{pid}-{colour}.png'

    if scratch:
        jobs = [[f'{key}/{icon(pid, colour)}', [.8, -.8, .56], [[pid, colour]], 0, 230]
                for pid, colour in parts]
        subprocess.run(['node', str(HERE / 'render.cjs'), str(scratch.resolve() / 'gallery-cad.json')],
                       input=json.dumps(jobs), text=True, check=True)

    def tray(counts):
        html = ['<div class="tray">']
        for (pid, colour), count in counts.items():
            image = icon(pid, colour)
            if not (folder / image).is_file():
                raise FileNotFoundError(image)
            html.append(f'<span><img src="{image}" alt="{pid} / {colour}">{count} × {pid}</span>')
        return ''.join(html) + '</div>'

    html = ['---', 'format:', '  html:', '    theme: none', '    embed-resources: true',
            '    minimal: true', f'pagetitle: "{name}"', '---', '', '```{=html}',
            f'<style>{STYLE}</style>', f'<header><h1>{escape(name)}</h1>',
            '<select id="language" aria-label="Language">' +
            ''.join(f'<option value="{lang.lower()}">{row[0]}</option>'
                    for lang, row in zip(LANGS, LABELS, strict=True)) + '</select></header>',
            '<nav><button id="prev">‹</button><select id="page" aria-label="Step">' +
            ''.join(f'<option>{i}</option>' for i in range(len(steps)+1)) +
            '</select><button id="next">›</button></nav>']
    if key == 'quadcopter':
        html.append(f'<strong>{labels(7)}</strong>')
    html += [f'<article><p>{translated(INTRO)}</p>',
             f'<img class="plate" src="{stem}.png" alt="{name}">',
             f'<h2>{labels(5)} · {parts.total()}</h2>', tray(parts), '</article>']
    for n, ((_, rows), step) in enumerate(zip(groups, steps, strict=True), 1):
        page = step['page']
        counts = Counter((pid, colour) for pid, colour, *_ in rows)
        html += [f'<article><div class="panel"><img class="plate" src="steps/{stem}-{n:02}.png" alt="{name} {n}">',
                 f'<div><h2>{labels(2)} {n}</h2><p>{translated(step["text"])}</p>',
                 f'<h2>{labels(5)} · {len(rows)}</h2>', tray(counts),
                 f'<p><a href="{original}#page={page}">{labels(6)} · {page}</a></p>',
                 '</div></div></article>']
    owner = "© GEARS Inc." if key == "simple-sugo" else "© 2020 EV3Lessons.com"
    credit = "Brick Studio redraw and new instructions" if key == "simple-sugo" else "Brick Studio"
    html += [f'<footer><a href="{original}">{escape(author)}</a> · {owner} ·',
             f'{credit} · <a href="{LICENCE}">CC BY-NC-SA 4.0</a> ·',
             '<a href="https://library.ldraw.org/">LDraw.org</a></footer>',
             '<script>const labels = ' + json.dumps(LABELS) + ';' + SCRIPT + '</script>', '```', '']
    qmd = folder / 'manual.qmd'
    qmd.write_text('\n'.join(html), encoding='utf8', newline='\n')
    if render:
        subprocess.run(['quarto', 'render', qmd.name, '--no-execute'], cwd=folder, check=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('model', choices=MODELS)
    parser.add_argument('--parts', type=Path, help='Scratch directory of the most recent guides.py render')
    parser.add_argument('--render', action='store_true')
    args = parser.parse_args()
    make(args.model, args.parts, args.render)
