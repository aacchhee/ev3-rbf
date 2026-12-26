// Ask AI against a pretend provider. Nothing leaves this computer.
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
const waiting = [], asked = [];
createInterface({input:proc.stdout}).on('line',line => waiting.shift()(line));
let browser, answer;
(async () => {
  browser = await chromium.launch({channel:process.platform === 'win32' ? 'msedge' : 'chromium'});
  const page = await browser.newPage({viewport:{width:1250,height:800}});
  page.setDefaultTimeout(7000);
  const errors = [];
  page.on('pageerror',e => errors.push(e.message));
  await page.route(/^https?:/,route => {
    const request = route.request();
    if (!request.url().startsWith('https://ai.example/v1/')) { errors.push(request.url()); return route.abort(); }
    const headers = {'Access-Control-Allow-Origin':'*','Access-Control-Allow-Headers':'authorization, content-type'};
    if (request.method() === 'OPTIONS') return route.fulfill({status:204,headers});
    asked.push({key:request.headers().authorization,...request.postDataJSON()});
    return route.fulfill({headers,contentType:'application/json',
      body:JSON.stringify({choices:[{message:{role:'assistant',content:answer},finish_reason:'stop'}]})});
  });
  await page.exposeFunction('nativeRequest',raw => new Promise(resolve => {
    waiting.push(resolve);
    proc.stdin.write(raw+'\n');
  }));
  await page.addInitScript(() => { window.pywebview = {api:{request:window.nativeRequest}}; });
  await page.goto(pathToFileURL(path.resolve('dist/editor/index.html')).href);
  await page.waitForSelector('#play:enabled');
  const python = async source => {
    await page.evaluate(async source => {
      if (!python) switchTo(true);
      $('code').value = source;
      window.PythonEditor.display(true,'code');
      await checkSource();
    },source);
    if (await page.getAttribute('#problems .bar','aria-expanded') === 'false') await page.click('#problems .bar');
  };
  // The library stays out of the way until somebody asks. Without a provider, asking opens its settings.
  assert.equal(await page.evaluate(() => typeof AIFeedback),'undefined');
  await python('robot.led("red")\nrobot.beep(120, 0.2)\nrobot.wait(1)');
  await page.click('#problems .ask');
  await page.waitForSelector('#ai-feedback-settings[open]');
  assert.equal(await page.isVisible('#ai-feedback-generatorModel'),false);
  await page.fill('#ai-feedback-base-url','https://ai.example/v1');
  await page.fill('#ai-feedback-settings input[type=password]','pretend');
  await page.fill('#ai-feedback-model','teacher');
  await page.locator('#ai-feedback-settings .ai-feedback-settings-grid>.ai-feedback-button:last-of-type').click();
  await page.waitForSelector('#ai-feedback-settings[open]',{state:'hidden'});
  assert.equal(asked.length,0);

  answer = 'The tone in [[2]] is too low. Try 300.';
  await page.click('#problems .ask');
  await page.waitForSelector('#problems .answer .place');
  assert.match(await page.textContent('#problems .answer'),/The tone in Line 2 is too low/);
  assert.equal(asked[0].key,'Bearer pretend');
  let sent = JSON.parse(asked[0].messages[1].content);
  assert.match(sent.responses[0].value,/^2: robot\.beep\(120, 0\.2\)$/m);
  assert.match(sent.evidence[0].text,/^Line 2: The EV3 can't play this tone/);
  // An answer stays while its problem does, and goes with it.
  await python('robot.led("red")\nrobot.beep(120, 0.2)\nrobot.wait(2)');
  assert.equal(await page.locator('#problems .answer .place').count(),1);
  await python('robot.led("red")\nrobot.beep(320, 0.2)\nrobot.wait(4000)');
  assert.equal(await page.locator('#problems .answer .place').count(),0);

  // Block users read about blocks, in their language, whatever the provider writes.
  for (const [language,words] of [['en','write Hi on line 13'],['de','Hi in Zeile 13 schreiben'],['ru','Hi'],['nb','Hi']]) {
    await page.evaluate(async language => {
      $('language').value = language;
      await $('language').onchange();
      editor.load((await send('convert',{source:'robot.led("red")\nfor _ in range(2):\n    robot.write("Hi", 13)'})).program);
      switchTo(false);
      // Blockly reports the new blocks a moment later.
      await new Promise(resolve => setTimeout(resolve,300));
      await $('compile').onclick();
    },language);
    await page.waitForSelector('#warning .ask');
    answer = 'Take out [[4]]. Use `robot.led("red")` instead. [[99]]';
    const before = asked.length;
    await page.click('#warning .ask');
    await page.waitForSelector('#warning .answer .place');
    const [system,user] = asked[before].messages.map(m => m.content);
    const material = JSON.parse(user);
    assert.match(system,/Never show or mention Python/);
    assert.doesNotMatch(user,/robot\.|def |range\(|import |forever\(/);
    assert.match(material.responses[0].value,/^4\. {5}\S/m);
    assert.match(material.evidence[0].text,/^Block 4: /);
    assert.equal((await page.textContent('#warning .answer .place')).includes(words),true);
    const shown = await page.textContent('#warning .answer');
    assert.doesNotMatch(shown,/robot\.|\[\[|\(/);
    assert.ok(shown.includes(await page.evaluate(() => problems.label('led'))));
    // Follow the advice: the red outline goes, the answer stays until it is closed.
    await page.click('#warning .place');
    assert.equal(await page.locator('#canvas .problem').count(),1);
    await page.evaluate(() => editor.workspace.getBlocksByType('ev_write')[0].dispose(true));
    await page.waitForFunction(() => !document.querySelector('#canvas .problem'));
    assert.equal(await page.isVisible('#warning .answer'),true);
    await page.click('#warning .close');
    assert.equal(await page.isVisible('#warning'),false);
  }
  // Copying the question into a chat remains possible. A chat cannot turn numbers into links.
  await page.evaluate(() => AIFeedback.saveConfig({...AIFeedback.loadConfig(),mode:'copy'}));
  await page.evaluate(() => { $('language').value = 'en'; return $('language').onchange(); });
  await python('robot.wiat(1)');
  const before = asked.length;
  await page.click('#problems .ask');
  await page.waitForSelector('#problems .ai-feedback-prompt');
  assert.doesNotMatch(await page.textContent('#problems .ai-feedback-prompt'),/\[\[/);
  assert.equal(asked.length,before);
  const missing = await page.evaluate(() => Object.keys(AIFeedback.locales.en).filter(k =>
    !AIFeedback.locales.ru[k] && !/^correct|image|updateFeedback/i.test(k)));
  if (missing.length) console.log('Shown in English to Russian readers: '+missing.join(', '));
  assert.deepEqual(errors,[]);
  console.log('AI help passed against a pretend provider.');
})().catch(e => { console.error(e); process.exitCode = 1; }).finally(async () => { await browser?.close(); proc.kill(); });
