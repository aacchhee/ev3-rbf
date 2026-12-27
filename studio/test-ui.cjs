// Exercise the real, local Blockly build against a Python subprocess. No device methods.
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
const methods = [];
const guideLanguages = [];
createInterface({input:proc.stdout}).on('line',line => waiting.shift()(line));
let browser, page, file;
(async () => {
  browser = await chromium.launch({channel:process.platform === 'win32' ? 'msedge' : 'chromium',
                                   args:['--disable-background-networking']});
  const errors = [];
  const context = await browser.newContext({viewport:{width:1250,height:800}});
  page = await context.newPage();
  page.setDefaultTimeout(7000);
  page.on('pageerror',e => { console.error(e); errors.push(e.message); });
  page.on('dialog', dialog => dialog.accept());
  page.on('request', req => {
    if (/^https?:/.test(req.url())) errors.push(req.url());
  });
  await page.context().setOffline(true);
  await page.exposeFunction('nativeRequest', raw => {
    const req = JSON.parse(raw);
    methods.push(req.method);
    if (req.method === 'guide') { guideLanguages.push(req.language); return '{}'; }
    if (req.method === 'export') { file = req.source; return '{}'; }
    if (req.method === 'open') return JSON.stringify({source:file});
    assert.ok(['init','check','problems','convert','wrap','unwrap','compile','simulate','practice'].includes(req.method));
    return new Promise(resolve => {waiting.push(resolve);proc.stdin.write(raw+'\n');});
  });
  await page.addInitScript(() => { window.pywebview = {api:{request:window.nativeRequest}}; });
  await page.goto(pathToFileURL(path.resolve('dist/editor/index.html')).href);
  await page.waitForSelector('#play:enabled');
  // One row above the program at every size. What does not fit is in the menu.
  const asOpened = page.viewportSize();
  for (const width of [1600,1300,1100,900,600,360]) {
    await page.setViewportSize({width,height:700});
    await page.waitForTimeout(150);
    assert.deepEqual(await page.evaluate(() => {
      const bar = document.querySelector('header');
      return [bar.scrollWidth <= bar.clientWidth, bar.offsetHeight < 64,
        document.querySelector('main').getBoundingClientRect().top <= bar.getBoundingClientRect().bottom + 1];
    }),[true,true,true],`one row at ${width}`);
    assert.equal(await page.evaluate(() => $('sample').closest('header') !== null),width >= 1300);
  }
  await page.setViewportSize(asOpened);
  const done = () => page.waitForFunction(() => !busy);
  const reveal = async id => {
    await page.waitForFunction(() => document.documentElement.classList.contains('narrow') ===
      (innerWidth / Number(getComputedStyle(document.documentElement).getPropertyValue('--size')) < 1000 ||
       innerHeight / Number(getComputedStyle(document.documentElement).getPropertyValue('--size')) < 450));
    if (await page.isVisible('#'+id)) return;
    if (await page.isVisible('#menu')) await page.click('#menu');
  };
  const click = async id => { await reveal(id); await page.click('#'+id); await done(); };
  const status = () => page.textContent('footer');
  await click('simulate');
  assert.match(await page.textContent('#events'),/523 Hz.*784 Hz/);
  await page.waitForFunction(()=>!playing);
  assert.match(await page.getAttribute('#screen','aria-label'),/523 Hz.*784 Hz/);
  assert.match(await page.textContent('#cue'),/523 Hz.*784 Hz/);
  assert.equal(await page.locator('[data-robot]:disabled').count(),2);
  await page.click('#play');
  assert.ok(await page.isVisible('#pair'));
  await page.click('#pair [value=cancel]');
  await done();
  assert.ok(await page.evaluate(()=>document.querySelector('header').scrollWidth<=innerWidth));
  await click('simulate');
  await click('simulate');
  assert.equal(await page.textContent('#cue'),'Simulation stopped');
  await click('compile');
  assert.match(await status(),/84 bytes/);
  await page.screenshot({path:'desktop.png'});
  const beforeGuide = await page.evaluate(()=>JSON.stringify(editor.read()));
  await click('guides');
  assert.deepEqual(guideLanguages,['en']);
  assert.equal(await page.evaluate(()=>JSON.stringify(editor.read())),beforeGuide);
  const book = await context.newPage();
  try {
    await book.goto(pathToFileURL(path.resolve('dist/editor/build.html')).href);
    await require('./test-guides.cjs')(book);
  } finally { await book.close(); }
  await require('./test-review.cjs')({page, click, methods});
  const dimensions = () => page.evaluate(() => {
    const rect = s => document.querySelector(s).getBoundingClientRect();
    return {
      label:rect('.blocklyToolboxCategoryLabel').height,
      row:rect('.blocklyToolboxCategory').height,
      trash:rect('.blocklyTrash').height,
      button:rect('#play').height,
      block:rect('.blocklyBlockCanvas .blocklyDraggable').height,
      scale:editor.workspace.scale
    };
  });
  const base = await dimensions();
  for (let i=0; i<4; ++i) await click('larger');
  const enlarged = await dimensions();
  for (const k of Object.keys(base)) assert.ok(enlarged[k] > base[k]*1.8, k+' must enlarge');
  assert.ok(await page.evaluate(() => {
    const bin = document.querySelector('.blocklyTrash').getBoundingClientRect();
    return bin.x < innerWidth && bin.y < innerHeight && bin.y > 0;
  }));
  await page.screenshot({path:'large.png'});
  await page.keyboard.press('Escape');
  assert.equal(await page.isVisible('#tools'),false);
  await page.locator('.blocklyToolboxCategory').filter({hasText:'My Blocks'}).click();
  await page.waitForSelector('.blocklyFlyout .blocklyFlyoutButton');
  assert.ok(await page.evaluate(() => editor.workspace.getFlyout().getWorkspace().scale > 1.8));
  await click('palette');
  await click('palette');
  await page.keyboard.press('Control+Equal');
  await click('larger');
  await page.reload();
  await page.waitForSelector('#play:enabled');
  assert.equal(await page.textContent('#scale'),'300%');
  await page.setViewportSize({width:820,height:600});
  await page.locator('.blocklyToolboxCategory').filter({hasText:'Movement'}).click();
  await page.waitForFunction(() => $('surface').scrollWidth > $('surface').clientWidth);
  await page.screenshot({path:'largest.png'});
  await page.locator('#pan').press('End');
  // Wait past Blockly's focusout and the next drawer layout.
  await page.evaluate(() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(()=>resolve()))));
  assert.ok(await page.evaluate(() => !$('pan').hidden && $('surface').scrollLeft > 0 &&
    editor.workspace.getFlyout().isVisible()));
  await page.locator('#pan').press('Home');
  await click('palette');
  await click('python');
  assert.equal(await page.evaluate(() => getComputedStyle($('code')).fontSize),'48px');
  await page.click('#fewer');
  assert.equal(await page.evaluate(() => getComputedStyle($('code')).fontSize),'36px');
  // The fit button makes way on a bar this small.
  await page.click('#more');
  assert.equal(await page.evaluate(() => getComputedStyle($('code')).fontSize),'48px');
  await click('simulate');
  assert.match(await page.textContent('#events'),/523 Hz/);
  await click('close');
  await page.keyboard.press('Control+0');
  assert.equal(await page.textContent('#scale'),'100%');
  await page.setViewportSize({width:1250,height:800});
  await click('blocks');
  await click('palette');
  await click('python');
  const initial = await page.inputValue('#code');
  assert.match(initial,/^robot\.volume\(20\)\n/);
  await page.locator('#pythonEditor .view-line').first().waitFor();
  assert.ok(await page.locator('#pythonEditor .view-line span').evaluateAll(spans=>
    new Set(spans.map(span=>getComputedStyle(span).color)).size>=3));
  await require('./type-python.cjs')(page,'if robot.pressed(1):');
  await page.keyboard.press('End');
  await page.keyboard.press('Enter');
  const indented=await page.inputValue('#code');
  assert.equal(indented,'if robot.pressed(1):\n    ');
  // One paste creates one undo stop. IME input can split a line at punctuation.
  await require('./type-python.cjs')(page,'robot.wait(0.1)',false);
  assert.equal(await page.inputValue('#code'),'if robot.pressed(1):\n    robot.wait(0.1)');
  await page.keyboard.press('Control+z');
  assert.equal(await page.inputValue('#code'),indented);
  await require('./type-python.cjs')(page,'if robot.pressed(1):\n  robot.wait(0.1)');
  await page.click('#problems .bar');
  await page.locator('#problems').filter({hasText:'four spaces'}).waitFor();
  await page.click('#problems .bar');
  await page.locator('#pythonEditor .squiggly-warning').first().waitFor();
  assert.match(await page.inputValue('#code'),/\n  robot\.wait/);
  await require('./type-python.cjs')(page,'import os');
  const refused = async id => {
    await reveal(id);
    await page.click('#'+id);
    await page.waitForSelector('#mismatch[open]');
    assert.equal(await page.isVisible('#mismatchSkip'),false);
    await page.click('#mismatchStay');
    await done();
  };
  await refused('blocks');
  assert.equal(await page.inputValue('#code'),'import os');
  assert.equal(await page.textContent('#problems .count'),'1');
  assert.equal(await page.isVisible('#problems .row'),false);
  await page.click('#problems .bar');
  assert.match(await page.textContent('#problems .row'),/Line 1.*The EV3 has no os/);
  await page.click('#problems .bar');
  await require('./type-python.cjs')(page,initial.replace('523','600'));
  await click('blocks');
  await click('simulate');
  assert.match(await page.textContent('#events'),/600 Hz/);
  await click('save');
  assert.match(file,/^from studio import classroom[^]*600/);
  await click('open');
  assert.equal(await page.inputValue('#code'),initial.replace('523','600'));
  await page.reload();
  await page.waitForSelector('#play:enabled');
  assert.equal(await page.inputValue('#code'),initial.replace('523','600'));
  // The virtual brick stands beside the code where both fit, and a simulation opens it elsewhere.
  const brick = () => page.isVisible('#screen');
  await page.setViewportSize({width:920,height:620});
  await page.waitForFunction(() => !document.documentElement.classList.contains('drawer'));
  assert.ok(await brick());
  await page.setViewportSize({width:880,height:620});
  await page.waitForFunction(() => document.documentElement.classList.contains('drawer'));
  assert.ok(!await brick());
  for (const id of ['compile','simulate']) assert.ok(await page.isVisible('#'+id));
  await reveal('sample');
  await page.selectOption('#sample','touch');
  await done();
  await click('inspect');
  await page.click('summary');
  await page.selectOption('#sensorFields select:first-of-type','1');
  await click('simulate');
  assert.match(await page.textContent('#events'),/Hello!/);
  await click('close');
  await page.screenshot({path:'tablet.png'});
  await page.setViewportSize({width:400,height:750});
  await reveal('sample');
  await page.selectOption('#sample','message');
  await done();
  await click('python');
  assert.match(await page.inputValue('#code'),/broadcast_wait/);
  await click('blocks');
  await click('simulate');
  assert.match(await page.textContent('#events'),/smile/);
  await click('close');
  await page.screenshot({path:'phone.png'});
  await page.setViewportSize({width:1360,height:840});
  const language = async id => {
    await reveal('language');
    await page.selectOption('#language',id);
    await done();
    assert.equal(await page.getAttribute('html','lang'),id);
  };
  const asPython = async () => page.inputValue('#code');
  // A saved file has the lines around the lesson that other Python editors need.
  const framed = text => 'from studio import classroom, ClassroomRobot\n\n\n@classroom\ndef lesson(robot: ClassroomRobot):\n'+
    text.trimEnd().replace(/^(?=.)/gm,'    ')+'\n\n\nif __name__ == "__main__":\n    lesson.run()\n';
  await click('python');
  const edited = '# Føler · Датчик · Gerät\n'+initial.replace('523, 0.15)','523, 0.15)  # пуск');
  await require('./type-python.cjs')(page,edited);
  await click('save');
  assert.equal(file,framed(edited));
  await language('ru');
  assert.equal(await asPython(),edited);
  await click('blocks');
  assert.match((await page.textContent('#canvas')).replaceAll('\u00a0',' '),/когда программа запущена/);
  await click('save');
  assert.equal(file,framed(edited));
  await page.screenshot({path:'russian.png'});
  const target = {nb:'når programmet starter',de:'wenn das Programm startet',en:'when program starts'};
  for (const id of ['nb','de','en']) {
    await language(id);
    assert.ok(((await page.textContent('#canvas')).replaceAll('\u00a0',' ')).includes(target[id]));
    await click('save');
    assert.equal(file,framed(edited));
  }
  await page.evaluate(() => {
    const volume = editor.workspace.getTopBlocks()[0].getNextBlock();
    volume.getNextBlock().getInputTargetBlock('A0').setFieldValue(629,'VALUE');
    volume.dispose(true);
  });
  await click('python');
  assert.equal(await asPython(),edited.replace('523','629').replace('robot.volume(20)\n',''));
  const beforeError = await page.evaluate(() => editor.read());
  const complex = '# keep\nimport os\nx = os.name\n';
  await require('./type-python.cjs')(page,complex);
  await page.waitForSelector('#problems:not([hidden])');
  await language('de');
  await refused('blocks');
  assert.match(await page.textContent('#problems'),/Probleme/);
  assert.equal(await asPython(),complex);
  assert.deepEqual(await page.evaluate(() => editor.read()),beforeError);
  await click('save');
  assert.equal(file,complex);
  await require('./type-python.cjs')(page,initial);
  await click('blocks');
  assert.equal(await page.isVisible('#warning'),false);
  assert.equal(await page.isVisible('#problems'),false);
  // A new language keeps the zoom and shows the start of the program beside the palette.
  const placed = () => page.evaluate(() => {
    const [start] = editor.workspace.getTopBlocks(true), box = start.getSvgRoot().querySelector('.blocklyPath').getBoundingClientRect();
    const canvas = document.getElementById('canvas').getBoundingClientRect();
    const gap = box.left-document.querySelector('.blocklyToolbox').getBoundingClientRect().right;
    // One cell of the grid.
    return {scale:editor.workspace.scale, inside:Math.abs(gap-22*editor.workspace.scale) < 2 &&
      box.top >= canvas.top && box.right <= canvas.right && box.bottom <= canvas.bottom};
  });
  const shift = by => page.evaluate(by => editor.workspace.getTopBlocks(true)[0].moveBy(by,by),by);
  for (const [scale,away] of [[1.6,0],[.6,0],[1.3,-900],[1,1800]]) {
    await shift(away);
    for (const id of ['nb','ru','en','de']) {
      const inPython = id === 'ru' || id === 'de';
      await page.evaluate(scale => { editor.workspace.setScale(scale); editor.workspace.scroll(-300,-200); },scale);
      if (inPython) await click('python');
      await language(id);
      if (inPython) await click('blocks');
      await page.waitForTimeout(150);
      assert.deepEqual(await placed(),{scale,inside:true},[id,scale,away].join(' '));
    }
    await shift(-away);
  }
  await page.evaluate(() => { editor.workspace.setScale(.95); editor.home(); });
  // Each program keeps its own contents, name and unsaved mark.
  const tabs = () => page.locator('.tab button:first-child').allTextContents();
  while (await page.locator('.tab').count() > 1) await page.locator('.closeTab').last().click();
  assert.equal(await page.isVisible('#tabs'),false);
  const first = await page.evaluate(() => JSON.stringify(editor.read()));
  await page.evaluate(() => files.saved('first.py'));
  await click('new');
  assert.deepEqual(await tabs(),['first.py','my_lesson.py']);
  assert.equal(await page.evaluate(() => editor.read()[0].body.length),0);
  await reveal('sample');
  await page.selectOption('#sample','touch');
  await done();
  assert.deepEqual(await tabs(),['first.py','my_lesson.py','touch.py']);
  await page.locator('.tab button').filter({hasText:'first.py'}).click();
  assert.equal(await page.evaluate(() => JSON.stringify(editor.read())),first);
  await page.evaluate(() => editor.workspace.getBlocksByType('ev_beep')[0].getInputTargetBlock('A0').setFieldValue(700,'VALUE'));
  await page.locator('.tab.current button').filter({hasText:'• first.py'}).click();
  await page.fill('.tab input','Über/uns');
  await page.keyboard.press('Enter');
  assert.deepEqual(await tabs(),['• Über uns.py','my_lesson.py','touch.py']);
  await page.reload();
  await page.waitForSelector('#play:enabled');
  assert.deepEqual(await tabs(),['• Über uns.py','my_lesson.py','touch.py']);
  await page.locator('.tab button').filter({hasText:'touch.py'}).click();
  assert.equal(await page.evaluate(() => editor.read()[0].body[0].op),'if_else');
  await page.locator('.tab button').filter({hasText:'Über uns.py'}).click();
  await click('save');
  assert.match(file,/beep\(700/);
  assert.deepEqual(await tabs(),['Über uns.py','my_lesson.py','touch.py']);
  await page.locator('.closeTab').nth(1).click();
  await page.locator('.closeTab').nth(1).click();
  assert.equal(await page.isVisible('#tabs'),false);
  await page.evaluate(() => editor.workspace.getBlocksByType('ev_beep')[0].getInputTargetBlock('A0').setFieldValue(523,'VALUE'));
  // Loose blocks have no Python. Switching must ask, mark them, and never drop them.
  const attached = await page.evaluate(() => {
    const program = JSON.stringify(editor.read());
    for (const type of ['ev_wait','lit_number']) {
      const b = editor.workspace.newBlock(type);
      b.initSvg(); b.render(); b.moveBy(420,type === 'ev_wait' ? 40 : 160);
    }
    return program;
  });
  await page.click('#python');
  assert.match(await page.textContent('#mismatchText'),/: 2\./);
  await page.click('#mismatchStay');
  await done();
  assert.equal(await page.locator('#canvas .loose').count(),2);
  assert.equal(await page.getAttribute('#blocks','aria-pressed'),'true');
  await page.click('#python');
  await page.click('#mismatchSkip');
  await done();
  const typed = (await asPython()).replace('523','  611');
  await require('./type-python.cjs')(page,typed);
  await click('blocks');
  assert.equal(await page.evaluate(() => editor.loose().length),2);
  assert.equal(await page.evaluate(() => JSON.stringify(editor.read(true))),attached.replace('523','611'));
  await page.evaluate(() => editor.loose().forEach(b => b.dispose()));
  await click('python');
  assert.equal(await asPython(),typed);
  await require('./type-python.cjs')(page,initial);
  await click('blocks');
  const sweep = () => page.evaluate(async () => {
    const {blocks} = await send('init');
    const start = body => [{op:'start', args:[], body}];
    for (const [op, {kind,args}] of Object.entries(blocks)) {
      const b = {op, args:Object.values(args).map(x => Array.isArray(x) ? x[0] :
        typeof x === 'string' && x.startsWith('@') ? x.slice(1) : x)};
      if (['hat','loop','branch'].includes(kind)) b.body = [{op:'wait',args:[1]}];
      if (kind === 'branch') b.otherwise = [{op:'clear',args:[]}];
      const program = kind === 'hat' ? [b] : start(['bool','value'].includes(kind) ?
        [{op:'set',args:['result', b]}] : [b]);
      editor.load(program);
      const actual = editor.read();
      if (JSON.stringify(actual) !== JSON.stringify(program)) throw Error(op+' was changed by Blockly');
    }
    const toolbox = editor.workspace.getToolbox();
    for (const item of toolbox.getToolboxItems()) toolbox.setSelectedItem(item);
    return Object.keys(blocks).length;
  });
  let count = 0;
  for (const id of ['nb','ru','de','en']) {
    await language(id);
    count += await sweep();
  }
  assert.equal(count,472);
  assert.deepEqual(errors,[]);
  console.log(count+' blocks round-tripped. Desktop, tablet and phone passed offline.');
})().catch(async error => {
  console.error(error);
  if (page) console.error(await page.textContent('footer').catch(() => 'No footer'));
  process.exitCode = 1;
}).finally(async () => { proc.kill(); if (browser) await browser.close(); });
