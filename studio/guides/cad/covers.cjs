// From the repository root, prepare the pinned geometry as for each guide
// (cad/README.md, drive/README.md including --droid, sumo/README.md and
// ../lessons/cad-nxt/README.md), then run node studio/guides/cad/covers.cjs.
// These are separate renders of complete assemblies. No guide pages are cropped.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const {execFileSync} = require('node:child_process');
const build = path.resolve(__dirname, '../../../build');
const out = path.resolve(__dirname, '../lessons/cad-covers');

// Catalogue ID, camera towards the front and one side, expected mesh count.
const covers = {
  pilot: [
    ['enterprise', [.82,-.61,1], 117],
    ['discovery', [.74,-.58,-1], 153]
  ],
  drive: [
    ['endeavour', [1,-.63,.88], 88],
    ['compact-bot', [.70,-.52,1], 108],
    ['triple-torque', [.87,-.56,1], 132]
  ],
  droid: [['droidbot-2', [1,-.78,.88], 218]],
  nxt: [
    ['nxt-camp-bot', [-.74,-.56,-1], 54],
    ['nxtbot', [-.79,-.54,1], 134],
    ['cyberbot', [.77,-.56,1], 108]
  ],
  sumo: [
    ['four-wheel-sumo', [-.89,-.56,-1], 171],
    ['flipper-sumo', [1,-.53,.87], 121]
  ]
};

function assembly(group, id) {
  if (group === 'pilot') {
    // Match plates.cjs. The Discovery motor and the separately turned hub
    // replace the composite part, retaining the recorded 45 degree angle.
    return require('./poses.cjs').model(id).flatMap(row => {
      if (id !== 'discovery' || row[4] !== 37) return [row];
      const [part,,position,basis] = row;
      assert.equal(part, '99455');
      return [
        ['99535c01',15,position,basis],
        ['99543',4,position,[-.7071,.7071,0,-.7071,-.7071,0,0,0,1]]
      ];
    });
  }
  // Use only the robot, leaving Cyberbot's loose colour module and
  // Flipper's separate remote in their respective assembly guides.
  if (group === 'nxt') return require('./nxt/render.cjs').parts(id);
  if (group === 'sumo') {
    const {pose} = require('./sumo/draw.cjs');
    const {rows,stages} = require(path.join(build, 'sumo-robots.json'))[id];
    if (id === 'four-wheel-sumo') return rows.map(pose);
    const refs = stages.flat();
    assert.equal(new Set(refs).size, rows.length - 1);
    assert(!refs.includes(121));
    return refs.map(ref => pose(rows[ref]));
  }
  const {place,check} = require('./drive/render.cjs');
  const parts = require(path.join(build, group+'-models.json'))[id].map(place);
  check(id, parts);
  return group === 'droid' ? require('./drive/droidbot-caster.cjs')(parts) : parts;
}

// Each family selects a different geometry file before the renderer loads.
// Separate Node processes keep those files and the renderer's mesh caches isolated.
const group = process.argv[2];
if (group === undefined) {
  fs.mkdirSync(out, {recursive:true});
  for (const key of Object.keys(covers)) {
    const args = [__filename,key];
    if (key === 'droid') args.push('--droid');
    execFileSync(process.execPath,args,{stdio:'inherit'});
  }
  const files = Object.values(covers).flat().map(([id]) => id+'.png');
  assert.deepEqual(fs.readdirSync(out).filter(f => f.endsWith('.png')).sort(), files.sort());
  require('./credits.cjs').check(out);
} else {
  assert(Object.hasOwn(covers,group));
  if (group === 'pilot') process.env.EV3_CAD_SOURCE = path.join(build,'cad.json');
  for (const [id,eye,count] of covers[group]) {
    const parts = assembly(group,id);
    assert.equal(parts.length,count,id);
    const file = path.join(out,id+'.png');
    // Four samples per axis. Leave the renderer's white margin intact.
    require('./renderer.cjs').render(parts,eye,720-1e-8,file,4);
    const bytes = fs.readFileSync(file);
    const width = bytes.readUInt32BE(16), height = bytes.readUInt32BE(20);
    assert.equal(Math.max(width,height),720,id);
    console.log(id,width,height,count,'meshes',bytes.length,'bytes');
  }
}
