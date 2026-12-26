// Make, use, change and undo a student's own block, and read the same thing as Python.
const {chromium} = require('playwright');
const {spawn} = require('node:child_process');
const fs = require('node:fs'), path = require('node:path');
const {pathToFileURL} = require('node:url');
const assert = require('node:assert/strict');
const {createInterface} = require('node:readline');
process.chdir(__dirname);
const venv = path.resolve('../.venv/Scripts/python.exe');
const proc = spawn(fs.existsSync(venv) ? venv : 'python', ['-u', '-c',
  'import sys; from studio.api import request_json\nfor line in sys.stdin: print(request_json(line))'],
  {cwd:'..', stdio:['pipe','pipe','inherit'], env:{...process.env, PYTHONIOENCODING:'utf-8'}});
const waiting = [];
createInterface({input:proc.stdout}).on('line',line => waiting.shift()(line));
let browser, page;
const shot = name => process.env.SHOTS && page.screenshot({path:path.join(process.env.SHOTS,name+'.png')});
(async () => {
  browser = await chromium.launch({channel:process.platform === 'win32' ? 'msedge' : 'chromium'});
  const errors = [];
  let exported;
  page = await (await browser.newContext({viewport:{width:1250,height:800},deviceScaleFactor:process.env.SHOTS ? 2 : 1})).newPage();
  page.setDefaultTimeout(7000);
  page.on('pageerror',e => { console.error(e); errors.push(e.message); });
  await page.exposeFunction('nativeRequest', raw => {
    const req = JSON.parse(raw);
    if (req.method === 'export') { exported = req.source; return '{}'; }
    return new Promise(resolve => { waiting.push(resolve); proc.stdin.write(raw+'\n'); });
  });
  await page.addInitScript(() => { window.pywebview = {api:{request:window.nativeRequest}}; });
  await page.goto(pathToFileURL(path.resolve('dist/editor/index.html')).href);
  await page.waitForSelector('#play:enabled');
  const done = () => page.waitForFunction(() => !busy);
  const click = async id => {
    if (!await page.isVisible('#'+id)) await page.click('#menu');
    await page.click('#'+id);
    await done();
  };
  const read = () => page.evaluate(() => editor.read());
  const drawer = () => page.evaluate(() => {
    const toolbox = editor.workspace.getToolbox();
    toolbox.clearSelection();
    toolbox.setSelectedItem(toolbox.getToolboxItems().at(-1));
    return editor.workspace.getFlyout().getWorkspace().getTopBlocks(true).map(b => [b.type,b.own?.name || b.getFieldValue('A0')]);
  });

  // The window closes first, and its answer follows.
  const closed = async () => {
    await page.waitForSelector('#own',{state:'hidden'});
    await page.evaluate(() => new Promise(next => setTimeout(next,30)));
  };

  // Make it with the button in the drawer.
  assert.deepEqual(await drawer(),[]);
  await shot('1-empty');
  await page.locator('.blocklyFlyoutButton').click();
  await page.fill('#ownName','drive square');
  await page.click('#ownAdd');
  await page.keyboard.type('side');
  await page.click('#ownAdd');
  await page.keyboard.type('side');
  assert.match(await page.textContent('#ownNote'),/same name/);
  assert.ok(await page.isDisabled('#ownDone'));
  await page.locator('#ownInputs input').nth(1).fill('speed');
  assert.equal(await page.textContent('#ownPython'),'def drive_square(side, speed):');
  await shot('2-dialog');
  for (const bad of ['2 fast','while','beep','print','a+b']) {
    await page.fill('#ownName',bad);
    assert.ok(await page.isDisabled('#ownDone'),bad);
  }
  await page.fill('#ownName','drive square');
  await page.keyboard.press('Enter');
  await closed();
  assert.deepEqual(await drawer(),[['ev_call','drive_square'],['ev_variable','side'],['ev_variable','speed'],['ev_return',null]]);
  await shot('3-drawer');

  // Use it with a value and a calculation, and put its inputs to work.
  await page.evaluate(() => {
    const B = Blockly.serialization.blocks, ws = editor.workspace;
    ws.getToolbox().clearSelection();
    const define = ws.getBlocksByType('ev_define')[0];
    const literal = VALUE => ({shadow:{type:'lit_number',fields:{VALUE:String(VALUE)}}});
    const wait = B.append({type:'ev_wait',inputs:{A0:{...literal(1),block:{type:'ev_variable',fields:{A0:'side'}}}}},ws);
    define.nextConnection.connect(wait.previousConnection);
    const call = B.append({type:'ev_call',extraState:{name:'drive_square',params:['side','speed']},
      inputs:{V0:literal(2),V1:{...literal(1),block:{type:'ev_plus',inputs:{A0:literal(3),A1:literal(4)}}}}},ws);
    const start = ws.getBlocksByType('ev_start')[0];
    start.nextConnection.connect(call.previousConnection);
  });
  const call = async () => (await read()).find(b => b.op === 'start').body[0].args;
  const sum = {op:'plus',args:[3,4]};
  assert.deepEqual(await call(),['drive_square',{op:'args',args:[2,sum]}]);
  await shot('4-used');
  await click('python');
  let code = await page.inputValue('#code');
  assert.match(code,/def drive_square\(side, speed\):\n +robot\.wait\(side\)/);
  assert.match(code,/drive_square\(2, \(3 \+ 4\)\)/);
  await shot('5-python');
  await click('blocks');
  assert.deepEqual(await call(),['drive_square',{op:'args',args:[2,sum]}]);

  // Change it: a new name, the first input renamed, the second one gone, a third one added.
  const edit = async () => {
    await page.evaluate(() => editor.own.edit(editor.workspace.getBlocksByType('ev_define')[0]));
    await page.waitForSelector('#own');
  };
  await edit();
  await page.fill('#ownName','go around');
  await page.locator('#ownInputs button').first().click();
  await page.click('#ownAdd');
  await page.keyboard.type('times');
  await page.click('#ownDone');
  await closed();
  assert.deepEqual(await call(),['go_around',{op:'args',args:[sum,1]}]);
  await edit();
  await page.locator('#ownInputs input').first().fill('power');
  await page.click('#ownDone');
  await closed();
  assert.deepEqual((await read()).find(b => b.op === 'define').args,['go_around','power, times']);
  for (let i=0; i<2; ++i) await page.evaluate(() => editor.workspace.undo(false));
  assert.deepEqual(await call(),['drive_square',{op:'args',args:[2,sum]}]);
  for (let i=0; i<2; ++i) await page.evaluate(() => editor.workspace.undo(true));
  assert.deepEqual(await call(),['go_around',{op:'args',args:[sum,1]}]);

  // The real pencil opens the same window.
  await page.locator('#canvas .rainbow image').first().click();
  assert.equal(await page.inputValue('#ownName'),'go_around');
  await page.click('#ownCancel');

  // A rename follows into the inputs used inside the block.
  const wait = async () => (await read()).find(b => b.op === 'define').body[0].args[0];
  assert.deepEqual(await wait(),{op:'variable',args:['side']});
  const type = require('./type-python.cjs');
  await click('python');
  await type(page,'def double(n):\n    return n * 2\n\ndef hello():\n    robot.beep(440, 1)\n\nhello()\nx = double(4)\n');
  await click('blocks');
  const ops = JSON.stringify(await read());
  assert.match(ops,/"op":"result","args":\["double",4\]/);
  assert.match(ops,/"op":"call","args":\["hello",""\]/);
  await edit();
  await page.locator('#ownInputs input').first().fill('number');
  await page.click('#ownDone');
  await closed();
  assert.match(JSON.stringify(await read()),/"op":"multiply","args":\[\{"op":"variable","args":\["number"\]\},2\]/);
  assert.deepEqual((await drawer()).map(row => row[0]).slice(0,3),['ev_result','ev_variable','ev_call']);
  await shot('6-result');

  // A lesson saved before the slots existed.
  await page.evaluate(() => {
    const text = VALUE => ({shadow:{type:'lit_string',fields:{VALUE}}});
    editor.restore({blocks:{languageVersion:0,blocks:[
      {type:'ev_define',x:20,y:20,fields:{A0:'greet',A1:'who, sign'}},
      {type:'ev_start',x:20,y:200,next:{block:{type:'ev_call',fields:{A0:'greet'},
        inputs:{A1:{...text('Hi'),block:{type:'ev_args',inputs:{A0:text('Ada'),A1:text('!')}}}}}}}]}});
  });
  assert.deepEqual(await call(),['greet',{op:'args',args:['Ada','!']}]);
  // The whole workspace survives saving and a change of language.
  await page.evaluate(() => editor.restore(editor.snapshot()));
  await page.evaluate(() => { $('language').value = 'de'; $('language').onchange(); });
  await done();
  assert.deepEqual(await call(),['greet',{op:'args',args:['Ada','!']}]);
  await page.evaluate(() => { $('language').value = 'en'; $('language').onchange(); });
  await done();

  // A visit to the blocks changes only the line that was changed there.
  await click('python');
  const events = '# Two stacks\nwith robot.start():\n    robot.led("green")\n\n    robot.wait(0.5)   # half\n\n'+
    'with robot.when_touch(1, "pressed"):\n    robot.beep(1000, 1)\n';
  await type(page,events);
  await click('blocks');
  await page.evaluate(() => editor.workspace.getAllBlocks().find(b => b.type === 'ev_beep')
    .getInputTargetBlock('A0').setFieldValue(800,'VALUE'));
  await click('python');
  assert.equal(await page.inputValue('#code'),events.replace('1000','800'));

  // Python that has no block stays in Python, and is saved with the lines that other editors need.
  const typed = 'for i in range(3):\n    print(i)   # count\n    if i == 1: break\n';
  await type(page,typed);
  await page.click('#blocks');
  await page.waitForSelector('#mismatch');
  assert.match(await page.textContent('#mismatchText'),/print\(\), break/);
  await shot('7-only-python');
  await page.click('#mismatchStay');
  await done();
  assert.equal(await page.getAttribute('#python','aria-pressed'),'true');
  await click('save');
  assert.match(exported,/^from studio import classroom/);
  assert.ok(exported.includes(typed.trimEnd().replace(/^/gm,'    ')));
  await click('simulate');
  assert.match(await page.textContent('#events'),/text.*1/);

  // A phone has room for the window.
  await page.setViewportSize({width:360,height:640});
  await page.evaluate(() => editor.own.make());
  for (let i=0; i<4; ++i) await page.click('#ownAdd');
  const box = await page.locator('#own').boundingBox();
  assert.ok(box.x >= 0 && box.x+box.width <= 360 && box.y >= 0 && box.y+box.height <= 640);
  await shot('8-phone');
  assert.deepEqual(errors,[]);
  console.log('My Blocks made, used, changed, undone and matched with Python.');
})().catch(async error => {
  console.error(error);
  await page?.screenshot({path:'/tmp/own-fail.png'}).catch(() => {});
  process.exitCode = 1;
}).finally(async () => { await browser?.close(); proc.kill(); });
