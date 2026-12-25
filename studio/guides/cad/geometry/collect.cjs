// Record inputs to the current CAD recipes. No renders or file writes here.
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const {createRequire, wrap} = require('node:module');
const {runInThisContext} = require('node:vm');
const cad = path.dirname(__dirname);
const lessons = path.resolve(cad, '../lessons');
const renderer = require('../renderer.cjs');
const byFile = {};
const fsRead = {
  mkdirSync() {}, readFileSync: fs.readFileSync, statSync: fs.statSync,
  writeFileSync(file, data) {
    // loose.cjs normally regenerates trays.json. Compare instead.
    assert.equal(file, path.join(cad, 'trays.json'));
    assert.deepEqual(JSON.parse(data), JSON.parse(fs.readFileSync(file)));
  }
};

function record(rows, eye, size, file, ss = 2, up = [0,-1,0], previous = 0) {
  const name = path.relative(lessons, file).split(path.sep).join('/');
  assert.match(name, /^cad[\w-]*\/[\w.-]+\.png$/);
  assert(!byFile[name], name);
  // Store only post-conversion poses. No LDD/LDraw coordinate mapping table.
  for (const row of rows) assert(row.length <= 5 && (row.length < 5 || Number.isInteger(row[4])));
  byFile[name] = {rows, eye, size, ss, up, previous};
  return []; // sequence.cjs only uses pixel counts for its console report
}

// Only these trusted repository entry points run with a recording renderer.
// Their local imports of fs are read-only. Helpers import the regular maths.
function run(script, ...args) {
  const file = path.join(cad, script + '.cjs');
  const load = createRequire(file);
  const context = {exports: {}};
  function local(id) {
    if (id === 'node:fs') return fsRead;
    if (id.endsWith('/renderer.cjs')) return {...renderer, render: record};
    return load(id);
  }
  local.main = context;
  process.argv = [process.execPath, file, ...args];
  const body = runInThisContext(wrap(fs.readFileSync(file, 'utf8')), {filename: file});
  // Entry points use console.log for progress. Keep stdout machine readable.
  const log = console.log;
  try {
    console.log = () => {};
    body(context.exports, local, context, file, path.dirname(file));
  } finally {
    console.log = log;
  }
}

run('shapes');
run('plates', path.join(lessons, 'cad'), '1440');
run('wytch3');
run('animals/draw');
run('bases/draw');
run('drive/render');
run('drive/render', '--droid');
run('drive/droidbot-steps', '--droid');
run('nxt/render');
run('sumo/draw');
run('loose');
for (const id of ['flipper-sumo', 'triple-torque']) run('sequence', id);
for (const group of ['pilot','drive','droid','nxt','sumo']) {
  run('covers', group, ...(group === 'droid' ? ['--droid'] : []));
}
process.stdout.write(JSON.stringify(byFile));
