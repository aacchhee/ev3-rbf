// Clip rendered triangles against a centred cube, in LDraw units (20 per stud).
// Run after classroom.py --render. Also sample the fork and colour sensor
// separately on a 56 mm gauge. The other mechanism is parked for each run.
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
const fork = [], windowFaces = [];
const travel = side === 140;
let rightEdge = -Infinity;
for (const line of fs.readFileSync(model, 'utf8').split(/\r?\n/)) {
  if (line === '0 STEP') stage++;
  if (!line.startsWith('1 ')) continue;
  const fields = line.split(' ');
  const pos = fields.slice(2,5).map(Number);
  const mat = fields.slice(5,14).map(Number);
  const id = fields[14].split('.')[0];
  const faces = shape(id, 0).map(face => face.slice(1).map(p => add(pos, rot(mat, p))));
  if (travel && stage >= 17 && stage <= 19) {
    // Clip once along the pivot axis. Z is invariant through the stroke.
    for (const tri of faces) {
      for (const p of tri) rightEdge = Math.max(rightEdge, p[0]);
      let poly = clip(tri, 2, low[2]+tolerance, 1);
      if (poly.length) poly = clip(poly, 2, high[2]-tolerance, -1);
      if (poly.length && poly.some(p => p[0] > -145)) fork.push(poly);
    }
  }
  if (travel && id === '95650') for (const tri of faces) windowFaces.push(...tri);
  const inside = faces.some(face => {
    let poly = face;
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

if (travel) {
  assert(fork.length && windowFaces.length);
  const park = -48*Math.PI/180;
  // Vertical offset of the pressure shaft at nominal first contact is -8 studs.
  const touch = -Math.asin(8/Math.hypot(16,3))-Math.atan2(3,16);
  const scanPark = -66*Math.PI/180, scanEnd = -Math.PI/2-Math.asin(1/12);
  let minimum = Infinity, separation = Infinity, windowGap = Infinity;
  function clearance(r) {
    let gap = Infinity;
    const c = Math.cos(r), s = Math.sin(r);
    for (const tri of fork) {
      const moved = tri.map(([x,y,z]) =>
        [-320+c*(x+320)-s*(y+100), -100+s*(x+320)+c*(y+100), z]);
      for (const p of clip(moved,0,low[0],1)) gap = Math.min(gap,low[1]-p[1]);
    }
    return gap;
  }
  for (let i = 0; i <= 32; i++) {
    minimum = Math.min(minimum, clearance((touch-park)*i/32));
    const t = scanPark+(scanEnd-scanPark)*i/32;
    const dx = 240*(Math.cos(t)-Math.cos(scanPark));
    const dy = 240*(Math.sin(t)-Math.sin(scanPark));
    for (const [x,y] of windowFaces) {
      windowGap = Math.min(windowGap,low[1]-y-dy);
      separation = Math.min(separation,x+dx-rightEdge);
    }
  }
  console.log('33 poses each, LDU. Fork to gauge, sensor to gauge, sensor to raised fork:',
              ...[minimum,windowGap,separation].map(v => v.toFixed(3)));
  assert(minimum >= -tolerance && windowGap > 0 && separation > 0);
  // The polygonal sleeve has flats. Bracket actual mesh contact using a
  // second, deliberately over-travelled endpoint, then bisect the interval.
  let lo = touch-park, hi = lo+Math.PI/720;
  assert(clearance(lo) >= 0 && clearance(hi) < 0);
  for (let i = 0; i < 14; i++) {
    const mid = (lo+hi)/2;
    if (clearance(mid) < 0) hi = mid;
    else lo = mid;
  }
  console.log('Fork mesh contact (degrees):', ((park+lo)*180/Math.PI).toFixed(4));
}
