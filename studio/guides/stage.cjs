const fs = require('node:fs');
const {execFileSync} = require('node:child_process');
const yaml = require('yaml');
const {createHash} = require('node:crypto');
const assert = require('node:assert/strict');
module.exports = function stage(dist) {
  const get = name=>fs.readFileSync('guides/'+name,'utf8');
  const labels = yaml.parse(get('labels.yml'));
  for (const row of Object.values(labels)) assert.ok(row.length===4 && row.every(v=>typeof v==='string' && v));
  const inventory = JSON.parse(get('catalogue.json'));
  const subscriptions = new Set(inventory.filter(item=>item.kind==='subscription').map(item=>item.id));
  // Retain paid-source models with a build or an active reconstruction assignment.
  const included = JSON.parse(get('subscription-guides.json'));
  const active = new Set(included);
  assert.equal(active.size,included.length,'Duplicate subscription guide');
  for (const id of active) assert.ok(subscriptions.has(id),'Unknown subscription guide: '+id);
  const excluded = new Set([...subscriptions].filter(id=>!active.has(id)));
  const items = inventory.filter(item=>!excluded.has(item.id)), urls = {};
  for (const item of items) {
    urls[item.id]=item.url;
    for (const [part,url] of Object.entries(item.modules||{})) urls[item.id+'/'+part]=url;
  }
  for (const url of Object.values(urls)) assert.equal(new URL(url).protocol,'https:');
  // Our own models have no page elsewhere, so they stay out of the index of sources.
  const own=Object.fromEntries(fs.readdirSync('guides/own').filter(id=>id!=='parts').sort().map(id=>
    [id,JSON.parse(get('own/'+id+'/model.json'))]));
  for (const [id,{name,kit,lesson,ports,optional,designer,variantOf}] of Object.entries(own)) {
    // A version of another robot with its own drawings. It shares that robot's card, summary and projects.
    if (variantOf) {
      const item=items.find(item=>item.id===variantOf);
      assert.ok(item && !Object.hasOwn(urls,id),id);
      item.profiles.push({id,name,kit,lesson,ports,optional,guide:id});
      continue;
    }
    // Our drawings of a robot from the catalogue. Its designer, ports and link stay as they are there.
    if (designer) {
      assert.ok(items.some(item=>item.id===id),id);
      continue;
    }
    assert.ok(/^[a-z][a-z-]+$/.test(id) && !Object.hasOwn(urls,id),id);
    items.push({id,group:'Brick Studio',author:'Brick Studio',kind:'ownModel',own:true,
      profiles:[{id,name,kit,lesson,ports,optional}]});
  }
  // Render the guide content once. Quarto embeds each sheet once for offline use.
  const python = ['../.venv/Scripts/python.exe','../.venv/bin/python'].find(s=>fs.existsSync(s))
    || (process.platform==='win32' ? 'python' : 'python3');
  const dir = '../build/quarto-guides/';
  const supplements = require('./catalogue.cjs')(get,urls,dir,dist,excluded,own);
  execFileSync(python,['-I','../classroom/quarto_build.py'],{stdio:'inherit'});
  const html = fs.readFileSync(dir+'guides.html','utf8');
  const parts = html.match(/^([\s\S]*?)<\/head>\s*<body>([\s\S]*?)<\/body>\s*<\/html>\s*$/);
  assert.ok(parts, 'Unexpected Quarto layout');
  assert.ok(! /<(?:script|link|img)\b[^>]*\s(?:src|href)="(?!data:)/i.test(html), "The guide must be self-contained");
  const courses = [...parts[2].matchAll(/<div id="guide-([\w\/-]+)" class="course"/g)].map(m=>m[1]);
  assert.ok(courses.length && new Set(courses).size===courses.length);
  assert.deepEqual(courses.sort(),Object.keys(urls).filter(id=>!supplements[id]?.sourceOnly).concat(Object.keys(own).filter(id=>!own[id].designer || own[id].variantOf)).sort());
  const pieces=require('./cad/step-parts.json'), details={};
  for (const id of Object.keys(pieces)) {
    for (const [n,views] of Object.entries(require('./cad/plates.json')[id].details))
      details[id+'-'+n]=Math.max(1,views.length-1);
  }
  execFileSync(process.execPath,['guides/cad/inventory.cjs','--check'],{stdio:'inherit'});
  const models=require('./cad/models.json');
  for (const [id,[,,folder,sequence=['']]] of Object.entries(models)) {
    if (!folder) continue;
    for (const suffix of sequence) {
      const src='guides/lessons/cad-'+folder+'/'+id+suffix+'.png';
      assert.ok(fs.statSync(src).size>0);
      fs.copyFileSync(src,dist+'/illustrations/cad/'+id+suffix+'.png');
    }
  }
  const related=require('./related.json');
  for (const [id,pages] of Object.entries(related))
    for (const [page,nearby] of Object.entries(pages))
      assert.ok([+page,...nearby].every(n=>n>0 && n<=supplements[id].pages),id);
  const {pageViews,sequences,trays}=require('./cad/stage.cjs')(dist,supplements,models);
  // Each illustrated model has either a complete CAD cover or a viewport
  // onto a licensed page. Keep the original page intact in the reader.
  const covers=require('./card-pages.json');
  // Where the drawing sits on an author page with wide empty margins (crop.py). The page stays whole in the reader.
  const crops=require('./crops.json');
  for (const [id,pages] of Object.entries(crops))
    for (const [page,{size:[w,h],boxes,tag}] of Object.entries(pages))
      assert.ok(+page<=supplements[id].pages && boxes.length && boxes.concat(tag?[tag]:[]).every(([x,y,width,height])=>
        x>=0 && y>=0 && width>0 && height>0 && x+width<=w+5 && y+height<=h+5),id+' '+page);
  const posters='guides/lessons/cad-covers';
  require('./cad/credits.cjs').check(posters);
  fs.cpSync(posters,dist+'/illustrations/covers',{recursive:true});
  for (const id of Object.keys(pieces).concat(Object.keys(supplements).filter(id=>supplements[id].pages && !id.includes('/')))) {
    const cad=fs.existsSync(posters+'/'+id+'.png');
    assert.ok(cad!==!!covers[id],'Expected one catalogue picture for '+id);
    if(cad) continue;
    const [page,w,h,x,y,width,height]=covers[id];
    assert.ok(page>0 && page<=supplements[id].pages && width>0 && height>0 &&
      x>=0 && y>=0 && x+width<=w && y+height<=h,id);
  }
  // Related robots can share a challenge without copying four translations.
  const {activities,sources,robots}=yaml.parse(get('lessons/projects.yml'));
  const introductions={};
  const translated=row=>Array.isArray(row) && row.length===4 && row.every(v=>typeof v==='string' && v.trim());
  const projectFields=['name','setup','task','check'];
  for (const [id,project] of Object.entries(activities)) {
    assert.deepEqual(Object.keys(project).sort(),['check','name','setup','task'],id);
    for (const field of projectFields) assert.ok(translated(project[field]),id+' '+field);
  }
  const used=new Set();
  for (const {models,summary,projects} of robots) {
    assert.ok(translated(summary),String(models));
    assert.ok(projects.length>=3 && projects.length<=5 && new Set(projects).size===projects.length,String(models));
    for (const key of projects) {
      assert.ok(Object.hasOwn(activities,key),key);
      used.add(key);
    }
    for (let lang=0;lang<4;lang++)
      assert.equal(new Set(projects.map(k=>activities[k].name[lang])).size,projects.length,String(models));
    for (const id of models) {
      assert.ok(!introductions[id],id);
      introductions[id]={summary,projects};
    }
  }
  assert.deepEqual(Object.keys(introductions).sort(),inventory.map(i=>i.id).sort());
  // A version of a robot can add projects of its own.
  for (const {variantOf,projects} of Object.values(own)) if (variantOf && projects) projects.forEach(key=>used.add(key));
  assert.deepEqual([...used].sort(),Object.keys(activities).sort());
  for (const [key,[author,url]] of Object.entries(sources)) {
    assert.ok(used.has(key) && author && new URL(url).protocol==='https:',key);
  }
  for (const id of excluded) delete introductions[id];
  for (const [id,{summary,projects,use,designer,variantOf}] of Object.entries(own)) {
    if (designer) continue;
    if (variantOf) {
      assert.ok(use.every(translated),id);
      introductions[id]={projects:[...introductions[variantOf].projects,...projects||[]],use};
      continue;
    }
    assert.ok(translated(summary) && use.every(translated) && projects.every(key=>Object.hasOwn(activities,key)),id);
    introductions[id]={summary,projects,use};
  }
  const needs=yaml.parse(get('lessons/needs.yml')), variants=yaml.parse(get('lessons/variants.yml'));
  const sets=Object.fromEntries(Object.entries(yaml.parse(get('lessons/sets.yml'))).map(([id,list])=>[id,list.split(' ')]));
  for (const [id,list] of Object.entries(sets))
    assert.ok(items.some(item=>item.profiles.some(p=>p.id===id)) && list.every(set=>['core','home','two','more'].includes(set)),id);
  const versions=items.filter(item=>item.profiles.length>1).flatMap(item=>item.profiles.map(p=>p.id));
  for (const id of versions) assert.ok(translated(variants[id]?.name) && (!variants[id].about || translated(variants[id].about)),id);
  assert.equal(Object.keys(variants).length,versions.length);
  for (const [id,note] of Object.entries(needs)) assert.ok((introductions[id] || own[id]) && translated(note),id);
  const publishedProjects = new Set(Object.values(introductions).flatMap(guide=>guide.projects));
  for (const key of used) {
    if (!publishedProjects.has(key)) {
      delete activities[key];
      delete sources[key];
    } else if (Object.hasOwn(sources,key)) {
      urls['project/'+key]=sources[key][1];
    }
  }
  // Every guide with pictures of its own says how sure we are of it.
  const status={}, reasons={};
  for (const [reason,{colour,text,models}] of Object.entries(yaml.parse(get('status.yml')))) {
    assert.ok(['green','yellow','red'].includes(colour) && translated(text),reason);
    reasons[reason]={colour,text};
    for (const id of models) {
      assert.ok(!status[id],'Two colours for '+id);
      status[id]=reason;
    }
  }
  const illustrated=items.flatMap(item=>[item.id,...item.profiles.flatMap(p=>p.guide||[])]).filter(id=>
    pieces[id] || supplements[id]?.pages || supplements[id]?.cover || supplements[id]?.own);
  assert.deepEqual(Object.keys(status).sort(),illustrated.sort(),'Give each illustrated guide a colour');
  // The catalogue: a kind for every robot, and how much work each guide is.
  const kinds=yaml.parse(get('lessons/kinds.yml')), levels={}, kindOf={};
  for (const [kind,{name,cover,robots}] of Object.entries(kinds)) {
    assert.ok(translated(name) && supplements[cover]?.own,kind);
    for (const id of robots) {
      assert.ok(!kindOf[id],'Two kinds for '+id);
      kindOf[id]=kind;
    }
    delete kinds[kind].robots;
  }
  for (const {id} of items) assert.ok(kindOf[id],'Give '+id+' a kind');
  for (const id of illustrated) {
    const guide=html.slice(html.indexOf('<div id="guide-'+id+'"')).split('<div id="guide-')[1];
    const steps=guide.match(/class="step"/g).length;
    // A page with several drawings is several steps' work.
    const drawings=Object.values(crops[id]||{}).reduce((n,page)=>n+page.boxes.length-1,0);
    levels[id]=require('./levels.cjs')({id,own:own[id],pieces:pieces[id],steps,pages:steps+drawings});
  }
  // Beams and axles that show their length in the parts box (lengths.py).
  const lengths=Object.fromEntries(Object.entries(require('./lengths.json')).filter(([,size])=>size));
  // A report names the text it is about, so an old one is easy to recognise.
  const editions=Object.fromEntries(illustrated.map(id=>[id,createHash('sha256')
    .update(html.slice(html.indexOf('<div id="guide-'+id+'"')).split('<div id="guide-')[1]).digest('hex').slice(0,7)]));
  const data = JSON.stringify({items,labels,introductions,needs,sets,variants,activities,sources,supplements,pieces,details,models,related,pageViews,sequences,trays,covers,crops,status,reasons,editions,kinds,kindOf,levels,lengths}).replaceAll('<','\\u003c');
  const shell = get('reader.html').replace('<!--QUARTO-->',()=>parts[2])
    .replace('/*DATA*/',()=>'const {items,labels,introductions,needs,sets,variants,activities,sources,supplements,pieces,details,models,related,pageViews,sequences,trays,covers,crops,status,reasons,editions,kinds,kindOf,levels,lengths}='+data+';')
    .replace('/*JS*/',()=>get('reader.js'));
  const page = parts[1]+'<style>'+get('reader.css')+'</style></head><body>'+shell+'</body></html>';
  fs.writeFileSync(dist+'/build.html',page);
  fs.writeFileSync(dist+'/sources.json',JSON.stringify(urls));
};
