// Draw every source component, including individual motor hubs and wire ends.
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const build = path.resolve(__dirname, '../../../../build');
const prefix = process.argv.includes('--droid') ? 'droid-' : 'drive-';
process.env.EV3_CAD_SOURCE = path.join(build, prefix + 'cad.json');
const {render, mul, rot, add, diff} = require('../renderer.cjs');
const models = require(path.join(build, prefix + 'models.json'));
const stages = prefix === 'drive-' ? require(path.join(build, 'drive-steps.json')) : null;
const out = path.resolve(__dirname, '../../lessons/cad-drive');
const views = {
  'droidbot-2': [.69, -.55, .55],
  'endeavour': [1, -.87, .85],
  'compact-bot': [.53, -.51, 1],
  'triple-torque': [.73, -.43, 1]
};
// Numbers in the model file, including every nested subassembly.
const torqueViews = {
  5: [.71, -.55, -1],
  11: [.26, -.24, 1],
  18: [.41, -.52, 1],
  19: [1, -.86, .46],
  28: [.68, -1.07, 1]
};

const axes = [1,0,0, 0,-1,0, 0,0,-1];
const transpose = m => m.map((_, i) => m[(i % 3) * 3 + Math.floor(i / 3)]);
function inverseRotation(x, y, z, angle) {
  const c = Math.cos(-angle), s = Math.sin(-angle), t = 1-c;
  return [c+x*x*t, x*y*t-z*s, x*z*t+y*s,
          x*y*t+z*s, c+y*y*t, y*z*t-x*s,
          x*z*t-y*s, y*z*t+x*s, c+z*z*t];
}

function place([ref, mesh, colour, position, rotation, transform]) {
  // LXF stores the matrix in column order and 1 stud = 0.8 LDD = 20 LDU.
  const orientation = mul(transpose(rotation), inverseRotation(...transform.slice(3)));
  const origin = add(position, rot(orientation, transform.slice(0, 3).map(v => -25*v)));
  let matrix = mul(axes, mul(orientation, axes));
  if (mesh === '99617c01') {
    // The NXT shared LDD hub mapping and the EV3 case have opposite X and Y axes.
    matrix = mul(matrix, [-1,0,0, 0,-1,0, 0,0,1]);
  }
  return [mesh, colour, rot(axes, origin), matrix, ref];
}

function check(key, pieces) {
  // Independent checks on the converted positions in LDraw units.
  assert.equal(pieces.length, {'endeavour': 88, 'compact-bot': 108, 'triple-torque': 132, 'droidbot-2': 217}[key]);
  assert.equal(new Set(pieces.map(p => p[4])).size, pieces.length);
  const select = id => pieces.filter(p => p[0] === id);
  const motors = select('99550c01'), hubs = select('99617c01');
  assert.equal(hubs.length, ['endeavour', 'droidbot-2'].includes(key) ? 2 : 3);
  assert.equal(motors.length, hubs.length);
  for (const hub of hubs) {
    const matching = motors.filter(m => Math.hypot(...diff(hub[2], m[2])) < .05);
    assert.equal(matching.length, 1, key + ' hub ' + hub[4]);
    // The hub can rotate relative to the motor about its local X axis.
    const axis = p => rot(p[3], [1,0,0]);
    assert.ok(Math.hypot(...diff(axis(hub), axis(matching[0]))) < .001);
  }
  assert.equal(select('56908').length, 2);
  assert.equal(select('41897').length, 2);
  for (const rim of select('56908')) {
    const tyres = select('41897').filter(t => {
      const [x,y,z] = diff(rim[2], t[2]);
      return Math.hypot(x,y) < .05 && Math.abs(z) < 2.55;
    });
    assert.equal(tyres.length, 1, key + ' wheel ' + rim[4]);
  }
  assert.equal(select('95646').length, 1);
  if (key === 'droidbot-2') {
    for (const id of ['99380', '99385c01', '99386', '99535c01', '99543', '95652', '99948', '92911']) {
      assert.equal(select(id).length, 1, key + ' ' + id);
    }
    assert.equal(select('95650').length, 2);
  }
  if (key === 'triple-torque') {
    // The 12T and 36T shafts are three studs apart on each side.
    assert.equal(select('32270').length, 2);
    assert.equal(select('32498').length, 2);
    for (const pinion of select('32270')) {
      const gears = select('32498').filter(g => {
        const [x,y,z] = diff(g[2], pinion[2]);
        return Math.hypot(x,z) < .05 && Math.abs(y - 60) < .05;
      });
      assert.equal(gears.length, 1, key + ' pinion ' + pinion[4]);
    }
  }
}

module.exports={place,check};
if (require.main===module) for (const [key, rows] of Object.entries(models)) {
  fs.mkdirSync(out, {recursive: true});
  const pieces = rows.map(place);
  check(key, pieces);
  const complete = key === 'droidbot-2' ? require('./droidbot-caster.cjs')(pieces) : pieces;
  const file = path.join(out, key + '.png');
  render(complete, views[key], 1440, file, 2);
  console.log(key, complete.length, 'components', fs.statSync(file).size, 'bytes');
  if (key === 'triple-torque') {
    for (const [step,eye] of Object.entries(torqueViews)) {
      const partial = pieces.filter(p => stages[p[4]] <= Number(step));
      const name = key + '-' + step;
      render(partial, eye, 1440, path.join(out, name + '.png'), 2);
      console.log(name, partial.length, 'components');
    }
  }
}
