const assert=require('node:assert/strict');
const own=require('node:fs').readdirSync(require('node:path').join(__dirname,'guides/own')).filter(id=>id!=='parts');
const tracked=require('node:fs').readdirSync(require('node:path').join(__dirname,'guides/lessons/cad-tracked'));
const stepDrawings=id=>tracked.filter(name=>name.startsWith(id+'-step-')).length;

// The list shows one row of each kind, so tests open a robot with an event instead of a visible click.
// Colours come with words, and a report leaves nothing to type.
async function checkReports(book) {
  const words={green:/^Follows/,yellow:/^Our own work/,red:/^Not certain/};
  for (const [colour,text] of Object.entries(words)) {
    await book.locator('#colour').selectOption(colour);
    const marks=await book.locator('#cards .mark').evaluateAll(all=>all.map(mark=>mark.getAttribute('aria-label')));
    assert.ok(marks.length && marks.every(mark=>text.test(mark)),colour);
    assert.equal(await book.locator('#cards .grid>button').count(),marks.length);
  }
  await book.locator('#colour').selectOption('');
  assert.deepEqual(await book.locator('#kit option').evaluateAll(all=>all.map(option=>option.value)),['','core','home','two','more']);
  for (const [set,shown,hidden] of [['core','cor3','rac3r'],['home','rac3r','cor3'],['two','porter','cor3'],['more','seesaw','cor3']]) {
    await book.locator('#kit').selectOption(set);
    assert.equal(await book.locator('#cards [data-id='+shown+']').count(),1);
    assert.equal(await book.locator('#cards [data-id='+hidden+']').count(),0);
  }
  await book.locator('#kit').selectOption('');
  await book.locator('[data-id=homi3]').dispatchEvent('click');
  assert.equal(await book.locator('#mark').textContent(),"Follows the author's guide");
  assert.equal(await book.locator('#problem').isVisible(),false);
  // The first step names the set to have ready. Later steps leave the room to the drawing.
  assert.equal(await book.locator('#variantsTab').isVisible(),false);
  assert.match(await book.locator('#needs').innerText(),/^Before you start\s+You need one EV3 Home set, 31313/);
  await book.locator('#stepNext').click();
  assert.equal(await book.locator('#needs').isVisible(),false);
  await book.locator('#stepPrev').click();
  await book.locator('#list').click();
  const link=async ()=>new URL(await book.locator('#reportOpen').getAttribute('href')).searchParams;
  for (const id of own) {
    const model=require('./guides/own/'+id+'/model.json'), steps=book.locator('#stepNumber');
    await book.locator('[data-id="'+(model.variantOf || id)+'"]').dispatchEvent('click');
    if (model.variantOf) {
      await book.locator('#variantsTab').click();
      await book.locator('[data-version="'+id+'"]').click();
    }
    assert.equal(await steps.locator('option').count(),model.steps.length,id);
    // A redrawn LEGO robot names its designer and keeps the link to LEGO's guide.
    assert.equal(await book.locator('.source').isVisible(),!!(model.designer || model.license));
    if (model.designer) assert.ok((await book.locator('#credits').textContent()).startsWith(model.designer+' · LEGO · '));
    else if (model.license) assert.ok((await book.locator('#credits').textContent()).startsWith(model.credit[0]));
    else assert.match(await book.locator('#credits').textContent(),/^Model inspired by Fllcasts .*LDraw\.org/);
    assert.ok((await book.locator('#licence').getAttribute('href')).startsWith(model.license || 'https://library.ldraw.org/'));
    for (let i=0;i<model.steps.length;i++) {
      await steps.selectOption(String(i));
      assert.equal(await book.locator('.step:visible span[lang]:visible').textContent(),model.steps[i].text[0].replaceAll('\n',' '));
      assert.equal(await book.locator('.drawing').count(),(model.steps[i].detail?3:2)-(model.boxed || !model.steps[i].parts?1:0));
      if (model.steps[i].detail>1) assert.equal(await book.locator('#drawings .insets img').count(),model.steps[i].detail);
      assert.equal(await book.locator('.inventory strong').count(),model.boxed ? 0 : model.steps[i].parts.split(' ').filter(Boolean).length);
      // Longer beams and axles show their length.
      assert.deepEqual(await book.locator('.inventory .length').allTextContents(),model.boxed ? [] :
        model.steps[i].parts.split(' ').map(part=>require('./guides/lengths.json')[part.split('-')[0]]).filter(Boolean));
      await book.locator('#drawings').evaluate(area=>Promise.all([...area.querySelectorAll('img')].map(img=>img.decode())));
    }
    assert.deepEqual(await book.locator('#use p').allTextContents(),(model.use||[]).map(text=>text[0]),id);
    if (id==='curve-gauge') {
      await steps.selectOption('6');
      await book.locator('#problem').click();
      await book.locator('#reportTicks input').nth(1).check();
      let report=await link();
      assert.equal(report.get('title'),'Problem: Curve Gauge · step 7');
      assert.match(report.get('body'),/- \[ \] A part does not fit\n- \[x\] The picture is unclear/);
      await book.locator('#reportStep select').selectOption('3');
      report=await link();
      assert.match(report.get('title'),/step 3$/);
      await book.locator('#closeReport').click();
      await book.locator('#builtIt').click();
      assert.equal(await book.locator('#reportStep').isVisible(),false);
      report=await link();
      assert.equal(report.get('title'),'Built: Curve Gauge');
      assert.match(report.get('body'),/`curve-gauge · [\da-f]{7} · (red|yellow)`$/);
      await book.keyboard.press('Escape');
      assert.ok(await book.locator('#workshop').isVisible());
    }
    await book.locator('#list').click();
  }
}
// Several actions become numbered lines in every language, and the words themselves stay the same.
async function checkLines(book) {
  await book.locator('[data-id=rac3r]').dispatchEvent('click');
  await book.locator('#stepNumber').selectOption('2');
  const step=book.locator('.step:visible');
  assert.equal(await step.locator('.numbered .line:visible').count(),3);
  assert.match(await step.locator('.line:visible').first().innerText(),/^Build this part on the table/);
  assert.deepEqual(await step.locator('span[lang]').evaluateAll(all=>all.map(span=>span.querySelectorAll('.line').length)),[3,3,3,3]);
  await book.locator('#list').click();
}

module.exports=async book=>{
  const checkCredit=async ()=>{
    const link=book.locator('#licence');
    assert.ok(await link.isVisible());
    assert.equal(await link.getAttribute('href'),'https://creativecommons.org/licenses/by-nc-sa/4.0/');
    assert.match(await book.locator('#credits').textContent(),/Brick Studio.*LDraw\.org/);
  };
  const oldSize=book.viewportSize();
  await book.setViewportSize({width:390,height:820});
  // Kinds are the way in. One row of each stays in view until a kind or a filter is chosen.
  const kinds=book.locator('#kinds button');
  assert.equal(await kinds.count(),7);
  const counts=(await book.locator('#kinds small').allTextContents()).map(Number);
  assert.equal(counts[0],counts.slice(1).reduce((a,b)=>a+b));
  assert.equal(await book.locator('#cards .grid.short').first().locator('>button:visible').count(),2);
  await kinds.nth(1).click();
  assert.equal(await book.locator('#cards .portrait:visible').count(),counts[1]);
  await book.locator('#level').selectOption('easy');
  assert.ok(await book.locator('#cards .portrait').count()<counts[1]);
  assert.match(await book.locator('#cards .grid small').first().innerText(),/^Easy/);
  await book.locator('#clear').click();
  await kinds.first().click();
  assert.equal(await book.locator('#others').getAttribute('open'),null);
  assert.ok(await book.locator('header #guideZoom').isVisible());
  assert.equal(await book.locator('#back').isVisible(),false);
  assert.ok(await book.locator('#lang').isVisible());
  const portraits=book.locator('#cards .portrait img');
  assert.equal(await portraits.count(),28+own.filter(id=>!require('./guides/own/'+id+'/model.json').variantOf).length);
  assert.equal(await book.locator('#cards [data-id=domabot] img').count(),0);
  const pages=require('./guides/card-pages.json');
  const pictures=await portraits.evaluateAll(async pics=>Promise.all(pics.map(async img=>{
    img.loading='eager';
    await img.decode();
    return [img.closest('button').dataset.id,img.getAttribute('src'),img.naturalWidth,img.naturalHeight];
  })));
  for(const [id,file,w,h] of pictures){
    if(id==='track3r'){
      assert.equal(file,'illustrations/assemblies/track3r-cover.png');
      assert.equal(Math.max(w,h),720);
    } else if (id==='droidbot-jr') {
      assert.equal(file,'illustrations/assemblies/droidbot-jr-reference.png');
      assert.equal(Math.max(w,h),1100);
    } else if (id==='robot-arm') {
      assert.equal(file,'illustrations/assemblies/robot-arm-reference.png');
      assert.equal(Math.max(w,h),1000);
    } else if (own.includes(id)) {
      assert.equal(file,'illustrations/own/'+id+'/cover.webp');
      assert.equal(Math.max(w,h)>=1000,true,id);
    } else if(pages[id]){
      const [n,width,height]=pages[id];
      assert.deepEqual([file,w,h],['illustrations/ev3lessons/'+id+'/'+n+'.webp',width,height]);
    } else {
      assert.equal(file,'illustrations/covers/'+id+'.png');
      assert.equal(Math.max(w,h),720);
    }
  }
  // Exercise every introduction without loading any external lesson or motor code.
  const published=await book.locator('#cards').evaluate(cards=>{
    const ids=[...cards.querySelectorAll('.grid>button')].map(b=>b.dataset.id);
    const saved=locale;
    for (const id of ids) {
      for (locale=0;locale<4;locale++) {
        introduction(id);
        const projects=[...el('ideas').children];
        const texts=projects.map(li=>{
          const sections=[...li.querySelectorAll('dd')].map(dd=>dd.textContent.trim());
          if (sections.length!==3 || sections.some(text=>!text)) throw Error(id+' '+locale);
          return li.querySelector('h3').textContent.trim()||'';
        });
        if (texts.length<3 || texts.length>5 || new Set(texts).size!==texts.length || texts.includes('') ||
            !el('summary').textContent.trim()) throw Error(id+' '+locale);
      }
    }
    locale=saved;
    return ids;
  });
  const inventory=require('./guides/catalogue.json');
  const active=new Set(require('./guides/subscription-guides.json'));
  const publicIds=[...new Set(inventory.filter(item=>item.kind!=='subscription' || active.has(item.id)).map(item=>item.id).concat(own.filter(id=>!require('./guides/own/'+id+'/model.json').variantOf)))];
  assert.deepEqual(published.sort(),publicIds.sort());
  for (const id of ['enterprise','discovery']) {
    await book.locator('[data-id='+id+']').dispatchEvent('click');
    assert.equal(await book.locator('#reader').isVisible(),false);
    assert.equal(await book.locator('.course:visible .chapter:visible').count(),1);
    const tabs=book.locator('#chapters button');
    assert.equal(await tabs.count(),5);
    assert.equal(await book.locator('#guideNav').locator('button, select:visible').evaluateAll(controls=>
      ['list','buildTab','ideasTab','variantsTab'].every(id=>controls.some(control=>control.id===id))),true);
    const rowTops=await tabs.evaluateAll(buttons=>buttons.map(button=>button.getBoundingClientRect().top));
    assert.equal(new Set(rowTops).size,1,'all chapters use the same row');
    const stepTops=await book.locator('.stepBar > *').evaluateAll(controls=>
      controls.map(control=>control.getBoundingClientRect().top));
    assert.equal(new Set(stepTops).size,1,'Back, Step and Next share one row');
    const count=id==='enterprise'?24:27;
    const steps=book.locator('#stepNumber');
    assert.equal(await steps.locator('option').count(),count);
    assert.equal(await book.locator('.course:visible .sheets img').count(),8);
    assert.equal(await book.locator('#stepPrev').isDisabled(),true);
    assert.equal(await book.locator('.choice-exercise').count(),0);
    const translations=await book.locator('.course:visible .chapter h2,.course:visible .step').evaluateAll(nodes=>
      nodes.map(node=>Array.from(node.querySelectorAll('span[lang]'),item=>[item.lang,item.textContent.trim()])));
    assert.equal(translations.length,count+5);
    for (const row of translations) {
      assert.deepEqual(row.map(([lang])=>lang),['en','nb','ru','de']);
      assert.equal(new Set(row.map(([,line])=>line).filter(Boolean)).size,4);
    }
    for (let i=0;i<count;i++) {
      await steps.selectOption(String(i));
      assert.equal(await book.locator('.step:visible').getAttribute('data-step'),String(i+1));
      assert.equal(await book.locator('.drawing[data-kind=build]').count(),1);
      assert.ok(await book.locator('.drawing img').evaluateAll(async images=>{
        await Promise.all(images.map(img=>img.decode()));
        return images.every(img=>{
          const size=img.closest('.inventory')?640:img.closest('.insets')?900:1440;
          return img.src.includes('illustrations/cad/') && Math.max(img.naturalWidth,img.naturalHeight)>=size &&
            img.getBoundingClientRect().width>0 && img.getBoundingClientRect().height>0;
        });
      }),id+' step '+(i+1));
      assert.ok(await book.locator('body').evaluate(b=>b.scrollWidth<=b.clientWidth+1));
    }
    assert.equal(await book.locator('#stepNext').isDisabled(),true);
    await tabs.nth(1).click();
    assert.equal(await steps.inputValue(),id==='enterprise'?'6':'7');
    await book.locator('#stepNext').click();
    await book.locator('.drawing[data-kind=build]').click();
    await book.locator('#fitDetail').click();
    assert.equal(await book.locator('#detailScroll.big img').isVisible(),true);
    await book.keyboard.press('Escape');
    await book.locator('#largeDrawing').waitFor({state:'hidden'});
    await book.locator('#seePage').click();
    assert.equal(await book.locator('#page').inputValue(),'4');
    await book.locator('#next').click();
    await book.locator('#toSteps').click();
    assert.equal(await steps.inputValue(),id==='enterprise'?'11':'12');
    await book.locator('#variantsTab').click();
    assert.equal(await book.locator('#versions button').count(),3);
    assert.equal(await book.locator('#versions [aria-pressed=true]').getAttribute('data-version'),id);
    await book.locator('[data-version='+id+'-dual]').click();
    assert.equal(await book.locator('#workshop').isVisible(),true);
    assert.match(await book.locator('#ports').textContent(),/Color.*Color/);
    assert.equal(await steps.inputValue(),id==='enterprise'?'11':'12');
    for (const [lang,title] of Object.entries({nb:'Hjul',ru:'Колёса',de:'Räder',en:'Wheels'})) {
      await book.locator('#lang').selectOption(lang);
      await checkCredit();
      assert.equal(await book.inputValue('#lang'),lang);
      assert.equal(await steps.inputValue(),id==='enterprise'?'11':'12');
      assert.equal(await book.locator('#versions [aria-pressed=true]').getAttribute('data-version'),id+'-dual');
      assert.equal(await book.locator('.step:visible span[lang]:visible').getAttribute('lang'),lang);
      assert.equal(await book.locator('.chapter:visible h2 span:visible').getAttribute('lang'),lang);
      assert.equal(await tabs.nth(1).textContent(),'2 · '+title);
      assert.ok(await book.locator('body').evaluate(b=>b.scrollWidth<=b.clientWidth+1));
    }
    await book.locator('#list').click();
  }
  await checkReports(book);
  await checkLines(book);
  assert.equal(await book.locator('#guideContent .course').count(),202+own.filter(id=>require('./guides/own/'+id+'/model.json').variantOf).length-(inventory.length-published.length));
  for (const id of ['telegraph','luuma','mindcub3r']) {
    await book.locator('[data-id="'+id+'"]').dispatchEvent('click');
    assert.equal(await book.locator('#workshop').isVisible(),false);
    assert.match(await book.locator('#link').getAttribute('href'),/^https:\/\//);
    await book.locator('#list').click();
  }
  // An author's guide shows every building page as a step, once and in building order.
  for (const [id,pages,from,skipped] of [['homi3',64,2,[]],['quadcopter',43,2,[43]],['cor3',50,3,[37,42,48,50]],['simple-sugo',12,2,[12]],
    ['droidbot-2',138,2,[]],['driving-bas3',132,2,[]],['nxt-rov3r',109,2,[]],['roost3r',187,2,[]],['east3r-bunny',132,2,[]],['wytch3',97,2,[]]]) {
    const shown=await book.locator('#guide-'+id+' .step:not([data-page="0"])').evaluateAll(rows=>rows.map(row=>Number(row.dataset.page)));
    assert.deepEqual(shown,Array.from({length:pages-from+1},(_,i)=>i+from).filter(page=>!skipped.includes(page)),id);
  }
  // Guides drawn again in small steps: every step has our own drawing, and every building page of the author stands beside at least one of them.
  // The skipped DroidBot Jr pages show one loose part, or a turn that the step before already shows.
  for (const [id,count,pages,from,skipped,plain=0] of [['droidbot-jr',66,62,3,[3,19,23,29,36,37,39,42,45,56,60]],['sambot',67,50,2,[]],
    ['im-possible-too',85,59,2,[]],['seesaw',43,16,2,[],1],['nxt-driving-base',35,24,1,[]]]) {
    const rows=await book.locator('#guide-'+id+' .step').evaluateAll(rows=>rows.map(row=>[row.dataset.step,row.dataset.plate||'',Number(row.dataset.page)]));
    assert.equal(rows.length,count,id);
    const drawn=rows.filter(([n,plate])=>new RegExp(id+'-step-0*'+n+'\\b').test(plate)).length;
    assert.equal(drawn,count-plain,id);
    const shown=[...new Set(rows.map(row=>row[2]))].filter(Boolean).sort((a,b)=>a-b);
    assert.deepEqual(shown,Array.from({length:pages-from+1},(_,i)=>i+from).filter(page=>!skipped.includes(page)),id);
  }
  await book.locator('[data-id=droidbot-jr]').dispatchEvent('click');
  await checkCredit();
  assert.equal(await book.locator('#plateSource').isVisible(),false);
  assert.equal(await book.locator('#stepNumber option').count(),66);
  await book.locator('#stepNumber').selectOption('19');
  assert.match(await book.locator('.step:visible').innerText(),/hollow end/);
  // The grey line beside our drawing says from which side the robot is seen.
  assert.match(await book.locator('#frameHint').innerText(),/^Seen from the front\. The robot's left side is on the right in the picture\.$/);
  // Our drawing stands beside the author's page, never instead of it.
  await book.locator('#stepNumber').selectOption('25');
  assert.equal(await book.locator('#drawings .sheetPreview').count(),1);
  const droidbotPlate=book.locator('#drawings .plate');
  assert.match(await droidbotPlate.getAttribute('src'),/droidbot-jr-step-26\.png$/);
  await droidbotPlate.evaluate(img=>img.decode());
  await book.locator('#list').click();
  await book.locator('[data-id=robot-arm]').dispatchEvent('click');
  assert.equal(await book.locator('#stepNumber option').count(),29);
  await book.locator('#stepNumber').selectOption('19');
  assert.match(await book.locator('.step:visible').innerText(),/Seat their flat faces together/);
  assert.match(await book.locator('#link').getAttribute('href'),/#page=67$/);
  await book.locator('#drawings .plate').evaluate(img=>img.decode());
  assert.equal(await book.locator('#plateSource').isVisible(),false);
  await book.locator('#list').click();
  const shared=[];
  for (const id of ['wytch3','track3r']) {
    await book.locator('[data-id="'+id+'"]').dispatchEvent('click');
    const steps=book.locator('#stepNumber');
    const group=book.locator('#guide-'+id+' .step[data-plate]');
    const positions=await group.evaluateAll(rows=>rows.map(s=>[
      s.dataset.step,s.dataset.plate,...Array.from(s.querySelectorAll('span[lang]'),t=>t.textContent.trim())
    ]));
    assert.equal(positions.length,id==='wytch3'?23:28);
    assert.ok(positions.every(row=>row.length===6 && row.every(Boolean)));
    if(id==='wytch3') shared.push(...positions);
    else assert.deepEqual(positions.slice(0,23),shared);
    assert.equal(await steps.inputValue(),'0');
    assert.ok(await book.locator('#plateSource').isVisible());
    for(let n=1;n<=positions.length;n++) {
      if(n!==1) await book.locator('#stepNext').click();
      assert.equal(await steps.inputValue(),String(n-1));
      const img=book.locator('#drawings .plate');
      const file='illustrations/assemblies/track3r-'+String(n).padStart(2,'0')+'.png';
      assert.equal(await img.getAttribute('src'),file);
      assert.equal(await img.evaluate(async i=>{await i.decode();return Math.max(i.naturalWidth,i.naturalHeight);}),1200);
      assert.equal(await book.locator('#seePage').isVisible(),false);
      if(n===23) {
        await book.locator('#drawings .drawing').click();
        assert.equal(await book.locator('#detailScroll img').getAttribute('src'),file);
        await book.locator('#closeDetail').click();
        for(const [i,lang] of ['en','nb','ru','de','en'].entries()) {
          await book.locator('#lang').selectOption(lang);
          assert.equal(await book.locator('html').getAttribute('lang'),lang);
          assert.equal(await steps.inputValue(),'22');
          const text=await book.locator('.step:visible span[lang]:visible').textContent();
          assert.equal(text,positions[22][2+i%4]);
          assert.match(text,/1–23/);
          assert.ok(await book.locator('body').evaluate(b=>b.scrollWidth<=b.clientWidth+1));
        }
      }
    }
    await book.locator('#stepNext').click();
    assert.equal(await book.locator('#seePage').isVisible(),true);
    if(id==='wytch3') {
      assert.match(await book.locator('#drawings .sheetPreview img').getAttribute('src'),/wytch3\/2\.webp$/);
    } else {
      assert.match(await book.locator('#link').getAttribute('href'),/TRACK3R\.pdf(#page=39)?$/);
      assert.equal(await book.locator('#drawings img').count(),0);
    }
    await book.locator('#list').click();
  }
  for (const [id,n,file,size] of [['wytch3',80,'wytch3-80',1280],['droidbot-2',138,'droidbot-2',1440]]) {
    await book.locator('[data-id="'+id+'"]').dispatchEvent('click');
    await checkCredit();
    const index=await book.locator('#guide-'+id+' .step').evaluateAll(
      (steps,number)=>steps.findIndex(step=>Number(step.dataset.page)===number),n);
    assert.ok(index>=0,id+' page '+n);
    await book.locator('#stepNumber').selectOption(String(index));
    const img=book.locator('#drawings .plate');
    assert.ok((await img.getAttribute('src')).endsWith('/'+file+'.png'));
    assert.equal(await img.evaluate(async i=>{await i.decode();return Math.max(i.naturalWidth,i.naturalHeight);}),size);
    await book.locator('#seePage').click();
    const original=book.locator('#picture');
    await original.evaluate(i=>i.decode());
    assert.ok((await original.getAttribute('src')).endsWith('/'+id+'/'+n+'.webp'));
    if (id==='wytch3') {
      const compare=book.locator('#compare button');
      assert.deepEqual(await compare.allTextContents(),['Page 79','Page 81']);
      await compare.last().click();
      assert.equal(await book.locator('#page').inputValue(),'81');
    }
    await book.locator('#list').click();
  }
  for(const [id,{pages}] of Object.entries(require('./guides/cad/pages.json'))){
    await book.locator('[data-id="'+id+'"]').dispatchEvent('click');
    await checkCredit();
    for(const n of pages){
      const index=await book.locator('#guide-'+id+' .step').evaluateAll(
        (steps,number)=>steps.findIndex(step=>Number(step.dataset.page)===number),n);
      assert.ok(index>=0,id+' page '+n);
      await book.locator('#stepNumber').selectOption(String(index));
      const pics=book.locator('#drawings img');
      assert.equal(await pics.count(),2);
      const [drawing,original]=await pics.evaluateAll(async images=>{
        await Promise.all(images.map(i=>i.decode()));
        return images.map(i=>i.src);
      });
      assert.ok(drawing.endsWith('/'+id+'-p'+n+'.png'));
      assert.ok(original.endsWith('/'+id+'/'+n+'.webp'));
      assert.ok(await book.locator('body').evaluate(b=>b.scrollWidth<=b.clientWidth+1));
    }
    await book.locator('#drawings .sheetPreview').click();
    assert.equal(await book.locator('#pageDetail .drawing').isVisible(),true);
    await book.locator('#pageDetail .drawing').click();
    await book.locator('#largeDrawing').waitFor();
    await book.keyboard.press('Escape');
    await book.locator('#list').click();
  }
  for (const [id,[,,folder,views]] of Object.entries(require('./guides/cad/models.json'))) {
    if (!folder) continue;
    await book.locator('[data-id="'+id+'"]').dispatchEvent('click');
    await checkCredit();
    assert.match(await book.locator('#description').getAttribute('href'),/RobotDesigns.html#panel/);
    const path=require('./guides/cad/order.json')[id]?.map(r=>r[0])||[];
    const handset=id==='flipper-sumo'?1:0;
    const steps=book.locator('#stepNumber');
    assert.equal(await book.locator('#workshop select').count(),1);
    assert.equal(await steps.locator('option').count(),path.length?path.length+handset:await book.locator('.course:visible .step').count());
    const img=book.locator('#drawings .plate').last();
    const drawn=stepDrawings(id);
    if(drawn){
      // Our order for a model that its author published without steps: a drawing and its parts on every step.
      const finished=({cyberbot:59,nxtbot:65,'nxt-camp-bot':30,'four-wheel-sumo':59,endeavour:55,'compact-bot':57}[id]||drawn)-1;
      assert.equal(await steps.locator('option').count(),drawn);
      for(let i=0;i<drawn;i++){
        if(i) await book.locator('#stepNext').click();
        assert.ok((await img.getAttribute('src')).endsWith('/'+id+'-step-'+String(i+1).padStart(2,'0')+'.png'));
        assert.ok(await book.locator('#drawings img').evaluateAll(async pics=>{
          await Promise.all(pics.map(p=>p.decode()));
          return pics.every(p=>p.naturalWidth>0);
        }));
        // The author's finished robot stands beside our drawing of it. CyberBot goes on with an option.
        assert.equal(await book.locator('#drawings img[src$="/'+id+'/1.webp"]').count(),Number(i===finished));
      }
      assert.equal(await book.locator('#stepNext').isDisabled(),true);
      assert.ok(await book.locator('body').evaluate(b=>b.scrollWidth<=b.clientWidth+1));
      await steps.selectOption(String(finished));
    } else if(!path.length||handset){
      assert.ok((await img.getAttribute('src')).endsWith('/'+id+'.png'));
      assert.equal(await img.evaluate(async i=>{await i.decode();return Math.max(i.naturalWidth,i.naturalHeight);}),1440);
    }
    if(path.length){
      const overviews=new Set();
      for(const [i,n] of path.entries()){
        const position=i+handset;
        if(position) await book.locator('#stepNext').click();
        assert.equal(await steps.inputValue(),String(position));
        assert.ok((await img.getAttribute('src')).endsWith('/'+id+'-s'+n+'.png'));
        const parts=require('./guides/cad/trays.json')[id][n]?.split(' ')||[];
        assert.equal(await book.locator('#drawings .inventory img').count(),parts.length);
        assert.ok(await book.locator('#drawings img').evaluateAll(async pics=>{
          await Promise.all(pics.map(i=>i.decode()));
          return pics.every(i=>Math.max(i.naturalWidth,i.naturalHeight)===(i.classList.contains('plate')?1200:640));
        }));
        assert.ok(await book.locator('body').evaluate(b=>b.scrollWidth<=b.clientWidth+1));
        if((id==='triple-torque'?[1,6,12,19,20,29]:[1,8,23,31,36]).includes(Number(n))){
          await book.locator('#summaryView').click();
          const view=book.locator('#detailScroll img');
          await view.evaluate(i=>i.decode());
          overviews.add(await view.getAttribute('src'));
          assert.ok(await book.locator('#detailScroll p').textContent());
          await book.locator('#closeDetail').click();
          assert.equal(await steps.inputValue(),String(position));
        }
      }
      assert.deepEqual([...overviews],views.slice(handset).map(s=>'illustrations/cad/'+id+s+'.png'));
      assert.equal(await book.locator('#stepNext').isDisabled(),true);
      assert.equal(await book.locator('.step:visible').count(),1);
      await book.locator('#stepPrev').click();
      assert.equal(await steps.inputValue(),String(path.length+handset-2));
      await steps.selectOption('0');
      assert.equal(await book.locator('#stepPrev').isDisabled(),true);
      await book.locator('#chapters button').last().click();
      assert.ok((await img.getAttribute('src')).endsWith(id==='triple-torque'?'-s19.1.png':'-s23.png'));
    }
    await book.locator('#seePage').click();
    await book.locator('#picture').evaluate(img=>img.decode());
    await book.locator('#list').click();
  }
  await book.setViewportSize(oldSize);
  await book.locator('#find').fill('554');
  assert.equal(await book.locator('[data-id=fll-554]').count(),0);
  assert.equal(await book.locator('#guide-fll-554').count(),0);
  const sources=JSON.parse(require('node:fs').readFileSync('dist/editor/sources.json','utf8'));
  assert.equal(Object.hasOwn(sources,'fll-554'),false);
  await book.locator('#find').fill('Easy Bot');
  await book.locator('[data-id=fll-263]').dispatchEvent('click');
  assert.equal(await book.locator('#workshop').isVisible(),true);
  assert.match(await book.locator('#link').getAttribute('href'),/materials\/263-/);
  await book.locator('#list').click();
  await book.locator('#find').fill('enterprise');
  await book.locator('[data-id=enterprise]').dispatchEvent('click');
  await book.locator('#chapters button').nth(2).click();
  await book.locator('#seePage').click();
  assert.equal(await book.locator('#page').inputValue(),'6');
  await book.locator('#picture').evaluate(image=>image.decode());
  assert.equal(await book.locator('#picture').evaluate(image=>image.naturalWidth),1701);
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
    assert.ok(await book.locator('#reader').isVisible());
    assert.equal(await book.locator('#page').inputValue(),'1');
  }
};
