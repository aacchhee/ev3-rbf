"""Generate the offline Quarto reader. It uses relative paths throughout."""
import json
from collections import Counter
from pathlib import Path
TEMPLATE = r"""---
pagetitle: "HSS · Dual-colour EV3 pen plotter"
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
*{box-sizing:border-box}
body{margin:0;background:#f0f3f5;color:#132a3e;font:17px/1.48 system-ui,sans-serif}
main{max-width:1340px;margin:auto;padding:clamp(12px,2.7vw,34px)}
header,nav,footer,.views{display:flex;align-items:center;flex-wrap:wrap;gap:10px}
header{justify-content:space-between}header small{font-weight:650;letter-spacing:.065em;text-transform:uppercase;color:#476172}
h1{font-size:clamp(1.6rem,3.3vw,2.35rem);line-height:1.14;letter-spacing:-.025em;margin:.1em 0}
button,select{background:#fff;border:1px solid #bbcacd;border-radius:.48em;font:inherit;color:inherit;padding:.45em .8em;max-width:100%;min-height:46px}
button,a,select{cursor:pointer}button[aria-pressed=true],#next{background:#005e68;color:white}button:disabled{opacity:.5;cursor:default}
nav{margin-top:20px}#jump{flex:1;min-width:9em}progress{width:100%;height:8px;accent-color:#007e82}
article{display:grid;grid-template-columns:minmax(0,1.7fr) minmax(310px,1fr);margin:1em 0;overflow:hidden;border-radius:16px;background:white}
figure{margin:0;padding:12px;align-self:start;min-width:0}#pic{display:block;width:100%;height:clamp(290px,58vh,710px);object-fit:contain}
.views{justify-content:center;margin-top:10px}section{padding:20px;background:#fafbfc;min-width:0}
h2{line-height:1.28;font-size:1.28rem;margin:0}p{margin:.6em 0 1.1em}h3{font-size:1rem;margin:.9em 0 .3em}#caption{white-space:pre-line}
#ref,footer{color:#406072;font-size:.87rem;overflow-wrap:anywhere}a{color:#005976;text-underline-offset:.15em}
ul{padding:0;margin:0;list-style:none}li{display:grid;grid-template-columns:3.3em minmax(0,1fr) auto;gap:5px;border-top:1px solid #ccdadd;padding:7px 0;font-size:15px;align-items:baseline}
code{font-size:.92em}footer{gap:8px 16px}select:focus-visible,button:focus-visible,a:focus-visible{outline:3px solid #c74329;outline-offset:2px}
@media(max-width:920px){article{display:block}#pic{height:clamp(270px,43vh,540px)}}
@media(max-width:520px){#jump{order:-1;flex-basis:100%}nav{justify-content:space-between}section{padding:14px}}
</style>
<main>
<header><div><small>HSS Science Club · EV3</small><h1></h1></div>
<select id="lang" aria-label="Language"><option value="en">English</option><option value="nb">Norsk bokmål</option><option value="ru">Русский</option><option value="de">Deutsch</option></select></header>
<nav><button type="button" id="prev"></button><select id="jump"></select><button type="button" id="next"></button></nav>
<progress></progress>
<article>
<figure><a id="zoom"><img id="pic" alt=""></a><div class="views"></div></figure>
<section aria-live="polite"><h2></h2><p id="caption"></p><div id="ref"></div><h3></h3><ul class="parts"></ul></section>
</article>
<footer>
<a href="kit.md" id="kit"></a><a href="parts.md" id="all"></a><a href="model.ldr">LDraw</a>
<a href="SOURCES.md" id="notes"></a><a href="@SOURCE@">HSS Science Club</a>
<a href="https://creativecommons.org/licenses/by-nc/4.0/">CC BY-NC 4.0</a>
<a href="credits.json">LDraw.org · CC BY</a>
</footer>
</main>
<script>
(()=>{
const {book,ui,names,colors}=@PAYLOAD@;
const q=s=>document.querySelector(s),lang=q('#lang'),jump=q('#jump'),img=q('#pic');
let page=0,view=0;
function draw(){
 const l=lang.selectedIndex,T=k=>ui[k][l],s=book[page];
 document.documentElement.lang=lang.value;
 q('h1').textContent=T('title');document.title=T('title')+' · HSS';
 q('#prev').textContent='← '+T('prev');q('#next').textContent=T('next')+' →';
 q('#prev').disabled=page===0;q('#next').disabled=page===book.length-1;
 jump.replaceChildren(...book.map((_,i)=>new Option(i?T('step')+' '+i+' / '+(book.length-1)+' · '+T('section'+(i<=8?1:i<=16?2:i<=35||i>=60?3:4)):T('overview'),i)));
 jump.selectedIndex=page;jump.setAttribute('aria-label',T('step'));
 q('progress').max=book.length-1;q('progress').value=page;
 q('h2').textContent=jump.selectedOptions[0].textContent;
 const caption=s.text[l];
 q('#caption').textContent=caption.startsWith('1. ')?caption.replace(/ ([2-5]\. )/g,'\n$1'):caption;
 q('#ref').textContent=page?'Studio · '+s.source.replace('1130-1131','D1 + D2'):T('static');
 q('h3').textContent=page?T('tray')+' · '+s.tray.reduce((total,item)=>total+item[0],0):'';
 for(const k of ['kit','all','notes'])q('#'+k).textContent=T(k);
 q('.parts').replaceChildren(...s.tray.map(([num,part,c])=>{
   const row=document.createElement('li'),qty=document.createElement('strong'),label=document.createElement('span'),id=document.createElement('code');
   qty.textContent=num+' ×';label.textContent=names[part][l]+' · '+colors[c][l];id.textContent=part;
   row.append(qty,label,id);return row;
 }));
 const label=file=>file==='hss.png'?'HSS Science Club · CC BY-NC 4.0':/-(9|11)L\.png$/.test(file)?file.split('-').pop().split('.')[0]:page?T(file.match(/-([a-z]+)\.png$/)?.[1] || 'assembly'):T(file.split('.')[0]);
 q('.views').replaceChildren(...s.images.map((file,k)=>{
   const bt=document.createElement('button');bt.textContent=label(file);
   bt.setAttribute('aria-pressed',String(k===view));bt.onclick=()=>{view=k;draw()};return bt;
 }));
 img.alt=q('h2').textContent+' · '+label(s.images[view]);img.src=s.images[view];q('#zoom').href=s.images[view];
}
function go(n){if(n<0||n>=book.length)return;page=n;view=0;draw();window.scrollTo(0,0)}
jump.onchange=()=>go(jump.selectedIndex);lang.onchange=draw;
q('#next').onclick=()=>go(page+1);q('#prev').onclick=()=>go(page-1);
document.addEventListener('keydown',e=>{
 if(e.target.tagName==='SELECT'||e.ctrlKey||e.altKey||e.metaKey)return;
 if(e.key==='ArrowRight')go(page+1);
 if(e.key==='ArrowLeft')go(page-1);
});
draw();
})();
</script>
```
"""
def write(root,folder,url):
    read=lambda path:json.loads(path.read_text(encoding='utf8'))
    lex=read(root/'translations.json')
    rows=read(folder/'transforms.json')
    steps=read(folder/'steps.json')
    ui=lex['ui']
    book=[dict(text=ui['intro'],images=['cover.png','front.png','back.png','underside.png'],tray=[])]
    for step,caption in zip(steps,lex['captions'],strict=True):
        assert step['text'][0]==caption[0],step
        parts=Counter((p,str(c)) for p,c,*_ in rows[step['first']-1:step['last']])
        book.append(dict(text=caption,source=step['source'],images=step['images'],
                         tray=[[n,p,c] for (p,c),n in parts.items()]))
        assert all(p in lex['names'] and c in lex['colors'] for p,c in parts)
    # The licensed reference shows the pens and elastics omitted by the Studio model.
    if root != folder:
        import shutil
        shutil.copyfile(root/'hss.png',folder/'hss.png')
    book[-1]['images'].append('hss.png')
    book[-1]['text']=[a+'\n\n'+b for a,b in zip(book[-1]['text'],ui['finish'],strict=True)]
    for labels in [*ui.values(),*lex['names'].values(),*lex['colors'].values(),*lex['captions']]:
        assert len(labels)==4 and all(t.strip() for t in labels),labels
    payload=json.dumps(dict(lex,book=book),ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
    (folder/'guide.qmd').write_text(TEMPLATE.replace('@SOURCE@',url).replace('@PAYLOAD@',payload),
        encoding='utf8',newline='\n')

if __name__=='__main__':
    import assemble
    write(assemble.HERE,assemble.HERE,assemble.URL)
