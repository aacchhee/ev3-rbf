// Only the build reads YAML. Both apps ship the same validated strings and Blockly messages.
const fs = require('node:fs');
const assert = require('node:assert/strict');
const {execFileSync} = require('node:child_process');
const YAML = require('yaml');

const python = ['../.venv/Scripts/python.exe','../.venv/bin/python'].find(s => fs.existsSync(s))
  || (process.platform === 'win32' ? 'python' : 'python3');
const command = "import json,runpy; m=runpy.run_path('catalog.py'); print(json.dumps([m['BLOCKS'],m['GROUPS']]))";
const [blocks,groups] = JSON.parse(execFileSync(python,['-I','-c',command], {encoding:'utf8'}));
const choices = new Set(['true','false']);
for (const spec of Object.values(blocks)) {
  for (const d of Object.values(spec.args)) if (Array.isArray(d)) d.forEach(x => choices.add(x));
}
const names = {en:'English', nb:'Norsk bokmål', ru:'Русский', de:'Deutsch'};
const packs = {}, messages = {};
const keys = obj => Object.keys(obj).sort();
const placeholders = text => (text.match(/%\d+|\{\w+\}/g) || []).sort();
function validate(pack, id, base) {
  const schema = {groups, blocks, choices:Object.fromEntries([...choices].map(k => [k,true])), ui:base.ui};
  assert.deepEqual(keys(pack),keys(schema),id);
  for (const group of keys(schema)) {
    assert.deepEqual(keys(pack[group]),keys(schema[group]),id+'/'+group);
    for (const [key,text] of Object.entries(pack[group])) {
      const path = id+'/'+group+'/'+key;
      assert.ok(typeof text === 'string' && text.trim(),path);
      const required = group === 'blocks' ? keys(blocks[key].args).map((_,i) => '%'+(i+1)) :
        placeholders(base[group][key]);
      assert.deepEqual(placeholders(text),required,path);
    }
  }
}
for (const id of keys(names)) {
  packs[id] = YAML.parse(fs.readFileSync('locales/'+id+'.yml','utf8'));
  messages[id] = require('./node_modules/blockly/msg/'+id+'.js');
}
for (const id of keys(names)) validate(packs[id],id,packs.en);

module.exports = function stage(dist) {
  fs.writeFileSync(dist+'/languages.js',
    'const Languages='+ JSON.stringify({names,packs,messages})+';\n');
  const ui = Object.fromEntries(keys(names).map(id => [id,packs[id].ui]));
  fs.writeFileSync(dist+'/ui.json',JSON.stringify(ui));
  console.log(keys(names).length+' languages checked against '+keys(blocks).length+' block signatures');
};
module.exports.python = python;
