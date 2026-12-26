// Generate colour-specific part trays for the two ordered assembly guides.
// Reuse existing colour matches. A motor housing and hub are one item.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const build=path.resolve(__dirname,'../../../build');
const {render}=require('./renderer.cjs');
const {byPart,base}=require('./shapes.cjs');
const meshes=require(path.join(build,'cad.json'));
for(const id of ['drive','sumo']){
  for(const [key,value] of Object.entries(require(path.join(build,id+'-cad.json'))))
    if(!meshes[key]) meshes[key]=value;
}
const extra=path.resolve(__dirname,'../lessons/cad-parts');
fs.mkdirSync(extra,{recursive:true});
const catalogue=Object.fromEntries(Object.entries(byPart).map(([name,c])=>[base(name)+'_'+c,name]));
const torque=require(path.join(build,'drive-models.json'))['triple-torque'];
const flipper=require(path.join(build,'sumo-robots.json'))['flipper-sumo'];
const robots={'triple-torque':Object.fromEntries(torque.map(([r,p,c])=>[r,[p,c]])), 'flipper-sumo':flipper.rows};
const orders=require('./order.json'),result={};
for(const [id,steps] of Object.entries(orders)){
  const byNumber=result[id]={};
  for(const [n,,refs] of steps){
    if(steps.some(([k])=>k===n+'.1'))continue; // attach the assembled module
    const rows=refs.map(ref=>robots[id][ref]);
    const tray={};
    for(let [part,colour] of rows){
      if(['99617c01','99543'].includes(part))continue;
      if(['99550c01','99535c01'].includes(part)){
        const large=part==='99550c01';
        assert.ok(rows.some(([name])=>name===(large?'99617c01':'99543')));
        part=large?'95658':'95648';
      }
      const key=part+'_'+colour;
      if(!catalogue[key]){
        const eye=['32525','41239','32524','32271'].includes(part)?[1,-1.6,.58]:[.72,-.61,1];
        render([[part,colour]],eye,640-1e-8,path.join(extra,key+'.png'));
        catalogue[key]=key;
      }
      const file=catalogue[key];
      tray[file]=(tray[file]||0)+1;
    }
    byNumber[n]=Object.entries(tray).map(([file,qty])=>file+':'+qty).join(' ');
  }
}
fs.writeFileSync(path.join(__dirname,'trays.json'),JSON.stringify(result,null,2)+'\n');
