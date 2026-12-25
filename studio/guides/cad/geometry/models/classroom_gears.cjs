// Measure four standard gear pairs with the pinned triangles. The shafts in
// each model are checked separately. Coordinates here are local to a tooth pair.
const path = require('node:path');
const assert = require('node:assert/strict');
process.env.EV3_CAD_SOURCE = path.resolve(process.argv[2], 'classroom-egg-decorator-cad.json');
const {shape} = require('../../renderer.cjs');

// Project triangles along Y onto an XZ lattice. Save the largest Y on the
// lower-numbered shaft and smallest Y on its mate. A positive difference
// gives the required distance between their origins for this sample.
function depth(id, degrees, pose, sign, grid) {
  const {x0, z0, step, nx, nz} = grid;
  const out = new Float64Array(nx*nz).fill(-Infinity);
  const cs = Math.cos(degrees*Math.PI/180), sn = Math.sin(degrees*Math.PI/180);
  const vertex = ([x,y,z]) => {
    const [a,b,c] = pose(x*cs-y*sn, x*sn+y*cs, z);
    return [(a-x0)/step, sign*b, (c-z0)/step];
  };
  for (const face of shape(id, 0)) {
    const [a,b,c] = face.slice(1).map(vertex);
    const left = Math.max(0, Math.ceil(Math.min(a[0],b[0],c[0])-1e-6));
    const right = Math.min(nx-1, Math.floor(Math.max(a[0],b[0],c[0])+1e-6));
    const top = Math.max(0, Math.ceil(Math.min(a[2],b[2],c[2])-1e-6));
    const bottom = Math.min(nz-1, Math.floor(Math.max(a[2],b[2],c[2])+1e-6));
    if (left>right || top>bottom) continue;
    const u = b.map((v,i) => v-a[i]), v = c.map((w,i) => w-a[i]);
    const det = u[0]*v[2]-u[2]*v[0];
    if (Math.abs(det)<1e-9) continue;
    for (let z=top; z<=bottom; z++) for (let x=left; x<=right; x++) {
      const dx = x-a[0], dz = z-a[2];
      const m = (dx*v[2]-dz*v[0])/det, n = (dz*u[0]-dx*u[2])/det;
      if (m < -1e-6 || n < -1e-6 || m+n > 1+1e-6) continue;
      const i = x+z*nx;
      out[i] = Math.max(out[i], a[1]+m*u[1]+n*v[1]);
    }
  }
  return out;
}

function measure(label, distance, count, step, z0, end, pair) {
  const grid = {x0:-16.001, z0, step, nx:Math.ceil(32.001/step), nz:Math.ceil((end-z0)/step)};
  const gaps = [];
  for (let k=0; k<count; k++) {
    const [a,b] = pair(k/(count-1));
    const lower = depth(...a, 1, grid), upper = depth(...b, -1, grid);
    let required = -Infinity;
    for (let i=0; i<lower.length; i++) required = Math.max(required, lower[i]+upper[i]);
    assert(Number.isFinite(required));
    gaps.push(distance-required);
  }
  const minimum = Math.min(...gaps);
  console.log(label, count, 'samples. Initial / smallest gap (LDU):',
              gaps[0].toFixed(3), minimum.toFixed(3));
  return {initial:gaps[0], minimum};
}

const flat = (x,y,z) => [x,y,z];
for (const [id,teeth] of [['32498',36],['18575',20]]) {
  const d = 1.25*(teeth+12);
  const {initial, minimum} = measure(teeth+'T / 12T',d,21,.2,-10,10,
    t => [[id,360*t/teeth,flat],['32270',15-30*t,flat]]);
  // Fixed pitch, phased at rest. The faceted flanks overlap slightly
  // within a tooth cycle. Keep that diagnostic visible.
  assert(initial > 0 && minimum < 0 && minimum > -.25);
}
const scan = measure('Scanner',48,41,.07,-16.01,-9.9, t => [
  ['32498',10*t,(x,y,z) => [x,y,z-20]],
  ['6589',15-30*t,(x,y,z) => [x,-z,y]]
]);
assert(scan.minimum > 0 && scan.minimum < .5);
const lift = measure('Pen lift',17,7,.18,0,16.001, t => [
  ['6589',15-15*t,(x,y,z) => [x,z,-y]],
  ['6589',15*t,(x,y,z) => [x,-y,17-z]]
]);
assert(lift.minimum >= -.01 && lift.minimum < .1);
