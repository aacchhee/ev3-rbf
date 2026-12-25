// Prepare exactly the same local web assets and compiler for both shells.
const fs = require('node:fs'), path = require('node:path');
process.chdir(__dirname);
const dist = 'dist/editor', modules = '../android/generated';
for (const dir of [dist, modules]) {
  fs.rmSync(dir, {recursive: true, force: true});
  fs.mkdirSync(dir, {recursive: true});
}
fs.cpSync('web', dist, {recursive: true});
const base = 'node_modules/blockly/';
for (const file of ['blockly_compressed.js', 'msg/en.js']) {
  fs.copyFileSync(base + file, path.join(dist, path.basename(file)));
}
fs.cpSync(base+'media', dist+'/media', {recursive: true,
  filter: file => !/\.(mp3|ogg|wav)$/.test(file)});
for (const name of ['robot', 'rbf', 'logic', 'methods', 'panel', 'runtime', 'recording',
                    'runner', 'sensors', 'transfer', 'outcomes', 'motion']) {
  fs.copyFileSync('../'+name+'.py', modules+'/'+name+'.py');
}
fs.mkdirSync(modules+'/studio');
for (const name of fs.readdirSync('.').filter(s => s.endsWith('.py') && s !== 'windows.py')) {
  fs.copyFileSync(name, modules+'/studio/'+name);
}
