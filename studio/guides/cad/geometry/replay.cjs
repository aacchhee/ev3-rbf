// Replay one stored view using only the extracted snapshot and local renderer.
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const [directory, name] = process.argv.slice(2);
assert(directory && name, 'Expected extraction directory and view key');
const dir = path.resolve(directory);
const views = require(path.join(dir, 'views.json'));
assert(Object.hasOwn(views, name) && /^cad[\w-]*\/[\w.-]+\.png$/.test(name), 'Unknown view');
const {rows, eye, size, ss, up, previous} = views[name];
const out = path.join(dir, path.basename(name));
assert(!fs.existsSync(out), 'Choose a fresh directory or move the previous replay first');
process.env.EV3_CAD_SOURCE = path.join(dir, 'geometry.json');
const shapes = require(process.env.EV3_CAD_SOURCE);
// Reapply the NXT and sumo renderers' opaque display tint in memory only.
if (/^cad-nxt\/|\/(cyberbot|nxtbot|nxt-camp-bot|flipper-sumo|four-wheel-sumo)/.test(name)) {
  shapes['53790.dat'] = shapes['53790.dat'].map(row => row.replace(/^([134]) 47 /, '$1 10 '));
}
const {render} = require('../renderer.cjs');
render(rows, eye, size, out, ss, up, previous);
const reference = path.resolve(__dirname, '../../lessons', name);
const matches = fs.existsSync(reference) && fs.readFileSync(reference).equals(fs.readFileSync(out));
console.log(name, rows.length, 'placements', matches ? 'matches gallery byte for byte' : 'written to ' + out);
