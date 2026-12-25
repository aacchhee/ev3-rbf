'use strict';
const {chromium}=require('../studio/node_modules/playwright');
const assert=require('node:assert/strict');
const http=require('node:http'), fs=require('node:fs'), path=require('node:path');
function fakeBluetooth() {
  const state = window.link={commands:[],starts:0,corrupt:false,file:[],pending:[]};
  function respond(frame) {
    const counter=frame.slice(2,4);
    let body;
    state.commands.push(frame[4]);
    if (frame[4]===0) {
      const size=frame[5]+256*(frame[6]&3);
      if (size===9) body=[2,0,0,0,0,0,0,0,0,93];
      else if (size===1) {
        const start=new TextDecoder().decode(Uint8Array.from(frame)).includes('Lesson.rbf');
        if (start) state.starts++;
        body=[2,start?16:64];
      } else if (size===8) {
        body=state.poll++?[2,64,0,0,0,0,0,0,0]:[2,16,1,0,0,73,3,0,1];
      } else throw Error('unexpected direct command');
    } else {
      const code=frame[5];
      const text=at=>new TextDecoder().decode(Uint8Array.from(frame.slice(at,-1)));
      const read=data=>[8,data.length,0,0,0,1,...data];
      let result;
      if (code===0x99) result=read(text(8)==='../prjs'?Array.from(new TextEncoder().encode('PyRBF/\n')):[]);
      else if (code===0x92 && text(10)==='../prjs/PyRBF/Lesson.rbf') result=[0,1];
      else if (code===0x93) {state.file=frame.slice(7);result=[8,1];}
      else if (code===0x94) result=read(state.corrupt?[0]:state.file);
      else throw Error('unexpected filesystem command');
      body=[3,code,...result];
    }
    const packet=Uint8Array.from([body.length+2,0,...counter,...body]);
    state.pending.push(packet.slice(0,1),packet.slice(1,4),packet.slice(4));
  }
  Object.defineProperty(navigator,'serial',{value:{
    addEventListener(){},
    async requestPort(opts) {
      if(opts.filters[0].bluetoothServiceClassId!==0x1101)throw Error('wrong service');
      state.poll=0;
      return {open(){},close(){},
        writable:{getWriter(){return {write:bytes=>respond(Array.from(bytes)),abort(){},releaseLock(){}};}},
        readable:{getReader(){return {read:async()=>({value:state.pending.shift()}),cancel(){},releaseLock(){}};}}
      };
    }
  }});
}
const site=path.resolve('build/quarto/_site');
const types={'.mjs':'text/javascript','.js':'text/javascript','.html':'text/html','.wasm':'application/wasm','.css':'text/css','.json':'application/json','.svg':'image/svg+xml'};
const prefix='/ev3-rbf/';
const server=http.createServer((req,res)=>{
  const url=new URL(req.url,'http://localhost');
  if (url.pathname==='/favicon.ico') {res.writeHead(204);res.end();return;}
  if (!url.pathname.startsWith(prefix)) {res.writeHead(404);res.end();return;}
  const file=path.resolve(site,decodeURIComponent(url.pathname.slice(prefix.length))+(url.pathname.endsWith('/')?'index.html':''));
  if (!file.startsWith(site+path.sep) || !fs.existsSync(file)) {res.writeHead(404); res.end();console.log('missing',req.url);return;}
  res.setHeader('Content-Type',types[path.extname(file)]||'application/octet-stream');
  fs.createReadStream(file).pipe(res);
});
(async()=>{
  await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
  const root='http://127.0.0.1:'+server.address().port+prefix;
  const browser=await chromium.launch({channel:process.platform==='win32'?'msedge':undefined,args:['--disable-background-networking','--no-proxy-server','--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1']});
  try {
    const unexpected=[];
    const page=await browser.newPage({viewport:{width:1250,height:800}});
    page.setDefaultTimeout(18000);
    page.on('console',msg=>{if (['error','warning'].includes(msg.type()))console.log(msg.type(),msg.text().slice(0,280),msg.location().url?.slice(0,120))});
    page.on('pageerror',e=>unexpected.push(e.message.slice(0,250)));
    page.on('dialog',d=>d.accept());
    page.on('request',r=>{if (/^https?:/.test(r.url()) && !r.url().startsWith(root)) unexpected.push(r.url().slice(0,128));});
    page.on('requestfailed',r=>console.log('failed',r.url(),r.failure()?.errorText));
    await page.addInitScript(fakeBluetooth);
    await page.goto(root);
    await page.waitForFunction(()=>navigator.serviceWorker.controller!==null,null,{timeout:60000});
    await page.waitForFunction(()=>crossOriginIsolated,null,{timeout:60000});
    const editor=page.frameLocator('#studioFrame');
    await editor.locator('#simulate:enabled').waitFor();
    const app=page.frames().find(f=>f.url().includes('editor/index.html'));
    const click=async id=>{
      await editor.locator('#'+id).click();
      await app.waitForFunction(()=>!busy);
    };
    const status=()=>editor.locator('footer').textContent();
    await click('compile');
    assert.match(await status(),/84 bytes/);
    await click('practice');
    assert.match(await status(),/Simulated EV3.*84 bytes/);
    await click('simulate');
    assert.match(await editor.locator('#events').textContent(),/523 Hz.*784 Hz/);
    assert.deepEqual(await app.evaluate(()=>link.commands),[]);
    await click('connect');
    console.log('connection',await status());
    assert.match(await editor.locator('#connect').textContent(),/93%/);
    await click('play');
    console.log('result',await status());
    assert.equal(await app.evaluate(()=>link.starts),1);
    const bytes=Buffer.from(await app.evaluate(()=>link.file));
    const crypto=require('node:crypto');
    assert.equal(crypto.createHash('sha256').update(bytes).digest('hex'),'2b1cdc81fa8009c03c64d2a5ca385a6f59d9f777d1937d755c8017d38bf22499');
    const download=page.waitForEvent('download');
    await click('download');
    assert.deepEqual(fs.readFileSync(await (await download).path()),bytes);
    await app.evaluate(()=>{link.corrupt=true;});
    await click('play');
    assert.equal(await app.evaluate(()=>link.starts),1);
    assert.match(await status(),/interrupt/i);
    await click('convert');
    const lesson=await editor.locator('#code').inputValue();
    assert.match(lesson,/robot.beep/);
    await click('convert');
    await page.locator('.nav-link').filter({hasText:'Python'}).click();
    await page.getByRole('button',{name:/Run code/}).first().click();
    await page.getByText(/440 880/).first().waitFor();
    await page.locator('.nav-link').filter({hasText:'Build guides'}).click();
    const book=page.frameLocator('#buildFrame');
    await page.setViewportSize({width:390,height:820});
    await book.locator('[data-id=enterprise]').click();
    await book.locator('#variant').selectOption('enterprise-dual');
    assert.match(await book.locator('#ports').textContent(),/Color.*Color/);
    assert.ok(fs.readFileSync(path.join(site,'editor/build.html')).equals(fs.readFileSync('studio/dist/editor/build.html')));
    assert.equal(await book.locator('#chapters button').count(),5);
    assert.equal(await book.locator('#reader').isVisible(),false);
    assert.match(await book.locator('#link').getAttribute('href'),/Enterprise.pdf#page=3$/);
    await page.context().setOffline(true);
    await page.reload();
    await page.locator('.nav-link').filter({hasText:'Brick Studio'}).click();
    await page.setViewportSize({width:1250,height:800});
    await editor.locator('#simulate:enabled').waitFor();
    await editor.locator('#compile').click();
    await editor.locator('footer').filter({hasText:'84 bytes'}).waitFor();
    await page.locator('.nav-link').filter({hasText:'Build guides'}).click();
    await book.locator('[data-id=discovery]').click();
    await book.locator('#chapters button').last().click();
    const quiz=book.locator('[data-ctm-id="discovery-range-threshold"]');
    await quiz.getByRole('radio').last().check();
    await quiz.getByRole('button',{name:'Check',exact:true}).click();
    await quiz.getByText(/Correct!/).first().waitFor();
    assert.deepEqual(unexpected,[]);
    console.log('Offline reload, CTM, Studio, WebAssembly, guide and Web Serial doubles passed');
  } finally {await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1;}).finally(()=>server.close());
