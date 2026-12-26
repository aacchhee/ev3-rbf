// Orthographic whole-model views. All distances and part orientations come from the LXF.
const fs = require('node:fs');
const path = require('node:path');
const build = path.resolve(__dirname, '../../../../build');
process.env.EV3_CAD_SOURCE = path.join(build, 'nxt-cad.json');
// The shared renderer is opaque. Tint only the transparent LCD pane with the
// screen's own colour so the display underneath does not turn white.
const geometry = require(process.env.EV3_CAD_SOURCE);
geometry['53790.dat'] = geometry['53790.dat'].map(line => line.replace(/^([134]) 47 /, '$1 10 '));
const {mul, rot, add, render} = require('../renderer.cjs');
const models = require(path.join(build, 'nxt-poses.json'));

const views = {
  'nxt-camp-bot': [-.16, -.5, -.85],
  nxtbot: [-.62, -.49, 1],
  cyberbot: [.61, -.59, 1],
};
const flip = [1,0,0, 0,-1,0, 0,0,-1];
const transpose = m => m.map((_,i) => m[3*(i%3) + Math.floor(i/3)]);

function rotation(x, y, z, angle) {
  const c = Math.cos(angle), s = Math.sin(angle), t = 1 - c;
  return [
    c+x*x*t, x*y*t-z*s, x*z*t+y*s,
    x*y*t+z*s, c+y*y*t, y*z*t-x*s,
    x*z*t-y*s, y*z*t+x*s, c+z*z*t,
  ].map(n => Math.round(n * 1e5) / 1e5);
}

// Invert the XML part transform, then apply each individual LDD Bone as in ../poses.cjs.
function place([ref, id, color, bone, transform]) {
  const basis = transpose(bone.slice(0, 9));
  const local = mul(basis, transpose(rotation(...transform.slice(3))));
  const offset = rot(local, transform.slice(0, 3).map(n => -n));
  const pos = add(bone.slice(9), offset).map(n => Math.round(n * 2500) / 100);
  return [id, color, rot(flip, pos), mul(flip, mul(local, flip)), ref];
}

function parts(name, assembly = 0) {
  return models[name][assembly].map(place);
}

if (require.main === module) {
  const dir = path.resolve(__dirname, '../../lessons/cad-nxt');
  fs.mkdirSync(dir, {recursive: true});
  for (const name of process.argv.length > 2 ? process.argv.slice(2) : Object.keys(views)) {
    if (!Object.hasOwn(views, name)) throw Error('Unknown NXT model ' + name);
    const robot = parts(name);
    const loose = models[name].length > 1 ? parts(name, 1) : [];
    render(robot, views[name], 1440, path.join(dir, name + '.png'), 2);
    if (loose.length) {
      render(loose, [1,.64,-1], 900, path.join(dir, 'cyberbot-color-module.png'), 2);
    }
    console.log(name, robot.length, 'mounted parts,', loose.length, 'loose parts');
  }
}

module.exports = {parts, views};
