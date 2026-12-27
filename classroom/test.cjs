'use strict';
const {chromium}=require('../studio/node_modules/playwright');
const assert=require('node:assert/strict');
const http=require('node:http'), fs=require('node:fs'), path=require('node:path');
function fakeBluetooth() {
  const state = window.link={commands:[],starts:0,writes:0,tones:0,corrupt:false,file:[],pending:[]};
  function respond(frame) {
    const counter=frame.slice(2,4);
    let body;
    state.commands.push(frame[4]);
    if (frame[4]===0) {
      const size=frame[5]+256*(frame[6]&3);
      if (size===9 && state.dropBattery) {state.pending.push(null);return;}
      if (size===9) body=[2,0,0,0,0,0,0,0,0,93];
      else if (size===0 && frame[7]===0x94 && frame[8]===1) {
        if (state.refuseTone) body=[4];
        else {state.tones++;body=[2];}
      }
      else if (size===1) {
        const start=new TextDecoder().decode(Uint8Array.from(frame)).includes('Lesson.rbf');
        if (start) {state.starts++;state.poll=0;}
        body=[2,start||state.busySlot?16:64];
      } else if (size===8) {
        // A program that isn't ours has no Studio mark in its memory.
        body=state.busySlot?[2,16,1,0,0,0,0,0,0]:state.backPressed||state.poll++?[2,64,0,0,0,0,0,0,0]:[2,16,1,0,0,73,3,0,1];
      } else throw Error('unexpected direct command');
    } else {
      const code=frame[5];
      const text=at=>new TextDecoder().decode(Uint8Array.from(frame.slice(at,-1)));
      const read=data=>[8,data.length,0,0,0,1,...data];
      let result;
      if (code===0x99) {
        const file=state.file.length?'0'.repeat(32)+' '+state.file.length.toString(16)+' Lesson.rbf\n':'';
        result=read(Array.from(new TextEncoder().encode(text(8)==='../prjs'?'PyRBF/\n':file)));
      }
      else if (code===0x92 && text(10)==='../prjs/PyRBF/Lesson.rbf') result=[0,1];
      else if (code===0x93) {state.writes++;state.file=frame.slice(7);result=[8,1];}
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
      return {open(){if (state.refuseOpen) throw new DOMException('Offline test','NetworkError');},close(){state.closes=(state.closes||0)+1;},
        writable:{getWriter(){return {write:bytes=>respond(Array.from(bytes)),abort(){},releaseLock(){}};}},
        readable:{getReader(){return {read:async()=>{
          const value=state.pending.shift();
          return value===null?{done:true}:{value};
        },cancel(){},releaseLock(){}};}}
      };
    }
  }});
}
const site=path.resolve('build/quarto/_site');
const types={'.webp':'image/webp','.png':'image/png','.mjs':'text/javascript','.js':'text/javascript','.html':'text/html','.wasm':'application/wasm','.css':'text/css','.json':'application/json','.svg':'image/svg+xml'};
const prefix='/ev3-rbf/';
const guideFiles=JSON.parse(fs.readFileSync(path.join(site,'editor/guide-resources.json'),'utf8'));
let missingPicture=prefix+'editor/'+guideFiles[0], edition=0;
const server=http.createServer((req,res)=>{
  const url=new URL(req.url,'http://localhost');
  if (url.pathname==='/favicon.ico') {res.writeHead(204);res.end();return;}
  if (url.pathname===missingPicture) {res.writeHead(404);res.end();return;}
  if (!url.pathname.startsWith(prefix)) {res.writeHead(404);res.end();return;}
  const file=path.resolve(site,decodeURIComponent(url.pathname.slice(prefix.length))+(url.pathname.endsWith('/')?'index.html':''));
  if (!file.startsWith(site+path.sep) || !fs.existsSync(file)) {res.writeHead(404); res.end();console.log('missing',req.url);return;}
  res.setHeader('Content-Type',types[path.extname(file)]||'application/octet-stream');
  if (edition && url.pathname===prefix+'coi-serviceworker.js') {
    res.end(fs.readFileSync(file,'utf8').replace(/const revision="([a-f0-9]+)"/,`const revision="$1-test-${edition}"`));
    return;
  }
  fs.createReadStream(file).pipe(res);
});

// A page opened on Build guides loads the editor unseen. Firefox then measures texts in 10px sans-serif.
async function checkBlockWidths(browser,root) {
  const page = await browser.newPage({viewport:{width:1280,height:800}});
  page.setDefaultTimeout(30000);
  try {
    await page.addInitScript(()=>{
      const {set,get} = Object.getOwnPropertyDescriptor(CanvasRenderingContext2D.prototype,'font');
      Object.defineProperty(CanvasRenderingContext2D.prototype,'font',{get,set(value) {
        set.call(this,document.documentElement.getClientRects().length ? value : '10px sans-serif');
      }});
      // A frame that starts hidden reports no width.
      const width = Object.getOwnPropertyDescriptor(window,'innerWidth').get;
      Object.defineProperty(window,'innerWidth',{get:()=>document.documentElement?.getClientRects().length ? width.call(window) : 0});
    });
    await page.goto(root+'?view=guides');
    // The first visit loads the page a second time.
    await page.waitForFunction(()=>navigator.serviceWorker.controller && crossOriginIsolated,null,{timeout:60000});
    await page.frameLocator('#studioFrame').locator('#play:enabled').waitFor({state:'attached'});
    const app = await (await page.locator('#studioFrame').elementHandle()).contentFrame();
    // Each text ends inside its block and before a value that stands in the same row.
    const tight = () => app.evaluate(()=>{
      const box = node => node.getBoundingClientRect(), of = node => node.closest('.blocklyBlock');
      const paths = [...document.querySelectorAll('.blocklyBlockCanvas .blocklyBlock>.blocklyPath')];
      return [...document.querySelectorAll('.blocklyBlockCanvas .blocklyText')].filter(text=>{
        const {left,right,top,bottom,width} = box(text), block = of(text);
        return width<2 || right>box(block.querySelector(':scope>.blocklyPath')).right || paths.some(path=>{
          const other = box(path);
          return of(path)!==block && block.contains(path) && other.left>left && other.top<bottom && other.bottom>top && right>other.left;
        });
      }).map(text=>text.textContent);
    });
    const settled = async () => { await page.waitForTimeout(700); return tight(); };
    await page.click('#tabset-1-1-tab');
    assert.deepEqual(await settled(),[]);
    // The program stands one cell of the grid away from the palette, as when the editor opens in view.
    assert.ok(await app.evaluate(()=>document.querySelector('.blocklyBlockCanvas .blocklyPath').getBoundingClientRect().left-
      document.querySelector('.blocklyToolbox').getBoundingClientRect().right)>19);
    for (const [width,height] of [[1920,1080],[820,1180],[390,844]]) {
      await page.setViewportSize({width,height});
      assert.deepEqual(await settled(),[],String(width));
    }
  } finally { await page.close(); }
}
async function checkFirstMobileConnection(browser,root) {
  const page = await browser.newPage({viewport:{width:780,height:335},isMobile:true,hasTouch:true});
  page.setDefaultTimeout(18000);
  page.on('dialog',dialog=>dialog.accept());
  try {
    await page.addInitScript(fakeBluetooth);
    await page.addInitScript(()=>{
      if (window!==top || sessionStorage.getItem('setupReleased')) return;
      const register = navigator.serviceWorker.register.bind(navigator.serviceWorker);
      const gate = new Promise(resolve=>{
        window.finishConnectionSetup = ()=>{
          sessionStorage.setItem('setupReleased','1');
          resolve();
        };
      });
      navigator.serviceWorker.register = async (...args)=>{
        await gate;
        return register(...args);
      };
    });
    await page.goto(root);
    const editor = page.frameLocator('#studioFrame');
    await editor.locator('#play:enabled').waitFor();
    assert.equal(await editor.locator('#tools').isVisible(),false);
    await editor.locator('header #connect').click();
    assert.match(await editor.locator('#reason').innerText(),/preparing this browser/);
    assert.equal(await editor.locator('#connectionReload').isVisible(),false);
    const app = page.frames().find(frame=>frame.url().includes('editor/index.html'));
    assert.deepEqual(await app.evaluate(()=>link.commands),[]);
    await editor.locator('#connectionClose').click();

    const source = 'from robot import brick_lesson\n# Mobile setup check\n';
    await editor.locator('#menu').click();
    const chooser = page.waitForEvent('filechooser');
    await editor.locator('#open').click();
    await (await chooser).setFiles({name:'preserve.py',mimeType:'text/plain',buffer:Buffer.from(source)});
    await app.waitForFunction(()=>!busy);
    assert.equal(await editor.locator('#code').inputValue(),source);
    await editor.locator('header #connect').click();
    assert.match(await editor.locator('#reason').innerText(),/preparing this browser/);
    await page.evaluate(()=>finishConnectionSetup());
    await editor.locator('#connectionReload:visible').waitFor({timeout:60000});
    assert.match(await editor.locator('#reason').innerText(),/Browser setup is ready/);
    assert.equal(await editor.locator('#code').inputValue(),source);
    assert.deepEqual(await app.evaluate(()=>link.commands),[]);
    await Promise.all([
      page.waitForEvent('framenavigated',{predicate:frame=>frame===page.mainFrame()}),
      editor.locator('#connectionReload').click(),
    ]);
    await page.waitForFunction(()=>crossOriginIsolated,null,{timeout:60000});
    await editor.locator('#play:enabled').waitFor();
    assert.equal(await editor.locator('#code').inputValue(),source);
    const reloadedApp = page.frames().find(frame=>frame.url().includes('editor/index.html'));
    for (const [flag,reason] of [['refuseOpen',/could not open/],['dropBattery',/valid battery reply/]]) {
      await reloadedApp.evaluate(key=>{link[key]=true;},flag);
      await editor.locator('header #connect').click();
      await editor.locator('#connecting:visible').waitFor();
      assert.match(await editor.locator('#reason').innerText(),reason);
      assert.equal(await editor.locator('#upload').isDisabled(),true);
      await editor.locator('#connectionClose').click();
      await reloadedApp.waitForFunction(()=>!busy);
      await reloadedApp.evaluate(key=>{link[key]=false;},flag);
    }
    await editor.locator('header #connect').click();
    await editor.locator('#connect[aria-label*="93%"]').waitFor();
    assert.equal(await editor.locator('header #play').isEnabled(),true);
    assert.equal(await editor.locator('#connecting').isVisible(),false);
  } finally {
    await page.context().close();
  }
}

(async()=>{
  await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
  const root='http://127.0.0.1:'+server.address().port+prefix;
  const browser=await chromium.launch({channel:process.platform==='win32'?'msedge':undefined,args:['--disable-background-networking','--no-proxy-server','--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1']});
  try {
    const unexpected=[];
    const context=await browser.newContext({viewport:{width:1250,height:800}});
    const page=await context.newPage();
    page.setDefaultTimeout(18000);
    page.on('console',msg=>{if (['error','warning'].includes(msg.type()))console.log(msg.type(),msg.text().slice(0,280),msg.location().url?.slice(0,120))});
    page.on('pageerror',e=>unexpected.push(e.message.slice(0,250)));
    const dialogs=[];
    page.on('dialog',d=>{dialogs.push(d.message());d.accept();});
    page.on('request',r=>{if (/^https?:/.test(r.url()) && !r.url().startsWith(root)) unexpected.push(r.url().slice(0,128));});
    page.on('requestfailed',r=>console.log('failed',r.url(),r.failure()?.errorText));
    await page.addInitScript(fakeBluetooth);
    await page.goto(root);
    await page.waitForFunction(()=>navigator.serviceWorker.controller!==null,null,{timeout:60000});
    await page.waitForFunction(()=>crossOriginIsolated,null,{timeout:60000});
    const editor=page.frameLocator('#studioFrame');
    // One lamp beside the guides names what is loading, then stays and turns green.
    const lamp=page.locator('.nav-tabs #siteState');
    await editor.locator('#play:enabled').waitFor();
    await page.locator('#siteState.ready').waitFor();
    assert.equal(await lamp.isVisible(),true);
    const app=page.frames().find(f=>f.url().includes('editor/index.html'));
    const click=async id=>{
      if (!await editor.locator('#'+id).isVisible()) await editor.locator('#menu').click();
      await editor.locator('#'+id).click();
      await app.waitForFunction(()=>!busy);
    };
    // The gear beside the globe opens the editor's AI settings.
    assert.equal(await editor.locator('#ai').isVisible(),false);
    await page.click('#siteAI');
    await editor.locator('#ai-feedback-settings[open]').waitFor();
    assert.equal(await editor.locator('#ai-feedback-settings-title').textContent(),'AI settings');
    await editor.locator('#ai-feedback-settings>.ai-feedback-button').click();
    const status=()=>editor.locator('footer').textContent();
    assert.equal(await page.locator('.nav-tabs .nav-link').count(),2);
    assert.equal(await editor.locator('#download').count(),0);
    assert.equal(await editor.locator('#open').innerText(),'Open code');
    assert.equal(await editor.locator('#save').innerText(),'Save code');
    await click('compile');
    assert.match(await status(),/84 bytes/);
    assert.equal(await app.evaluate(async()=>(await send('practice',active())).size),84);
    await click('simulate');
    assert.match(await editor.locator('#events').textContent(),/523 Hz.*784 Hz/);
    await editor.locator('#cue').filter({hasText:/523 Hz.*784 Hz/}).waitFor();
    assert.match(await editor.locator('#screen').getAttribute('aria-label'),/523 Hz.*784 Hz/);
    assert.deepEqual(await app.evaluate(()=>link.commands),[]);
    assert.equal(await editor.locator('[data-robot]:disabled').count(),2);
    await app.evaluate(()=>{
      if (!crossOriginIsolated) throw Error('Expected isolated editor');
      window.isolationDescriptor=Object.getOwnPropertyDescriptor(window,'crossOriginIsolated');
      Object.defineProperty(window,'crossOriginIsolated',{configurable:true,value:false});
    });
    await click('connect');
    assert.match(await editor.locator('#reason').innerText(),/could not start the browser connection/);
    assert.equal(await editor.locator('#connectionReload').isVisible(),false);
    await editor.locator('#connectionClose').click();
    await app.evaluate(()=>Object.defineProperty(window,'crossOriginIsolated',window.isolationDescriptor));
    assert.deepEqual(await app.evaluate(()=>link.commands),[]);
    await click('connect');
    console.log('connection',await status());
    assert.match(await editor.locator('#connect').getAttribute('aria-label'),/93%/);
    await app.evaluate(()=>{link.busySlot=true;});
    await click('play');
    assert.match(await status(),/user program already active/);
    assert.equal(await app.evaluate(()=>link.closes||0),0);
    assert.equal(await editor.locator('#connecting').isVisible(),false);
    await app.evaluate(()=>{link.busySlot=false;link.refuseTone=true;});
    await click('direct');
    assert.match(await status(),/EV3 refused a direct command/);
    assert.equal(await app.evaluate(()=>link.closes||0),0);
    await app.evaluate(()=>{link.refuseTone=false;});
    await click('direct');
    assert.equal(await app.evaluate(()=>link.tones),2,await status());
    assert.deepEqual(await app.evaluate(()=>link.file),[]);
    await click('upload');
    assert.equal(await app.evaluate(()=>link.file.length),84);
    assert.equal(await app.evaluate(()=>link.starts),0);
    await click('play');
    console.log('result',await status());
    assert.equal(await app.evaluate(()=>link.starts),1);
    const bytes=Buffer.from(await app.evaluate(()=>link.file));
    const crypto=require('node:crypto');
    assert.equal(crypto.createHash('sha256').update(bytes).digest('hex'),'2b1cdc81fa8009c03c64d2a5ca385a6f59d9f777d1937d755c8017d38bf22499');
    await click('upload');
    assert.equal(await app.evaluate(()=>link.starts),1);
    assert.equal(await app.evaluate(()=>link.writes),1,'same program runs without another upload');
    await app.evaluate(()=>{link.file=[];});
    await click('play');
    assert.equal(await app.evaluate(()=>link.starts),2);
    assert.equal(await app.evaluate(()=>link.writes),2,'Run sends a missing program');
    await app.evaluate(()=>{link.file=[99];});
    await click('play');
    assert.equal(await app.evaluate(()=>link.starts),3);
    assert.equal(await app.evaluate(()=>link.writes),3,'Run updates a stale program');
    assert.deepEqual(dialogs,[]);
    // Back on the EV3 ends a program without a result. That is no error.
    await app.evaluate(()=>{link.backPressed=true;});
    await click('play');
    assert.match(await status(),/stopped on the EV3, probably with the Back button/);
    assert.equal(await editor.locator('footer.error').count(),0);
    await app.evaluate(()=>{link.backPressed=false;link.corrupt=true;});
    await click('play');
    assert.equal(await app.evaluate(()=>link.starts),4);
    assert.match(await status(),/read-back mismatch/i);
    assert.match(await editor.locator('#connect').getAttribute('aria-label'),/93%/);
    assert.deepEqual(dialogs,[]);
    await click('python');
    const lesson=await editor.locator('#code').inputValue();
    assert.match(lesson,/robot.beep/);
    const sample='# \u00e5 \u00fc \u0434\n'+lesson;
    const file=Buffer.from(sample);
    const chooser=page.waitForEvent('filechooser');
    await editor.locator('#open').click();
    await (await chooser).setFiles({name:'student.py',mimeType:'text/plain',buffer:file});
    await app.waitForFunction(()=>!busy);
    assert.equal(await editor.locator('#code').inputValue(),sample);
    const download=page.waitForEvent('download');
    await click('save');
    const saved=await download;
    assert.equal(saved.suggestedFilename(),'student.py');
    // The file also runs in other editors. Opened here again, it shows only the student's own lines.
    const framed=fs.readFileSync(await saved.path());
    assert.match(framed.toString(),/^from studio import classroom[^]*\n    robot\.beep[^]*lesson\.run\(\)\n$/);
    const again=page.waitForEvent('filechooser');
    await editor.locator('#open').click();
    await (await again).setFiles({name:'framed.py',mimeType:'text/plain',buffer:framed});
    await app.waitForFunction(()=>!busy);
    assert.equal(await editor.locator('#code').inputValue(),sample);
    await click('blocks');
    const book=page.frameLocator('#buildFrame');
    await page.setViewportSize({width:820,height:390});
    await editor.locator('html.narrow #redo').waitFor();
    const redoInset=await editor.locator('#redo').evaluate(button=>{
      const rect=button.getBoundingClientRect();
      const canvas=document.getElementById('canvas').getBoundingClientRect();
      return canvas.right-rect.right;
    });
    assert.ok(redoInset>=16,`Redo leaves ${redoInset}px for the scrollbar at 820×390`);
    await page.locator('#siteLanguage').selectOption('de');
    await page.locator('.nav-link').filter({hasText:'Anleitungen'}).click();
    await book.locator('#find').waitFor();
    assert.equal(await book.locator('header').isVisible(),false);
    assert.equal(await book.locator('#quick,#pack,#load').count(),0);
    for (const [width,height] of [[1204,700],[768,1024],[390,820]]) {
      await page.setViewportSize({width,height});
      const layout=await book.locator('#results').evaluate(row=>{
        const zoom=row.querySelector('#guideZoom').getBoundingClientRect();
        return [document.getElementById('find').getBoundingClientRect().top,zoom.height,
          zoom.right<=document.documentElement.clientWidth,row.getBoundingClientRect().height];
      });
      assert.ok(layout[0]<(width<480?230:width<1024?190:120) && layout[1]<=48 && layout[2] && layout[3]<(width<480?110:82),JSON.stringify({width,layout}));
      // Every kind of robot stays in view, also with the longer words.
      for (const language of ['nb','ru','en','de']) {
        await page.locator('#siteLanguage').selectOption(language);
        await book.locator('html[lang='+language+']').waitFor({state:'attached'});
        const cut=await book.locator('#kinds').evaluate(row=>[...row.children].filter(button=>{
          const box=button.getBoundingClientRect();
          return box.left<0 || box.right>document.documentElement.clientWidth || button.scrollWidth>button.clientWidth+1;
        }).map(button=>button.innerText));
        assert.deepEqual(cut,[],width+' '+language);
      }
    }
    await page.setViewportSize({width:1204,height:700});
    await book.locator('#more').click();
    assert.equal(await book.locator('#scale').textContent(),'125%');
    await book.locator('[data-id=enterprise]').dispatchEvent('click');
    assert.equal(await book.locator('header #guideZoom').isVisible(),true);
    await book.locator('#scale').click();
    assert.equal(await book.locator('#scale').textContent(),'100%');
    for (const [width,height] of [[768,1024],[1024,768],[800,1280],[1280,800]]) {
      await page.setViewportSize({width,height});
      await page.locator('.nav-tabs').waitFor({state:'hidden'}).catch(async error=>{
        const state=await page.locator('#buildFrame').evaluate(frame=>[
          frame.parentElement.className, document.documentElement.className,
          frame.contentDocument.documentElement.className, frame.contentWindow.innerWidth,
          frame.contentDocument.getElementById('scale').textContent
        ]);
        throw new Error(`Guide toolbar ${width}×${height}: ${state.join(', ')}`,{cause:error});
      });
      for (const language of ['en','nb','ru','de']) {
        await book.locator('#lang').selectOption(language);
        await app.waitForFunction(id=>!busy && language===id,language);
        const fits=await book.locator('header').evaluate(bar=>{
          const controls=[...bar.querySelectorAll('button:not([hidden]),select:not([hidden])')]
            .map(control=>control.getBoundingClientRect());
          return controls.length>=8 && bar.scrollWidth<=bar.clientWidth && controls.every(rect=>
            rect.width>0 && rect.right<=bar.clientWidth && rect.top<controls[0].bottom && rect.bottom>controls[0].top);
        });
        assert.ok(fits,`Guide toolbar ${width}×${height} (${language})`);
      }
    }
    await book.locator('#back').click();
    await page.locator('.nav-tabs').waitFor();
    await editor.locator('#play').waitFor();
    await page.locator('.nav-link').filter({hasText:'Anleitungen'}).click();
    await book.locator('header #more').waitFor();
    await page.setViewportSize({width:768,height:1024});
    await book.locator('#more').click();
    await page.locator('#siteLanguage').waitFor();
    assert.equal(await book.locator('#guideNav #scale').textContent(),'125%');
    await book.locator('#scale').click();
    await book.locator('header #lang').waitFor();
    await page.setViewportSize({width:700,height:820});
    await page.locator('#siteLanguage').waitFor();
    const picture=await book.locator('[data-id=enterprise] img').getAttribute('src');
    assert.equal(await book.locator('#portrait img').getAttribute('src'),picture);
    assert.match(await book.locator('#summary').textContent(),/Infrarot/);
    await book.locator('#chapters button').nth(1).click();
    assert.match(await book.locator('.step:visible').innerText(),/L-förmigen Balkens/);
    await book.locator('#buildTab').press('ArrowRight');
    assert.equal(await book.locator('#ideasTab').getAttribute('aria-selected'),'true');
    assert.equal(await book.locator('#workshop').isVisible(),false);
    assert.equal(await book.locator('#ideas li').count(),4);
    const figureEight=book.locator('#ideas li').first();
    assert.deepEqual(await figureEight.locator('dt').allTextContents(),['Vorbereitung','Aufgabe','Ergebnis prüfen']);
    assert.match(await figureEight.locator('dd').nth(0).innerText(),/Pappbecher 40 cm/);
    assert.match(await figureEight.locator('dd').nth(1).innerText(),/Acht/);
    assert.match(await figureEight.locator('dd').nth(2).innerText(),/endet am Start/);
    assert.match(await figureEight.locator('a').getAttribute('href'),/education\.lego\.com/);
    const reached=await book.locator('#stepNumber').inputValue();
    assert.notEqual(reached,'0');
    await page.locator('#siteLanguage').selectOption('ru');
    await page.locator('.nav-link').filter({hasText:'Инструкции'}).waitFor();
    await app.waitForFunction(()=>!busy && language==='ru');
    assert.match(await book.locator('#ideasTab').innerText(),/Проекты/);
    assert.match(await book.locator('#ideas').innerText(),/восьмёрка/i);
    await book.locator('#buildTab').click();
    assert.match(await book.locator('.step:visible').innerText(),/балки/);
    assert.equal(await book.locator('#stepNumber').inputValue(),reached);
    await page.locator('.nav-link').filter({hasText:'Brick Studio'}).click();
    await page.setViewportSize({width:1204,height:700});
    await click('python');
    assert.equal(await editor.locator('#code').inputValue(),sample);
    await page.setViewportSize({width:700,height:820});
    await page.locator('#siteLanguage').selectOption('nb');
    await page.locator('.nav-link').filter({hasText:'Byggeveiledninger'}).click();
    assert.match(await book.locator('.step:visible').innerText(),/bjelke/);
    await page.locator('#siteLanguage').selectOption('en');
    await app.waitForFunction(()=>!busy && language==='en');
    await book.locator('#chapters button').first().click();
    await book.locator('#list').click();
    await page.setViewportSize({width:390,height:820});
    assert.ok(await book.locator('#results #guideZoom').isVisible());
    await book.locator('[data-id=sk3tchbot]').dispatchEvent('click');
    assert.equal(await book.locator('#portrait img').count(),0);
    assert.match(await book.locator('#summary').innerText(),/dials/);
    await book.locator('#ideasTab').click();
    assert.equal(await book.locator('#ideas li').count(),3);
    await book.locator('#list').click();
    await book.locator('[data-id=enterprise]').dispatchEvent('click');
    await book.locator('#variantsTab').click();
    await book.locator('[data-version=enterprise-dual]').click();
    assert.match(await book.locator('#ports').textContent(),/Color.*Color/);
    assert.ok(fs.readFileSync(path.join(site,'editor/build.html')).equals(fs.readFileSync('studio/dist/editor/build.html')));
    assert.equal(await book.locator('#chapters button').count(),5);
    assert.equal(await book.locator('#guideNav #variantsTab').isVisible(),true);
    assert.ok(await book.locator('#chapters').evaluate(strip=>
      new Set([...strip.children].map(button=>button.getBoundingClientRect().top)).size===1));
    assert.equal(await book.locator('#reader').isVisible(),false);
    assert.match(await book.locator('#link').getAttribute('href'),/Enterprise.pdf#page=3$/);
    assert.equal(await page.locator('#siteLanguage').isVisible(),true);
    assert.equal(await editor.locator('#language').isVisible(),false);
    assert.equal(await book.locator('#lang').isVisible(),false);
    // Before the optional download, only pictures actually displayed are cached.
    const cachedPictures=await page.evaluate(async()=>(await Promise.all((await caches.keys()).map(async key=>
      (await (await caches.open(key)).keys()).map(req=>req.url.split('/illustrations/')[1])
        .filter(path=>/^(ev3lessons|sequences)\//.test(path))))).flat());
    const thumbnails=new Set(Object.entries(require('../studio/guides/card-pages.json'))
      .map(([id,[page]])=>'ev3lessons/'+id+'/'+page+'.webp'));
    assert.ok(cachedPictures.every(file=>thumbnails.has(file)));
    await book.locator('#list').click();
    await book.locator('#downloadGuides').click();
    await book.locator('#downloadGuides').filter({hasText:'Could not save all pictures'}).waitFor();
    await page.waitForFunction(async file=>!!(await caches.match(file)),root+'editor/'+guideFiles[1]);
    missingPicture=null;
    await book.locator('[data-id="simple-sugo"]').dispatchEvent('click');
    await book.locator('#savePictures').click();
    await book.locator('#savePictures').filter({hasText:'✓'}).waitFor();
    edition++;
    await page.evaluate(async()=>{
      const changed=new Promise(resolve=>navigator.serviceWorker.addEventListener('controllerchange',resolve,{once:true}));
      await (await navigator.serviceWorker.getRegistration()).update();
      await changed;
    });
    await book.locator('#savePictures').filter({hasText:'Save pictures offline'}).waitFor();
    await book.locator('#list').click();
    await book.locator('#downloadGuides').click();
    await book.locator('#downloadGuides').filter({hasText:'Guides ready offline'}).waitFor({timeout:60000});
    await book.locator('[data-id="simple-sugo"]').dispatchEvent('click');
    await book.locator('.sheetPreview img').evaluate(img=>img.decode());
    await book.locator('#savePictures').click();
    await book.locator('#savePictures').filter({hasText:'✓'}).waitFor();
    await book.locator('#list').click();
    await checkBlockWidths(browser,root);
    await checkFirstMobileConnection(browser,root);
    await new Promise(resolve=>{
      server.close(resolve);
      server.closeAllConnections();
    });
    await page.reload();
    await page.locator('.nav-link').filter({hasText:'Brick Studio'}).click();
    await page.setViewportSize({width:1250,height:800});
    await editor.locator('#play:enabled').waitFor();
    await editor.locator('#compile').click();
    await editor.locator('footer').filter({hasText:'84 bytes'}).waitFor();
    await page.locator('.nav-link').filter({hasText:'Build guides'}).click();
    // The one offline download includes shared builds, individual frames and parts.
    for(const id of ['track3r','wytch3']) {
      await book.locator('[data-id="'+id+'"]').dispatchEvent('click');
      await book.locator('#stepNumber').selectOption('22');
      const shared=book.locator('#drawings .plate');
      assert.match(await shared.getAttribute('src'),/assemblies\/track3r-23\.png$/);
      await shared.evaluate(img=>img.decode());
      await book.locator('#list').click();
    }
    await book.locator('[data-id="triple-torque"]').dispatchEvent('click');
    await book.locator('#stepNumber').selectOption('27');
    assert.match(await book.locator('#drawings .plate').getAttribute('src'),/triple-torque-s19\.10\.png$/);
    await book.locator('#drawings .plate').evaluate(i=>i.decode());
    await book.locator('#drawings .inventory img').evaluate(i=>i.decode());
    await book.locator('header #lang').selectOption('de');
    await book.locator('html[lang="de"]').waitFor();
    assert.equal(await book.locator('#stepNumber').inputValue(),'27');
    assert.match(await book.locator('#drawings .plate').getAttribute('src'),/triple-torque-s19\.10\.png$/);
    await book.locator('#stepNext').click();
    assert.match(await book.locator('#drawings .plate').getAttribute('src'),/triple-torque-s19\.png$/);
    await book.locator('header #lang').selectOption('en');
    await book.locator('html[lang="en"]').waitFor();
    await book.locator('#list').click();
    await book.locator('[data-id="simple-sugo"]').dispatchEvent('click');
    await book.locator('#seePage').click();
    await book.locator('#page').fill('12');
    await book.locator('#page').press('Tab');
    await book.locator('#picture').evaluate(img=>img.decode());
    await book.locator('#list').click();
    await book.locator('[data-id=discovery]').dispatchEvent('click');
    await book.locator('#chapters button').last().click();
    const image=book.locator('.drawing[data-kind=build] img');
    await image.evaluate(img=>img.decode());
    assert.equal(await image.evaluate(img=>Math.max(img.naturalWidth,img.naturalHeight)),1440);
    await book.locator('#seePage').click();
    assert.equal(await book.locator('#page').inputValue(),'8');
    const guideEntry=await page.context().newPage();
    await guideEntry.goto(root+'editor/build.html?view=guides&lang=ru');
    await guideEntry.frameLocator('#buildFrame').locator('html[lang=ru] #downloadGuides').waitFor();
    // A link can name a robot, or one version of it.
    await guideEntry.goto(root+'?view=guides&robot=simple-sugo-standard&lang=en');
    const named=guideEntry.frameLocator('#buildFrame');
    await named.locator('#title').filter({hasText:'Standard parts'}).waitFor();
    assert.match(await named.locator('#drawings .lead img').getAttribute('src'),/simple-sugo-standard\/1\.webp$/);
    await guideEntry.close();
    assert.deepEqual(unexpected,[]);
    console.log('Offline reload, code files, Studio, WebAssembly, illustrated guides and Web Serial doubles passed');
  } finally {await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1;}).finally(()=>server.close());
