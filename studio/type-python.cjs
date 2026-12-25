const assert=require('node:assert/strict');
module.exports=async (page,text,replace=true)=>{
  const field=page.locator('#pythonEditor .monaco-editor textarea').first();
  await field.focus();
  if (replace) await page.keyboard.press('Control+a');
  await field.evaluate((el,value)=>{
    const clipboardData=new DataTransfer();
    clipboardData.setData('text/plain',value);
    el.dispatchEvent(new ClipboardEvent('paste',{clipboardData,bubbles:true,cancelable:true}));
  },text);
  if (replace) assert.equal(await page.inputValue('#code'),text);
};
