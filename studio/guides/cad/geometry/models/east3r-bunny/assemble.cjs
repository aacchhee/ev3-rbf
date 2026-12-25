// node assemble.cjs  —  rebuild the reference pose, with measurements in studs.
// The linked photographs, inferred joints and limitations are listed in AUDIT.md.
'use strict';
const fs = require('node:fs'), path = require('node:path');
const X = [1,0,0], Y = [0,1,0], Z = [0,0,1], O = [0,0,0];
const mul = (v,t) => v.map(x=>x*t), neg = v=>mul(v,-1);
const add = (v,w)=>v.map((x,i)=>x+w[i]);
const cross = ([a,b,c],[x,y,z])=>[b*z-c*y,c*x-a*z,a*y-b*x];
const unit = v=>mul(v,1/Math.hypot(...v));
const rot = (m,v)=>m.map(row=>row.reduce((s,a,i)=>s+a*v[i],0));
const transpose = m=>m[0].map((_,i)=>m.map(row=>row[i]));
const basis = (x,y,z=cross(x,y))=>transpose([x,y,z]);
const frame = (y,z)=>basis(cross(y,z),y,z);
const turn = deg=>[Math.cos(Math.PI*deg/180), Math.sin(Math.PI*deg/180),0];
const rz = deg=>basis(turn(deg),turn(deg+90));
const eye = basis(X,Y);
const mm = (a,b)=>transpose(transpose(b).map(v=>rot(a,v)));
const out = ['0 East3r Bunny - reference pose from photographs',
  '0 Name: model.ldr','0 Author: EV3 RBF contributors',
  '0 // Adapted from East3r Bunny by Ahmad Sahar (Tomafuwi Productions), EV3Lessons.',
  '0 // CC BY-NC-SA 4.0 https://creativecommons.org/licenses/by-nc-sa/4.0/',
  '0 // https://ev3lessons.com/RobotDesigns/instructions/EAST3RBUNNY.pdf',
  '0 // See AUDIT.md before using as an assembly reference.'];
let R = rz(-34), offset = O;
function group(label,origin,m,fn) {
  out.push('0 // '+label);
  const a = offset,b = R;
  offset = add(a,rot(b,origin)); R = mm(b,m);
  fn(); offset = a; R = b;
}
function part(id,col,v,m=eye) {
  const W = mm(R,m), [i,j,k] = transpose(W);
  if (Math.hypot(...add(cross(i,j),neg(k)))>1e-6 ||
      [i,j,k].some(x=>Math.abs(Math.hypot(...x)-1)>1e-6)) throw Error(id);
  const pose = [...mul(add(offset,rot(R,v)),20), ...W.flat()].map(x=>+x.toFixed(7));
  out.push([1,col,...pose,id+'.dat'].join(' '));
}
const beam = (id,c,pos,length,axis)=>part(id,c,pos,frame(axis,length));
const axle = (id,c,pos,axis)=>part(id,c,pos,basis(axis,Math.abs(axis[1])<1e-8 ? Y : Z));
const black = (v,a=Z)=>axle(2780,0,v,a);
const blue = (v,a=Z)=>axle(6558,1,v,a);
const sides = fn=>[-1,1].forEach(s=>fn(s,mul(Z,s)));

group('47-77  Drive and longitudinal rails',O,eye,()=>{
  sides((s,z)=>{
    part(95658,15,[0,0,4*s],basis(neg(Z),neg(Y)));
    beam(41239,0,[13,0,4*s],X,Z);
    beam(32525,4,[4,0,6*s],X,Z);
    axle(32209,72,[0,0,4.85*s],z);
    part(42003,4,[7,0,7*s],basis(Y,X));
    blue([7,0,6*s],neg(z));
    black([8,0,6.5*s]); black([9,0,5.5*s]);
    axle(6587,19,[19,0,3*s],z);
    blue([17,0,3*s],z);
    black([s>0?16:15,0,3.5*s]);
    for (const x of [7,9]) axle(32054,4,[x,0,2*s],z);
  });
  axle(4519,71,[9,0,0],Z);
  part(6536,4,[7,0,0],basis(Z,X));
  axle(32062,4,[7,0,-.5],Z);
});

group('39-46 and 64-76  Neck',O,eye,()=>{
  part(99455,15,[20.5,2,0],basis(neg(Z),neg(Y)));
  sides((s,z)=>{
    part(32140,0,[19,0,3*s],basis(X,neg(Z)));
    part(32526,0,[16,3,4*s],frame(Z,X));
    part(32140,0,[16,4,3*s],basis(neg(X),neg(Z)));
    part(6536,4,[18,0,2*s],basis(Z,neg(X)));
    blue([20,3,2*s],neg(z));
    black([19,3,3.5*s]);
    black([16,3,3.5*s]);
    axle(43093,1,[16,4,3.5*s],neg(z));
  });
});

group('78-89  Shoulder yoke',O,eye,()=>{
  part(64179,71,[14,6,0]);
  sides((s,z)=>{
    part(63869,71,[10,6,4*s],basis(Z,neg(Y)));
    axle(32062,4,[10,6,3.5*s],z);
    black([10,5.5,3*s],Y);
    part(32009,0,[18,6,4*s],frame(neg(Z),X));
    for(const x of [13,15]) black([x,6,3.5*s]);
    axle(3673,71,[14,6,2.5*s],z);
    axle(3673,71,[14,6,4.5*s],z);
  });
});

group('113-123  Controller saddle',O,eye,()=>{
  beam(32278,0,[6,-1,0],Z,Y);
  black([6,-.5,0],Y);
  sides((s,z)=>{
    axle(43093,1,[6,-.5,7*s],Y);
    beam(32278,0,[4,-2,2*s],X,Y);
    for (const x of [-3,9]) black([x,-2.5,2*s],Y);
    for (const x of [5,10,11]) black([x,-1.5,2*s],Y);
    part(42003,4,[10,-1,3*s],basis(Z,X));
    part(60483,0,[9,-1,4*s],frame(z,X));
    axle(32062,4,[9,-1,3.5*s],z);
    black([10,-1,4.5*s],z);
  });
  part(95646,15,[3,-7,0],basis(neg(Z),Y));
});

// The photographs show a bent rear linkage surrounding each motor.
sides((s,z)=>{
  group('90-100  Hind linkage '+s,[0,0,0],eye,()=>{
    const high = [6,0,0], toe = [2,8,0];
    // Solve the two fixed-length rods between the outer joints.
    const D = unit(add(toe,neg(high))), chord = Math.sqrt(80);
    const arm = Math.hypot(7.2,1.6);
    const run = (arm**2+80-36)/(2*chord);
    const low = add(high,add(mul(D,run),mul(cross(Z,D),Math.sqrt(arm**2-run**2))));
    const outer = add(low,neg(high));
    const along = unit(add(mul(outer,7.2),mul(cross(Z,outer),1.6)));
    part(32009,0,[2,0,7*s],frame(Z,neg(Y)));
    part(32271,0,add(high,mul(z,8)),frame(neg(Z),along));
    blue(add(low,mul(z,7)),z);
    axle(32062,4,[6,0,7.5*s],z);
    beam(32524,0,add(mul(add(low,toe),.5),mul(z,6)),unit(add(toe,neg(low))),Z);
    axle(6587,19,[2,8,6*s],z);
    const foot = turn(34), heel = add(toe,neg(mul(foot,2)));
    const inner = unit(add(mul(heel,7.2),mul(cross(Z,heel),1.6)));
    part(32271,0,add(mul(inner,7.2),add(mul(cross(Z,inner),-1.6),mul(z,2))),frame(neg(Z),neg(inner)));
    group('Hind paw',add(heel,mul(z,4)),rz(34),()=>{
      for(const d of [-1,0]) beam(40490,0,[4,0,d*s],X,Z);
      for(const d of [-2,1]) part(48989,71,[1,0,d*s],basis(Y,X));
      axle(32073,71,[7,0,-.5*s],Z);
      for(const d of [-1,1]) {
        part(98347,15,[7,0,1.25*d-.5*s],basis(Z,Y));
        part(3713,4,[7,0,2*d-.5*s]);
      }
      black([5,0,-.5*s]); black([6,0,-.5*s]);
    });
  });
  group('101-112  Forepaw '+s,[14,6,s*5],rz(81),()=>{
    for(const d of [1,-2]) beam(40490,0,[4,0,d*s],X,Z);
    part(32271,0,[1,0,0],frame(Z,X));
    beam(32316,0,[6,0,-s],X,Z);
    axle(4519,71,[8.2,1.6,0],Z);
    blue([4,0,0],z);
    for(const x of [5,7]) {
      black([x,0,-1.5*s]); black([x,0,.5*s]);
    }
    for(const d of [-1,1]) part(41669,15,[8.2,1.6,d*s],frame(Z,turn(172)));
  });
});

group('2-6  Medium motor and bevel drive',O,eye,()=>{
  part(87408,0,[20.5,2,0],basis(Y,neg(X)));
  part(6589,19,[22,2,0],frame(Y,X));
  axle(4519,71,[20.5,2,0],X);
  part("32198b",19,[23,2,.05]);
  axle(60485,71,[23,2,0],Z);
});

group('5-27  Frame, muzzle and crown',[23,2,0],rz(34),()=>{
  part(64178,71,O,mm(rz(-66),basis(neg(Z),X)));
  beam(32524,0,[1,1,0],Z,Y);
  sides((s,z)=>{
    part(32526,0,[-1,-3,2*s],basis(z,mul(X,s)));
    for (const y of [-3,1]) blue([-1,y,2*s],neg(X));
    part(6536,4,[0,0,4*s],basis(z,Y));
    // Two layers per side. Through pins at holes one and six land on the two bridges.
    for (const d of [-1,0]) part(32271,0,[0,d,2*s],frame(mul(Y,s),X));
    for (const x of [1,6]) blue([x,0,2*s],Y);
    const f = turn(-12);
    part(s>0?64391:64683,15,[.5,1.25,4*s],frame(turn(78),f));
    part(32009,0,[-2,-5,2*s],frame(neg(Z),turn(194)));
    part(60484,0,[-1,-3,3*s],frame(Z,neg(Y)));
    part(42610,71,[0,-2.75,4*s]);
    part(50951,0,[0,-2.75,4*s]);
    black([0,-3,3.5*s],z);
    beam(32523,0,[3,-3.8,3*s],X,Z);
    beam(32523,0,[1,-4.3,s],X,Z);
    for (const x of [2,4]) blue([x,-3.8,2*s],z);
    part(s>0?61071:61070,15,[4,-3.9,s],frame(turn(104),turn(194)));
    beam(32316,0,[-2,-3,3*s],Y,Z);
    axle(6628,0,[-2,-4,1.5*s],z);
  });
  part(32009,0,[-2,-5,0],frame(neg(Z),turn(194)));
  // The two red cross blocks each have a local X axle bore.
  part(42003,4,[6,1,1],basis(X,Z));
  part(6536,4,[6,1,-1],basis(X,neg(Z)));
  part(60483,0,[5,1,-1],frame(X,Z));
  axle(32062,4,[5.5,1,-1],X);
  axle(87083,72,[6.5,1,0],X);
  part(57585,71,[7.85,1,0],frame(X,Y));

  sides((s,z)=>{
    const direction = unit([-.62,-.8,.23*s]);
    const normal = unit(cross(Z,direction));
    const transverse = cross(direction,normal);
    // A 32005 has five stud pitches between ball centres.
    const start = [-2,-4,s], ear = basis(normal,transverse,direction);
    const top = rot(ear,[1,-3*s,3]);
    const line = unit(add(add([-3.5,-5.7,3.8*s],top),neg(start)));
    const end = add(start,mul(line,5));
    const bridge = add(end,neg(top));
    group('28-38  Ear '+s,bridge,basis(normal,transverse,direction),()=>{
      part(48989,71,O,basis(X,Z));
      beam(32525,4,[0,0,7],Z,Y);
      for (const d of [-1,1]) {
        part(d<0?64681:64393,15,[0,d,2],basis(mul(X,-d),mul(Y,-d)));
        part(d<0?87086:87080,15,[0,d,1],basis(mul(X,d),mul(Y,-d)));
        axle(32054,4,[-1,d,1.5],neg(Z));
        black([-1,d,-2],Y);
      }
      for (const q of [4,6]) blue([0,0,q],Y);
      part(6536,4,[1,0,-1],basis(X,mul(Y,-s)));
      axle(43093,1,[.5,0,-1],X);
      part(32013,4,[0,-3*s,3],frame(X,mul(Y,-s)));
      axle(6628,0,[.5,-3*s,3],neg(X));
      axle(43093,1,[0,-1.5*s,3],mul(Y,-s));
    });
    const y = unit(cross(X,line));
    part(32005,0,start,frame(y,line));
  });
});
if(new Set(out.filter(x=>x.startsWith('1 '))).size!==out.filter(x=>x.startsWith('1 ')).length)
  throw Error('Duplicate placement');
fs.writeFileSync(path.join(__dirname,'model.ldr'),out.join('\n')+'\n');
console.log(out.filter(x=>x.startsWith('1 ')).length+' references');
