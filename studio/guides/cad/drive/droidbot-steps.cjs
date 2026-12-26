// Photograph-based component selection. See lessons/cad-drive/DROIDBOT-STEPS.md.
const path = require('node:path');
const assert = require('node:assert/strict');
if (!process.argv.includes('--droid')) throw Error('Run droidbot-steps.cjs --droid');
const {place,check} = require('./render.cjs');
const attachCaster = require('./droidbot-caster.cjs');
const {render,add,diff,rot,mul} = require('../renderer.cjs');
const build = path.resolve(__dirname, '../../../../build');
const out = path.resolve(__dirname, '../../lessons/cad-drive');
const models = require(path.join(build, 'droid-models.json'));
const pieces = models['droidbot-2'].map(place);
check('droidbot-2',pieces);
for (const [index,piece] of pieces.entries()) assert.equal(piece[4],index);

function move([part,colour,centre,basis,ref],offset) {
  return [part,colour,add(centre,offset),basis,ref];
}
function openBracket([part,colour,centre,basis,ref]){
  // 6536 rotates about its round hole, one stud from the cross hole. Leave
  // the long pin in place. The open cross hole is above it in photos 124–125.
  const side = ref===124 ? -1 : 1;
  const hinge = add(centre,rot(basis,[0,20,0]));
  const pin = pieces[ref===124 ? 125 : 203];
  assert.ok(Math.hypot(...diff(hinge,add(pin[2],[20,0,0])))<.05);
  const open = mul([1,0,0,0,0,-side,0,side,0],basis);
  const raised = diff(hinge,rot(open,[0,20,0]));
  assert.deepEqual(raised.map(Math.round),[190,-130,side<0 ? -260 : 60]);
  return [part,colour,raised,open,ref];
}
function parts(page,indices){
  let result=indices.map(i=>pieces[i]);
  if(indices.includes(36)){
    // In the photographs a second touch sensor stands in for the gyro on the same
    // pin centres. The two touch sensors face forward. Their plungers point +X.
    const delta=[0,0,120];
    assert.deepEqual(move(pieces[141],delta)[2].map(Math.round),pieces[36][2].map(Math.round));
    result=result.filter(p=>p[4]!==36);
    result.push(move(pieces[141],delta),move(pieces[142],delta));
    if(page===6){
      const left=[141,142,143];
      // Separate the outer sensors to expose all four long pins on the frame.
      result=result.map(p=>{
        const id=p[4], z=p[2][2];
        if (left.includes(id)||id===37)
          return move(p,[0,0,z < -100 ? -62 : 62]);
        return p;
      });
    }
  }
  if(indices.includes(216)) result=attachCaster(result);
  if(page===124){
    result = result.map(p=>{
      if([124,204].includes(p[4])) return openBracket(p);
      if([128,199].includes(p[4])) return move(p,[0,-20,0]);
      return p;
    });
  }
  return result;
}

// Reference groups were identified from the photos, then placed in the final
// LXF coordinates. Each page deliberately isolates the current subassembly.
const motors = [5,6,79,80,84,85,138,139,140];
const sensorFrame = [31,32,33,34,35,36,37,38,141,142,143,144];
const cradle = [...motors, ...sensorFrame, 39,40,81,82,145,169];
const redTabs = [41,43,44,68,70,83];
const rearBar = [74,75,76,77,78,146,147,150,151,152,153];
const retainer = [73,148,149];
const brace = [41,42,43,44,45,155,156,168];
const crosspiece = [50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,163,164,165,166,167];
const ultrasonic = [20,21,22,25,26,27,28,29,30,170,177,188];
const wheels = [0,1,2,3,4,7,113,132,133,134,135,136];
const rear = [9,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,114,131,137,206,207,208,212,213,214,215,216];
const front = [8,10,11,12,13,14,15,112,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,181,184,185,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,209,210,211];
const views = [
  [3,motors,[.83,1,-.68],[0,1,0]],
  [6,sensorFrame,[.8,1,-.58],[0,1,0]],
  [13,cradle,[.3,-.4,1]],
  [22,[...cradle,...redTabs,...rearBar],[-.70,-1.31,-.70]],
  [27,[...rearBar,...retainer],[-.84,-.81,.49]],
  [44,brace,[.37,-.58,1],[-1,-.75,0]],
  [56,crosspiece,[-1,-.64,-.44],[0,-1,-.29]],
  [75,ultrasonic,[.45,-.56,1]],
  [90,wheels,[.55,.55,1],[0,1,0]],
  [108,rear,[-.65,1,.74],[0,1,0]],
  [124,front,[.5,-.85,.79]],
  [132,[0,1,2,3,4,7,8,9],[-.39,-.22,.99]]
];
const counts = {3:9,6:13,13:28,22:45,27:14,44:8,56:21,75:12,90:12,108:39,124:47,132:8};
for (const [page,indices,eye,up] of views) {
  assert.equal(new Set(indices).size,indices.length);
  const selection=parts(page,indices);
  assert.equal(selection.length,counts[page]);
  if (indices.includes(36)) {
    assert.equal(selection.filter(p=>p[0]==='99385c01').length,2);
    assert.equal(selection.filter(p=>p[0]==='99386').length,2);
    assert.ok(!selection.some(p=>p[0]==='99380'));
  }
  if (page===13 || page===22) {
    // Two seven-hole rails, counting from the front. Long pins span three layers.
    for (const [side,refs] of [[1,[37,169,40]],[-1,[143,145,81]]]) {
      const centres = refs.map(id=>selection.find(p=>p[4]===id)[2].map(Math.round));
      assert.deepEqual(centres,[[70,-130,-100+70*side],[10,-130,-100+60*side],[-10,-130,-100+70*side]]);
    }
  }
  if (page===22 || page===44) {
    for (const id of page===22 ? [43,70] : [43]) {
      const pin=selection.find(p=>p[4]===id);
      assert.deepEqual(pin[2].map(Math.round),[-30,-150,id===43 ? -10 : -190]);
      assert.equal(pin[0],'43093');
    }
  }
  assert.equal(new Set(selection.map(p=>JSON.stringify([p[0],p[2]]))).size,selection.length);
  const file=path.join(out,'droidbot-2-p'+page+'.png');
  render(selection,eye,1440,file,2,up);
  console.log('DroidBot 2 page',page,selection.length,'parts');
}
