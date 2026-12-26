const {render,shape}=require('./renderer.cjs');
const byColor={0:'2780 32523 32316 40490 32140 32526 56145 32009 44309 60484 32184 32014 32072 41897',1:'43093 6558',4:'32054 32034 32062 32013 42003 32523r 32140r',14:'32123a',15:'32526w 41669 32278 95646 95658 99455 95648 95650 95654 99380 95652',71:'64178 64179 32073 60485 55615 4519 40490g 41239 32525 56908 6590 32316g 44294 6536',72:'87083 92911 55013 42003d',80:'99948'};
const byPart=Object.fromEntries(Object.entries(byColor).flatMap(([k,list])=>list.split(' ').map(i=>[i,Number(k)])));
const base=i=>i.replace(/[gwrd]$/,'');
const camera={92911:[-1,-.83,-1],55615:[-1,-.83,-1],32009:[1,-1.6,.58]};
for(const id of '95648 95650 95652 95654 99455'.split(' ')) camera[id]=[.77,-.52,-1];
for(const id of '32140 32140r 32278 32316 32316g 32523 32523r 32525 32526 32526w 40490 40490g 41239 60484 64178 64179'.split(' ')) camera[id]=[1,-1.6,.58];
camera['32184']=[1,-.55,.88];
camera['95658']=[1,-.8,-.95];
if(require.main===module)for(const item of (process.argv.length>2?process.argv.slice(2):Object.keys(byPart))){
  render([[base(item),byPart[item]]],camera[item]||[.57,-.58,1],640-1e-8,'studio/guides/lessons/cad/'+item+'.png');
}
module.exports={base,byPart};
