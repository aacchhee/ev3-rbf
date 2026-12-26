// Render a cumulative build and separately assembled modules from the recorded LXF order.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const [id,filter='.*']=process.argv.slice(2);
const stages=require('./order.json')[id];
const build=path.resolve(__dirname,'../../../build');
const out=path.resolve(__dirname,'../lessons/cad-steps');
fs.mkdirSync(out,{recursive:true});
let byRef;
if(id==='flipper-sumo'){
  const {pose}=require('./sumo/draw.cjs');
  const {rows,stages:original}=require(path.join(build,'sumo-robots.json'))[id];
  assert.deepEqual(stages.filter(r=>!r[0].includes('.')).map(r=>r[2]),original);
  byRef=rows.map(pose);
}else{
  const {place,check}=require('./drive/render.cjs');
  const pieces=require(path.join(build,'drive-models.json'))[id].map(place);
  check(id,pieces);
  byRef=Object.fromEntries(pieces.map(p=>[p[4],p]));
  const original=require(path.join(build,'drive-steps.json'));
  for(const [number,,refs] of stages) for(const ref of refs) assert.equal(original[ref],parseInt(number));
}
const {render}=require('./renderer.cjs');
const cameras=require('./cameras.json')[id];
const assembly=[], moduleParts=[];
for(const [n,eye,refs] of stages){
  const nested=n.includes('.');
  const parts=nested?moduleParts:assembly;
  if(!nested && moduleParts.length){
    assert.deepEqual(moduleParts,refs);
    moduleParts.length=0;
  }
  const previous=parts.length;
  parts.push(...refs);
  assert.equal(new Set(parts).size,parts.length);
  if(!new RegExp(filter).test(n))continue;
  const file=path.join(out,id+'-s'+n+'.png');
  const counts=render(parts.map(r=>byRef[r]),cameras[n]||eye,1200-1e-8,file,2,[0,-1,0],previous);
  console.log(n,refs.join(','),counts.join(','),counts.some(x=>x<80)?'REVIEW':'');
}
assert.equal(assembly.length,id==='flipper-sumo'?121:132);
