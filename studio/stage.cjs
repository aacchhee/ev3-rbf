// Prepare exactly the same local web assets and compiler for both shells.
const fs = require('node:fs'), path = require('node:path');
process.chdir(__dirname);
const dist = 'dist/editor', native = 'dist/native-editor', modules = '../android/generated';
for (const dir of [dist, native, modules]) {
  fs.rmSync(dir, {recursive: true, force: true});
  fs.mkdirSync(dir, {recursive: true});
}
fs.cpSync('web', dist, {recursive: true});
// One local script also works from file URLs inside the native apps.
require('esbuild').buildSync({
  entryPoints:['python-editor.js'], bundle:true, minify:true, format:'iife',
  globalName:'PythonEditor', outfile:dist+'/python-editor.js',
  loader:{'.ttf':'dataurl'},legalComments:'eof'
});
for(const file of ['LICENSE','ThirdPartyNotices.txt'])
  fs.copyFileSync('node_modules/monaco-editor/'+file,dist+'/Monaco-'+file);
const base = 'node_modules/blockly/';
// Keep the licence with the vendored runtime in both build outputs.
const apache = fs.readFileSync('node_modules/xml-name-validator/LICENSE.txt','utf8');
if (!apache.includes('Apache License') || !apache.includes('END OF TERMS AND CONDITIONS'))
  throw Error('Missing Apache licence');
fs.writeFileSync(dist+'/Blockly-LICENSE.txt',
  'Blockly 12.3.1, https://github.com/google/blockly\n\n'+apache);
require('./localize.cjs')(dist);
require('./guides/stage.cjs')(dist);
require('node:child_process').execFileSync(require('./localize.cjs').python,['-I','ctm.py',dist],{stdio:'inherit'});
for (const file of ['blockly_compressed.js']) {
  fs.copyFileSync(base + file, path.join(dist, path.basename(file)));
}
fs.cpSync(base+'media', dist+'/media', {recursive: true,
  filter: file => !/\.(mp3|ogg|wav)$/.test(file)});
const webOnly = new Set(['build.html','illustrations','sources.json']);
fs.cpSync(dist, native, {recursive:true,
  filter:file=>!webOnly.has(path.relative(dist,file).split(path.sep)[0])});
for (const name of ['robot', 'rbf', 'vm_trace', 'logic', 'loop_timing', 'methods', 'panel', 'runtime', 'recording',
                    'runner', 'sensors', 'transfer', 'outcomes', 'motion']) {
  fs.copyFileSync('../'+name+'.py', modules+'/'+name+'.py');
}
fs.mkdirSync(modules+'/studio');
for (const name of fs.readdirSync('.').filter(s => s.endsWith('.py') && s !== 'windows.py')) {
  fs.copyFileSync(name, modules+'/studio/'+name);
}
