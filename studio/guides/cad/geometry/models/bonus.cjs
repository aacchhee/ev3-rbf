// Render a single 31313 design per process. Keep source credits local to these drawings.
const fs = require('node:fs');
const path = require('node:path');
const {mesh, dest, author, url, jobs} = JSON.parse(fs.readFileSync(0, 'utf8'));
process.env.EV3_CAD_SOURCE = mesh;
const {render} = require('../../renderer.cjs');

for (const [name, eye, parts, previous, size, page] of jobs) {
  const file = path.join(dest, name);
  fs.mkdirSync(path.dirname(file), {recursive:true});
  const fields = {
    Source: url + '#page=' + page,
    Description: 'Design by ' + author + '. Independent static reconstruction using LDraw.org parts.',
    Copyright: 'Design rights retained by the original designer. LEGO instructions (c) The LEGO Group.',
    License: 'LDraw parts only: https://library.ldraw.org/documentation/licenses-and-legal/legal-information'
  };
  const credits = () => Object.entries(fields).map(([k,v]) => Buffer.from(k+'\0'+v, 'latin1'));
  const draw = (rows, prior) => render(rows,eye,size,file,2,[0,-1,0],prior,{credits});
  const visible = draw(parts, previous);
  const hidden = visible.filter(n => n < 12).length;
  if (hidden) {
    console.log(name, hidden, 'small or hidden additions');
    // Keep the relative orientation and spacing of the new parts for inspection.
    const detail = name.replace('.png','-detail.png');
    render(parts.slice(previous),eye,size*.75,path.join(dest,detail),2,[0,-1,0],0,{credits});
  }
}
