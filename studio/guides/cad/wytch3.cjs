// Pages 79–81 show the loose pieces, two identical pairs, then their mounting.
// The cross axle goes into the end, leaving the round pin exposed.
const {render}=require('./renderer.cjs');
const beams=[0,1,0,-1,0,0,0,0,1];
const pins=[0,-1,0,1,0,0,0,0,1];
const pairs=[-40,40].flatMap(x=>[
  ['32184',4,[x,0,0],beams],
  ['43093',1,[x-20,-10,0],pins]
]);
render(pairs,[.15,-.33,-1],1280,'studio/guides/lessons/cad-drive/wytch3-80.png');
