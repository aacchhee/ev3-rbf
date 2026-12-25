const fs = require('node:fs');
const {execFileSync} = require('node:child_process');
const yaml = require('yaml');
const assert = require('node:assert/strict');
module.exports = function stage(dist) {
  const get = name=>fs.readFileSync('guides/'+name,'utf8');
  const labels = yaml.parse(get('labels.yml'));
  for (const row of Object.values(labels)) assert.ok(row.length===4 && row.every(v=>typeof v==='string' && v));
  const items = JSON.parse(get('catalogue.json')), urls = {};
  for (const item of items) {
    urls[item.id]=item.url;
    for (const [part,url] of Object.entries(item.modules||{})) urls[item.id+'/'+part]=url;
  }
  for (const url of Object.values(urls)) assert.equal(new URL(url).protocol,'https:');
  // Render the guide content once. Quarto embeds CTM's working choice controls and styles.
  const python = ['../.venv/Scripts/python.exe','../.venv/bin/python'].find(s=>fs.existsSync(s))
    || (process.platform==='win32' ? 'python' : 'python3');
  execFileSync(python,['-I','../classroom/quarto_build.py'],{stdio:'inherit'});
  const dir = '../build/quarto-guides/';
  const html = fs.readFileSync(dir+'guides.html','utf8');
  const parts = html.match(/^([\s\S]*?)<\/head>\s*<body>([\s\S]*?)<\/body>\s*<\/html>\s*$/);
  assert.ok(parts, 'Unexpected Quarto layout');
  assert.doesNotMatch(html, /<(?:script|link|img)\b[^>]*\s(?:src|href)="(?!data:)/i);
  const courses = [...parts[2].matchAll(/<div id="guide-([\w-]+)" class="course"/g)].map(m=>m[1]);
  assert.ok(courses.length && new Set(courses).size===courses.length);
  for (const id of courses) assert.ok(items.some(item=>item.id===id),id);
  const data = JSON.stringify({items,labels}).replaceAll('<','\\u003c');
  const shell = get('reader.html').replace('<!--QUARTO-->',()=>parts[2])
    .replace('/*DATA*/',()=>'const {items,labels}='+data+';')
    .replace('/*JS*/',()=>get('reader.js'));
  const page = parts[1]+'<style>'+get('reader.css')+'</style></head><body>'+shell+'</body></html>';
  fs.writeFileSync(dist+'/build.html',page);
  fs.copyFileSync(dir+'LICENSE',dist+'/ctm-LICENSE.txt');
  fs.copyFileSync(dir+'resolved-repos.json',dist+'/ctm-sources.json');
  fs.writeFileSync(dist+'/sources.json',JSON.stringify(urls));
};
