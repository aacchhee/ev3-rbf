"""Compile the CAD stages into an offline Quarto guide. Run next to fieldguide.py."""
import argparse
from collections import Counter
import html
import json
from pathlib import Path
import re
import shutil

HERE = Path(__file__).resolve().parent
LANG = ('en', 'nb', 'ru', 'de')
UI = [
    ['Overview','Oversikt','Обзор','Überblick'],
    ['Front','Foran','Спереди','Vorne'],
    ['Back','Bak','Сзади','Hinten'],
    ['Underside','Underside','Снизу','Unterseite'],
    ['Step','Trinn','Шаг','Schritt'],
    ['Detail','Detalj','Деталь','Detail'],
    ['Parts','Deler','Детали','Teile'],
    ['Next','Neste','Далее','Weiter'],
    ['Previous','Forrige','Назад','Zurück'],
    ['Unpowered proposal','Forslag uten strøm','Проект без питания','Entwurf ohne Strom'],
    ['Full view','Helhet','Общий вид','Gesamtbild'],
]
PAGE = """---
pagetitle: @TITLE@
engine: markdown
filters: [ctm-assessment]
format:
  html:
    theme: none
    minimal: true
    html-math-method: plain
---

```{=html}
<style>
*{box-sizing:border-box}body{font:17px/1.42 system-ui,sans-serif;color:#172e42;background:#f1f4f5;margin:0}
main{max-width:1240px;margin:auto;padding:clamp(14px,3vw,38px)}
header,nav,footer,.views{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
header,footer{justify-content:space-between}h1{font-size:clamp(1.4rem,3.5vw,2.3rem);margin:0;letter-spacing:-.04em}
small{font-size:14px}button,select{min-height:46px;border:1px solid #c8d1d6;border-radius:7px;background:white;color:inherit;font:inherit;padding:7px 13px}
button{cursor:pointer}button:disabled{cursor:default;opacity:.45}button[aria-pressed=true],#next{background:#11576b;color:white}
nav{margin:1em 0}#jump{flex:1;min-width:130px}progress{display:block;width:100%;height:7px;accent-color:#127769}
article{display:grid;grid-template-columns:minmax(0,1.9fr) minmax(280px,1fr);background:white;margin-top:14px;border-radius:14px;overflow:hidden}
figure{margin:0;text-align:center;padding:14px;align-self:center}img{width:100%;height:clamp(260px,53vh,650px);object-fit:contain}
.views{justify-content:center}aside{padding:clamp(16px,2vw,32px);background:#fafbf9;border-left:1px solid #e1e8e6}
strong{letter-spacing:.04em;color:#975211}p{font-size:1.13rem}ul{list-style:none;padding:0;margin:0}li{display:flex;gap:9px;padding:7px 0;border-top:1px solid #dbe4e6;align-items:baseline}
li b{white-space:nowrap;color:#11576b}code{font-size:14px}li span{font-size:15px;overflow-wrap:anywhere}
footer{margin-top:16px;font-size:14px}a{color:#11576b}
@media (max-aspect-ratio:1/1),(max-width:780px){article{display:block}img{height:41vh}aside{border:0}p{margin:8px 0}main{padding:15px}nav{margin:10px 0}}
</style>
<main>
<header><h1>@HEAD@</h1><select id="locale" aria-label="Language"><option value="en">English</option><option value="nb">Norsk bokmål</option><option value="ru">Русский</option><option value="de">Deutsch</option></select></header>
<nav><button id="prev"></button><select id="jump" aria-label="Step"></select><button id="next"></button></nav>
<progress></progress>
<article>
<figure><a id="zoom" target="_blank"><img id="plate" alt=""></a><div class="views"></div></figure>
<aside aria-live="polite"><strong></strong>@EXTRA@<p id="caption"></p><h3></h3><ul></ul></aside>
</article>
<footer><span><a href="@SOURCE@">FLLCasts · @ID@</a> · <a href="model.ldr">LDraw</a> · <a href="parts.md">BOM</a> · <a href="SOURCES.md">Fit</a></span><span>ev3-rbf · <a href="credits.json">LDraw.org · CC BY 2.0 / 4.0</a></span></footer>
</main>
<script id="manual" type="application/json">@DATA@</script>
<script>
(()=>{
const q=s=>document.querySelector(s), [labels,stages]=JSON.parse(q('#manual').textContent);
const lang=q('#locale'),jump=q('#jump'),img=q('#plate'),last=stages.length-1;
let pos=0,view=0;
function draw(){
 const l=lang.selectedIndex,t=i=>labels[i][l],s=stages[pos];
 document.documentElement.lang=lang.value;@CALLS@
 q('strong').textContent=t(9);
 q('#caption').textContent=s.text[l];
 q('#prev').textContent='← '+t(8);q('#prev').disabled=!pos;
 q('#next').textContent=t(7)+' →';q('#next').disabled=pos===last;
 jump.replaceChildren(...stages.map((_,i)=>new Option(i?t(4)+' '+i+' / '+last:t(0),i)));
 jump.selectedIndex=pos;
 q('progress').max=last;q('progress').value=pos;
 const v=q('.views');v.replaceChildren();
 s.images.forEach(([file,k],i)=>{
   const b=document.createElement('button');b.textContent=t(k);b.setAttribute('aria-pressed',i===view);
   b.onclick=()=>{view=i;draw()};v.append(b);
 });
 const [file,k]=s.images[view];img.alt=jump.selectedOptions[0].text+' · '+t(k);q('#zoom').href=img.src=file;
 q('h3').textContent=pos?t(6)+' · '+s.tray.reduce((sum,row)=>sum+row[0],0):'';
 q('ul').replaceChildren(...s.tray.map(([n,p,c,name])=>{
   const li=document.createElement('li'),b=document.createElement('b'),a=document.createElement('span');
   b.textContent=n+' ×';a.textContent=p+' · '+c+' · '+name;li.append(b,a);return li;
 }));
}
function go(n){if(n>=0&&n<=last){pos=n;view=0;draw()}}
lang.onchange=draw;jump.onchange=()=>go(jump.selectedIndex);
q('#prev').onclick=()=>go(pos-1);q('#next').onclick=()=>go(pos+1);
document.addEventListener('keydown',e=>{if(e.target.tagName==='SELECT')return;
 if(e.key==='ArrowLeft')go(pos-1);if(e.key==='ArrowRight')go(pos+1)});
draw();
})();
</script>
```
"""


def compile_page(root):
    def read(name):
        return (root / name).read_text('utf8')
    doc = read('BUILD.md')
    title = doc.splitlines()[0][2:]
    source = re.search(r'\[Original\]\((https://[^)]+)\)', doc)[1]
    labels = {}
    for line in read('parts.md').splitlines():
        if line.startswith('| ') and line[2].isdigit():
            _, _, name, color, pid, *_ = map(str.strip, line.split('|'))
            label, code = color.rsplit(' (', 1)
            labels[pid.strip('`'), int(code[:-1])] = (label, name)
    stages = [dict(text=re.findall(r'\*\*[A-Z]{2}\*\* · (.+)', doc)[:4],
                   images=[[n+'.png', i] for i, n in enumerate(('cover','front','back','underside'))], tray=[])]
    # Display model-specific dry-fit instructions before the first step.
    notes = re.findall(r'^\*\*([A-Z]{2})\*\* · (.+)$', read('SOURCES.md'), re.M)
    if notes:
        if sorted(code for code, _ in notes) != ['DE', 'EN', 'NB', 'RU']:
            raise ValueError(f'{root.name}: need one fit note per language')
        by_code = dict(notes)
        stages[0]['text'] = [intro + ' ' + by_code[code]
                             for intro, code in zip(stages[0]['text'], ('EN', 'NB', 'RU', 'DE'))]
    rows = json.loads(read('transforms.json'))
    for i, s in enumerate(json.loads(read('steps.json')),1):
        counts = Counter((p,c) for p,c,*_ in rows[s['first']-1:s['last']])
        tray = [[n,p,*labels[p,c]] for (p,c),n in counts.items()]
        images = [[f'steps/{i:02}.png',10]]
        if s.get('focus'):
            images.append([f'steps/{i:02}-detail.png',5])
        stages.append(dict(text=s['text'],images=images,tray=tray))
    payload = json.dumps([UI,stages],ensure_ascii=False,indent=1).replace('<',r'\u003c')
    # Optional illustrated insert for joints hidden by the end of a step.
    extra = calls = ''
    if (root / 'JOINTS.html').is_file():
        extra = '<p><a id="joints" target="_blank" rel="noopener"></a></p>'
        calls = '''
 const joint=q('#joints');
 joint.href='JOINTS.html#'+lang.value;
 joint.textContent=['Before closing','Før du lukker','До закрытия узлов','Vor dem Schließen'][l]+' · 15 / 21 / 22';
 joint.parentElement.hidden=![0,15,21,22].includes(pos);'''
    return (PAGE.replace('@EXTRA@', extra).replace('@CALLS@', calls).replace('@TITLE@',json.dumps(title,ensure_ascii=False)).replace('@HEAD@',html.escape(title))
            .replace('@SOURCE@',html.escape(source)).replace('@ID@',root.name).replace('@DATA@',payload))


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('models',nargs='+')
    ap.add_argument('--stage',type=Path,help='Copy checked pages to a local CTM Assessment project')
    ap.add_argument('--write',action='store_true',help='Refresh checked-in Quarto sources')
    args = ap.parse_args()
    for key in args.models:
        root = HERE / key
        qmd = root / 'guide.qmd'
        text = compile_page(root)
        if args.write:
            qmd.write_text(text,encoding='utf8',newline='\n')
        if qmd.read_text('utf8') != text:
            raise ValueError(f'{key} guide.qmd is stale')
        if args.stage:
            out = args.stage / key
            out.mkdir(exist_ok=True,parents=True)
            for name in ('guide.qmd','SOURCES.md','credits.json','parts.md','model.ldr','steps.json','transforms.json'):
                shutil.copyfile(root / name, out / name)
            if (root / 'JOINTS.html').is_file():
                shutil.copyfile(root / 'JOINTS.html', out / 'JOINTS.html')
            for image in root.rglob('*.png'):
                dest = out / image.relative_to(root)
                dest.parent.mkdir(exist_ok=True,parents=True)
                shutil.copyfile(image,dest)
        print(key,'Quarto source checked')
