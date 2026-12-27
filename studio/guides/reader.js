'use strict';
const el = id => document.getElementById(id);
const args = new URLSearchParams(location.search);
if (parent===window && args.get('view')==='guides') {
  const classroom=new URL('../',location.href);
  classroom.search=location.search;
  location.replace(classroom);
}
const languages = {en:'English', nb:'Norsk bokmål', ru:'Русский', de:'Deutsch'};
let savedLanguage;
try { savedLanguage=localStorage.getItem('lesson-language'); } catch {}
let locale = Object.keys(languages).indexOf(args.get('lang') || savedLanguage || (parent===window?navigator.language.split('-')[0]:'en'));
if (locale < 0) locale = 0;
const t = key => labels[key]?.[locale] || key;
const profileName = profile => labels[profile.id] ? t(profile.id) : profile.name;
const embedded = parent !== window && args.has('app');
const tabbed = parent !== window && !embedded;
const root=document.documentElement;
root.classList.toggle('tabbed',tabbed);
function view(detail) {
  el('library').hidden=detail;
  el('detail').hidden=!detail;
  placeGuideNav();
}
let book, selected, version, guide, section, current = 1, image, scale = 100;
function placeGuideNav() {
  if (!tabbed) return;
  const nav=el('guideNav'), language=el('lang');
  const fits=!el('detail').hidden && innerWidth*100/scale>=760;
  const focused=document.activeElement;
  if (fits && nav.parentElement!==language.parentElement) language.before(nav);
  if (!fits && nav.parentElement!==el('detail')) el('intro').before(nav);
  const changed=root.classList.contains('compact-guide')!==fits;
  root.classList.toggle('compact-guide',fits);
  el('back').hidden=language.hidden=!fits;
  const zoom=el('guideZoom');
  const home=fits ? language.parentElement : el(el('detail').hidden?'results':'guideNav');
  if (zoom.parentElement!==home) home.append(zoom);
  if (changed) parent.postMessage({guide:'compact',active:fits},'*');
  if (focused!==document.activeElement && focused.getClientRects().length)
    focused.focus({preventScroll:true});
}
// Put words beside the drawing when the zoomed page is wide and low enough.
function placeStep() {
  root.classList.toggle('side',innerWidth>innerHeight && innerWidth*100/scale>=700);
}
window.addEventListener('resize',()=>{ placeGuideNav(); placeStep(); });
function sourceFor(key,index) {
  if (sheets.has(key)) return sheets.get(key)[index].src;
  if (supplements[key]?.pages) return 'illustrations/ev3lessons/'+key+'/'+(index+1)+'.webp';
  if (!book.file) return 'pictures/'+key+'/'+(index+1)+'.webp';
  return URL.createObjectURL(book.file.slice(...book.sections.get(key)[index],'image/webp'));
}
const guides = new Map();
for (const item of items) {
  if (item.url) guides.set(item.id,item.url);
  for (const [name,url] of Object.entries(item.modules || {})) guides.set(item.id+'/'+name,url);
}
function zoom(value) {
  scale = Math.max(100,Math.min(300,Number(value) || 100));
  document.documentElement.style.zoom = scale/100;
  // Viewport units ignore the zoom above, so drawings divide by it.
  document.documentElement.style.setProperty('--zoom',String(scale/100));
  el('scale').textContent = scale+'%';
  el('scale').setAttribute('aria-label',t('resetZoom')+' · '+scale+'%');
  el('less').disabled = scale === 100;
  el('more').disabled = scale === 300;
  placeGuideNav();
  placeStep();
}
function node(tag,text) {
  const child = document.createElement(tag);
  child.textContent = text;
  return child;
}
function options(id,pairs,initial) {
  const select = el(id);
  select.replaceChildren(...pairs.map(([key,text])=>new Option(text,key)));
  if (pairs.some(([key])=>key === initial)) select.value = initial;
}
// Only the authored guide can define captions, CAD views or original sheets.
const courses = new Map(Array.from(document.querySelectorAll('#guideContent .course'),
  course=>[course.id.slice('guide-'.length),course]));
const sheets = new Map([...courses].map(([id,course])=>[id,[...course.querySelectorAll('.sheets img')]]).filter(([,images])=>images.length));
const bundled=new Map(Object.entries(supplements).filter(([,v])=>v.pages).map(([id,v])=>[id,Array(v.pages)]));
const pagesFor = key=>sheets.get(key) || bundled.get(key) || book?.sections.get(key);
const hasPictures = key=>book?.keys.has(key) || sheets.has(key) || bundled.has(key) || !!supplements[key]?.cover || !!supplements[key]?.own;
// The surest guides come first.
const colourOf=id=>reasons[status[id]]?.colour;
const markOf=id=>t(status[id]==='built' ? 'realBuild' : colourOf(id));
// The surest guides come first, and among them the easiest.
const catalogue = items.slice().sort((a,b)=>['red','yellow','green'].indexOf(colourOf(b.id))-['red','yellow','green'].indexOf(colourOf(a.id))
  || (levels[a.id]?.work||0)-(levels[b.id]?.work||0));
const progress = new Map();
// Captions and quantity labels stay as text even when a drawing is enlarged.
function art(src,alt='') {
  const img=node('img','');
  img.alt=alt;
  img.decoding='async';
  img.src=src;
  return img;
}
function drawing(area,label,step,caption=t('step')+' '+step) {
  const button=node('button','');
  button.className='drawing';
  button.dataset.kind=label;
  const name=t(label)+' · '+caption;
  button.setAttribute('aria-label',t('magnify')+' · '+name+' '+area.textContent);
  button.setAttribute('aria-haspopup','dialog');
  button.append(node('b',t(label)),area);
  button.onclick=()=>{
    el('drawingTitle').textContent=name;
    el('detailScroll').replaceChildren(area.cloneNode(true));
    setDetailZoom(false);
    el('largeDrawing').showModal();
  };
  return button;
}
function partTray(inventory,folder='cad',type='.png') {
  const list=node('span','');
  list.className='inventory';
  for (const entry of inventory.split(' ')) {
    const [id,count='1']=entry.split(':');
    const number=folder==='cad'?id.split('_')[0].replace(/[gwrd]$/,''):id.split('-')[0];
    // A cable is chosen by its length, not by its part number.
    const part=id.startsWith('933c01_')?t('plug'):{55804:'20 cm',11145:'25 cm',11146:'35 cm',11147:'50 cm'}[number]||number;
    const item=node('span','');
    item.append(art('illustrations/'+folder+'/'+id+type),node('strong',count+'× '),node('small',part));
    // As in LEGO's parts overview: how long a beam or axle is stands in a small square.
    if (lengths[number]) {
      const size=node('span',lengths[number]);
      size.className='length';
      size.title=t('length');
      item.append(' ',size);
    }
    list.append(item);
  }
  return list;
}
function assembly(step) {
  const n=step.dataset.step, key=section+'-'+n;
  const views=[];
  const path='illustrations/cad/';
  const inventory=pieces[section][n-1];
  if(inventory) views.push(drawing(partTray(inventory),'parts',n));
  const count=details[key] || 0;
  if (count) {
    const strip=node('span','');
    strip.className='insets';
    for(let i=1;i<=count;i++){
      const pane=node('span','');
      if (count>1) pane.append(node('strong',String(i)));
      pane.append(art(path+key+'-d'+i+'.png',t('detail')+' '+i));
      strip.append(pane);
    }
    views.push(drawing(strip,'detail',n));
  }
  const view=art(path+key+'.png',t('build')+' '+n);
  view.className='plate';
  views.push(drawing(view,'build',n));
  return views;
}
// Our own drawings have a parts tray, sometimes close-ups, and the build.
const closeUps=(path,count)=>Array.from({length:count},(_,i)=>path+'-d'+(i ? i+1 : '')+'.webp');
function ownAssembly(n) {
  const [parts,detail]=supplements[section].own[n-1], path='illustrations/own/'+section+'/'+n;
  const views=parts ? [drawing(partTray(parts,'own/parts','.webp'),'parts',n)] : [];
  if (detail===1) views.push(drawing(plateView(closeUps(path,1)[0],t('detail')+' '+n),'detail',n));
  else if (detail) {
    const strip=node('span','');
    strip.className='insets';
    closeUps(path,detail).forEach((src,i)=>{
      const pane=node('span','');
      pane.append(node('strong',String(i+1)),art(src,t('detail')+' '+(i+1)));
      strip.append(pane);
    });
    views.push(drawing(strip,'detail',n));
  }
  views.push(drawing(plateView(path+'.webp',t('build')+' '+n),'build',n));
  return views;
}
function plateView(src,alt) {
  const view=art(src,alt);
  view.className='plate';
  return view;
}
function pageDrawing(number){
  const [file,kind,source]=pageViews[section][number];
  const label=t('page')+' '+(source||number);
  const view=art('illustrations/cad/'+file+'.png',t(kind)+' · '+label);
  view.className='plate';
  const button=drawing(view,kind,number,label);
  if(source) button.firstChild.textContent+=' · '+label;
  return button;
}
const frameUrl=(id,n)=>'illustrations/sequences/'+id+'-s'+n+'.png';
function showFrame(index,n,step,overview,last){
  const name='LXF '+(section==='flipper-sumo'?'2.':'')+n;
  const nested=n.includes('.');
  const join=sequences[section][index].includes(n+'.1');
  const view=art(frameUrl(section,n),name);
  view.className='plate';
  view.onerror=()=>{view.alt=t('unavailable');};
  const parts=trays[section][n];
  const hint=nested?t('moduleView'):join?t('fitModule'):'';
  const label=el('frameHint');
  label.hidden=false;
  label.textContent=[hint,parts?.includes('933c01_')?t('wiringAdvice'):t('added')].filter(Boolean).join(' ');
  // The group caption refers to the original step numbers. Keep it with
  // the stage picture, and keep final wiring advice visible on the last step.
  step.parentElement.hidden=!last;
  const summary=el('summaryView');
  summary.hidden=false;
  summary.textContent=t('summaryView');
  summary.onclick=()=>{
    el('drawingTitle').textContent=t('summaryView');
    const caption=step.querySelector('span:not([hidden])').textContent;
    el('detailScroll').replaceChildren(node('p',caption),overview);
    setDetailZoom(false);
    el('largeDrawing').showModal();
  };
  if(parts) el('drawings').append(drawing(partTray(parts),'parts',n,name));
  const assembly=drawing(view,nested?'detail':'build',n,name);
  assembly.firstChild.textContent+=' · '+name;
  el('drawings').append(assembly);
}
function sourceLink(page) {
  if (!guides.get(section)) return;
  const url=new URL(guides.get(section));
  if (!args.has('native') && page && /\.pdf$/i.test(url.pathname)) url.hash='page='+page;
  el('link').href=url.href;
}
function companionPage(page,open) {
  const available=page>0 && page<=pagesFor(section)?.length;
  const button=el('seePage');
  button.textContent=available ? t('fullPage')+' '+page : el('link').textContent+(page?' · '+t('page')+' '+page:'');
  button.onclick=available ? open : ()=>el('link').click();
  if (!available) return [];
  const thumb=node('button','');
  thumb.className='sheetPreview';
  const picture=art(sourceFor(section,page-1),t('page')+' '+page);
  picture.onerror=()=>{picture.alt=t('unavailable');};
  const view=crops[section]?.[page];
  if (view) {
    const {size:[w,h],boxes,tag,paper}=view;
    // Empty margins make way for the drawing. A page of six small drawings becomes six windows.
    const frame=node('span','');
    frame.className='panes'+(boxes.length>1?' many':'');
    frame.style.setProperty('--across',Math.min(boxes.length,3));
    frame.style.setProperty('--down',Math.ceil(boxes.length/3));
    frame.style.setProperty('--rows',boxes.length>3 ? Math.ceil(boxes.length/2) : boxes.length);
    frame.append(...boxes.map((box,i)=>cutout(i ? art(picture.src) : picture,w,h,box)));
    if (tag) {
      // The step number and parts stand beside the drawing, and are covered where they were.
      const [[x,y,width,height]]=boxes, cover=node('i','');
      cover.style.cssText=`left:${100*(tag[0]-x)/width}%;top:${100*(tag[1]-y)/height}%;width:${100*tag[2]/width}%;height:${100*tag[3]/height}%;background:${paper}`;
      frame.lastChild.append(cover);
      const label=cutout(art(picture.src),w,h,tag);
      label.classList.add('tag');
      frame.prepend(label);
      frame.classList.add('split');
      frame.style.background=paper;
    }
    thumb.append(frame);
  } else thumb.append(picture);
  thumb.onclick=open;
  return [thumb];
}
function clearPreview(){
  const pic=el('drawings').querySelector('.sheetPreview img');
  if (pic?.src.startsWith('blob:')) URL.revokeObjectURL(pic.src);
  el('drawings').replaceChildren();
}
function setDetailZoom(big) {
  el('detailScroll').classList.toggle('big',big);
  el('fitDetail').textContent=t(big?'fit':'magnify');
  el('detailScroll').scrollTo(0,0);
}
el('fitDetail').onclick=()=>setDetailZoom(!el('detailScroll').classList.contains('big'));
el('closeDetail').onclick=()=>el('largeDrawing').close();
let resourceState='downloadGuides';
function updateResourceButton() {
  const button=el('downloadGuides');
  button.hidden=!tabbed || !navigator.serviceWorker?.controller;
  button.disabled=resourceState==='downloadingGuides' || resourceState==='guidesReady';
  button.textContent=t(resourceState);
}
el('downloadGuides').onclick=async()=>{
  const controller=navigator.serviceWorker.controller;
  resourceState='downloadingGuides';
  updateResourceButton();
  try {
    const response=await fetch('guide-resources.json');
    if (!response.ok) throw Error();
    const files=await response.json();
    for (let i=0;i<files.length;i+=8) {
      if (controller!==navigator.serviceWorker.controller) return;
      await Promise.all(files.slice(i,i+8).map(async file=>{
        const url=new URL(file,location.href);
        const picture=await fetch(url);
        if (!picture.ok || !(await caches.match(url.href))) throw Error();
        await picture.arrayBuffer();
      }));
    }
    if (controller!==navigator.serviceWorker.controller) return;
    resourceState='guidesReady';
  } catch {
    if (controller!==navigator.serviceWorker.controller) return;
    resourceState='retryPictures';
  }
  updateResourceButton();
};
// On Pages the service worker stores each requested page. A teacher can
// also prepare a whole manual before class without fetching the rest.
const downloads=new Map();
function downloadControl() {
  const button=el('savePictures'),info=supplements[section];
  button.hidden=!(info?.pages || info?.own) || !!(models[section] || pageViews[section]) || !tabbed || !navigator.serviceWorker?.controller;
  if (button.hidden) return;
  const state=downloads.get(section);
  const amount=(info.bytes/1e6).toLocaleString(document.documentElement.lang,{maximumFractionDigits:1});
  button.disabled=!!state && !state.failed;
  button.textContent=state?.done ? t('ready')+' ✓' :
    state?.failed ? t('retryPictures') : state ? state.count+' / '+((info.own ? info.own.length : info.pages)+(sequences[section]?.flat().length||0)) :
      t('savePictures')+' · '+amount+' MB';
}
el('savePictures').onclick=async()=>{
  const controller=navigator.serviceWorker.controller;
  const id=section,info=supplements[id],state={count:0};
  downloads.set(id,state);
  downloadControl();
  try {
    const files=Array.from({length:info.pages},(_,i)=>sourceFor(id,i));
    if (info.own) {
      const path='illustrations/own/';
      files.push(path+id+'/cover.webp',...new Set(info.own.flatMap(([parts,detail],i)=>[path+id+'/'+(i+1)+'.webp',
        ...closeUps(path+id+'/'+(i+1),detail),...(parts ? parts.split(' ') : []).map(p=>path+'parts/'+p.split(':')[0]+'.webp')])));
    }
    for(const n of sequences[id]?.flat()||[]) files.push(frameUrl(id,n));
    for(const file of files) {
      if (controller!==navigator.serviceWorker.controller) return;
      const url=new URL(file,location.href);
      const response=await fetch(url);
      if (!response.ok || !(await caches.match(url.href))) throw Error();
      await response.arrayBuffer();
      state.count++;
      if(section===id) downloadControl();
    }
    state.done=true;
  } catch { state.failed=true; }
  if(section===id) downloadControl();
};
if (tabbed) navigator.serviceWorker?.addEventListener('controllerchange',()=>{
  downloads.clear();
  resourceState='downloadGuides';
  updateResourceButton();
  downloadControl();
});
function revealChapter() {
  const strip=el('chapters'), active=strip.querySelector('[aria-current]');
  if (!active || strip.scrollWidth<=strip.clientWidth) return;
  const view=strip.getBoundingClientRect(), chapter=active.getBoundingClientRect();
  if (chapter.left<view.left) strip.scrollLeft+=chapter.left-view.left;
  else if (chapter.right>view.right) strip.scrollLeft+=chapter.right-view.right;
}
// A step with several actions reads as numbered lines. The English text tells which sentences are actions.
// A remark or a warning stays on the line of the action before it, and remarks before the first action stay on top.
const doing='Add|Adapt|Align|Assemble|Attach|Bend|Brace|Bridge|Bring|Build|Carry|Centre|Check|Clip|Close|Compare|Complete|Confirm|Connect|Copy|Drop|Extend|Fasten|Feed|Fit|Fix|Fold|Follow|Gather|Guide|Hang|Hold|Hook|Insert|Install|Join|Lay|Lead|Lift|Line|Lock|Look|Loop|Lower|Make|Mark|Mesh|Mirror|Mount|Move|Open|Pass|Pin|Place|Plug|Point|Prepare|Press|Pull|Push|Put|Raise|Remove|Rest|Return|Roll|Rotate|Route|Run|Screw|Seat|Secure|Set|Slide|Slip|Snap|Spread|Stack|Stand|Start|Straddle|Stretch|Support|Swing|Take|Test|Thread|Tie|Tilt|Trace|Trap|Tuck|Turn|Unplug|Wrap';
const action=new RegExp('^(?:(?:Now|Then|First|Finally|Next|Again|Later|Once more),? )?(?:'+doing+'|'+doing.toLowerCase()+')\\b(?! (?:motor|side|end|hole|pin|beam|axle)\\b)|^(?:Work (?:on|at) |Do (?:the same|it|this) |Now the )');
const actionLater=new RegExp('^(?:On|In|At|From|For|To|With|Under|Below|Above|Behind|Beside|Before|After|Inside|Outside|Near|When|If|Between|Seen)\\b[^.]*?(?:, | side )(?:then )?(?:'+doing.toLowerCase()+')\\b');
const actionAfterColon=new RegExp('^[^.:]{1,40}: (?:'+doing.toLowerCase()+')\\b');
const sentences=text=>text.trim().split(/(?<=[.!?…])\s+(?=[^a-zа-яæøåäöü])/);
// Gives the start of each line. One action needs no number; when it comes with much explanation, each sentence is a bullet.
function lines(text) {
  const all=sentences(text), starts=all.flatMap((sentence,i)=>[action,actionLater,actionAfterColon].some(form=>form.test(sentence)) ? i : []);
  if (starts.length>1) return {count:all.length,starts,numbered:true};
  return text.length>200 && all.length>2 ? {count:all.length,starts:all.map((_,i)=>i),numbered:false} : null;
}
function numberLines(step) {
  if (step.dataset.lined) return;
  step.dataset.lined='yes';
  const spans=[...step.querySelectorAll(':scope>span[lang]')], english=spans.find(span=>span.lang==='en');
  const plan=english && lines(english.textContent);
  const show=(span,before,texts,numbered)=>{
    const list=node('span','');
    list.setAttribute('role','list');
    list.className=numbered ? 'lines numbered' : 'lines';
    list.append(...texts.flatMap((text,i)=>{
      const row=node('span',text);
      row.className='line';
      row.setAttribute('role','listitem');
      return i ? [' ',row] : [row];
    }));
    span.replaceChildren(...(before ? [before+' '] : []),list);
  };
  for (const span of spans) {
    // Line breaks in the text itself are the author's own lines.
    if (span.querySelector(':scope>br')) {
      show(span,'',[...span.childNodes].filter(part=>part.nodeType===3).map(part=>part.textContent.trim()),true);
      continue;
    }
    if (!plan || span.children.length) continue;
    const all=sentences(span.textContent);
    // Where a translation has other sentence breaks, each of its sentences gets a line.
    const starts=all.length===plan.count ? plan.starts : all.map((_,i)=>i);
    if (starts.length<2) continue;
    show(span,all.slice(0,starts[0]).join(' '),starts.map((from,i)=>all.slice(from,starts[i+1]).join(' ')),plan.numbered);
  }
}
function showCourse() {
  const course = courses.get(section);
  downloadControl();
  el('workshop').hidden = !course;
  el('toSteps').hidden = el('attribution').hidden = !course;
  el('detail').classList.remove('stepping');
  if (!course) return;
  for (const item of courses.values()) item.hidden = item!==course;
  const info=supplements[section];
  const redrawn=models[section]||pageViews[section];
  const hasPlates=!!course.querySelector('[data-plate]');
  const credit=info?.designer ? info.designer+' · LEGO · '+t('redrawnGuide') : info?.own && !info.license ? t('ownCredit') : info ? info.credit[locale].replace(/ · CC BY-NC-SA 4\.0$/,'') : t('credits');
  el('credits').textContent=redrawn||hasPlates ? credit+' · '+t('redraw') : credit;
  el('licence').hidden=!!info && !info.license && !info.own;
  el('licence').href=info?.own && !info.license ? 'https://library.ldraw.org/documentation/licenses-and-legal/legal-information' : 'https://creativecommons.org/licenses/by-nc-sa/4.0/';
  el('licence').textContent=info?.own && !info.license ? 'LDraw.org ↗' : 'CC BY-NC-SA 4.0';
  el('plateSource').hidden=!hasPlates || !['track3r','wytch3'].includes(section);
  el('cadSources').hidden=!models[section];
  if (models[section]) {
    el('description').href='https://ev3lessons.com/en/RobotDesigns.html#panel'+models[section][0];
    el('originalPicture').href='https://ev3lessons.com/RobotDesigns/images/'+models[section][1];
  }
  el('description').textContent=t('description');
  el('originalPicture').textContent=t('originalPicture');
  el('chapters').hidden=!!info?.own;
  const chapters = [...course.querySelectorAll('.chapter')];
  const steps = [...course.querySelectorAll('.step')];
  // A single path covers every illustrated step, including separate modules.
  // A stage with no substeps (such as the Flipper handset) is one step.
  const route=steps.flatMap((step,index)=>{
    const numbers=sequences[section]?.[index];
    return (numbers?.length?numbers:[null]).map(frame=>({step,index,frame}));
  });
  const buttons = chapters.map((chapter,i)=>{
    const title=chapter.dataset.tab?t(chapter.dataset.tab):chapter.querySelector('h2 span:not([hidden])').textContent;
    const button=node('button','');
    const number=node('span',(i+1)+' · ');
    number.className='chapterIndex';
    button.append(number,title);
    button.onclick=()=>choose(route.findIndex(r=>r.step===chapter.querySelector('.step')),true);
    return button;
  });
  el('chapters').replaceChildren(...buttons);
  el('chapters').setAttribute('aria-label',el('title').textContent);
  const select=el('stepNumber');
  select.parentElement.hidden=route.length<2;
  options('stepNumber',route.map((r,i)=>[String(i),t('step')+' '+(i+1)+' / '+route.length]));
  select.onchange=()=>choose(select.selectedIndex);
  el('stepPrev').onclick=()=>choose(select.selectedIndex-1,false,true);
  el('stepNext').onclick=()=>choose(select.selectedIndex+1,false,true);
  function choose(position,focus=false,move=false) {
    if (!route[position]) return;
    const {step,index,frame}=route[position];
    numberLines(step);
    progress.set(section,position);
    // The introduction has done its job once building starts.
    el('detail').classList.toggle('stepping',position>0);
    el('needs').hidden=position>0 || !el('needs').lastChild.textContent;
    select.parentElement.style.setProperty('--done',(position+1)/route.length);
    const active=step.closest('.chapter');
    chapters.forEach((chapter,i)=>{
      chapter.hidden=chapter!==active;
      if (!chapter.hidden) buttons[i].setAttribute('aria-current','step');
      else buttons[i].removeAttribute('aria-current');
    });
    revealChapter();
    for (const s of steps) s.parentElement.hidden=s!==step;
    select.selectedIndex=position;
    el('stepPrev').disabled=position===0;
    el('stepNext').disabled=position===route.length-1;
    const page=Number(step.dataset.page);
    sourceLink(page);
    clearPreview();
    el('frameHint').hidden=true;
    el('summaryView').hidden=true;
    el('summaryView').onclick=null;
    const openPage=()=>{
      el('workshop').hidden=true;
      el('reader').hidden=false;
      magnify(false);
      turn(page);
      el('reader').scrollIntoView();
      el('toSteps').focus({preventScroll:true});
    };
    const plate=step.dataset.plate;
    el('seePage').hidden=!!plate;
    if (supplements[section]?.own) {
      el('seePage').hidden=true;
      el('frameHint').hidden=false;
      el('frameHint').textContent=t('added');
      el('drawings').append(...ownAssembly(index+1));
    } else if(plate) {
      if (page>0 && page<=pagesFor(section)?.length) {
        // Our drawing explains the author's page. It never takes its place.
        el('seePage').hidden=false;
        const [thumb]=companionPage(page,openPage);
        thumb.classList.add('drawing');
        thumb.prepend(node('b',t('original')+' · '+page));
        el('drawings').append(thumb);
      }
      if (step.dataset.tray) el('drawings').append(drawing(partTray(step.dataset.tray,'own/parts','.webp'),'parts',index+1));
      const view=art('illustrations/assemblies/'+plate+'.png',step.querySelector('span:not([hidden])').textContent);
      view.className='plate';
      // The hint says from which side the robot is seen and what the full colours mean. Empty: a cable is led on a loose part.
      const hint=step.dataset.hint ?? 'added';
      el('frameHint').hidden=!hint;
      if (hint) el('frameHint').textContent=hint.split(' ').map(t).join(' ');
      el('drawings').append(drawing(view,'build',index+1));
    } else if (pieces[section]) {
      el('seePage').textContent=t('fullPage')+' '+page;
      el('seePage').onclick=openPage;
      // Steps that build a module on the table say so above the drawing.
      const hint=step.dataset.hint;
      el('frameHint').hidden=!hint;
      if (hint) el('frameHint').textContent=hint.split(' ').map(t).join(' ');
      el('drawings').append(...assembly(step));
    } else if (models[section]) {
      const suffix=models[section][3]?.[index]||'';
      const view=art('illustrations/cad/'+section+suffix+'.png',el('title').textContent);
      view.className='plate';
      if(frame) showFrame(index,frame,step,view,position===route.length-1);
      else el('drawings').append(drawing(view,models[section][3]?'build':'reference',index+1));
      el('seePage').textContent=t('original');
      el('seePage').onclick=openPage;
    } else if(pageViews[section]?.[page]){
      el('drawings').append(pageDrawing(page));
      const [thumb]=companionPage(page,openPage);
      thumb.classList.add('drawing');
      thumb.prepend(node('b',t('original')+' · '+page));
      el('drawings').append(thumb);
    } else el('drawings').append(...companionPage(page,openPage));
    el('toSteps').onclick=()=>{
      closeOverview();
      el('reader').hidden=true;
      el('workshop').hidden=false;
      let start=steps.findIndex(s=>Number(s.dataset.page)===current);
      if (start<0) {
        const prior=Math.max(0,...steps.map(s=>Number(s.dataset.page)).filter(n=>n<=current));
        start=prior?steps.findIndex(s=>Number(s.dataset.page)===prior):steps.findIndex(s=>Number(s.dataset.page)>0);
      }
      choose(page===current ? position : route.findIndex(r=>r.index===Math.max(start,0)),true);
    };
    // One drawing leads. Parts, close-ups and source pages support it.
    const views=[...el('drawings').children];
    const lead=views.find(v=>['build','reference'].includes(v.dataset.kind)) || views[0];
    lead?.classList.add('lead');
    if (move && el('workshop').getBoundingClientRect().top<0) el('workshop').scrollIntoView();
    if (focus) {
      const heading=active.querySelector('h2');
      heading.tabIndex=-1;
      heading.focus({preventScroll:true});
      el('workshop').scrollIntoView();
    }
  }
  choose(progress.get(section)||0);
}
// Frame a part of a page in CSS without altering the original page or its credits.
function cutout(picture,w,h,[x,y,width,height]) {
  const window=node('span','');
  window.className='cutout';
  window.style.aspectRatio=width+'/'+height;
  window.style.setProperty('--ratio',width/height);
  window.style.setProperty('--natural',width+'px');
  picture.style.width=100*w/width+'%';
  picture.style.height=100*h/height+'%';
  picture.style.left=-100*x/width+'%';
  picture.style.top=-100*y/height+'%';
  window.append(picture);
  return window;
}
function cataloguePicture(id) {
  const wrapper=node('span','');
  wrapper.className='portrait';
  const picture=node('img','');
  picture.alt='';
  picture.loading='lazy';
  picture.decoding='async';
  if (supplements[id]?.own) {
    picture.src='illustrations/own/'+id+'/cover.webp';
    wrapper.append(picture);
  } else if (supplements[id]?.cover) {
    picture.src='illustrations/assemblies/'+supplements[id].cover+'.png';
    wrapper.append(picture);
  } else if (covers[id]) {
    const [page,w,h,...box]=covers[id];
    picture.src=sourceFor(id,page-1);
    wrapper.append(cutout(picture,w,h,box));
  } else {
    picture.src=sheets.has(id)||bundled.has(id)?'illustrations/covers/'+id+'.png':sourceFor(id,0);
    wrapper.append(picture);
  }
  return wrapper;
}
let kind='';
// As many as fit one row of a wide window. The style sheet hides what a narrower one has no room for.
const PREVIEW=6;
const filters=['kit','level','colour'].map(el);
// One card: the robot, how hard it is and which set it takes. The mark says how sure we are of the guide.
function card(item,fitting) {
  const profile=item.profiles[0], ready=hasPictures(item.id);
  const button=node('button','');
  button.dataset.id=item.id;
  const title=node('span','');
  title.className='modelName';
  title.append(node('b',profileName(profile)));
  if (ready) {
    const shown=fitting?.guide || item.id, colour=colourOf(shown);
    button.append(cataloguePicture(shown),title);
    if (colour) {
      const mark=node('span','');
      mark.className='mark';
      mark.dataset.colour=colour;
      mark.title=markOf(shown);
      mark.setAttribute('role','img');
      mark.setAttribute('aria-label',markOf(shown));
      title.append(mark);
    }
    const set=(fitting ? sets[fitting.id] : sets[item.id])?.map(set=>t('short-'+set)).join(' / ');
    button.append(node('small',[levels[shown] && t('level-'+levels[shown].level),set].filter(Boolean).join(' · ')));
  } else {
    button.classList.add('linked');
    title.append(node('small',item.author));
    button.append(title);
  }
  button.onclick=()=>{
    selected=item;
    // With a set chosen, open the version that set can build.
    version=(fitting || profile).id;
    options('module',[[item.id,t('base')],...Object.keys(item.modules||{}).map(k=>[item.id+'/'+k,t(k)])]);
    view(true);
    selectTab(el('buildTab'));
    el('portrait').replaceChildren(...(ready ? [cataloguePicture(item.id)] : []));
    show();
    el('title').focus();
    scrollTo(0,0);
  };
  return button;
}
function drawCards() {
  const term=el('find').value.toLowerCase().trim().split(/\s+/), searching=!!term[0];
  const [set,level,colour]=filters.map(select=>select.value);
  const found=Object.fromEntries(Object.keys(kinds).map(id=>[id,{cards:[],links:[]}]));
  for (const item of catalogue) {
    const ready=hasPictures(item.id);
    // A version counts when it passes every filter on its own.
    const fitting=item.profiles.find(p=>(!set || sets[p.id]?.includes(set)) &&
      (!level || levels[p.guide || item.id]?.level===level) && (!colour || colourOf(p.guide || item.id)===colour));
    if (!fitting) continue;
    const words=[item.group,item.author,introductions[item.id].summary[locale],introductions[item.id].summary[0],kinds[kindOf[item.id]].name[locale],...item.profiles.flatMap(p=>
      [p.name,profileName(p),...(variants[p.id]?.name || []),p.id,p.lesson,p.kit,...Object.values(p.ports).map(t)])].join(' ').toLowerCase();
    if (!term.every(w=>words.includes(w))) continue;
    found[kindOf[item.id]][ready ? 'cards' : 'links'].push([item,set || level || colour ? fitting : undefined]);
  }
  const all=Object.values(found).flatMap(({cards})=>cards), narrowed=searching || filters.some(select=>select.value);
  el('cards').querySelectorAll('img').forEach(img=>URL.revokeObjectURL(img.src));
  // The kinds are the way in. Each button says how many robots are left with these filters.
  el('kinds').replaceChildren(...['',...Object.keys(kinds)].map(id=>{
    const button=node('button',''), count=id ? found[id].cards.length : all.length;
    button.dataset.kind=id;
    button.setAttribute('aria-pressed',String(id===kind));
    if (id) {
      const picture=node('img','');
      picture.alt='';
      picture.src='illustrations/own/'+kinds[id].cover+'/cover.webp';
      button.append(picture);
    }
    button.append(node('span',id ? kinds[id].name[locale] : t('allKinds')),node('small',String(count)));
    button.classList.toggle('empty',!count);
    button.onclick=()=>{
      kind=id;
      drawCards();
      el('kinds').querySelector('[data-kind="'+id+'"]').focus({preventScroll:true});
    };
    return button;
  }));
  const rows=[];
  const heading=(text,count)=>{
    const h=node('h2',text+' ');
    h.append(node('small',String(count)));
    return h;
  };
  for (const [id,{cards}] of Object.entries(found)) {
    if (!cards.length || kind && kind!==id) continue;
    // Without a kind or a filter, every kind shows its first row.
    const short=!kind && !narrowed && cards.length>PREVIEW;
    const h=heading(kinds[id].name[locale],cards.length);
    if (!kind) rows.push(h);
    if (short) {
      const more=node('button',t('showAll'));
      more.className='showAll';
      more.setAttribute('aria-label',t('showAll')+' · '+kinds[id].name[locale]);
      more.onclick=()=>{
        kind=id;
        drawCards();
        scrollTo(0,0);
      };
      h.append(more);
    }
    const grid=node('div','');
    grid.className='grid'+(short ? ' short' : '');
    grid.append(...cards.map(([item,fitting])=>card(item,fitting)));
    rows.push(grid);
  }
  const links=Object.entries(found).filter(([id])=>!kind || kind===id).flatMap(([,{links}])=>links);
  if (!rows.length) rows.push(node('p',t('none')));
  // Robots with a guide elsewhere stay out of the way, below everything we have pictures for.
  if (links.length) {
    const more=node('details',''), grid=node('div','');
    more.id='others';
    more.open=searching;
    more.append(node('summary',t('others')+' · '+links.length),grid);
    grid.className='grid';
    grid.append(...links.map(([item])=>card(item)));
    rows.push(more);
  }
  el('cards').replaceChildren(...rows);
  el('clear').hidden=!narrowed;
}
const tabs=['buildTab','ideasTab','variantsTab'].map(el);
function selectTab(active) {
  for (const tab of tabs) {
    tab.setAttribute('aria-selected',String(tab===active));
    tab.tabIndex=tab===active ? 0 : -1;
    el(tab.getAttribute('aria-controls')).hidden=tab!==active;
  }
  if (active===el('buildTab')) revealChapter();
}
for (const tab of tabs) {
  tab.onclick=()=>selectTab(tab);
  tab.onkeydown=event=>{
    const shown=tabs.filter(tab=>!tab.hidden), at=shown.indexOf(tab), last=shown.length-1;
    const next={ArrowLeft:at ? at-1 : last,ArrowRight:at<last ? at+1 : 0,Home:0,End:last}[event.key];
    if (next===undefined) return;
    event.preventDefault();
    event.stopPropagation();
    selectTab(shown[next]);
    shown[next].focus();
  };
}
// Versions of one robot, for other sensors, tools or sets.
function showVersions() {
  const {profiles}=selected;
  el('variantsTab').hidden=profiles.length===1;
  el('variantsTab').textContent=t('variantsTab');
  el('variantsHint').textContent=t('variantsHint');
  el('versions').replaceChildren(...profiles.length===1 ? [] : profiles.map(p=>{
    const {name,about}=variants[p.id], button=node('button','');
    button.dataset.version=p.id;
    button.setAttribute('aria-pressed',String(p.id===version));
    if (profiles.some(p=>p.guide)) button.append(cataloguePicture(p.guide || selected.id));
    button.append(node('b',name[locale]),node('span',about?.[locale] || ''),
      node('small',[p.id===version && '✓ '+t('variantNow'),p.kit!=='EV3' && p.kit].filter(Boolean).join(' · ')));
    button.onclick=()=>{
      version=p.id;
      show();
      selectTab(el('buildTab'));
      el('buildTab').focus();
    };
    return button;
  }));
}
function introduction(id) {
  const {summary}=introductions[id], {projects,use=[]}=introductions[guide] || introductions[id];
  el('summary').textContent=summary[locale];
  el('buildTab').textContent=t('buildTab');
  el('ideasTab').textContent=t('ideasTab');
  // Limits and motor directions of our own models belong beside the tasks, where the program is written.
  el('use').hidden=!use.length;
  el('useTitle').textContent=t('useTitle');
  el('use').replaceChildren(el('useTitle'),...use.map(text=>node('p',text[locale])));
  // Which set to have ready belongs beside the first step. choose() hides it once building starts.
  el('needs').firstChild.textContent=t('useTitle');
  // One fact per line, like the actions of a step.
  const facts=(needs[guide]?.[locale] || '').split('\n');
  if (facts.length===1 && facts[0].length>200) facts.splice(0,1,...sentences(facts[0]));
  el('needs').lastChild.className=facts.length>1 ? 'lines' : '';
  el('needs').lastChild.replaceChildren(...(facts.length>1 ? facts.map(fact=>{
    const row=node('span',fact);
    row.className='line';
    return row;
  }) : facts));
  el('ideas').replaceChildren(...projects.map(key=>{
    const li=node('li','');
    const brief=node('dl','');
    for (const [field,label] of [['setup','projectSetup'],['task','projectTask'],['check','projectCheck']]) {
      brief.append(node('dt',t(label)),node('dd',activities[key][field][locale]));
    }
    li.append(node('h3',activities[key].name[locale]),brief);
    if (sources[key]) {
      const [author,url]=sources[key];
      const link=node('a',t('inspired')+' '+author+' ↗');
      link.href=url;
      if (args.has('native')) link.onclick=event=>{
        event.preventDefault();
        parent.postMessage({guide:'source',id:'project/'+key},'*');
      };
      link.target='_blank';
      link.rel='noopener noreferrer';
      li.append(link);
    }
    return li;
  }));
}
// A yellow or red guide asks for the one thing we cannot do here: somebody building it.
function sure() {
  const reason=reasons[status[guide]];
  el('sure').hidden=!reason;
  if (!reason) return;
  el('mark').textContent=markOf(guide);
  el('mark').dataset.colour=reason.colour;
  el('why').textContent=reason.text[locale];
  el('builtIt').textContent='✓ '+t('builtIt');
  el('problem').textContent='! '+t('problem');
  el('builtIt').parentElement.hidden=reason.colour==='green';
}
const ticks={builtIt:['builtHolds','builtSame','builtMoves','builtRuns'],
  problem:['issueFit','issuePicture','issueParts','issueText','issueLoose']};
function openReport(kind) {
  const name=el('title').textContent;
  el('reportTitle').textContent=t(kind)+' · '+name;
  el('reportHelp').textContent=t('reportHelp');
  el('reportOpen').textContent=t('reportOpen');
  el('closeReport').setAttribute('aria-label',t('close'));
  const step=el('reportStep').querySelector('select'), steps=el('stepNumber');
  el('reportStep').hidden=kind!=='problem' || !steps.options.length;
  el('reportStep').querySelector('span').textContent=t('step');
  step.replaceChildren(...Array.from(steps.options,(_,i)=>new Option(i+1,i+1,false,i===steps.selectedIndex)));
  el('reportTicks').replaceChildren(...ticks[kind].map(key=>{
    const label=node('label',''), box=node('input','');
    box.type='checkbox';
    box.value=key;
    label.append(box,' '+t(key));
    return label;
  }));
  // The title stays in English, so all reports sort together.
  const fill=()=>{
    const rows=[...el('reportTicks').querySelectorAll('input')].map(box=>'- ['+(box.checked?'x':' ')+'] '+t(box.value));
    const at=el('reportStep').hidden ? '' : ' · step '+step.value;
    const body=['**'+name+'**'+(at&&' · '+t('step')+' '+step.value),'',...rows,'',t('reportPhoto'),'',
      '`'+section+' · '+editions[guide]+' · '+colourOf(guide)+'`'].join('\n');
    const url=new URL('https://github.com/aacchhee/ev3-rbf/issues/new');
    url.searchParams.set('title',(kind==='problem'?'Problem: ':'Built: ')+name+at);
    url.searchParams.set('body',body);
    el('reportOpen').href=url.href;
  };
  el('report').oninput=fill;
  fill();
  el('report').showModal();
}
for (const kind of Object.keys(ticks)) el(kind).onclick=()=>openReport(kind);
el('closeReport').onclick=()=>el('report').close();
el('reportOpen').onclick=()=>el('report').close();
function show() {
  const p = selected.profiles.find(p=>p.id===version);
  // Most versions share the robot's guide. A few have drawings of their own.
  guide = p.guide || selected.id;
  section = p.guide || el('module').value;
  el('module').hidden = !selected.modules || !!p.guide;
  showVersions();
  el('title').textContent = p.guide ? profileName(selected.profiles[0])+' · '+variants[p.id].name[locale] : profileName(p);
  if (selected.profiles.some(p=>p.guide)) el('portrait').replaceChildren(cataloguePicture(guide));
  introduction(selected.id);
  sure();
  el('credit').textContent = [...new Set([selected.group,sheets.has(selected.id)?'Sanjay & Arvind Seshan':selected.author,p.kit,selected.own?'':p.id].filter(Boolean))].join(' · ');
  el('link').href = guides.get(section) || guides.get(selected.id) || '#';
  document.querySelector('.source').hidden=!!selected.own;
  document.querySelector('#detail article').hidden=!!selected.own && !Object.keys(p.ports).length;
  el('link').textContent = t(selected.kind==='pages' ? 'pdf':'link');
  el('access').textContent = t(selected.kind);
  el('ports').replaceChildren();
  for (const port of 'ABCD1234') {
    if (!p.ports[port]) continue;
    const box = document.createElement('div'), pin = node('b',port);
    if (/\d/.test(port)) pin.className = 'sensor';
    box.append(pin,node('span',t(p.ports[port])+(p.optional.includes(port)?' · '+t('optional'):'')));
    el('ports').append(box);
  }
  el('lesson').textContent = p.lesson;
  showCourse();
  el('reader').hidden = courses.has(section) || !pagesFor(section);
  if (!el('reader').hidden) el('access').textContent=tabbed?t('pages'):t('ready')+' · '+t('pages');
  el('sheet').classList.remove('big');
  magnify(false);
  if (!el('reader').hidden) {
    let saved;
    try { saved = localStorage.getItem('guide-page-'+section); } catch {}
    turn(Number(saved)||1);
  }
}
function turn(n) {
  const pages = pagesFor(section);
  current = Math.min(pages.length,Math.max(1,Math.round(n)||1));
  closeOverview();
  sourceLink(current);
  const extra=el('pageDetail');
  extra.hidden=!pageViews[section]?.[current];
  extra.replaceChildren();
  if(!extra.hidden) extra.append(pageDrawing(current));
  const alternatives=related[section]?.[current]||[];
  const also=el('compare');
  also.hidden=!alternatives.length;
  also.replaceChildren(node('span',t('compare')),...alternatives.map(p=>{
    const button=node('button',t('page')+' '+p);
    button.onclick=()=>turn(p);
    return button;
  }));
  if (image) URL.revokeObjectURL(image);
  image = sourceFor(section,current-1);
  el('lens').classList.remove('wide');
  el('picture').src = image;
  el('picture').alt = el('title').textContent+' · '+t('page')+' '+current;
  el('sheet').scrollTo(0,0);
  el('page').max = el('jump').max = pages.length;
  el('page').value = el('jump').value = current;
  el('pages').textContent = '/ '+pages.length;
  el('prev').disabled = current===1;
  el('next').disabled = current===pages.length;
  try {localStorage.setItem('guide-page-'+section,current);} catch {}
}
function translate() {
  const id=Object.keys(languages)[locale];
  document.documentElement.lang = el('lang').value = id;
  for (const span of document.querySelectorAll('#guideContent span[lang]')) span.hidden=span.lang!==id;
  document.title = 'Brick Studio · '+t('heading');
  zoom(scale);
  for (const id of ['heading','link','wiring','note','credits']) el(id).textContent=t(id);
  for (const id of ['back','list']) el(id).textContent='← '+t(id);
  for (const id of ['prev','next','focus','overview']) {
    el(id).title=t(id);
    el(id).setAttribute('aria-label',t(id));
  }
  el('overview').textContent=t('overview');
  el('toSteps').textContent=t('toSteps');
  el('stepNumber').setAttribute('aria-label',t('step'));
  el('stepPrev').textContent=t('stepBack');
  el('stepNext').textContent=t('stepForward');
  for (const [id,key] of [['stepNext','nextStep'],['stepPrev','prevStep'],['closeDetail','close']])
    el(id).setAttribute('aria-label',t(key));
  el('jump').setAttribute('aria-label',t('page'));
  el('lens').querySelector('p').textContent=t('lens');
  el('lens').querySelector('div').setAttribute('aria-label',t('magnify'));
  for (const id of ['find','level','kit','less','more','page','module']) el(id).setAttribute('aria-label',t(id));
  el('find').placeholder=t('find');
  el('clear').textContent=t('clear');
  el('kinds').setAttribute('aria-label',t('allKinds'));
  el('lang').setAttribute('aria-label',t('language'));
  updateResourceButton();
  options('level',[['',t('level')],...['easy','medium','hard'].map(level=>[level,t('level-'+level)])],el('level').value);
  options('kit',[['',t('kit')],...['core','home','two','more'].map(set=>[set,t('set-'+set)])],el('kit').value);
  el('colour').setAttribute('aria-label',t('colours'));
  options('colour',[['',t('checked')],...['green','yellow','red'].map(c=>[c,t(c)])],el('colour').value);
  drawCards();
  if (selected) {
    const reading=!el('reader').hidden && courses.has(section);
    const page=current;
    options('module',[[selected.id,t('base')],...Object.keys(selected.modules||{}).map(k=>[selected.id+'/'+k,t(k)])],el('module').value);
    show();
    if (reading) {
      el('workshop').hidden=true;
      el('reader').hidden=false;
      turn(page);
    }
  }
}
// The pack is data only. Never insert its strings into HTML or use its keys as URLs.
async function readPack(file) {
  const header = await file.slice(0,12).arrayBuffer();
  if (new TextDecoder().decode(header.slice(0,8))!=='EV3BOOK1') throw Error();
  let offset=12+new DataView(header).getUint32(8,true);
  if (offset>1_000_000 || offset>=file.size) throw Error();
  const index=JSON.parse(await file.slice(12,offset).text());
  const sections=new Map(), keys=new Set();
  for (const [key,sizes] of Object.entries(index)) {
    if (!guides.has(key) || !Array.isArray(sizes) || !sizes.length || sizes.length>2000) throw Error();
    keys.add(key.split('/')[0]);
    sections.set(key,sizes.map(size=>{
      if (!Number.isInteger(size) || size<12 || size>10_000_000) throw Error();
      const start=offset;
      offset+=size;
      return [start,offset];
    }));
  }
  if (!sections.size || offset!==file.size) throw Error();
  return {file,sections,keys};
}
function storedPack() {
  return new Promise((resolve,reject)=>{
    const db=indexedDB.open('ev3-builds',1);
    db.onupgradeneeded=()=>db.result.createObjectStore('book');
    db.onerror=db.onblocked=reject;
    db.onsuccess=()=>{
      const tx=db.result.transaction('book');
      const req=tx.objectStore('book').get('current');
      tx.oncomplete=()=>resolve(req.result);
      tx.onabort=reject;
      db.result.close();
    };
  });
}
let thumbnails=[];
function closeOverview() {
  el('thumbs').replaceChildren();
  el('thumbs').hidden=true;
  el('overview').setAttribute('aria-expanded','false');
  for (const url of thumbnails) URL.revokeObjectURL(url);
  thumbnails=[];
}
function overview(start) {
  closeOverview();
  const box=el('thumbs'), pages=pagesFor(section);
  box.hidden=false;
  el('overview').setAttribute('aria-expanded','true');
  const group=(symbol,to)=>{
    const button=node('button',symbol);
    button.onclick=()=>overview(to);
    box.append(button);
  };
  if (start) group('← '+(start-11)+'–'+start,start-12);
  for (let i=start;i<Math.min(start+12,pages.length);++i) {
    const button=node('button',i+1), thumb=document.createElement('img');
    thumb.alt='';
    thumb.src=sourceFor(section,i);
    thumbnails.push(thumb.src);
    button.prepend(thumb);
    if (current===i+1) button.setAttribute('aria-current','page');
    button.onclick=()=>{ turn(i+1);el('overview').focus(); };
    box.append(button);
  }
  if (start+12<pages.length) group((start+13)+'–'+Math.min(start+24,pages.length)+' →',start+12);
  box.scrollTo(0,0);
}
el('overview').onclick=()=>el('thumbs').hidden?overview(12*Math.floor((current-1)/12)):closeOverview();
el('focus').onclick=()=>{
  el('focus').setAttribute('aria-pressed',String(document.body.classList.toggle('reading')));
  if (document.body.classList.contains('reading')) {
    scrollTo(0,0);
    requestAnimationFrame(()=>detailAt(.55,.5));
  } else el('reader').scrollIntoView();
};
el('jump').oninput=()=>turn(Number(el('jump').value));
el('back').hidden=!embedded;
el('back').onclick=()=>parent.postMessage({guide:'close'},'*');
if (args.has('native')) el('link').onclick=e=>{
  e.preventDefault();
  parent.postMessage({guide:'source',id:section},'*');
};
el('list').onclick=()=>{
  closeOverview();
  const key=selected.id;
  clearPreview();
  selected=null;
  const portrait=el('portrait').querySelector('img');
  if (portrait) URL.revokeObjectURL(portrait.src);
  el('portrait').replaceChildren();
  view(false);
  el('cards').querySelector('[data-id="'+key+'"]')?.focus();
};
el('less').onclick=()=>zoom(scale-25);
el('more').onclick=()=>zoom(scale+25);
el('scale').onclick=()=>zoom(100);
el('prev').onclick=()=>turn(current-1);
el('next').onclick=()=>turn(current+1);
el('page').onchange=()=>turn(Number(el('page').value));
function magnify(big) {
  el('sheet').classList.toggle('big',big);
  el('magnify').textContent=t(big?'fit':'magnify');
  el('magnify').setAttribute('aria-pressed',String(big));
  if (big) requestAnimationFrame(()=>el('sheet').scrollLeft=(el('sheet').scrollWidth-el('sheet').clientWidth)/2);
}
el('magnify').onclick=()=>magnify(!el('sheet').classList.contains('big'));
function detailAt(x,y) {
  const window=el('lens').querySelector('div');
  window.scrollTo(x*window.scrollWidth-window.clientWidth/2,y*window.scrollHeight-window.clientHeight/2);
}
el('picture').onload=()=>{
  const picture=el('picture');
  const wide=picture.naturalWidth>=picture.naturalHeight*1.25;
  el('lens').classList.toggle('wide',wide);
  if (wide) {
    const detail=el('lens').querySelector('img');
    detail.onload=()=>detailAt(.55,.5);
    detail.src=image;
  }
};
el('picture').onclick=event=>{
  if (!el('lens').offsetWidth) return;
  const box=el('picture').getBoundingClientRect();
  detailAt((event.clientX-box.left)/box.width,(event.clientY-box.top)/box.height);
};
el('find').oninput=drawCards;
for (const select of filters) select.onchange=()=>{
  select.classList.toggle('on',!!select.value);
  drawCards();
};
el('clear').onclick=()=>{
  el('find').value='';
  for (const select of filters) {
    select.value='';
    select.classList.remove('on');
  }
  drawCards();
  el('find').focus();
};
el('module').onchange=show;
el('lang').onchange=()=>{
  locale=el('lang').selectedIndex;
  translate();
  const studioLanguage=el('lang').value;
  try { localStorage.setItem('lesson-language',studioLanguage); } catch {}
  if (window!==parent) parent.postMessage({studioLanguage},'*');
};
window.addEventListener('message',event=>{
  if (parent===window || event.source!==parent) return;
  const next=Object.keys(languages).indexOf(event.data?.studioLanguage);
  if (next<0 || next===locale) return;
  locale=next;
  translate();
});
el('picture').onerror=()=>{el('picture').alt=t(bundled.has(section)?'unavailable':'error');};
options('lang',Object.entries(languages),Object.keys(languages)[locale]);
view(false);
zoom(args.get('zoom'));
if (typeof includedPages !== 'undefined') {
  const sections=new Map(Object.entries(includedPages).map(([key,count])=>[key,Array(count)]));
  book={sections,keys:new Set([...sections.keys()].map(k=>k.split('/')[0]))};
}
translate();
// A link such as ?view=guides&robot=simple-sugo-standard opens one robot, or one version of it.
let wanted;
try { wanted=new URLSearchParams(parent.location.search).get('robot'); } catch {}
const linked=wanted && items.find(item=>item.profiles.some(p=>p.id===wanted));
if (linked) {
  card(linked).click();
  version=wanted;
  show();
}
if (window!==parent) parent.postMessage({guide:'ready'},'*');
storedPack().then(async file=>{
  if (file && !book) {
    const saved=await readPack(file);
    if (!book) {book=saved;translate();}
  }
}).catch(()=>{});
document.addEventListener('keydown',event=>{
  if (el('largeDrawing').open || el('report').open) return;
  if (event.key==='Escape') {
    if (!el('thumbs').hidden) closeOverview();
    else if (document.body.classList.contains('reading')) el('focus').click();
    else if (selected && !el('projects').hidden) {
      selectTab(el('buildTab'));
      el('buildTab').focus();
      return;
    }
    else if (selected && !el('reader').hidden && courses.has(section)) el('toSteps').click();
    else if (selected) el('list').click();
    else if (embedded) el('back').click();
  }
  if (!selected || el('instructions').hidden || /INPUT|SELECT/.test(event.target.tagName)) return;
  const stepMode=!el('workshop').hidden;
  if (!stepMode && el('reader').hidden) return;
  if (event.key==='ArrowRight') el(stepMode?'stepNext':'next').click();
  if (event.key==='ArrowLeft') el(stepMode?'stepPrev':'prev').click();
});
