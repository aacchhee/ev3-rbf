const {render}=require('./renderer.cjs'),{model}=require('./poses.cjs'),{base,byPart}=require('./shapes.cjs');
const cfg=require('./plates.json'),fs=require('node:fs'), inventory=require('./step-parts.json');
const [,,folder,size,filter='.*']=process.argv;
fs.mkdirSync(folder,{recursive:true});
for(const name of ['discovery','enterprise']){
const all=model(name), used=[];
function draw(rows,...args) {
  // Discovery has a 45 degree rotor orientation in its LXF (ref 36).
  // Keep the motor a single inventory item even when drawing its rotor separately.
  const faces=rows.flatMap(row=>{
    if (name!=='discovery'||row[4]!==37) return [row];
    const [,,pos,axis]=row;
    return [['99535c01',15,pos,axis],['99543',4,pos,[-.7071,.7071,0,-.7071,-.7071,0,0,0,1]]];
  });
  render(faces,...args);
}
const {ids,eyes}=cfg[name];
for(const [index,refs] of ids.entries()){
 const id=name+'-'+(index+1);
 const parts=refs?refs.split(' ').map(s=>all.find(row=>row[4]===Number(s))):[];
 const wanted=inventory[name][index].split(' ').filter(Boolean).flatMap(s=>{const [type,count=1]=s.split(':');return Array(+count).fill(base(type))});
 const types=parts.map(p=>p[0]);
 if(wanted.sort().join()!=types.sort().join())throw Error(id+': '+types+' <> '+wanted);
 used.push(...parts);
 if(new Set(used).size!==used.length)throw Error('repeated refs');
 if(!new RegExp(filter).test(id))continue;
 const [eye,up]=cfg.views[eyes.split(' ')[index]];
 draw(used,eye,+size,folder+'/'+id+'.png',size>400?2:1,up);
 const detail=cfg[name].details[index+1];
 if(detail){
   const [view,...groups]=detail;
   for(const [k,group] of (groups.length?groups:['added']).entries()){
     const [axis,vertical]=cfg.views[cfg[name].special?.[(index+1)+'-'+(k+1)]||view];
     const groupParts=group==='added'?parts:group==='all'?used:group.split(' ').map(s=>used.find(p=>p[4]===+s));
     draw(groupParts,axis,Math.min(size,group==='all'?1440:900),folder+'/'+id+'-d'+(k+1)+'.png',size>400?2:1,vertical);
   }
 }
}
if(used.length!==all.length)throw Error('incomplete');
}
