// Run with Node from any directory. No downloads or robot access.
const fs=require('node:fs'), path=require('node:path'), assert=require('node:assert/strict');
const plan=require('./plates.json'), parts=require('./step-parts.json'), checks=require('./checks.json');
const root=path.resolve(__dirname,'../lessons');
const out=['# Drawing audit','',
  '## 1. Read the originals first','',
  'Start with Sanjay and Arvind Seshan’s descriptions and model pictures. Read the PDF pages and write down the new pieces, their side, hole positions, orientation and the parts still visible from earlier steps. Do this before reading the proposed checks below. Use the LXF to confirm hidden connections. The complete model has no assembly order. Record disagreements with the manual separately.',''];
const remote='https://ev3lessons.com/RobotDesigns/';
const link=(text,url)=>'['+text+']('+url+')';
const expected=new Set();
for(const [id,anchor] of [['enterprise',4],['discovery',7]]){
  const pdf=require('../catalogue.json').find(i=>i.id===id).url;
  out.push('**'+id.toUpperCase()+'** · '+[
    link('Original description','https://ev3lessons.com/en/RobotDesigns.html#panel'+anchor),
    link('Original picture',remote+'images/'+id+'.png'),link('Full manual',pdf),
    link('Original 3D model',remote+'instructions/'+id+'.lxf')].join(' · '),'',
    'Original page images · '+Array.from({length:8},(_,i)=>link(i+1,id+'/page-'+(i+1)+(i<2?'.webp':'.png'))).join(' · '),'');
}
out.push('For the other models start with the original links at the top of each inventory.','',
  '- [TRACK3R and Wytch3 chassis, TRACK3R side panels and spinner](cad-tracked/AUDIT.md)',
  '- [Catalogue covers, full model views and photo windows](COVERS.md)',
  '- [Triple Torque and Flipper step drawings and part trays](cad-steps/AUDIT.md)',
  '- [DroidBot 2.0 photo sequence](cad-drive/DROIDBOT-STEPS.md)',
  '- [Driving Bas3 and NXT Rov3r details](cad-bases/AUDIT.md)',
  '- [Wytch3, Roost3r and East3r Bunny details](cad-animals/AUDIT.md)',
  '- [Endeavour, Compact Bot, Triple Torque and DroidBot 2](cad-drive/AUDIT.md)',
  '- [NXT Camp Bot, NXTBot and Cyberbot](cad-nxt/README.md)',
  '- [Four-wheel and Flipper Sumo](../cad/sumo/README.md)','',
  '- [Wytch3 original description](https://ev3lessons.com/en/RobotDesigns.html#panel21) · [PDF](https://ev3lessons.com/RobotDesigns/instructions/wytch3.pdf#page=80) · [loose pieces](ev3lessons/wytch3/79.webp) · [joint](ev3lessons/wytch3/80.webp) · [mounted](ev3lessons/wytch3/81.webp)','',
  '## 2. Compare each picture','',
  'For [Wytch3 page 80](cad-drive/wytch3-80.png) compare the two matching red 32184 connectors and blue 43093 axle pins with the three photographs. Each cross axle goes into an end hole. Both round pin ends stay exposed. This is a manual reconstruction from the photos, with no LXF. After preparing the pilot geometry, run `node studio/guides/cad/wytch3.cjs`.','',
  'See [per-picture screening](ev3lessons/quality.csv), [photographic source measurements](ev3lessons/photos-base.md) and [obscured connections](ev3lessons/photos-animals.md). The [alternate views](../related.json) link to nearby originals without inferring hidden joints.','',
  'These instructions and checks are our interpretation. The source drawings have no equivalent prose for every step. Each assembly retains all earlier pieces. Reference numbers in backticks are LXF Part refIDs, not part numbers. Each detail uses only the listed references. Compare front and back views before calling a part missing.','',
  'The printed parts, assemblies and insets are too small for a high-density tablet. Dimensions below give approximate original pixel bounds for each view. New parts have a 640 px long edge, assemblies 1440 px and insets 900 px except for the final underside view. Each part link displays one piece. Counts are separate text.','',
  'Rebuild using the [rendering instructions](../cad/README.md), [camera and step table](../cad/plates.json) and [parts inventory](../cad/step-parts.json). Use [the other guide sources](ev3lessons/CREDITS.md) for catalogue pages that have no CAD substitution.','');
function image(file,label){
  expected.add(file+'.png');
  return link(label,'cad/'+file+'.png');
}
for(const id of Object.keys(parts)){
  const pdf=require('../catalogue.json').find(i=>i.id===id).url;
  const text=fs.readFileSync(path.join(root,'_'+id+'.qmd'),'utf8').split('\n');
  const rows=text.filter(line=>line.includes('data-step='));
  const words=text.filter(line=>line.startsWith('[['));
  const {ids,eyes,details,special={}}=plan[id];
  assert.equal(rows.length,ids.length);
  assert.equal(rows.length,checks[id].length);
  for(const [i,row] of rows.entries()){
    const n=i+1, key=id+'-'+n, page=row.match(/data-page="(\d+)"/)[1];
    const dims=[...row.matchAll(/data-(parts|build|detail)="([\d ]+)"/g)].map(([,name,box])=>{
      const [x,y,r,b]=box.split(' ').map(Number);
      return name+' '+(r-x)*2+'×'+(b-y)*2;
    });
    const photo=parts[id][i].split(' ').filter(Boolean).map(s=>{
      const [part,count='1']=s.split(':');
      return count+' × '+image(part,part.replace(/[gwrd]$/,''));
    });
    out.push('### '+id+' '+n,'',
      link('Original page '+page,id+'/page-'+page+'.png')+' · '+link('PDF',pdf+'#page='+page)+' · '+
      link('Four languages','_'+id+'.qmd#L'+(text.indexOf(words[i])+1))+' · '+dims.join(', '),'',
      words[i].split(']')[0].slice(2)+' **Check** — '+checks[id][i],'',
      (photo.join(', ')||'No new parts')+' · '+image(key,'Assembly')+' · camera `'+eyes.split(' ')[i]+'` · added `'+(ids[i]||'none')+'`','');
    if(details[n]){
      const [view,...groups]=details[n];
      for (const [k,g] of (groups.length?groups:[ids[i]]).entries()) {
        out.push('- '+image(key+'-d'+(k+1),'Detail '+(k+1))+' · camera `'+(special[n+'-'+(k+1)]||view)+'` · `'+g+'`');
      }
      out.push('');
    }
  }
}
assert.deepEqual([...expected].sort(),fs.readdirSync(path.join(root,'cad')).filter(f=>f.endsWith('.png')).sort());
const target=path.join(root,'DRAWING-AUDIT.md'),body=out.join('\n').trimEnd()+'\n';
if(process.argv.includes('--check')) assert.equal(fs.readFileSync(target,'utf8').replaceAll('\r\n','\n'),body);
else fs.writeFileSync(target,body);
console.log(expected.size+' CAD drawings matched to their source steps');
require('./sequence-audit.cjs');
