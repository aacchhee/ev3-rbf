const assert=require('node:assert/strict');
module.exports=async ({page,click})=>{
  const snapshot=()=>page.evaluate(()=>JSON.stringify(editor.read()));
  const before=await snapshot();
  await click('practice');
  assert.match(await page.textContent('footer'),/Simulated EV3.*84 bytes/);
  await click('guides');
  const book=page.frameLocator('#manual');
  const answer=async (id,wrong,correct)=>{
    const q=book.locator('[data-ctm-id="'+id+'"]');
    await q.getByRole('radio').nth(wrong).check();
    await q.locator('.choice-exercise-check').click();
    assert.match(await q.innerText(),/Not correct yet/);
    await q.getByRole('radio').nth(correct).check();
    await q.locator('.choice-exercise-check').click();
    assert.match(await q.innerText(),/Correct!/);
  };
  const oldSize=page.viewportSize();
  await page.setViewportSize({width:390,height:820});
  assert.equal(await book.locator('#cards .guided').count(),2);
  for (const id of ['enterprise','discovery']) {
    await book.locator('[data-id='+id+']').click();
    assert.equal(await book.locator('#reader').isVisible(),false);
    assert.equal(await book.locator('.course:visible .chapter:visible').count(),1);
    const tabs=book.locator('#chapters button');
    assert.equal(await tabs.count(),5);
    for (const [i,num] of [3,4,6,7,8].entries()) {
      await tabs.nth(i).click();
      assert.equal(await book.locator('.chapter:visible').getAttribute('data-page'),String(num));
      assert.equal(await book.locator('#seePage').isVisible(),false);
      assert.ok(await book.locator('body').evaluate(b=>b.scrollWidth<=b.clientWidth+1));
      if (i===1 && id==='enterprise') await answer('enterprise-clearance',0,1);
      if (i===1 && id==='discovery') await answer('discovery-balance',1,0);
      if (i===4) await answer(id+(id==='enterprise'?'-range-units':'-range-threshold'),1,2);
    }
    await book.locator('#variant').selectOption(id+'-dual');
    assert.match(await book.locator('#ports').textContent(),/Color.*Color/);
    assert.match(await book.locator('.chapter:visible').innerText(),/Correct!/);
    await book.locator('#list').click();
  }
  await page.setViewportSize(oldSize);
  await book.locator('#find').fill('554');
  await book.locator('[data-id=fll-554]').click();
  assert.equal(await book.locator('#workshop').isVisible(),false);
  assert.match(await book.locator('#link').getAttribute('href'),/materials\/554-/);
  await book.locator('#list').click();
  await book.locator('#find').fill('enterprise');
  const image=await page.evaluate(()=>document.getElementById('screen').toDataURL('image/webp'));
  const bytes=Buffer.from(image.split(',')[1],'base64');
  const index=Buffer.from(JSON.stringify({enterprise:Array(8).fill(bytes.length)}));
  const size=Buffer.alloc(4);
  size.writeUInt32LE(index.length);
  const file=Buffer.concat([Buffer.from('EV3BOOK1'),size,index,...Array(8).fill(bytes)]);
  const pack=buffer=>book.locator('#pack').setInputFiles({name:'book.ev3book',mimeType:'application/octet-stream',buffer});
  await pack(file);
  await book.locator('#notice').filter({hasText:'Offline'}).waitFor();
  await pack(file.subarray(0,-1));
  await book.locator('#notice').filter({hasText:'Could not'}).waitFor();
  await book.locator('[data-id=enterprise]').click();
  await book.locator('#chapters button').nth(2).click();
  await book.locator('#seePage').click();
  assert.equal(await book.locator('#page').inputValue(),'6');
  await book.locator('#page').fill('1');
  await book.locator('#page').press('Tab');
  await book.locator('#next').click();
  assert.equal(await book.locator('#page').inputValue(),'2');
  await book.locator('#overview').click();
  await book.locator('#thumbs button').first().click();
  assert.equal(await book.locator('#page').inputValue(),'1');
  for (const language of ['de','ru','nb','en']) {
    await book.locator('#lang').selectOption(language);
    assert.equal(await book.locator('html').getAttribute('lang'),language);
  }
  await book.locator('#back').click();
  await page.locator('#book').waitFor({state:'hidden'});
  assert.equal(await snapshot(),before);
};
