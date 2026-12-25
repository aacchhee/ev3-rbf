const assert=require('node:assert/strict');
module.exports=async ({page,click})=>{
  const snapshot=()=>page.evaluate(()=>JSON.stringify(editor.read()));
  const before=await snapshot();
  await click('practice');
  assert.match(await page.textContent('footer'),/Simulated EV3.*84 bytes/);
  await click('guides');
  const book=page.frameLocator('#manual');
  await book.locator('#find').fill('554');
  await book.locator('[data-id=fll-554]').click();
  assert.match(await book.locator('#link').getAttribute('href'),/materials\/554-/);
  await book.locator('#list').click();
  await book.locator('#find').fill('enterprise');
  const image=await page.evaluate(()=>document.getElementById('screen').toDataURL('image/webp'));
  const bytes=Buffer.from(image.split(',')[1],'base64');
  const index=Buffer.from(JSON.stringify({enterprise:[bytes.length,bytes.length]}));
  const size=Buffer.alloc(4);
  size.writeUInt32LE(index.length);
  const file=Buffer.concat([Buffer.from('EV3BOOK1'),size,index,bytes,bytes]);
  const pack=buffer=>book.locator('#pack').setInputFiles({name:'book.ev3book',mimeType:'application/octet-stream',buffer});
  await pack(file);
  await book.locator('#notice').filter({hasText:'Offline'}).waitFor();
  await pack(file.subarray(0,-1));
  await book.locator('#notice').filter({hasText:'Could not'}).waitFor();
  await book.locator('[data-id=enterprise]').click();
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
