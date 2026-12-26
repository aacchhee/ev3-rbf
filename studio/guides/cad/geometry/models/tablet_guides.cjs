// Run with NODE_PATH pointing at studio/node_modules, and a local Chromium.
// node tablet_guides.cjs SITE OUTPUT fll-976 ...
const { chromium } = require('playwright');
const fs = require('node:fs'), path = require('node:path');
const assert = require('node:assert/strict');
const {pathToFileURL} = require('node:url');
const [base, out, ...models] = process.argv.slice(2);
async function test(browser, key, width, height) {
  const p = await browser.newPage({ viewport:{ width,height }, offline:true });
  const errors=[];
  p.on('pageerror', e=>errors.push(e.message));
  p.on('request', req=>{if(/^https?:/.test(req.url()))errors.push(req.url())});
  const dir = path.join(base,key);
  const read = file=>JSON.parse(fs.readFileSync(path.join(dir,file),'utf8'));
  const rows = read('transforms.json'), steps = read('steps.json');
  const inventory = fs.readFileSync(path.join(dir,'parts.md'),'utf8');
  const colors = new Map([...inventory.matchAll(/^\| \d+ \| [^|]+ \| (.+?) \((\d+)\) \| `([^`]+)`/gm)].map(m=>[m[3]+'/'+m[2], m[1]]));
  await p.goto(pathToFileURL(path.join(dir,'guide.html')).href);
  await p.locator('#plate').waitFor({timeout:15000});
  for (const [l,lang] of ['en','nb','ru','de'].entries()) {
    await p.selectOption('#locale', lang);
    await p.selectOption('#jump','0');
    const stages = await p.evaluate(async ()=>{
      const q=s=>document.querySelector(s), result=[];
      for(let i=0; i<q('#jump').options.length; i++){
        if(i)q('#next').click();
        const files=[];
        for(let j=0; j<q('.views').children.length;j++){
          q('.views').children[j].click();
          const im=q('#plate');await im.decode();
          if(!im.naturalWidth || !im.clientHeight || document.documentElement.scrollWidth>innerWidth+1)throw Error('fit '+i);
          files.push(im.getAttribute('src'));
        }
        result.push({language:document.documentElement.lang,step:q('#jump').selectedIndex,
          files,text:q('#caption').textContent, tray:[...q('ul').children].map(x=>[parseInt(x.firstChild.textContent),...x.lastChild.textContent.split(' · ').slice(0,2)])});
      }
      if(!q('#next').disabled)throw Error('end');
      q('#prev').click();
      if(q('#jump').selectedIndex!==result.length-2)throw Error('previous');
      return result;
    });
    assert.equal(stages.length, steps.length+1);
    assert.deepEqual(stages[0].files,['cover.png','front.png','back.png','underside.png']);
    for(const [n,s] of steps.entries()) {
      const data=stages[n+1];
      assert.equal(data.language,lang);assert.equal(data.step,n+1);assert.equal(data.text,s.text[l]);
      const stem='steps/'+String(n+1).padStart(2,'0');
      assert.deepEqual(data.files,s.focus?[stem+'.png',stem+'-detail.png']:[stem+'.png']);
      const tally = new Map();
      for(const [id,c] of rows.slice(s.first-1,s.last)){
        const k=id+'/'+c;
        tally.set(k,[1+(tally.get(k)?.[0]||0), id, colors.get(k)]);
      }
      assert.deepEqual(data.tray,[...tally.values()]);
    }
    await p.selectOption('#jump',String(Math.ceil(steps.length/2)));
    if(l===0 || l===2)await p.screenshot({path:path.join(out,key+'-'+width+'-'+lang+'.png'),fullPage:true});
    console.log(key,width,height,lang,stages.length-1,'steps',stages.reduce((n,s)=>n+s.files.length,0),'images, trays and navigation OK');
  }
  assert.deepEqual(errors,[]);
  await p.close();
}
(async()=>{
  fs.mkdirSync(out,{recursive:true});
  const browser=await chromium.launch({executablePath:process.env.CHROME,headless:true});
  try {
    for(const key of models)for(const [w,h] of [[768,1024],[1024,768]])await test(browser,key,w,h);
  } finally { await browser.close() }
})().catch(e=>{console.error(e);process.exitCode=1});
