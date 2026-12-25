// Clip rendered triangles against a centred cube, in LDraw units (20 per stud).
// Run after classroom.py --render. This checks the parked pose only.
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const education = process.argv[3] === '45544';
const name = education ? 'mindcub3r-45544' : 'mindcub3r';
process.env.EV3_CAD_SOURCE = path.resolve(process.argv[2], 'classroom-' + name + '-cad.json');
const {shape, rot, add} = require('../../../renderer.cjs');
const model = path.join(__dirname, education ? '45544' : '', 'model.ldr');
const side = Number(process.argv[4] || 56) * 2.5;
assert(Number.isFinite(side) && side > 0);
const base = -110; // tray floor, y positive down
const low = [-side / 2, base - side, -side / 2];
const high = [side / 2, base, side / 2];
const tolerance = 0.01; // ignore faces coincident with the gauge

function clip(poly, i, bound, sign) {
  const points = [];
  let a = poly.at(-1);
  for (const b of poly) {
    const keepA = sign * (a[i] - bound) >= 0;
    const keepB = sign * (b[i] - bound) >= 0;
    if (keepA !== keepB) {
      const t = (bound - a[i]) / (b[i] - a[i]);
      points.push(a.map((v, j) => v + t * (b[j] - v)));
    }
    if (keepB) points.push(b);
    a = b;
  }
  return points;
}

let stage = 1;
let hits = 0;
for (const line of fs.readFileSync(model, 'utf8').split(/\r?\n/)) {
  if (line === '0 STEP') stage++;
  if (!line.startsWith('1 ')) continue;
  const fields = line.split(' ');
  const pos = fields.slice(2,5).map(Number);
  const mat = fields.slice(5,14).map(Number);
  const id = fields[14].split('.')[0];
  const inside = shape(id, 0).some(face => {
    let poly = face.slice(1).map(p => add(pos, rot(mat, p)));
    for (let i = 0; i < 3 && poly.length; i++) {
      poly = clip(poly, i, low[i] + tolerance, 1);
      poly = clip(poly, i, high[i] - tolerance, -1);
    }
    return poly.length > 0;
  });
  if (inside) {
    hits++;
    console.log('Check stage', stage, id, 'at', pos);
  }
}
console.log(name, side / 2.5, 'mm, intersecting part surfaces:', hits);
if (hits) process.exitCode = 1;
