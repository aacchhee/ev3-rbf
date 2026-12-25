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
    await page.waitForSelector('#simulate:enabled');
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
    await page.waitForSelector('#simulate:enabled');
  }

  await click('python');
  await page.fill('#code','while not robot.pressed(1):\n    robot.wait(0.1)\nrobot.beep(523, 0.1)');
  await page.evaluate(() => { $('limit').value = 20; });
  await click('compile');
  const compiled = await page.textContent('footer');
  if (!/100/.test(compiled)) failures.push('No repeat-until warning: '+compiled);
  await click('simulate');
  const result = await page.textContent('footer');
  if (!await page.isVisible('footer.error') || !/100/.test(result)) {
    failures.push('No repeat-until fault: '+result);
  }
  await page.evaluate(data => {
    localStorage.setItem('lesson-v1',JSON.stringify({blocks:data,python:false,code:''}));
  },original);
  await page.reload();
  await page.waitForSelector('#simulate:enabled');
  assert.deepEqual(failures,[]);
};
