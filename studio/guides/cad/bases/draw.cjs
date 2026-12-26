// Read AUDIT.md and the original photographs first. Positions below are in LDraw units.
// Local +y points down. One stud is 20 units. Rotations are proper rotations only.
const fs=require('node:fs'), path=require('node:path'), assert=require('node:assert/strict');
const root=path.resolve(__dirname,'../../../..');
process.env.EV3_CAD_SOURCE=path.join(root,'build/bases-cad.json');
const {render,identity}=require('../renderer.cjs');
const out=path.resolve(__dirname,'../../lessons/cad-bases');
fs.mkdirSync(out,{recursive:true});
const white=15, light=71, dark=72, blue=1, red=4, black=0;
const X=identity, Y=[0,-1,0,1,0,0,0,0,1], up=[0,1,0,-1,0,0,0,0,1];
const Z=[0,0,-1,0,1,0,1,0,0], across=[0,0,1,0,1,0,-1,0,0];
const P=(id,col,x,y,z,mat=X)=>[String(id),col,[x,y,z],mat];
const both=fn=>[-1,1].flatMap(fn);
function detail(model,page,count,parts,eye) {
  assert.equal(parts.length,count);
  for(const [,,,matrix] of parts) {
    const [a,b,c,d,e,f,g,h,i]=matrix;
    assert.equal(a*(e*i-f*h)+b*(f*g-d*i)+c*(d*h-e*g),1);
  }
  const file=path.join(out,model+'-p'+page+'.png');
  render(parts,eye,1280,file);
  console.log(path.basename(file),count,fs.statSync(file).size);
}
const drive=(...args)=>detail('driving-bas3',...args);
const rover=(...args)=>detail('nxt-rov3r',...args);

// The 7 x 5 frame has round-pin seats on one edge and axle tips raised on the other.
drive(24,7,[P(64179,light,0,0,0),...both(s=>[
  P(2780,black,50,0,s*40), P(43093,blue,-40,-10,s*60,up),
  P(6536,red,-40,-20,s*60,[0,1,0,1,0,0,0,0,-1])
])],[-1,-1.28,-.83]);

// Two rear brackets. The black friction pins exit at right angles to the blue axle pins.
drive(55,8,both(s=>[
  P(32184,red,s*42,0,0,Y), P(2780,black,s*42,0,10,Z),
  ...both(t=>[P(43093,blue,s*42+20*t,-10,0,Y)])
]),[.47,-.73,1]);

// Split connector and single lug interlock on a 3L axle. Both pins go into the single-lug piece.
for(const s of [1,-1]) {
  const split=s===1?[0,0,1,1,0,0,0,1,0]:[0,0,-1,1,0,0,0,-1,0];
  drive(s===1?115:101,5,[P(41678,red,0,0,0,split),
    P(32291,red,0,0,0,s===1?up:Y), P(4519,light,0,-10,0,Y),
    ...both(t=>[P(2780,black,20*s,10*t,10,Z)])
  ],[.53*s,-.46,1]);
}

// Only the forward crossbar from the fork assembly. The #2 joiner's central hole stays open.
drive(124,3,[P(32034,red,0,0,0,across),...both(s=>[P(32073,light,s*60,0,0)])],[-.72,-.85,1]);

// White 7L beam across the two inward mounts. The light grey connectors run lengthwise.
const mount=[0,0,1,1,0,0,0,1,0];
rover(32,5,[P(32524,white,0,-20,-20,across),...both(s=>[
  P(42003,light,s*60,0,0,mount),P(43093,blue,s*60,-10,-20,Y)
])],[-.48,-1,-1]);

// Both fork axes are parallel. Only the closed assembly is shown, without the motor.
rover(40,4,[
  ...both(s=>[P(32009,light,s*80,0,0,[0,-1,0,-1,0,0,0,0,-1])]),
  P(60485,light,0,-80,0),P(60485,light,0,0,160)
],[.89,-.78,1]);

// The second crossbar is four hole intervals from the first. Eight pins join the layers.
// Six more stand proud, four at the motor edge and two at the free ends of the rails.
rover(53,20,[
  ...both(s=>[P(32525,white,100*s,0,0),P(32316,light,20*s,0,-60),
    P(2780,black,100*s,-10,100,Y),P(2780,black,80*s,-30,-100,Y),P(2780,black,40*s,-30,-100,Y)]),
  ...[-100,-20].flatMap(z=>[P(32525,white,0,-20,z,across),
    ...[-100,-20,20,100].map(x=>P(2780,black,x,-10,z,Y))])
],[.96,-1.271,1]);

// The two short mounting pieces sit two holes in from the ends of a 13L crossbar.
rover(71,7,[P(41239,white,0,0,0,across),...both(s=>[
  P(32184,black,60*s,20,0,Y),
  ...both(t=>[P(43093,blue,s*60+20*t,10,0,Y)])
])],[.36,-.74,1]);

// Exploded side cheeks for the ultrasonic sensor, with the two long pins inserted from one side.
const cheek=[0,0,1,-1,0,0,0,-1,0];
const towardRight=[-1,0,0,0,1,0,0,0,-1];
rover(89,6,[...both(s=>[
  P(42003,light,50*s,0,0,cheek),P(43093,blue,50*s,-10,20,Y)
]),P(6558,blue,30,0,0,towardRight),P(6558,blue,30,0,-20,towardRight)],[-.73,-.91,1]);

// The brackets have different pin directions. The right-angle bend is the fourth hole.
rover(96,3,[P(32140,dark,-30,0,0,[0,0,1,0,-1,0,1,0,0]),P(2780,black,30,-10,0,Y),P(2780,black,10,-10,0,Y)],[.28,-1.22,1]);
rover(102,3,[P(32140,dark,30,0,0,[0,0,-1,0,-1,0,-1,0,0]),P(2780,black,-30,10,0,Y),P(2780,black,-10,-10,0,Y)],[-.33,-.47,1]);
