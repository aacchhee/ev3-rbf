// Inputs are local LDraw placements, rendered using the same software as the guides.
const fs = require('node:fs');
const path = require('node:path');
process.env.EV3_CAD_SOURCE = process.argv[2];
const {render} = require('../../renderer.cjs');
for (const [name,eye,rows,previous,size] of JSON.parse(fs.readFileSync(0,'utf8'))) {
  const file = path.join(__dirname,name);
  fs.mkdirSync(path.dirname(file),{recursive:true});
  const visible = render(rows,eye,size,file,2,[0,-1,0],previous);
  if (visible.length && !visible.some(n=>n>50)) throw Error('No visible change in '+name);
  console.log(name, visible.filter(n=>n<10).length, 'occluded references');
}
