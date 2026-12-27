'use strict';
const $ = id => document.getElementById(id);
const panel = document.querySelector('aside');
const samples = {
  touch:"if robot.pressed(1):\n    robot.write('Hello!', 1)\n    robot.beep(660, 0.2)\nelse:\n    robot.write('Try touch 1', 1)",
  loops:"robot.move_speed(20)\nfor _ in range(3):\n    robot.move('forward', 1, 'seconds')\n    robot.steer(100, 0.5, 'rotations')",
  message:"with robot.start():\n    robot.broadcast_wait('go')\n    robot.led('green')\nwith robot.receive('go'):\n    robot.image('smile')\n    robot.beep(523, 0.15)"
};
let editor, files, problems, python = false, busy = false, ticket = 0, connected = null;
const requests = new Map();
window.complete = (id, result) => {
  requests.get(id)?.(result);
  requests.delete(id);
};
async function send(method, args={}) {
  const raw = JSON.stringify({method, lang:language, ...args});
  const response = window.mobile ?
    await new Promise(resolve => { requests.set(++ticket, resolve); window.mobile.request(ticket,raw); }) :
    await window.pywebview.api.request(raw);
  const data = JSON.parse(response);
  if ('error' in data) {
    const message = data.error;
    if (Object.hasOwn(pack().ui,message)) throw Object.assign(Error(t(message,{limit:data.limit})),{key:message});
    const kind = /classroom runtime/.test(message) ? 'simOnly' : 'problem';
    throw Error(language === 'en' ? message : t(kind)+' · '+message);
  }
  return data;
}
function renderConnection() {
  const button = $('connect');
  button.classList.toggle('connected',Boolean(connected));
  if (connected) {
    const level = t('batteryLevel',{level:connected.battery});
    $('brickGauge').style.setProperty('--charge',connected.battery+'%');
    button.title = connected.device+' · '+level;
    button.classList.toggle('low',connected.battery <= 20);
    button.setAttribute('aria-label',t('connect')+' · '+button.title);
  } else {
    button.title = t(window.browserStudio || window.mobile ? 'connect' : 'pair');
    button.setAttribute('aria-label',t('connect'));
  }
  for (const control of document.querySelectorAll('[data-robot]')) control.disabled = !connected;
}
function status(message, error=false, good=false) {
  const bar = document.querySelector('footer');
  bar.textContent = message;
  bar.classList.toggle('error',error);
  bar.classList.toggle('good',good);
}
// One lamp with words: what is loading, or what went wrong and what to do.
// Inside the website it stands in the site's own bar, beside the guides.
let runtime = {key:'loadingPython'}, slow;
function showRuntime() {
  const {key,detail} = runtime, failed = Boolean(key && !/^(loading|slow|loaded)/.test(key));
  const text = key ? t(key) : '', el = $('runtime');
  el.textContent = text;
  el.title = detail || '';
  el.classList.toggle('ready',key === 'loaded');
  el.classList.toggle('failed',failed);
  if (window.browserStudio && window !== parent)
    parent.postMessage({studioState:{text,failed,ready:key === 'loaded',reload:t('reloadPage')}},location.origin);
}
function setRuntime(key,detail) {
  clearTimeout(slow);
  runtime = {key,detail};
  showRuntime();
  if (key?.startsWith('loading')) slow = setTimeout(() => setRuntime('slowLoad'),12000);
}
function active() {
  if (python) editor.checkWorkspace();
  return python ? {source:$('code').value} : {program:editor.read()};
}
const capture = () => ({python, code:$('code').value, blocks:editor.snapshot()});
// What the blocks say, leaving out where they stand. Moving a block is not an unsaved change.
let known;
function meaning() {
  try { return JSON.stringify(editor.read(true))+editor.loose().length; } catch { return ''; }
}
function fill({program,source}) {
  editor.load(program);
  $('code').value = source;
  switchTo(false);
}
function persist() {
  try {
    localStorage.setItem('lesson-v1', JSON.stringify(capture()));
    return true;
  } catch {
    status(t('local'),true);
    return false;
  }
}
function showPanel(open) {
  if (!open) stopReplay();
  panel.classList.toggle('shown',open);
  if (open) fields();
  $('inspect').setAttribute('aria-expanded',String(open));
}
function switchTo(py) {
  python = py;
  $('canvas').hidden = py;
  $('surface').hidden = py;
  if (py) {
    editor.workspace.getToolbox().clearSelection();
    $('pan').hidden = true;
  }
  $('palette').hidden = py;
  $('code').hidden = !py;
  window.PythonEditor?.display(py,t('code'));
  $('python').setAttribute('aria-pressed',String(py));
  $('blocks').setAttribute('aria-pressed',String(!py));
  problems.clear();
  problems.show([]);
  scheduleCheck();
  if (!py) editor.resize();
  showPanel(false);
  known = meaning();
  persist();
}
function action(fn) {
  return async () => {
    if (busy || !editor) return;
    stopReplay();
    busy = true;
    const parts = ['tools','files','view','sample','tabs','workbench'].map($);
    for (const part of parts) part.inert = true;
    try { await fn(); }
    catch (e) { status(e.message,true); }
    finally {
      busy = false;
      for (const part of parts) part.inert = false;
    }
  };
}
let pendingCheck, revision = 0;
// Advice stands in the same list, after the problems.
function findings({problems:found,indent}) {
  return indent && !found.some(p => p.line === indent) ?
    [...found,{stage:'advice',advice:t('indent'),line:indent}] : found;
}
// Look for problems before connecting, sending or simulating.
async function blocked(simulating=false) {
  if (!python && editor.loose().length) return problems.loose();
  const {problems:found} = await send('problems',active());
  return problems.report(found.filter(p => !simulating || p.stage === 'python'));
}
async function checkSource() {
  const ticket = ++revision;
  const source = $('code').value;
  const result = await send('check',{source});
  if (ticket === revision && python && source === $('code').value) problems.show(findings(result));
  return result.issue && result.problems[0];
}
function scheduleCheck() {
  clearTimeout(pendingCheck);
  ++revision;
  // Incomplete stacks are normal while dragging, and half a line is normal while typing.
  if (python) pendingCheck = setTimeout(() => checkSource().catch(e => status(e.message,true)),900);
}
function generate() {
  return send('convert',python ? active() : {...active(),previous:$('code').value});
}
// Ask before a switch that cannot show the lesson one to one.
function mismatch(title,text,stay,skip) {
  const dialog = $('mismatch');
  $('mismatchTitle').textContent = t(title);
  $('mismatchText').textContent = text;
  $('mismatchStay').textContent = t(stay);
  $('mismatchSkip').hidden = !skip;
  if (skip) $('mismatchSkip').textContent = t(skip);
  dialog.returnValue = 'stay';
  return new Promise(resolve => {
    dialog.onclose = () => resolve(dialog.returnValue === 'skip');
    dialog.showModal();
  });
}
let converted;
async function convert() {
  if (python) {
    const problem = await checkSource();
    if (problem) {
      status(t('pythonTitle'),true);
      await mismatch('pythonTitle',(problem.line ? t('line',{number:problem.line})+': ' : '')+
        problems.words(problem).join(' '),'pythonStay');
      return;
    }
    const source = $('code').value, result = await generate();
    if (result.pythonOnly?.length) {
      status(t('noBlocksTitle'),true);
      await mismatch('noBlocksTitle',t('noBlocks',{steps:[...new Set(result.pythonOnly.map(step => step.name))].join(', ')}),'pythonStay');
      return;
    }
    if (!result.keeps && converted?.source !== source &&
        !await mismatch('layoutTitle',t('layoutText'),'pythonStay','layoutSkip')) return;
    // Keep block positions when no structural edit was made, and always keep loose blocks.
    // The order of the stacks can differ between the text and the canvas.
    const stacks = program => JSON.stringify(program.map(stack => JSON.stringify(stack)).sort());
    let same = false;
    try { same = stacks(editor.read(true)) === stacks(result.program); } catch {}
    if (!same) editor.load(result.program,
      editor.loose().map(b => Blockly.serialization.blocks.save(b,{addCoordinates:true})));
    converted = {source,program:JSON.stringify(result.program)};
    switchTo(false);
    status(t('convertedBlocks')+(source.includes('#') ? ' '+t('pythonOnly') : ''));
    return;
  }
  editor.checkWorkspace();
  const count = editor.loose().length;
  if (count) {
    const attached = editor.read(true).length > 0;
    if (!await mismatch('looseTitle',t('looseText',{count}),'looseShow',attached && 'looseSkip')) {
      editor.showLoose();
      status(t('loose'),true);
      return;
    }
  }
  const result = await send('convert',{program:editor.read(true),previous:$('code').value});
  // An unchanged lesson gets its own text back, spacing included.
  $('code').value = converted?.program === JSON.stringify(result.program) && converted.source === $('code').value ?
    converted.source : result.source;
  switchTo(true);
  status(t('converted'));
}
const inputs = {};
const sensors = {
  touch:['Touch',['Released','Pressed']], reflection:['Reflection %',0,100],
  ambient:['Ambient %',0,100], color:['Color',['None','Black','Blue','Green','Yellow','Red','White','Brown']],
  distance:['Distance (mm)',0,2550], angle:['Gyro (°)',-32768,32767], gyro_rate:['Rate (°/s)',-440,440]
};
// Shown only when the lesson uses them.
const rareSensors = {
  proximity:['proximity',0,100], remote:['remote',0,11], beacon_heading:['beacon',-25,25], beacon_distance:['beacon',-1,100],
  rgb_red:['rgb',0,1023], rgb_green:['rgb',0,1023], rgb_blue:['rgb',0,1023]
};
function uses(op) {
  try { return (python ? $('code').value : JSON.stringify(editor.read(true))).includes(op); } catch { return false; }
}
function fields() {
  $('sensorFields').replaceChildren();
  const rare = Object.entries(rareSensors).filter(([,[op]]) => uses(op));
  for (const [key,[title,lo,hi]] of [...Object.entries(sensors),...rare]) {
    const label = document.createElement('label'), k = key+$('port').value;
    const input = document.createElement(Array.isArray(lo) ? 'select' : 'input');
    if (Array.isArray(lo)) lo.forEach((txt,i) => input.add(new Option(choice(txt.toLowerCase()),i)));
    else { input.type = 'number'; input.min = lo; input.max = hi; }
    input.value = inputs[k] ?? 0;
    input.oninput = () => inputs[k] = Number(input.value);
    label.append(t(key),input);
    $('sensorFields').append(label);
  }
}
let lastResult;
function display(result) {
  lastResult = result;
  const {angles,led,display,seconds} = result;
  $('cue').hidden=$('timeline').hidden=true;
  panel.querySelector('.badge').textContent=t('offline');
  $('elapsed').textContent = seconds.toFixed(2)+' '+t('second');
  $('angles').replaceChildren();
  for (const [name,angle] of Object.entries(angles)) {
    const el = document.createElement('div'), val = document.createElement('span');
    val.textContent = Math.round(angle)+'°';
    el.append(name,val);
    $('angles').append(el);
  }
  $('led').style.background = ({red:'#f44554',green:'#14bd82',orange:'#f59928'})[led.split('_')[0]] || '';
  drawScreen(display);
  renderEvents(result);
}
function drawScreen(display) {
  const ctx = $('screen').getContext('2d');
  ctx.clearRect(0,0,178,128);
  ctx.fillStyle = '#29364b';
  ctx.textBaseline = 'top';
  if (display.image) {
    ctx.font = '70px sans-serif';
    ctx.fillText(({heart:'♥',smile:'☺',arrow:'➜',cross:'×',tick:'✓',surprised:'⊙'})[display.image],52,26);
  }
  for (const [key,value] of Object.entries(display)) {
    if (key === 'image') continue;
    const [x,y] = key.split(',').map(Number), [text,font] = value;
    if (font === 'line') {
      const [,,toX,toY] = key.split(',').map(Number);
      ctx.beginPath();
      ctx.moveTo(x+.5,y+.5);
      ctx.lineTo(toX+.5,toY+.5);
      ctx.lineCap = 'square';
      ctx.strokeStyle = ctx.fillStyle;
      ctx.stroke();
      continue;
    }
    ctx.font = ({small:'8px',normal:'10px',large:'17px',bold:'bold 12px'})[font]+' monospace';
    ctx.fillText(text,x,y);
  }
  $('screen').setAttribute('aria-label',[t('screen'),display.image,...Object.values(display).filter(Array.isArray).map(row=>row[0])].filter(Boolean).join(' · '));
}
function renderEvents(result) {
  const {events,variables,lists,complete}=result;
  $('events').replaceChildren();
  for (const [at,what,...data] of events) {
    const row = document.createElement('div'), time = document.createElement('time');
    row.className='event';
    time.textContent = at.toFixed(2)+' '+t('second');
    const description = eventLabel(what,data);
    row.append(time,description);
    $('events').append(row);
  }
  for (const [name,value] of Object.entries({...variables,...lists})) {
    const row = document.createElement('div');
    row.textContent = name+' = '+JSON.stringify(value).slice(0,300);
    $('events').append(row);
  }
  if (!$('events').childElementCount) $('events').textContent = t('noOutput');
  status(t(complete ? 'finished' : 'limitReached'));
  showPanel(true);
}
async function start() {
  const initial = await send('init');
  for (const [id,name] of Object.entries(Languages.names)) $('language').add(new Option(name,id));
  localize(language);
  let removeZoom;
  function create() {
    editor = createEditor(initial.blocks,initial.groups);
    removeZoom = installZoom(editor);
    editor.workspace.addChangeListener(e => {
      if (e.isUiEvent) return;
      if (!python) problems.clear();
      if (document.querySelector('#canvas .loose')) editor.markLoose(true);
      const now = meaning();
      if (known !== undefined && now !== known) files.touch();
      known = now;
      persist();
    });
  }
  problems = installProblems();
  files = installFiles({capture, renamed:name => status(name), show(state) {
    editor.restore(state.blocks);
    $('code').value = state.code;
    switchTo(state.python);
    welcome();
    status(files.name);
  }});
  create();
  // The banner and footer can both wrap without a window resize.
  let unseen = false;
  new ResizeObserver(([{contentRect}]) => {
    if (!contentRect.width) { unseen = true; return; }
    if (!python) editor.resize();
    // The observer is silent while the whole page is hidden, so ask the editor too.
    if (unseen || editor.away()) editor.redraw();
    unseen = false;
  }).observe($('canvas'));
  document.fonts?.ready.then(() => editor.redraw());
  const changeLanguage=action(async () => {
    const id = $('language').value;
    const snapshot = editor.snapshot(), zoom = editor.workspace.scale;
    const showing = panel.classList.contains('shown');
    removeZoom();
    editor.workspace.dispose();
    $('palette').setAttribute('aria-pressed','true');
    $('pan').hidden = true;
    $('surface').hidden = $('canvas').hidden = false;
    localize(id);
    create();
    editor.restore(snapshot);
    editor.workspace.setScale(zoom);
    editor.home();
    switchTo(python);
    if (lastResult) display(lastResult);
    else welcome();
    showPanel(showing);
    status(t('langChanged'));
    if (python) await checkSource();
  });
  $('language').onchange = changeLanguage;
  window.addEventListener('message',event=>{
    if (window===parent || event.source!==parent || event.origin!==location.origin) return;
    if (event.data?.studioAI) return AI.settings();
    const id=event.data?.studioLanguage;
    if (typeof id!=='string' || !Object.hasOwn(Languages.names,id) || id===language) return;
    const apply=()=>{
      if (busy) { setTimeout(apply,100); return; }
      $('language').value=id;
      changeLanguage();
    };
    apply();
  });
  let saved;
  try { saved = JSON.parse(localStorage.getItem('lesson-v1')); } catch {}
  if (saved?.blocks) {
    editor.restore(saved.blocks);
    $('code').value = saved.code;
    // Earlier versions put the lines for other Python editors into every program. Take them out once.
    if (!localStorage.getItem('own-code-v1')) {
      const plain = async source => (await send('unwrap',{source})).source;
      $('code').value = await plain(saved.code || '');
      await files.rewrite(plain);
    }
    switchTo(saved.python);
    if (!localStorage.getItem('lesson-tabs')) files.restored();
  } else {
    editor.load(initial.program);
    known = meaning();
    files.starter();
  }
  try { localStorage.setItem('own-code-v1','1'); } catch {}
  files.render();

  // The keys on the virtual brick and the menu below it hold the same input.
  const keys = document.querySelectorAll('.keypad button');
  function hold(value) {
    inputs.button0 = value;
    $('button').value = String(value);
    for (const key of keys) key.setAttribute('aria-pressed',String(Number(key.dataset.key) === value));
  }
  $('button').onchange = () => hold(Number($('button').value));
  for (const key of keys) key.onclick = () =>
    hold(key.getAttribute('aria-pressed') === 'true' ? 0 : Number(key.dataset.key));
  $('port').onchange = fields;
  $('code').oninput = () => { stopReplay(); files.touch(); persist(); scheduleCheck(); };
  let tabNavigates = false;
  $('code').onkeydown = e => {
    if (e.key === 'Tab' && !tabNavigates && !e.shiftKey) {
      e.preventDefault();
      e.target.setRangeText('    ',e.target.selectionStart,e.target.selectionEnd,'end');
      files.touch();
      persist();
      scheduleCheck();
    }
    tabNavigates = e.key === 'Escape';
  };
  $('ai').onclick = AI.settings;
  $('undo').onclick = () => editor.workspace.undo(false);
  $('redo').onclick = () => editor.workspace.undo(true);
  $('inspect').onclick = () => showPanel(!panel.classList.contains('shown'));
  $('close').onclick = () => showPanel(false);
  $('blocks').onclick = action(() => python && convert());
  $('python').onclick = action(() => !python && convert());
  $('sample').onchange = action(async () => {
    const choice = $('sample').value;
    $('sample').value = '';
    if (!choice) return;
    const result = await send('convert',choice === 'chime' ? {program:initial.program} : {source:samples[choice]});
    files.add(choice,() => fill(result));
    status(t('example'));
  });
  $('new').onclick = action(async () => {
    const result = await send('convert',{source:'pass'});
    files.add('my_lesson.py',() => fill(result));
    status(t('newReady'));
  });
  $('save').onclick = action(async () => {
    editor.checkWorkspace();
    const raw = python && await checkSource();
    // The file also runs in other Python editors. The lines for that stay out of the student's way here.
    const {source} = await send('wrap',{source:python ? $('code').value : (await generate()).source});
    const {name} = await send('export',{source,name:files.name});
    files.saved(name);
    status(t(raw ? 'original' : 'saved'));
  });
  $('open').onclick = action(async () => {
    const file = await send('open'), {source} = await send('unwrap',{source:file.source.replace(/^\uFEFF/,'')});
    const {issue} = await send('check',{source});
    const program = issue ? [] : (await send('convert',{source})).program;
    files.add(file.name || '',() => {
      editor.load(program);
      $('code').value = source;
      switchTo(true);
    });
    status(t(issue ? issue.kind : 'opened'));
  });
  const simulate = action(async () => {
    if (await blocked(true)) return;
    const lesson=active();
    prepareAudio();
    showPanel(true);
    panel.scrollTop=0;
    status(t('running'));
    const result=await send('simulate',{...lesson,inputs,seconds:Number($('limit').value)});
    // The virtual brick met a step it cannot do. Point at it.
    if (result.problem) {
      showPanel(false);
      problems.report([result.problem]);
      return;
    }
    display(result);
    replay(result);
  });
  $('simulate').onclick = () => playing ? stopReplay() : simulate();
  $('compile').onclick = action(async () => {
    if (await blocked()) return;
    const result = await send('compile',active());
    status(t('compiled',{size:result.size}),false,true);
  });
  $('connect').onclick = action(async () => {
    if (!window.mobile && !window.browserStudio) {
      $('pair').returnValue = 'cancel';
      const answer = new Promise(resolve => $('pair').onclose = () => resolve($('pair').returnValue));
      $('pair').showModal();
      if (await answer !== 'ok') return;
    }
    connected = await send('connect',{address:$('address').value});
    renderConnection();
    status(t('battery'));
  });
  for (const [method,done] of Object.entries({play:'played',upload:'uploaded',direct:'streamed'})) $(method).onclick = action(async () => {
    if (!connected || await blocked()) return;
    const lesson = active();
    const result = await send('compile',lesson);
    if (method === 'direct' && !result.tones) throw Error(t('onlySound'));
    status(t(method === 'play' && result.mask ? 'moving' : method+'Hint'));
    const {running} = await send(method,lesson);
    status(t(running === 'stopped' ? 'stoppedOnRobot' : running ? 'onRobot' : done));
  });
  // The main action also leads to the connection. Running still needs its own press.
  const run = $('play').onclick, ready = action(async () => { clear = !await blocked(); });
  let clear;
  $('play').onclick = async () => {
    if (connected) return run();
    clear = false;
    await ready();
    if (clear) $('connect').click();
  };
  setRuntime('loaded');
  $('compile').disabled = $('simulate').disabled = $('play').disabled = false;
  function welcome() {
    display({angles:{A:0,B:0,C:0,D:0},led:'off',display:{'18,46':['Brick Studio','large'],'18,72':[t('ready'),'normal']},
             seconds:0,events:[],variables:{},lists:{}});
    lastResult = null;
    showPanel(false);
    $('events').textContent = t('hint');
  }
  welcome();
  status(t(saved ? 'restored' : 'welcome'));
}
function begin() {
  start().catch(e => {
    setRuntime(['noPython','noTools'].includes(e.key) ? e.key : 'noStart',e.message);
    status(e.message,true);
  });
}
setRuntime(window.studioStage || 'loadingPython');
if (window.mobile || window.pywebview?.api) begin();
else window.addEventListener('pywebviewready',begin,{once:true});
