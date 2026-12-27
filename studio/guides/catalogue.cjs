const assert = require('node:assert/strict');
const fs = require('node:fs');
const yaml = require('yaml');
const escapeText = text=>text.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');

function translations(values) {
  assert.ok(Array.isArray(values) && values.length===4);
  return ['en','nb','ru','de'].map((lang,i)=>{
    const text=values[i];
    assert.ok(typeof text==='string' && text.trim());
    return '<span lang="'+lang+'">'+escapeText(text.trim()).replaceAll('\n','<br>')+'</span>';
  }).join('');
}

// An author's building pages in building order, such as "7 3-6 8-17". A page without a note of ours
// becomes a step of its own just before the next page that has one.
function everyPage(order,chapters,pages,text) {
  const rows=order.split(' ').flatMap(range=>{
    const [from,to=from]=range.split('-').map(Number);
    assert.ok(from>0 && from<=to && to<=pages,range);
    return Array.from({length:to-from+1},(_,i)=>from+i);
  });
  assert.equal(new Set(rows).size,rows.length);
  let at=0;
  const filled=chapters.map(({title,steps})=>({title,steps:steps.flatMap(step=>{
    // A drawing of ours without an author page stays where it is.
    if (step.page==null) return [step];
    const end=rows.indexOf(step.page,Math.max(at-1,0));
    assert.ok(end>=0,'page '+step.page+' is out of order');
    const before=rows.slice(at,end).map(page=>({page,text}));
    at=end+1;
    return [...before,step];
  })}));
  filled.at(-1).steps.push(...rows.slice(at).map(page=>({page,text})));
  return filled;
}

// Quarto includes the same translated chapters in the native and browser readers.
// Image paths stay out of the HTML until a student opens a particular drawing.
module.exports=function catalogue(get,urls,dir,dist,excluded,own) {
  const html=[], supplements={}, art=dist+'/illustrations';
  require('./cad/credits.cjs').check('guides/lessons/cad-tracked');
  const assemblies=yaml.parse(get('lessons/assemblies.yml'));
  const plates=new Set();
  function plateName(name) {
    assert.ok(typeof name==='string' && /^[a-z0-9-]+$/.test(name),name);
    if (!plates.has(name)) {
      fs.mkdirSync(art+'/assemblies',{recursive:true});
      fs.copyFileSync('guides/lessons/cad-tracked/'+name+'.png',art+'/assemblies/'+name+'.png');
      plates.add(name);
    }
    return name;
  }
  const {asDrawn}=yaml.parse(get('labels.yml'));
  for (const file of ['kits','partners','ev3lessons']) {
    const lessons=yaml.parse(get('lessons/'+file+'.yml'));
    for (const [id,lesson] of Object.entries(lessons)) {
      if (excluded.has(id.split('/')[0])) continue;
      assert.ok(Object.hasOwn(urls,id) && !supplements[id] && /^[\w-]+(\/[\w-]+)?$/.test(id),id);
      const {pages=0,credit,license,chapters,sourceOnly}=lesson;
      assert.ok(Number.isInteger(pages) && pages>=0 && pages<=2000 && chapters.length,id);
      translations(credit);
      if (sourceOnly) {
        assert.equal(pages,0,id);
        supplements[id]={sourceOnly:true};
        continue;
      }
      if (license) assert.equal(license,'https://creativecommons.org/licenses/by-nc-sa/4.0/');
      let bytes=0;
      for (let page=1;page<=pages;page++) {
        const path='ev3lessons/'+id+'/'+page+'.webp';
        const input='guides/lessons/'+path;
        bytes+=fs.statSync(input).size;
        fs.mkdirSync(art+'/ev3lessons/'+id,{recursive:true});
        fs.copyFileSync(input,art+'/'+path);
      }
      supplements[id]={pages,bytes,credit,license};
      if (lesson.cover) supplements[id].cover=plateName(lesson.cover);
      html.push('<div id="guide-'+id+'" class="course" hidden>');
      let count=0;
      // Expand once at build time. Both manuals get local step numbers and navigation.
      const expanded=chapters.flatMap(chapter=>{
        if (!Object.hasOwn(chapter,'include')) return [chapter];
        assert.deepEqual(Object.keys(chapter),['include']);
        assert.ok(Object.hasOwn(assemblies,chapter.include),chapter.include);
        return assemblies[chapter.include];
      });
      // A shared base from another guide stays in front of the author's own pages.
      const base=expanded.length-chapters.filter(chapter=>chapter.steps).length;
      const course=lesson.every ? [...expanded.slice(0,base),...everyPage(lesson.every,expanded.slice(base),pages,asDrawn)] : expanded;
      for (const {title,steps} of course) {
        assert.ok(steps.length,id);
        html.push('<div class="chapter"><h2>'+translations(title)+'</h2>');
        for (const {page,text,plate,parts,tray,hint} of steps) {
          const sourcePage=page ?? lesson.pageForPlate?.[plate];
          if (sourcePage!=null) assert.ok(Number.isInteger(sourcePage) && sourcePage>0 && (!pages||sourcePage<=pages),id);
          const ref=sourcePage || (pages===1 && !plate?1:0);
          for (const part of tray?.split(' ')||[]) {
            assert.match(part,/^[\da-z]+-\d+:[1-9]\d*$/,id);
            assert.ok(plate && fs.statSync('guides/own/parts/'+part.split(':')[0]+'.webp').size>0,id);
          }
          const figure=(plate?' data-plate="'+plateName(plate)+'"':'')+(tray?' data-tray="'+tray+'"':'')+(hint==null?'':' data-hint="'+hint+'"');
          const inventory=parts?'<small class="stepParts">'+escapeText(parts)+'</small>':'';
          html.push('<p><span class="step" data-step="'+(++count)+'" data-page="'+ref+'"'+figure+'>'+translations(text)+inventory+'</span></p>');
        }
        html.push('</div>');
      }
      html.push('</div>');
    }
  }
  for (const file of fs.readdirSync('guides/own/parts'))
    assert.ok(file.split('-')[0].replace('.webp','') in require('./lengths.json'),'Run lengths.py: '+file);
  // Optional steps come last: 1, 2 … choose their heading in `extra`.
  // Our own drawings: one picture, a parts tray and any close-ups for every step.
  const closeUps=(n,count=0)=>Array.from({length:Number(count)},(_,i)=>n+'-d'+(i ? i+1 : '')+'.webp');
  for (const [id,{credit,license,designer,boxed,extra,steps}] of Object.entries(own)) {
    const input='guides/own/'+id, output=art+'/own/'+id;
    let bytes=0;
    const files=['cover.webp',...steps.flatMap(({detail},i)=>[(i+1)+'.webp',...closeUps(i+1,detail)])];
    assert.deepEqual(fs.readdirSync(input).sort(),['model.json',...files].sort(),id);
    fs.mkdirSync(output,{recursive:true});
    for (const file of files) {
      bytes+=fs.statSync(input+'/'+file).size;
      fs.copyFileSync(input+'/'+file,output+'/'+file);
    }
    supplements[id]={pages:0,bytes,credit:Array.isArray(credit) ? credit : Array(4).fill(credit),license,designer,own:steps.map(({parts,detail})=>{
      for (const part of parts ? parts.split(' ') : []) {
        assert.match(part,/^[\da-z]+-\d+:[1-9]\d*$/,id);
        assert.ok(fs.statSync('guides/own/parts/'+part.split(':')[0]+'.webp').size>0);
      }
      // Some drawings have the parts box in the picture.
      return [boxed ? '' : parts,Number(detail||0)];
    })};
    html.push('<div id="guide-'+id+'" class="course" hidden><div class="chapter"><h2>'+translations(['Build','Bygg','Сборка','Bauen'])+'</h2>',
      ...steps.map(({text,optional},i)=>(optional && steps[i-1].optional!==optional ? '</div><div class="chapter"><h2>'+translations(extra[optional-1])+'</h2>' : '')+'<p><span class="step" data-step="'+(i+1)+'" data-page="0">'+translations(text)+'</span></p>'),'</div></div>');
  }
  fs.cpSync('guides/own/parts',art+'/own/parts',{recursive:true});
  fs.mkdirSync(dir,{recursive:true});
  fs.writeFileSync(dir+'_catalogue.qmd','```{=html}\n'+html.join('\n')+'\n```\n');
  fs.cpSync('guides/lessons/cad',art+'/cad',{recursive:true});
  return supplements;
};
