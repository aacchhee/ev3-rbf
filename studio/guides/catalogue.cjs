const assert = require('node:assert/strict');
const fs = require('node:fs');
const yaml = require('yaml');
const escapeText = text=>text.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');

function translations(values) {
  assert.ok(Array.isArray(values) && values.length===4);
  return ['en','nb','ru','de'].map((lang,i)=>{
    const text=values[i];
    assert.ok(typeof text==='string' && text.trim());
    return '<span lang="'+lang+'">'+escapeText(text)+'</span>';
  }).join('');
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
  for (const file of ['kits','partners','ev3lessons']) {
    const lessons=yaml.parse(get('lessons/'+file+'.yml'));
    for (const [id,lesson] of Object.entries(lessons)) {
      if (excluded.has(id.split('/')[0])) continue;
      assert.ok(Object.hasOwn(urls,id) && !supplements[id] && /^[\w-]+(\/[\w-]+)?$/.test(id),id);
      const {pages=0,credit,license,chapters,sourceOnly,finishedPose}=lesson;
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
      if (finishedPose) supplements[id].finishedPose=true;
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
      for (const {title,steps} of expanded) {
        assert.ok(steps.length,id);
        html.push('<div class="chapter"><h2>'+translations(title)+'</h2>');
        for (const {page,text,plate,parts} of steps) {
          const sourcePage=page ?? lesson.pageForPlate?.[plate];
          if (sourcePage!=null) assert.ok(Number.isInteger(sourcePage) && sourcePage>0 && (!pages||sourcePage<=pages),id);
          const ref=sourcePage || (pages===1?1:0);
          const figure=plate?' data-plate="'+plateName(plate)+'"':'';
          const inventory=parts?'<small class="stepParts">'+escapeText(parts)+'</small>':'';
          html.push('<p><span class="step" data-step="'+(++count)+'" data-page="'+ref+'"'+figure+'>'+translations(text)+inventory+'</span></p>');
        }
        html.push('</div>');
      }
      html.push('</div>');
    }
  }
  // Our own models carry one drawing and one parts tray for every step.
  for (const [id,{credit,steps}] of Object.entries(own)) {
    const input='guides/own/'+id, output=art+'/own/'+id;
    let bytes=0;
    const files=['cover.webp',...steps.flatMap(({detail},i)=>[(i+1)+'.webp',...(detail?[(i+1)+'-d.webp']:[])])];
    assert.deepEqual(fs.readdirSync(input).sort(),['model.json',...files].sort(),id);
    fs.mkdirSync(output,{recursive:true});
    for (const file of files) {
      bytes+=fs.statSync(input+'/'+file).size;
      fs.copyFileSync(input+'/'+file,output+'/'+file);
    }
    supplements[id]={pages:0,bytes,credit:Array(4).fill(credit),own:steps.map(({parts,detail})=>{
      for (const part of parts.split(' ')) {
        assert.match(part,/^[\da-z]+-\d+:[1-9]\d*$/,id);
        assert.ok(fs.statSync('guides/own/parts/'+part.split(':')[0]+'.webp').size>0);
      }
      return [parts,Number(!!detail)];
    })};
    html.push('<div id="guide-'+id+'" class="course" hidden><div class="chapter"><h2>'+translations(['Build','Bygg','Сборка','Bauen'])+'</h2>',
      ...steps.map(({text},i)=>'<p><span class="step" data-step="'+(i+1)+'" data-page="0">'+translations(text)+'</span></p>'),'</div></div>');
  }
  fs.cpSync('guides/own/parts',art+'/own/parts',{recursive:true});
  fs.mkdirSync(dir,{recursive:true});
  fs.writeFileSync(dir+'_catalogue.qmd','```{=html}\n'+html.join('\n')+'\n```\n');
  fs.cpSync('guides/lessons/cad',art+'/cad',{recursive:true});
  return supplements;
};
