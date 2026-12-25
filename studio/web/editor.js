'use strict';
const $ = id => document.getElementById(id);
const panel = document.querySelector('aside');
const samples = {
  touch:"if robot.pressed(1):\n    robot.write('Hello!', 1)\n    robot.beep(660, 0.2)\nelse:\n    robot.write('Try touch 1', 1)",
  loops:"robot.move_speed(20)\nfor _ in range(3):\n    robot.move('forward', 1, 'seconds')\n    robot.steer(100, 0.5, 'rotations')",
  message:"with robot.start():\n    robot.broadcast_wait('go')\n    robot.led('green')\nwith robot.receive('go'):\n    robot.image('smile')\n    robot.beep(523, 0.15)",
  empty:"pass"
};
let editor, python = false, busy = false, ticket = 0, connected = false;
const requests = new Map();
window.complete = (id, result) => {
  requests.get(id)?.(result);
  requests.delete(id);
};
async function send(method, args={}) {
  const raw = JSON.stringify({method, ...args});
  const response = window.mobile ?
    await new Promise(resolve => { requests.set(++ticket, resolve); window.mobile.request(ticket,raw); }) :
    await window.pywebview.api.request(raw);
  const data = JSON.parse(response);
  if ('error' in data) throw Error(data.error);
  return data;
}
function status(message, error=false) {
  const bar = document.querySelector('footer');
  bar.textContent = message;
  bar.classList.toggle('error',error);
}
function active() {
  return python ? {source:$('code').value} : {program:editor.read()};
}
function persist() {
  try {
    localStorage.setItem('lesson-v1', JSON.stringify({python, code:$('code').value, blocks:editor.snapshot()}));
  } catch { status('Local save unavailable. Use Save .py before closing.',true); }
}
function showPanel(open) {
  panel.classList.toggle('shown',open);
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
  $('python').setAttribute('aria-pressed',String(py));
  $('blocks').setAttribute('aria-pressed',String(!py));
  $('convert').textContent = py ? '← Convert to Blocks' : 'Convert to Python →';
  if (!py) editor.resize();
  showPanel(false);
  persist();
}
function action(fn) {
  return async () => {
    if (busy || !editor) return;
    busy = true;
    document.querySelector('nav').inert = true;
    $('workbench').inert = true;
    try { await fn(); }
    catch (e) { status(e.message,true); }
    finally {
      busy = false;
      document.querySelector('nav').inert = false;
      $('workbench').inert = false;
    }
  };
}
async function convert() {
  const result = await send('convert',active());
  // Keep original Python comments and workspace positions when no structural edit was made.
  if (python) {
    let same = false;
    try { same = JSON.stringify(editor.read()) === JSON.stringify(result.program); } catch {}
    if (!same) editor.load(result.program);
  } else {
    let original;
    try { original = await send('convert',{source:$('code').value}); } catch {}
    if (!original || original.source !== result.source) $('code').value = result.source;
  }
  switchTo(!python);
  status(python ? 'Edit Python, then convert back to see the blocks.' : 'Your Python lesson is now in blocks.');
}
const inputs = {};
const sensors = {
  touch:['Touch',['Released','Pressed']], reflection:['Reflection %',0,100],
  ambient:['Ambient %',0,100], color:['Color',['None','Black','Blue','Green','Yellow','Red','White','Brown']],
  distance:['Distance (mm)',0,2550], angle:['Gyro (°)',-32768,32767], gyro_rate:['Rate (°/s)',-440,440]
};
function fields() {
  $('sensorFields').replaceChildren();
  for (const [key,[title,lo,hi]] of Object.entries(sensors)) {
    const label = document.createElement('label'), k = key+$('port').value;
    const input = document.createElement(Array.isArray(lo) ? 'select' : 'input');
    if (Array.isArray(lo)) lo.forEach((txt,i) => input.add(new Option(txt,i)));
    else { input.type = 'number'; input.min = lo; input.max = hi; }
    input.value = inputs[k] ?? 0;
    input.oninput = () => inputs[k] = Number(input.value);
    label.append(title,input);
    $('sensorFields').append(label);
  }
}
function display({angles,led,display,seconds,complete,events,variables,lists}) {
  $('elapsed').textContent = seconds.toFixed(2)+' s';
  $('angles').replaceChildren();
  for (const [name,angle] of Object.entries(angles)) {
    const el = document.createElement('div'), val = document.createElement('span');
    val.textContent = Math.round(angle)+'°';
    el.append(name,val);
    $('angles').append(el);
  }
  $('led').style.background = ({red:'#f44554',green:'#14bd82',orange:'#f59928'})[led.split('_')[0]] || '';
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
    ctx.font = ({small:'8px',normal:'10px',large:'17px',bold:'bold 12px'})[font]+' monospace';
    ctx.fillText(text,x,y);
  }
  $('events').replaceChildren();
  for (const [at,what,...data] of events) {
    const row = document.createElement('div'), time = document.createElement('time');
    time.textContent = at.toFixed(2)+' s';
    const description = what === 'tone' ? data[0] === null ? 'Silence' :
      data[0]+' Hz · '+(data[1] === null ? 'on' : data[1]+' s')+' · '+data[2]+'%' :
      what+'  '+data.filter(x => x !== null).join('  ');
    row.append(time,description);
    $('events').append(row);
  }
  for (const [name,value] of Object.entries({...variables,...lists})) {
    const row = document.createElement('div');
    row.textContent = name+' = '+JSON.stringify(value).slice(0,300);
    $('events').append(row);
  }
  if (!$('events').childElementCount) $('events').textContent = 'No output during this preview.';
  status(complete ? 'Simulation finished. The brick was not contacted.' : 'Preview ended at the time limit. Events or loops may still be waiting.');
  showPanel(true);
}
async function start() {
  const initial = await send('init');
  editor = createEditor(initial.blocks,initial.groups);
  installZoom(editor);
  let saved;
  try { saved = JSON.parse(localStorage.getItem('lesson-v1')); } catch {}
  if (saved?.blocks) {
    editor.restore(saved.blocks);
    $('code').value = saved.code;
    switchTo(saved.python);
  } else editor.load(initial.program);
  fields();
  ['None','Left','Center','Right','Up','Down'].forEach((v,i) => $('button').add(new Option(v,i)));
  $('button').onchange = () => inputs.button0 = Number($('button').value);
  $('port').onchange = fields;
  $('code').oninput = persist;
  let tabNavigates = false;
  $('code').onkeydown = e => {
    if (e.key === 'Tab' && !tabNavigates && !e.shiftKey) {
      e.preventDefault();
      e.target.setRangeText('    ',e.target.selectionStart,e.target.selectionEnd,'end');
      persist();
    }
    tabNavigates = e.key === 'Escape';
  };
  editor.workspace.addChangeListener(e => { if (!e.isUiEvent) persist(); });
  $('undo').onclick = () => editor.workspace.undo(false);
  $('redo').onclick = () => editor.workspace.undo(true);
  $('inspect').onclick = () => showPanel(!panel.classList.contains('shown'));
  $('close').onclick = () => showPanel(false);
  $('blocks').onclick = action(() => python && convert());
  $('python').onclick = action(() => !python && convert());
  $('convert').onclick = action(convert);
  $('sample').onchange = action(async () => {
    const choice = $('sample').value;
    $('sample').value = '';
    if (!choice || !confirm('Replace the current lesson? Save a copy first if you want to keep it.')) return;
    const result = await send('convert',choice === 'chime' ? {program:initial.program} : {source:samples[choice]});
    editor.load(result.program);
    $('code').value = result.source;
    switchTo(false);
    status('Example ready. Press Simulate to try it.');
  });
  $('save').onclick = action(async () => {
    const result = await send('convert',active());
    let source = result.source;
    if ($('code').value.includes('from studio import classroom') &&
        $('code').value.includes('@classroom') && $('code').value.includes('lesson.run()')) {
      try {
        if ((await send('convert',{source:$('code').value})).source === source) source = $('code').value;
      } catch {}
    }
    await send('export',{source});
    status('Python lesson saved.');
  });
  $('open').onclick = action(async () => {
    const {source} = await send('open');
    const result = await send('convert',{source});
    if (!confirm('Replace your current lesson with this Python file?')) return;
    editor.load(result.program);
    $('code').value = source;
    switchTo(true);
    status('Opened a Python lesson. Convert to see its blocks.');
  });
  $('simulate').onclick = action(async () => display(await send('simulate',
      {...active(),inputs,seconds:Number($('limit').value)})));
  $('compile').onclick = action(async () => {
    const result = await send('compile',active());
    status('Standalone .rbf ready · '+result.size+' bytes · '+(result.mask ? 'uses motors' : 'no motors')+' · offline check only');
  });
  $('connect').onclick = action(async () => {
    if (!window.mobile) {
      $('pair').returnValue = 'cancel';
      const answer = new Promise(resolve => $('pair').onclose = () => resolve($('pair').returnValue));
      $('pair').showModal();
      if (await answer !== 'ok') return;
    }
    const result = await send('connect',{address:$('address').value});
    $('connect').querySelector('span').textContent = result.device+' · '+result.battery+'%';
    $('connect').classList.add('connected');
    connected = true;
    $('play').disabled = false;
    status('Battery checked. Playback needs your confirmation.');
  });
  $('play').onclick = action(async () => {
    if (!connected) return;
    const lesson = active();
    const result = await send('compile',lesson);
    if (!result.playable) throw Error('Use one start stack with only sound and wait blocks.');
    await send('play',lesson);
    status('Lesson verified and played on the EV3.');
  });
  $('convert').disabled = $('simulate').disabled = false;
  display({angles:{A:0,B:0,C:0,D:0},led:'off',display:{'18,46':['Brick Studio','large'],'18,72':['Ready to simulate','normal']},
           seconds:0,events:[],variables:{},lists:{}});
  showPanel(false);
  $('events').textContent = 'Press Simulate to try your lesson.';
  status(saved ? 'Restored your local lesson.' : 'Snap blocks below the start event, or convert your lesson to Python.');
}
if (window.mobile || window.pywebview?.api) start().catch(e => status(e.message,true));
else window.addEventListener('pywebviewready',() => start().catch(e => status(e.message,true)),{once:true});
