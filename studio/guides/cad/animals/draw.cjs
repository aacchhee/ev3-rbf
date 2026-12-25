// Measured details from Ahmad Sahar's photographs. See AUDIT.md before using.
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
process.env.EV3_CAD_SOURCE=path.resolve(__dirname,'../../../../build/animals-cad.json');
const {render,identity}=require('../renderer.cjs');
const out=path.resolve(__dirname,'../../lessons/cad-animals');
fs.mkdirSync(out,{recursive:true});
const right=[0,0,1,0,1,0,-1,0,0]; // Beam holes parallel to Y, length along X.
const up=[0,1,0,-1,0,0,0,0,1];  // Local pin +X to -Y.
const down=[0,-1,0,1,0,0,0,0,1];
const back=[-1,0,0,0,1,0,0,0,-1];
const beam=(part,x,y,z=0)=>[part,0,[x,y,z],right];
const pin=(x,y,z=0)=>[2780,0,[x,y,z],up];
const seen=new Set();
function plate(name,eye,parts,upVector){
  assert(!seen.has(name));
  seen.add(name);
  for(const [,,xyz,m=identity] of parts){
    assert(xyz.every(Number.isFinite));
    const [a,b,c,d,e,f,g,h,i]=m;
    assert.equal(a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g),1);
  }
  const file=path.join(out,name+'.png');
  render(parts,eye,1280,file,2,upVector);
  console.log(name,parts.length,fs.statSync(file).size);
}
// The loose outside beam is deliberately separated, as in original step 17.
plate('wytch3-p19',[-.12,.73,-1],[
  beam(32278,60,0),beam(32278,-60,20),beam(32278,60,94),
  [6558,1,[-80,20,0],down],[6558,1,[80,20,0],down],[6558,1,[200,20,0],down]
]);
// 9L steering link, ball centres eight hole pitches apart.
plate('wytch3-p39',[.17,.52,-1],[
  beam(32293,-80,0),...[-80,80].map(x=>[6628,0,[x,10,0],down])
]);
plate('wytch3-p76',[.38,-.91,-1],[
  [32184,4,[0,0,0],[0,1,0,0,0,1,1,0,0]],
  ...[-20,20].flatMap(x=>[[4519,71,[x,0,10],right],['32123a',14,[x,0,-15]]])
]);
// The eye of each connector faces the pin. Both free blue pin ends face right.
plate('east3r-bunny-p38',[.24,-.8,-1],[1,-1].flatMap(s=>{
  const z=44*s;
  return [
    [32005,0,[0,0,z],[0,0,1,0,s,0,-s,0,0]],
    [6628,0,[0,s*10,z],s>0?down:up],
    [32013,4,[0,s*20,z],[0,0,-1,1,0,0,0,-1,0]],
    [43093,1,[30,s*20,z],back]
  ];
}));
// Neck rails before mounting. Tan 3L axle with hollow stud, 2L black pin.
for(const [n,s,hole] of [[51,1,5],[61,-1,4]]) {
  plate('east3r-bunny-p'+n,[.16*s,-1.35,-1],[
    beam(41239,0,0),[6587,19,[120*s,0,0],up],pin((120-20*(hole-1))*s,-10)
  ],[0,0,1]);
}
// Show the crossbar and the two separate rails before fitting them.
plate('east3r-bunny-p121',[.16,.82,-1],[
  beam(32278,0,0),pin(0,10),
  ...[-140,140].map(x=>[43093,1,[x,10,0],down]),
  ...[88,166].flatMap(y=>[
    beam(32278,0,y),pin(-140,y-10),pin(100,y-10),
    pin(20,y+10),pin(120,y+10),pin(140,y+10)
  ])
]);
plate('roost3r-p34',[.8,-1,.95],[
  beam(32524,0,0),
  ...[-1,1].flatMap(s=>[
    [42003,4,[60*s,20,20],[0,0,1,1,0,0,0,1,0]],
    [43093,1,[60*s,10,0],down],
    [2780,0,[50*s,20,20]]
  ])
]);
// Two opposite 2x4 brackets. Keep red axles at the long tips.
plate('roost3r-p60',[.24,-1,-1],[-1,1].flatMap(s=>[
  [32140,0,[90*s,0,0],[0,0,-s,0,s,0,1,0,0]],
  [32062,4,[90*s,-10,0],up],pin(30*s,-10,20)
]));
// Second leg. The slot points inwards and the 5L beam sits on the 3L.
plate('roost3r-p85',[.63,-2.5,.75],[
  [32009,0,[0,0,0]],beam(32523,60,-20),beam(32316,80,-40),
  ...[40,60].map(x=>[6558,1,[x,-20,0],up])
]);
// The blue axle ends face the two black supports on either side of the beak.
plate('roost3r-p112',[.46,-.62,-1],[-1,1].flatMap(s=>[
  [42610,71,[40*s,0,0],right],[43093,1,[30*s,0,0],s>0?back:identity]
]));
