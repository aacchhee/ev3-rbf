"""Compile an independent Quarto manual from the local CAD, stage and inventory records."""
from pathlib import Path as P
from collections import Counter
import json, html
here=P(__file__).resolve().parent
def read(f):return json.loads((here/f).read_text('utf8'))
def dump(d):return json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
m=read('geometry.json')['meta']
steps=read('steps.json')
rows=read('transforms.json')
kit=read('inventory.json')
lex=read('translations.json')
w=lex['vocab']; notes=lex['notes']
dispenser=m['id'].endswith('dispenser')
for t in [*w.values(),*notes.values()]:
    assert len(t)==4 and all(x.strip() for x in t)
def items(idx):
    c=Counter()
    for j in idx:
        p,col,*_=rows[j]
        p=kit['aliases'].get(p,p)
        if p:c[p,str(col)]+=1
    return [[p,col,n] for (p,col),n in c.items()]
views={'front':'cover.png','back':'reverse.png','under':'below.png'}
stage=[dict(text=w['start'],views=views,parts=[],pages=[])]
for i,s in enumerate(steps,1):
    note=notes[str(i)]
    if 'pinPairs' in s:
        v={'bottomBeam':s['first'],'middleBeam':s['open'],'topBeam':s['plate']}
    elif i==18:
        v={'pins':s['first'],'spacer':s['open'],'front':s['plate']}
    elif i==47:
        v={'sockets':s['open'],'front':s['plate']}
    else:
        v={}
        if 'first' in s:v['align']=s['first']
        v['front']=s['plate']
        if 'open' in s:v['hidden']=s['open']
    if 'detail' in s:v['detail']=s['detail']
    tray=items(s['add'])
    stage.append(dict(text=note,views=v,parts=tray,pages=s['pages']))
    if 'pinPairs' in s:
        stage[-1]['holes']=dict(zip(v,s['pinPairs'],strict=True))
stage.append(dict(text=notes['end'],views=views,parts=[[x['id'],'wire',x['n']] for x in kit['parts'] if x['id'] in ('11145','11146','11147')],pages=[104 if dispenser else 95]))
assert sorted(a for s in steps for a in s['add'])==list(range(len(rows)))
for v in stage:
    for label,x in v['views'].items():
        assert label in w,label
        assert (here/x).is_file(),x
    for p,col,n in v['parts']:
        assert p in w and col in w and n>=1,(p,col,n)
actual=Counter()
for v in stage:
    for p,col,n in v['parts']:actual[p]+=n
expected=Counter()
for x in kit['parts']:expected[x['id']]+=x['n']
assert actual==expected,(actual,expected)
doc=r"""---
pagetitle: "@TITLE@"
engine: markdown
filters: [ctm-assessment]
format:
  html:
    theme: none
    minimal: true
    html-math-method: plain
---

@FENCE@{=html}
<style>
*{box-sizing:border-box}body{font:17px/1.45 system-ui,sans-serif;color:#172c42;background:#f1f4f5;margin:0}
main{max-width:1240px;margin:auto;padding:clamp(12px,2.5vw,34px)}
header,nav,footer,.views{display:flex;gap:9px;align-items:center;flex-wrap:wrap}
header,footer{justify-content:space-between}h1{font-size:clamp(1.25rem,3.2vw,2.2rem);margin:0;letter-spacing:-.04em}
h2{font-size:1.25rem;margin:0 0 .6rem}small,footer{font-size:.88rem}
button,select,summary{font:inherit;min-height:46px;padding:8px 13px;
border:1px solid #cbd6de;background:white;border-radius:8px;color:inherit;cursor:pointer}
button[aria-pressed=true],#next{background:#10596b;color:#fff}
button:disabled{opacity:.42;cursor:default}nav{margin:1rem 0 .6rem}#jump{flex:1;min-width:110px}
progress{width:100%;height:7px;display:block;accent-color:#10596b}
article{display:grid;grid-template-columns:minmax(0,1.8fr) minmax(290px,1fr);margin:1rem 0;border:1px solid #d9e2e5;border-radius:14px;overflow:hidden;background:#fff}
figure{margin:0;padding:12px;align-self:center}img{display:block;width:100%;height:clamp(260px,53vh,670px);object-fit:contain}
#holes:not([hidden]){display:grid;grid-template-columns:repeat(9,1fr);padding-inline:.55%;text-align:center}
#holes:not([hidden])+img{height:auto}
#holes span{justify-self:center;line-height:1.8;width:1.8em;border-radius:50%;color:#506475;font-size:clamp(.8rem,2.1vw,1.15rem)}
#holes .active{position:relative;background:#10596b;color:white;font-weight:700;margin-bottom:14px}
#holes .active::after{content:"";position:absolute;top:100%;left:calc(50% - 1px);width:2px;height:14px;background:#10596b}
.views{justify-content:center;margin-top:.75rem}aside{padding:clamp(14px,2.1vw,26px);background:#fafbf9}
#caption{margin:0 0 1rem}#page{color:#8f4015;font-weight:650;display:block;margin-bottom:.5rem}
ul{padding:0;margin:0;list-style:none}li{padding:.44rem 0;border-top:1px solid #dde4e5;display:flex;gap:.5rem}
li b{color:#10596b;white-space:nowrap}li span{overflow-wrap:anywhere}a{color:#10596b}
details{margin:.6rem 0 1.2rem}summary{font-weight:600}table{border-collapse:collapse;width:100%;font-size:.92rem;background:white}
td,th{text-align:left;padding:.55rem;border-bottom:1px solid #e3eaed}tr.plus{color:#8f4015;font-weight:bold}
@media(max-aspect-ratio:1/1),(max-width:795px){article{display:block}img{height:39vh}aside{border-top:1px solid #dce3e4}}
@media(max-width:600px){nav{display:grid;grid-template-columns:1fr 1fr}#jump{grid-area:1/1/2/3}table{font-size:.8rem}th,td{padding:.34rem}}
</style>
<main><header><h1></h1><select id="locale" aria-label="Language"><option value="en">English</option><option value="nb">Norsk bokmål</option><option value="ru">Русский</option><option value="de">Deutsch</option></select></header>
<nav><button id="prev"></button><select id="jump"></select><button id="next"></button></nav><progress></progress>
<article><figure><div id="holes" hidden aria-hidden="true"></div><img id="plate" src="cover.png" alt="@TITLE@"><div class="views"></div></figure>
<aside aria-live="polite"><small id="page"></small><h2></h2><p id="caption"></p><ul id="tray"></ul></aside></article>
<details><summary></summary><div id="stockTable"></div></details>
<footer><span id="notice"></span><a id="source" href="@SOURCE@"></a><a href="model.ldr">LDraw</a>
<a href="SOURCES.md">© @YEAR@ EV3 Robots and More</a><a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">CC BY-NC-SA 4.0</a>
<a href="credits.json">LDraw · CC BY 2.0 / 4.0</a></footer></main>
<script>
(()=>{
const data=@DATA@, q=s=>document.querySelector(s), $=s=>q('#'+s);
let lang=0,step=0;
const t=k=>data.labels[k][lang], title=i=>i===0?t('startbtn'):i===data.steps.length-1?t('finish'):t('step')+' '+i+' / '+(data.steps.length-2);
const put=(id,s)=>$(id).textContent=s;
function show(){
  const s=data.steps[step];
  $('jump').value=String(step);
  q('progress').max=data.steps.length-1;q('progress').value=step;
  $('prev').disabled=!step;$('next').disabled=step===data.steps.length-1;
  put('page',s.pages.length?'PDF · '+s.pages.join(', '):'LEGO MINDSTORMS · 31313');
  q('h2').textContent=title(step);put('caption',s.text[lang]);
  const strip=q('.views');strip.replaceChildren();
  for(const [k,path] of Object.entries(s.views)){
    const pair=s.holes?.[k];
    let b=document.createElement('button'); b.textContent=t(k)+(pair?' · '+pair.join(' + '):'');
    b.onclick=()=>{ $('plate').src=path;$('plate').alt=title(step)+' · '+b.textContent;
     const holes=$('holes');holes.hidden=!pair;holes.replaceChildren();
     if(pair)for(let i=1;i<=9;i++){
       const mark=document.createElement('span');mark.textContent=i;
       if(pair.includes(i))mark.className='active';
       holes.append(mark);
     }
     for(const btn of strip.children)btn.setAttribute('aria-pressed',String(b===btn))};
    strip.append(b);
  }
  strip.firstChild.click();
  $('tray').replaceChildren();
  for(const [p,c,n] of s.parts){
    const li=document.createElement('li'),count=document.createElement('b'),span=document.createElement('span');
    count.textContent=n+' ×';span.textContent=t(p)+(c==='wire'?'':' · '+t(c))+' · '+p;
    li.append(count,span);$('tray').append(li);
  }
}
function language(){
 lang=$('locale').selectedIndex;document.documentElement.lang=$('locale').value;
 document.title=q('h1').textContent=t(data.title);
 for(const k of ['prev','next','source','notice'])put(k,t(k));
 $('jump').replaceChildren(...data.steps.map((_,i)=>new Option(title(i),i)));
 $('jump').setAttribute('aria-label',t('step'));
 q('summary').textContent=t('parts')+' · 31313';
 const table=document.createElement('table');$('stockTable').replaceChildren(table);
 const line=(a,head=false)=>{let tr=document.createElement('tr');for(let s of a){let td=document.createElement(head?'th':'td');td.textContent=s;tr.append(td)}table.append(tr);return tr};
 line([t('parts'),'LEGO',t('need'),t('stock'),t('extra')],true);
 for(const p of data.inventory){
  let wire=p.id.startsWith('1114'),tr=line([t(p.id)+' · '+p.id+(wire?'':' · '+t(p.c)),p.element,p.n,p.stock,p.extra||'–']);
  if(p.extra)tr.className='plus';
 }
 show();
}
$('locale').onchange=language;
$('jump').onchange=()=>{step=Number($('jump').value);show()};
$('prev').onclick=()=>{if(step>0){step--;show()}};
$('next').onclick=()=>{if(step+1<data.steps.length){step++;show()}};
language();
})();
</script>
@FENCE@
"""
data=dict(title='title',labels=w,steps=stage,inventory=kit['parts'])
for key,value in [('FENCE',chr(96)*3),('TITLE',m['title']),('YEAR','2018' if dispenser else '2016'),('SOURCE',m['project']),('DATA',dump(data))]:
    doc=doc.replace('@'+key+'@',value)
(here/'guide.qmd').write_text(doc,'utf8',newline='\n')
print(here.name,len(steps),'steps',sum(len(s['views']) for s in stage),'views')
