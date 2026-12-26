"""Generate independent Quarto field manuals from fieldguide's checked data."""
from collections import Counter
from html import escape
from pathlib import Path
import argparse
import json
import re

HERE = Path(__file__).resolve().parent
# LDraw ID, colour, counts from Education 45544, 45560. Count units assembled.
# An absent key needs a sourcing decision, never assume an alias is compatible.
STOCK = """
95646 15 1 0
95658 15 2 0
99455 15 1 0
95652 15 1 0
95650 15 1 0
95648 15 2 0
32523 0 2 0
32523 71 0 10
32523 15 0 1
32523 4 4 2
32523 14 4 0
32523 1 4 0
32523 2 4 0
32316 71 4 5
32524 71 4 16
40490 71 6 7
32525 71 4 6
41239 71 6 0
32278 15 6 13
60484 0 4 2
60483 0 4 6
32140 4 6 4
32140 71 0 8
32526 71 2 6
32526 15 4 0
32271 71 4 4
32348 15 6 0
32009 15 4 2
6629 0 4 2
64178 71 1 6
64179 71 3 9
2780 0 60 170
3673 71 10 0
6558 1 30 33
32556a 19 6 14
59443 71 4 2
43093 1 20 57
3749 19 8 6
32054 4 22 0
32062 4 10 22
4519 71 14 12
3705 0 4 5
32073 71 6 8
3706 0 4 1
94925 71 4 0
44294 71 5 2
3707 0 2 1
60485 71 2 5
3737 0 2 1
3708 0 2 1
87083 72 2 8
55013 72 2 6
6587 69 2 16
3713 71 10 45
32123a 14 10 16
6538b 4 6 4
6536 71 8 4
42003 72 8 4
32184 0 8 4
32013 0 4 6
32034 0 4 5
32014 0 2 2
87082 71 4 2
56908 71 2 2
41897 0 2 2
3649 71 2 2
3648b 72 4 3
10928 72 4 2
32269 0 2 1
32270 0 2 2
32498 0 2 0
32072 0 4 0
6589 19 2 3
64392 0 1 0
64682 0 1 0
87080 0 1 1
87086 0 1 1
"""
stock = {(n, int(c)): (int(a), int(b)) for n,c,a,b in
         (line.split() for line in STOCK.strip().splitlines())}
LEGO = 'https://education.lego.com/en-gb/product-resources/mindstorms-ev3/downloads/whats-in-the-box/'
LANG = ('en','nb','ru','de')
labels = [
    ('Overview','Oversikt','Обзор','Übersicht'),
    ('Step','Trinn','Шаг','Schritt'),
    ('Front','Foran','Спереди','Vorne'),
    ('Back','Bak','Сзади','Hinten'),
    ('Underneath','Underside','Снизу','Unterseite'),
    ('Detail','Detalj','Крупный план','Detail'),
    ('New parts','Nye deler','Новые детали','Neue Teile'),
    ('CAD study · no physical test','CAD-modell · ikke fysisk testet',
     'Модель САПР · без физических испытаний','CAD-Modell · kein Praxistest'),
    ('Earlier parts are pale. Open any drawing to enlarge it.',
     'Tidligere deler er lyse. Trykk på en tegning for å forstørre den.',
     'Ранее установленные детали бледнее. Нажмите на рисунок для увеличения.',
     'Bereits montierte Teile sind blass. Tippe zum Vergrößern auf ein Bild.'),
    ('Kit check','Deler i settene','Сверка с наборами','Teilevergleich'),
    ('Source and credits','Kilde og kreditering','Источник и авторы','Quelle und Urheber'),
]

def tr(row):
    if isinstance(row, int):
        row = labels[row]
    return ''.join(f'<span lang="{l}">{escape(t)}</span>' for l,t in zip(LANG,row,strict=True))


def guide(key, check):
    root = HERE / key
    read = lambda name: (root/name).read_text('utf8')
    rows = json.loads(read('transforms.json'))
    steps = json.loads(read('steps.json'))
    names = {(p,int(c)): (n,col) for n,col,c,p in re.findall(
        r'^\| \d+ \| ([^|]+) \| ([^|]+) \((\d+)\) \| \x60([^\x60]+)\x60', read('parts.md'), re.M)}
    title = read('BUILD.md').splitlines()[0][2:]
    original = re.search(r'https://(?:www\.)?fllcasts\.com/materials/[^)\s]+', read('SOURCES.md')).group()
    def count(seq):
        return Counter((pid,color) for pid,color,*_ in seq)
    bom = count(rows)
    def plate(link, alt):
        if not (root/link).is_file():
            raise FileNotFoundError(link)
        return f'<img src="{link}" alt="{escape(alt)}" tabindex="0" role="button">'
    lines = [f'---\ntitle: "{title}"\nformat:\n  html:\n    theme: none\n    toc: false\n    minimal: true\n---',
             '', chr(96)*3+'{=html}', STYLE,
             '<main id="manual" data-l="en">',
             f'<header><b>{escape(title)}</b><select aria-label="Language">'
             '<option value="en">English</option><option value="nb">Bokmål</option>'
             '<option value="ru">Русский</option><option value="de">Deutsch</option></select></header>',
             '<nav><button id="prev" aria-label="Previous">←</button><select id="jump" aria-label="Step"></select>'
             '<button id="next" aria-label="Next">→</button></nav>',
             f'<article id="s0"><div class="grid"><div>{plate("cover.png", title)}</div><aside>'
             f'<strong>{tr(7)}</strong><p>{tr(8)}</p><div class="portraits">']
    for j,v in enumerate(('front','back','underside'),2):
        lines.append(f'<figure>{plate(v+".png",v)}<figcaption>{tr(j)}</figcaption></figure>')
    lines.append('</div></aside></div></article>')
    total = Counter()
    for i,step in enumerate(steps,1):
        counts = count(rows[step['first']-1:step['last']])
        total += counts
        img = f'steps/{i:02d}'
        lines += [f'<article id="s{i}" hidden><div class="grid"><div>{plate(img+".png",str(i))}</div>',
                  f'<aside><strong>{tr(1)} {i} / {len(steps)}</strong><p>{tr(step["text"])}</p>']
        if step.get('focus'):
            lines.append(f'<figure class="close">{plate(img+"-detail.png",str(i)+" detail")}<figcaption>{tr(5)}</figcaption></figure>')
        lines.append(f'<h3>{tr(6)}</h3><ul>')
        for k,qty in counts.items():
            n,col = names[k]
            lines.append(f'<li><b>{qty} ×</b> <code>{escape(k[0])}</code> · {escape(col)} · {escape(n)}</li>')
        lines.append('</ul></aside></div></article>')
    if total != bom:
        raise ValueError('tray mismatch')
    kit = [f'# {title} · {sum(bom.values())} rigid parts', '',
           f'One [45544 and one 45560]({LEGO}). Counts by part and colour. '
           'Source any listed excess separately. A question mark reserves the entire quantity for manual verification. '
           'Confirm mould, tyre profile and axle fit before substituting. Count cables separately.', '',
           '| ID | Colour | Used | 45544 | 45560 | Extra or check |', '|---|---|---:|---:|---:|---:|']
    extra = []
    for k,q in sorted(bom.items()):
        a,b = stock.get(k, ('?', '?'))
        need = f'{q} ?' if a == '?' else str(max(0,q-a-b))
        name,col = names[k]
        kit.append(f'| {k[0]} | {col} | {q} | {a} | {b} | {need} |')
        if need != '0':
            extra.append(f'{need} × {k[0]} ({col})')
    lines += [f'<footer><a href="kit.md">{tr(9)}</a> · <a href="model.ldr">LDraw</a> · '
              f'<a href="SOURCES.md">{tr(10)}</a> · <a href="{original}">FLLCasts {key[4:]}</a><br>'
              'Design &amp; drawings © ev3-rbf contributors · '
              '<a href="credits.json">LDraw.org authors</a> · '
              '<a href="https://creativecommons.org/licenses/by/2.0/">CC BY 2.0</a> / '
              '<a href="https://creativecommons.org/licenses/by/4.0/">4.0</a></footer>',
              '<dialog><button aria-label="Close">×</button><img alt=""></dialog></main>',
              SCRIPT, chr(96)*3]
    for name,content in [('guide.qmd',lines),('kit.md',kit)]:
        out = '\n'.join(content)+'\n'
        if check:
            if read(name) != out:
                raise ValueError(f'Stale {key}/{name}')
        else:
            (root/name).write_text(out,encoding='utf8',newline='\n')
    print(key, len(steps), sum(bom.values()), 'extra or check:', ', '.join(extra) or 'none')


STYLE = """<style>
body>header,#title-block-header,h1.title{display:none}body{margin:0;color:#173243;font:17px/1.45 system-ui;background:#f2f6f6}
#manual{max-width:1180px;margin:auto;padding:0 3vw 18px}header,nav,footer{display:flex;align-items:center;justify-content:space-between;gap:.6rem;padding:.65rem 0;flex-wrap:wrap}
header b{font-size:clamp(19px,3.5vw,31px);letter-spacing:-.04em}
nav{position:sticky;top:0;background:#f2f6f6;z-index:1;border-top:1px solid #cad9dd}
button,select{background:white;border:1px solid #99adb5;border-radius:9px;font:inherit;min-height:46px;padding:6px 13px;color:inherit}
button{background:#08545d;color:white;font-size:21px;cursor:pointer;min-width:65px}button:disabled{opacity:.4}
article{border:1px solid #d7e2e5;background:white;border-radius:16px;padding:16px}
.grid{display:grid;grid-template-columns:1.35fr 1fr;gap:20px}
aside{min-width:0}strong{color:#075865}h3,p,ul{margin:8px 0}ul{list-style:none;padding:0;font-size:14px}
li{border-top:1px solid #e0e7e8;padding:6px 0}li b{color:#066567}code{font-size:14px}
img{cursor:zoom-in;display:block;width:100%;object-fit:contain;max-height:68vh}
figure{margin:0}figcaption{font-size:13px;text-align:center}
.portraits{display:flex;gap:.7em}.portraits figure{width:32%}
.close img{max-height:26vh}footer{display:block;font-size:14px;color:#43606a}a{color:#075965}
dialog{width:94vw;border:0;border-radius:14px}dialog button{position:absolute;top:8px;right:8px}dialog img{max-height:84vh;cursor:zoom-out}
dialog::backdrop{background:#102b39bf}#manual span[lang]{display:none}
#manual[data-l=en] span[lang=en],#manual[data-l=nb] span[lang=nb],#manual[data-l=ru] span[lang=ru],#manual[data-l=de] span[lang=de]{display:inline}
@media(max-aspect-ratio:1/1),(max-width:720px){.grid{grid-template-columns:1fr;gap:12px}img{max-height:42vh}.close{float:right;max-width:46%;margin-left:.8rem}ul{clear:both}}
</style>"""
SCRIPT = """<script>
(()=>{
 const root=document.getElementById('manual'), get=s=>root.querySelector(s), pages=[...root.querySelectorAll('article')];
 const language=get('header select'), jump=get('#jump'), modal=get('dialog');
 const names={en:['Overview','Step'],nb:['Oversikt','Trinn'],ru:['Обзор','Шаг'],de:['Übersicht','Schritt']};
 function show(n){
   n=Math.max(0,Math.min(pages.length-1,n||0));
   pages.forEach((a,i)=>a.hidden=n!==i);
   jump.selectedIndex=n; get('#prev').disabled=!n; get('#next').disabled=n===pages.length-1;
   history.replaceState(null,'','#s'+n); window.scrollTo(0,0);
 }
 function setLanguage(){
   const lang=language.value, labels=names[lang], n=Number(location.hash.slice(2));
   root.dataset.l=lang; document.documentElement.lang=lang;
   jump.replaceChildren(...pages.map((a,i)=>new Option(i?labels[1]+' '+i+' / '+(pages.length-1):labels[0],i)));
   show(n);
 }
 language.onchange=setLanguage; jump.onchange=()=>show(jump.selectedIndex);
 get('#prev').onclick=()=>show(jump.selectedIndex-1);get('#next').onclick=()=>show(jump.selectedIndex+1);
 root.querySelectorAll('article img').forEach(img=>{
   img.onclick=()=>{get('dialog img').src=img.src;modal.showModal()};
   img.onkeydown=e=>{if(e.key==='Enter')img.click()};
 });
 modal.onclick=()=>modal.close();setLanguage();
})();
</script>"""

if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('models',nargs='+')
    cli.add_argument('--check',action='store_true')
    args = cli.parse_args()
    for key in args.models:
        guide(key,args.check)
