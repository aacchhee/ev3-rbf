// One process per static model. Use its own credits for every drawing.
const fs = require('node:fs');
const path = require('node:path');
process.env.EV3_CAD_SOURCE = process.argv[2];
const {render} = require('../../renderer.cjs');
const [meta, jobs] = JSON.parse(fs.readFileSync(0, 'utf8'));
require('../../credits.cjs').texts = () =>
  Object.entries(meta).map(([key, value]) => Buffer.from(key + '\0' + value, 'latin1'));
for (const [name, eye, rows, old, size] of jobs) {
  const file = path.join(process.argv[3], name);
  const visible = render(rows, eye, size, file, 2, [0, -1, 0], old);
  const small = visible.flatMap((area, i) => area < 80 ? [i + 1] : []);
  if (small.length) console.log(name, 'check visibility of additions', small.join(', '));
}
