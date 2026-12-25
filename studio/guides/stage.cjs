const fs = require('node:fs');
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
  const data = JSON.stringify({items,labels}).replaceAll('<','\\u003c');
  const page = get('reader.html').replace('/*CSS*/',()=>get('reader.css'))
    .replace('/*DATA*/',()=>'const {items,labels}='+data+';')
    .replace('/*JS*/',()=>get('reader.js'));
  fs.writeFileSync(dist+'/build.html',page);
  fs.writeFileSync(dist+'/sources.json',JSON.stringify(urls));
};
