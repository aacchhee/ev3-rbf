const data=require('../../../build/modeldata.json'), {mul,rot,add,render,shape}=require('./renderer.cjs'),{byPart,base}=require('./shapes.cjs');
const F=[1,0,0,0,-1,0,0,0,-1];
function rotation(x,y,z,a){
 const c=Math.cos(a),s=Math.sin(a),t=1-c;
 return [c+x*x*t,x*y*t-z*s,x*z*t+y*s,x*y*t+z*s,c+y*y*t,y*z*t-x*s,x*z*t-y*s,y*z*t+x*s,c+z*z*t].map(n=>Math.round(n*1e4)/1e4);
}
const trans=m=>m.map((_,i)=>m[i%3*3+Math.floor(i/3)]);
const alias={74042:'95658',74043:'99455',74665:'95648',32123:'32123a'};
const alt={74042:'99550c01',74043:'99535c01',74665:'99385c01'};
function part(row){
 const [ref,id,col,bone,orientation]=row;
 const p=alias[id]||id;
 const c={26:0,21:4,23:1,24:14,1:15,194:71,199:72,315:80}[col.split(',')[0]];
 const t=data.t[alt[id]||p];
 if(!t)return null;
 const r=rotation(...t.slice(3)), m=trans(orientation);
 const a=mul(m,trans(r));
 const pos=add(bone,rot(a,t.slice(0,3).map(n=>-n*25)));
 return [p,byPart[p]===15&&p!=='32278'?15:c??byPart[p],rot(F,pos),mul(F,mul(a,F)),ref];
}
function model(name){return data[name].filter(row=>!['54725','59158','99386'].includes(row[1])).map(part)}
module.exports={model,F};
