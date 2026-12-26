// Regression cases for PR #22. Exercise actual Blockly menus and saved workspace data.
const assert = require('node:assert/strict');

module.exports = async function review({page, click, methods}) {
  const failures = [];
  const original = await page.evaluate(() => {
    const beep = editor.workspace.getTopBlocks()[0].getNextBlock().getNextBlock();
    beep.getSvgRoot().setAttribute('data-test','first-tone');
    return editor.snapshot();
  });
  await page.locator('[data-test=first-tone] > .blocklyPath').first()
    .click({button:'right',position:{x:8,y:17}});
  const menu = page.locator('.blocklyContextMenu:visible');
  await menu.waitFor();
  const labels = (await menu.innerText()).replaceAll('\u00a0',' ');
  assert.match(labels,/Duplicate/i);
  if (/Add Comment|Disable Block/i.test(labels)) failures.push('Unsupported menu entries: '+labels);
  await page.keyboard.press('Escape');

  for (const kind of ['disabled','comment']) {
    const snapshot = await page.evaluate(({original,kind}) => {
      editor.restore(original);
      const beep = editor.workspace.getTopBlocks()[0].getNextBlock().getNextBlock();
      if (kind === 'disabled') beep.setDisabledReason(true,'MANUALLY_DISABLED');
      else beep.setCommentText('Behold dette! ü');
      const saved = editor.snapshot();
      localStorage.setItem('lesson-v1',JSON.stringify({blocks:saved,python:false,code:''}));
      return saved;
    },{original,kind});
    // Reopen the same saved data through the normal boot path.
    await page.reload();
    await page.waitForSelector('#play:enabled');
    const verify = () => page.evaluate(() => {
      const beep = editor.workspace.getTopBlocks()[0].getNextBlock().getNextBlock();
      return {disabled:!beep.isEnabled(),note:beep.getCommentText()};
    });
    const restored = await verify();
    if (kind === 'disabled') assert.ok(restored.disabled);
    else assert.equal(restored.note,'Behold dette! ü');
    assert.ok(JSON.stringify(snapshot).includes(kind === 'disabled' ? 'MANUALLY_DISABLED' : 'Behold dette!'));
    for (const id of ['simulate','compile','save','convert']) {
      const index = methods.length;
      await click(id);
      const invoked = methods.slice(index);
      const message = await page.textContent('footer');
      if (invoked.length || !await page.isVisible('footer.error') || !message.toLowerCase().includes(kind)) {
        failures.push(kind+' / '+id+' called '+invoked.join(',')+' and reported '+message);
      }
      assert.deepEqual(await verify(),restored);
    }
    await page.evaluate(data => {
      localStorage.setItem('lesson-v1',JSON.stringify({blocks:data,python:false,code:''}));
    },original);
    await page.reload();
    await page.waitForSelector('#play:enabled');
  }

  await click('python');
  await require('./type-python.cjs')(page,'while not robot.pressed(1):\n    robot.wait(0.1)\nrobot.beep(523, 0.1)');
  await page.evaluate(() => { $('limit').value = 60; });
  for (const language of ['nb','de','ru','en']) {
    if (!await page.isVisible('#language')) await page.click('#menu');
    await page.selectOption('#language',language);
    await page.waitForFunction(() => !busy);
    for (const [body,limit] of [['robot.wait(0.1)',500],['robot.move("forward",0.02,"seconds")',100]]) {
      await require('./type-python.cjs')(page,'while not robot.pressed(1):\n    '+body+'\nrobot.beep(523, 0.1)');
      await click('compile');
      const compiled = await page.textContent('footer');
      assert.ok(compiled.includes(await page.evaluate(limit => t('untilNotice',{step:1,limit}),limit)),compiled);
      assert.ok(compiled.includes(String(limit)));
      await click('simulate');
      assert.ok(await page.isVisible('footer.error'));
      const result = await page.textContent('footer');
      assert.equal(result,await page.evaluate(limit => t('untilFault',{limit}),limit));
      assert.ok(result.includes(String(limit)));
      if (language === 'en') assert.equal(result,'Loop limit hit ('+limit+')');
    }
    await require('./type-python.cjs')(page,'while not robot.pressed(1):\n    robot.wait(.01)\n'+
      'while not robot.pressed(2):\n    robot.move("forward",.05,"seconds")');
    await click('compile');
    const preview = await page.textContent('footer');
    for (const row of [{step:1,limit:500},{step:4,limit:100}]) {
      assert.ok(preview.includes(await page.evaluate(r => t('untilNotice',r),row)));
    }
    const keyword = {en:'Add a wait', nb:'vent', de:'Warte', ru:'ожид'}[language];
    const fast = 'while not robot.pressed(1):\n    level = robot.reflection(3)\nrobot.beep(523,.1)';
    await require('./type-python.cjs')(page,fast);
    await page.waitForFunction(word => !$('warning').hidden &&
      $('warning').textContent.toLowerCase().includes(word.toLowerCase()),keyword);
    const advice = await page.textContent('#warning');
    // A warning must allow conversion, simulation and compilation in either view.
    await click('blocks');
    await click('compile');
    assert.ok((await page.textContent('footer')).includes(advice));
    await page.evaluate(() => { $('limit').value = 1; });
    await click('simulate');
    assert.ok((await page.textContent('#events')).includes(advice));
    await page.waitForFunction(()=>!playing);
    await page.evaluate(() => { $('limit').value = 60; });
    await click('simulate');
    assert.ok(await page.isVisible('footer.error'));
    assert.ok(await page.isVisible('#warning'));
    assert.ok((await page.textContent('#warning')).includes(advice));
    await click('python');
    await require('./type-python.cjs')(page,'n = 0\nwhile not robot.pressed(1):\n    n += 1\n    robot.led("red")\n    robot.beep(440,.05)\n    robot.wait(.1)');
    await click('compile');
    assert.match(await page.textContent('footer'),/500/);
    assert.equal(await page.isVisible('#warning'),false);
  }
  await click('blocks');
  // Let Blockly lay out the workspace, then change only the banner height.
  const checkFit = async name => {
    const [clipped, bin] = await page.evaluate(async () => {
      await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)));
      const rect = s => document.querySelector(s).getBoundingClientRect();
      return [rect('.blocklySvg').bottom - rect('#canvas').bottom,
              rect('.blocklyTrash').bottom - rect('footer').top];
    });
    if (Math.abs(clipped) > 1 || bin > 1) failures.push({name,clipped,bin});
  };
  for (const [width,height] of [[1250,800],[800,1100],[390,780]]) {
    await page.setViewportSize({width,height});
    await page.evaluate(async () => {
      const source = 'while not robot.pressed(1):\n    level = robot.reflection(3)';
      editor.load((await send('convert',{source})).program);
    });
    await page.waitForSelector('#warning:visible');
    await checkFit(width+' with advice');
    const jumped = await page.evaluate(async () => {
      const banner = $('warning');
      let hidden = false;
      const observer = new MutationObserver(() => { hidden ||= banner.hidden; });
      observer.observe(banner,{attributes:true,attributeFilter:['hidden']});
      editor.workspace.getTopBlocks()[0].moveBy(5,0);
      await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)));
      observer.disconnect();
      return hidden;
    });
    if (jumped) failures.push(width+' lost advice while moving a block');
    await page.evaluate(async () => editor.load((await send('init')).program));
    await page.waitForSelector('#warning',{state:'hidden'});
    await checkFit(width+' after clearing advice');
  }
  await page.setViewportSize({width:1250,height:800});
  await page.evaluate(data => {
    localStorage.setItem('lesson-v1',JSON.stringify({blocks:data,python:false,code:''}));
  },original);
  await page.reload();
  await page.waitForSelector('#play:enabled');
  assert.deepEqual(failures,[]);
};
