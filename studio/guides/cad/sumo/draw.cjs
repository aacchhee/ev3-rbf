// Draw each original rigid part exactly once. The two models have different
// forward directions in LEGO Digital Designer.
const path = require('node:path');
const fs = require('node:fs');
const build = path.resolve(__dirname, '../../../../build');
process.env.EV3_CAD_SOURCE = path.join(build, 'sumo-cad.json');
// The renderer is opaque. Give the NXT and EV3 windows a mint and a grey
// tint so they remain visible against their white surrounds. Keep the
// other clear parts (including the plug shells) unchanged.
const geometry = require(process.env.EV3_CAD_SOURCE);
geometry['53790.dat'] = geometry['53790.dat'].map(line => line.replace(/^([134]) 47 /, '$1 10 '));
geometry['99141c01.dat'] = geometry['99141c01.dat'].map(line =>
  line.endsWith(' 99148p01.dat') ? line.replace(/^1 47 /, '1 72 ') : line
);
const {render, add, mul, rot} = require('../renderer.cjs');
const robots = require(path.join(build, 'sumo-robots.json'));
const out = path.resolve(__dirname, '../../lessons/cad-sumo');
const views = {
  'four-wheel-sumo': [-0.87, -0.52, -1],
  'flipper-sumo': [0.96, -0.55, 1],
};
// Caption 1 shows the completed robot and the remote. In captions 2–6
// the handset is set aside and the robot follows the recorded LXF steps.
const flipperCaptions = [
  [2,  7, [1.1, -1.3, 0.35]],
  [3, 22, [0.95, -0.43, 1]],
  [4, 30, [1, -0.35, 0.5]],
  [5, 35, [0.72, -0.54, -1]],
  [6, 44, [1, -0.5, 0.63]],
];
const flip = [1,0,0, 0,-1,0, 0,0,-1];
function transpose(m) {
  return m.map((_, i) => m[i % 3 * 3 + Math.floor(i / 3)]);
}
function rotation(x, y, z, angle) {
  const c = Math.cos(angle), s = Math.sin(angle), t = 1-c;
  return [
    c+x*x*t, x*y*t-z*s, x*z*t+y*s,
    x*y*t+z*s, c+y*y*t, y*z*t-x*s,
    x*z*t-y*s, y*z*t+x*s, c+z*z*t,
  ];
}
function pose([id, colour, frame, mapping]) {
  // Invert the LDraw-to-LDD part transform, then place the part at the
  // original LXF bone. LXF measures 0.8 per stud and LDraw measures 20.
  const base = transpose(frame.slice(0, 9));
  const axis = mul(base, transpose(rotation(...mapping.slice(3))));
  const offset = rot(axis, mapping.slice(0, 3).map(n => -25*n));
  const origin = add(frame.slice(9).map(n => 25*n), offset);
  return [id, colour, rot(flip, origin), mul(flip, mul(axis, flip))];
}
function plate(name, rows, eye) {
  const file = path.join(out, name + '.png');
  // The renderer rounds the projected bounds up to whole pixels. Avoid
  // a 1441st pixel from floating-point noise at the long edge.
  render(rows, eye, 1440 - 1e-8, file, 2);
  const bytes = fs.readFileSync(file);
  const width = bytes.readUInt32BE(16), height = bytes.readUInt32BE(20);
  if (Math.max(width, height) !== 1440) throw Error(name + ' size mismatch');
  console.log(name, width, height, rows.length, 'source parts');
}
module.exports={pose};
if (require.main===module) for (const [name, {rows, stages}] of Object.entries(robots)) {
  fs.mkdirSync(out, {recursive:true});
  const all = rows.map(pose);
  plate(name, all, views[name]);
  if (name === 'flipper-sumo') {
    for (const [caption, end, eye] of flipperCaptions) {
      const refs = stages.slice(0, end).flat();
      plate(name + '-' + caption, refs.map(ref => all[ref]), eye);
    }
  }
}
