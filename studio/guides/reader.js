'use strict';
const el = id => document.getElementById(id);
const args = new URLSearchParams(location.search);
const languages = {en:'English', nb:'Norsk bokmål', ru:'Русский', de:'Deutsch'};
let locale = Object.keys(languages).indexOf(args.get('lang') || navigator.language.split('-')[0]);
if (locale < 0) locale = 0;
const t = key => labels[key]?.[locale] || key;
const embedded = parent !== window && args.has('app');
let book, selected, section, current = 1, image, scale = 100;
function sourceFor(key,index) {
  if (!book.file) return 'pictures/'+key+'/'+(index+1)+'.webp';
  return URL.createObjectURL(book.file.slice(...book.sections.get(key)[index],'image/webp'));
}
const guides = new Map();
for (const item of items) {
  guides.set(item.id,item.url);
  for (const [name,url] of Object.entries(item.modules || {})) guides.set(item.id+'/'+name,url);
}
function zoom(value) {
  scale = Math.max(100,Math.min(300,Number(value) || 100));
  document.documentElement.style.zoom = scale/100;
  el('scale').textContent = scale+'%';
  el('less').disabled = scale === 100;
  el('more').disabled = scale === 300;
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
// Only the checked-in Quarto document supplies teaching content. Packs supply pictures.
const courses = new Map(Array.from(document.querySelectorAll('#guideContent .course'),
  course=>[course.id.slice('guide-'.length),course]));
const catalogue = items.slice().sort((a,b)=>Number(courses.has(b.id))-Number(courses.has(a.id)));
const progress = new Map();
function showCourse() {
  const course = courses.get(section);
  el('workshop').hidden = !course;
  if (!course) return;
  for (const item of courses.values()) item.hidden = item!==course;
  const chapters = [...course.querySelectorAll('.chapter')];
  const buttons = chapters.map((chapter,i)=>{
    const button = node('button',(i+1)+' · '+chapter.dataset.tab);
    button.onclick = ()=>choose(i,true);
    return button;
  });
  el('chapters').replaceChildren(...buttons);
  el('chapters').setAttribute('aria-label',el('title').textContent);
  function choose(index,focus) {
    progress.set(section,index);
    const active = chapters[index];
    chapters.forEach((chapter,i)=>{
      chapter.hidden = index!==i;
      if (index===i) buttons[i].setAttribute('aria-current','step');
      else buttons[i].removeAttribute('aria-current');
    });
    const page = Number(active.dataset.page);
    el('seePage').hidden = !(book?.sections.get(section)?.length>=page);
    el('seePage').textContent = t('page')+' '+page+' ↓';
    el('seePage').onclick = ()=>{
      turn(page);
      el('reader').scrollIntoView();
      el('page').focus({preventScroll:true});
    };
    if (!args.has('native')) el('link').href = guides.get(section)+'#page='+page;
    const next = chapters[index+1];
    el('continue').textContent = (next ? next.dataset.tab : t('wiring'))+' →';
    el('continue').onclick = ()=>next ? choose(index+1,true) : el('wiring').focus();
    if (focus) {
      const heading = active.querySelector('h2');
      heading.tabIndex = -1;
      heading.focus({preventScroll:true});
      el('workshop').scrollIntoView();
    }
  }
  choose(progress.get(section)||0,false);
}
function drawCards() {
  const term = el('find').value.toLowerCase().trim().split(/\s+/);
  const cards = [];
  for (const item of catalogue) {
    const profile = item.profiles[0];
    if (el('group').value && item.group !== el('group').value) continue;
    if (el('kit').value && String(profile.kit) !== el('kit').value) continue;
    if (el('local').checked && !book?.keys.has(item.id)) continue;
    const words = [item.group,item.author,...item.profiles.flatMap(p=>
      [p.name,p.id,p.lesson,p.kit,...Object.values(p.ports).map(t)])].join(' ').toLowerCase();
    if (!term.every(w=>words.includes(w))) continue;
    const button = document.createElement('button');
    const ready = book?.keys.has(item.id);
    const course = courses.has(item.id);
    const chip = node('span',[course && t('guided'), ready && t('ready'),
      !ready && !course && t(item.kind)].filter(Boolean).join(' · '));
    if (course) button.classList.add('guided');
    if (ready) chip.className = 'ready';
    const prefix = item.id.startsWith('fll-') ? '#'+item.id.slice(4)+' · ' : '';
    if (ready && book.sections.has(item.id)) {
      const cover=document.createElement('img');
      cover.loading='lazy';
      cover.alt='';
      cover.src=sourceFor(item.id,0);
      button.append(cover);
    }
    button.append(node('small',item.group+' · '+profile.kit),node('b',prefix+profile.name),chip);
    button.dataset.id = item.id;
    button.onclick = () => {
      selected = item;
      options('variant',item.profiles.map(p=>[p.id,p.name]),item.id);
      options('module',[[item.id,t('base')],...Object.keys(item.modules||{}).map(k=>[item.id+'/'+k,t(k)])]);
      el('variant').hidden = item.profiles.length === 1;
      el('module').hidden = !item.modules;
      el('library').hidden = true;
      el('detail').hidden = false;
      show();
      el('title').focus();
      scrollTo(0,0);
    };
    cards.push(button);
  }
  el('cards').querySelectorAll('img').forEach(img=>URL.revokeObjectURL(img.src));
  el('cards').replaceChildren(...cards);
  el('count').textContent = cards.length+' / '+items.length;
}
function show() {
  const p = selected.profiles.find(p=>p.id===el('variant').value);
  section = el('module').value;
  el('title').textContent = p.name;
  el('credit').textContent = [...new Set([selected.group,selected.author,p.kit,p.id])].join(' · ');
  el('link').href = guides.get(section);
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
  el('reader').hidden = !book?.sections.has(section);
  if (!el('reader').hidden) el('access').textContent=t('ready')+' · '+t('pages');
  el('sheet').classList.remove('big');
  magnify(false);
  if (!el('reader').hidden) {
    let saved;
    try { saved = localStorage.getItem('guide-page-'+section); } catch {}
    turn(Number(saved)||1);
  }
}
function turn(n) {
  const pages = book.sections.get(section);
  current = Math.min(pages.length,Math.max(1,Math.round(n)||1));
  closeOverview();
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
  document.documentElement.lang = Object.keys(languages)[locale];
  document.title = 'Brick Studio · '+t('heading');
  for (const id of ['heading','load','only','link','wiring','note','quick','steps']) el(id).textContent=t(id);
  for (const id of ['back','list']) el(id).textContent='← '+t(id);
  for (const id of ['prev','next','focus','overview']) {
    el(id).title=t(id);
    el(id).setAttribute('aria-label',t(id));
  }
  el('overview').textContent=t('overview');
  el('jump').setAttribute('aria-label',t('page'));
  el('lens').querySelector('p').textContent=t('lens');
  el('lens').querySelector('div').setAttribute('aria-label',t('magnify'));
  for (const id of ['find','group','kit','less','more','page','module','variant']) el(id).setAttribute('aria-label',t(id));
  el('find').placeholder=t('find');
  el('lang').setAttribute('aria-label',t('language'));
  el('notice').textContent = book ? book.keys.size+' · '+t('ready') : t('help');
  for (const filter of ['kit','group']) {
    const values = new Set(items.map(i=>filter==='group'?i.group:String(i.profiles[0].kit)));
    options(filter,[['',t(filter)],...Array.from(values,x=>[x,x])],el(filter).value);
  }
  drawCards();
  if (selected) {
    options('module',[[selected.id,t('base')],...Object.keys(selected.modules||{}).map(k=>[selected.id+'/'+k,t(k)])],section);
    show();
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
function storePack(file) {
  return new Promise((resolve,reject)=>{
    const db=indexedDB.open('ev3-builds',1);
    db.onupgradeneeded=()=>db.result.createObjectStore('book');
    db.onerror=db.onblocked=reject;
    db.onsuccess=()=>{
      const tx=db.result.transaction('book',file?'readwrite':'readonly');
      const table=tx.objectStore('book');
      const req=file?table.put(file,'current'):table.get('current');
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
  const box=el('thumbs'), pages=book.sections.get(section);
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
  selected=null;
  el('library').hidden=false;
  el('detail').hidden=true;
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
el('find').oninput=el('kit').onchange=el('group').onchange=el('local').onchange=drawCards;
el('module').onchange=el('variant').onchange=show;
el('lang').onchange=()=>{locale=el('lang').selectedIndex;translate();};
el('picture').onerror=()=>{el('picture').alt=t('error');};
el('load').onclick=()=>el('pack').click();
el('pack').onchange=async()=>{
  const file=el('pack').files[0];
  if (!file) return;
  el('pack').value='';
  try {
    book=await readPack(file);
    translate();
    try { await storePack(file); } catch { el('notice').textContent=t('session'); }
  } catch { el('notice').textContent=t('error'); }
};
options('lang',Object.entries(languages),Object.keys(languages)[locale]);
zoom(args.get('zoom'));
if (typeof includedPages !== 'undefined') {
  const sections=new Map(Object.entries(includedPages).map(([key,count])=>[key,Array(count)]));
  book={sections,keys:new Set([...sections.keys()].map(k=>k.split('/')[0]))};
  el('local').checked=true;
  el('load').hidden=true;
}
translate();
if (embedded) parent.postMessage({guide:'ready'},'*');
storePack().then(async file=>{
  if (file && !book) {
    const saved=await readPack(file);
    if (!book) {book=saved;translate();}
  }
}).catch(()=>{});
document.addEventListener('keydown',event=>{
  if (event.key==='Escape') {
    if (!el('thumbs').hidden) closeOverview();
    else if (document.body.classList.contains('reading')) el('focus').click();
    else if (selected) el('list').click();
    else if (embedded) el('back').click();
  }
  if (!selected || el('reader').hidden || /INPUT|SELECT/.test(event.target.tagName) || event.target.closest('#workshop')) return;
  if (event.key==='ArrowRight') el('next').click();
  if (event.key==='ArrowLeft') el('prev').click();
});
