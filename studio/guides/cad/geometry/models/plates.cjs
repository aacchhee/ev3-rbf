// Local renderer entry point for LEGO designs. The default guide credits refer
// to a different collection. Supply plate-specific metadata in this process.
const fs = require('node:fs');
const path = require('node:path');
const [mesh, folder, id, source] = process.argv.slice(2);
process.env.EV3_CAD_SOURCE = mesh;
const credits = {
  Copyright: 'Original design by LEGO. Independent illustration by ev3-rbf contributors.',
  Source: source,
  Description: 'Static reconstruction with parts from LDraw.org. See accompanying AUDIT.md.',
  'LDraw terms': 'https://library.ldraw.org/documentation/licenses-and-legal/legal-information'
};
if (id === 'spik3r') Object.assign(credits, {
  Copyright: 'SPIK3R LDraw model by Philippe Hurbain [Philo]. Adaptation by ev3-rbf contributors.',
  Source: 'https://library.ldraw.org/omr/sets/1018',
  License: 'https://creativecommons.org/licenses/by/2.0/',
  Description: 'Regrouped SPIK3R assembly with parts from LDraw.org. See AUDIT.md for changes.'
});
require('../../credits.cjs').texts = () => Object.entries(credits)
  .map(([k, v]) => Buffer.from(k + '\0' + v, 'latin1'));
const {render} = require('../../renderer.cjs');
for (const [name, eye, rows, previous, size] of JSON.parse(fs.readFileSync(0, 'utf8'))) {
  const file = path.join(folder, name);
  fs.mkdirSync(path.dirname(file), {recursive:true});
  let visible = render(rows, eye, size, file, 2, [0,-1,0], previous);
  if (visible.length && Math.max(...visible) < 50) {
    const [x,y,z] = eye;
    for (const pose of [[-x,-y,-z],[z,-.5,-x],[-z,.5,x]]) {
      visible = render(rows, pose, size, file, 2, [0,-1,0], previous);
      if (Math.max(...visible) >= 50) break;
    }
    if (Math.max(...visible) < 50) throw Error('No visible change in ' + name);
  }
  if (visible.some(n => n < 10)) console.log(name, 'new part pixels', visible.join(' '));
}
