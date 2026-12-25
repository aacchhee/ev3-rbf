// Separate process, catalogue credits and scratch geometry for each edition.
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
process.env.EV3_CAD_SOURCE = process.argv[2];
const {render} = require('../../renderer.cjs');
const credits = require('../../credits.cjs');
const {jobs,author,url,title,folder} = JSON.parse(fs.readFileSync(0,'utf8'));
const root = path.resolve(__dirname,folder);
assert(root.startsWith(__dirname + path.sep));
fs.mkdirSync(path.join(root,'steps'),{recursive:true});
credits.texts = () => Object.entries({
  Copyright:'Design by '+author+'. Independent static reconstruction by ev3-rbf contributors.',
  Source:url, Description:title+'. Review drawing with parts from LDraw.org.',
  License:'Design rights retained by creator. Parts: https://library.ldraw.org/documentation/licenses-and-legal/legal-information'
}).map(([k,v])=>Buffer.from(k+'\0'+v,'latin1'));
for (const [name,eye,parts,prior,size] of jobs) {
  const file = path.join(root,name);
  const seams = folder === 'luuma';
  const pixels = render(parts,eye,size,file,2,[0,-1,0],prior,{seams});
  // If the body hides an addition, show the new group on its own too.
  if (pixels.some(p => p < 12)) {
    const inset = name.replace('.png','-detail.png');
    const [x,y,z] = eye;
    render(parts.slice(prior),[-x,y>0 ? -.55 : .45,-z],560,
           path.join(root,inset),2,[0,-1,0],0,{seams});
    console.log(inset);
  }
}
