const assert = require('node:assert/strict');
const fs = require('node:fs');
const yaml = require('yaml');

function translations(values) {
  assert.ok(Array.isArray(values) && values.length===4);
  return ['en','nb','ru','de'].map((lang,i)=>{
    const text=values[i];
    assert.ok(typeof text==='string' && text.trim());
    return '<span lang="'+lang+'">'+text.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;')+'</span>';
  }).join('');
}

// Quarto includes the same translated chapters in the native and browser readers.
// Image paths stay out of the HTML until a student opens a particular drawing.
module.exports=function catalogue(get,urls,dir,dist) {
  const html=[], supplements={}, art=dist+'/illustrations';
  for (const file of ['kits','partners','ev3lessons']) {
    const lessons=yaml.parse(get('lessons/'+file+'.yml'));
    for (const [id,lesson] of Object.entries(lessons)) {
      assert.ok(Object.hasOwn(urls,id) && !supplements[id] && /^[\w-]+(\/[\w-]+)?$/.test(id),id);
      const {pages=0,credit,license,chapters}=lesson;
      assert.ok(Number.isInteger(pages) && pages>=0 && pages<=2000 && chapters.length,id);
      translations(credit);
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
      html.push('<div id="guide-'+id+'" class="course" hidden>');
      let count=0;
      for (const {title,steps} of chapters) {
        assert.ok(steps.length,id);
        html.push('<div class="chapter"><h2>'+translations(title)+'</h2>');
        for (const {page,text} of steps) {
          if (page!=null) assert.ok(Number.isInteger(page) && page>0 && (!pages||page<=pages),id);
          const ref=page || (pages===1?1:0);
          html.push('<p><span class="step" data-step="'+(++count)+'" data-page="'+ref+'">'+translations(text)+'</span></p>');
        }
        html.push('</div>');
      }
      html.push('</div>');
    }
  }
  fs.mkdirSync(dir,{recursive:true});
  fs.writeFileSync(dir+'_catalogue.qmd','```{=html}\n'+html.join('\n')+'\n```\n');
  fs.cpSync('guides/lessons/cad',art+'/cad',{recursive:true});
  return supplements;
};
