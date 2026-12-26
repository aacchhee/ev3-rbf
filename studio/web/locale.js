// Never translate a program value, a student's string or the Python source.
let language = 'en';
try {
  const saved = localStorage.getItem('lesson-language');
  if (Object.hasOwn(Languages.names,saved)) language = saved;
} catch {}
const pack = () => Languages.packs[language];
const t = (key,params={}) => pack().ui[key].replace(/\{(\w+)\}/g,(_,name) => params[name]);
const choice = key => pack().choices[key];

// Blockly draws the bin without a name or a hint.
function labelBin() {
  const bin = document.querySelector('.blocklyTrash');
  if (!bin) return;
  const hint = bin.querySelector('title') || document.createElementNS('http://www.w3.org/2000/svg','title');
  hint.textContent = t('bin');
  bin.prepend(hint);
}
function localize(id) {
  language = id;
  document.documentElement.lang = id;
  try { localStorage.setItem('lesson-language',id); } catch {}
  Object.assign(Blockly.Msg,Languages.messages.en,Languages.messages[id]);
  const q = selector => document.querySelector(selector);
  for (const [selector,key] of Object.entries({
    '#menu span':'menu','#codeGroup h2':'groupCode','#modeGroup h2':'groupMode','#robotGroup h2':'groupRobot',
    '#guideGroup h2':'groupGuides','#viewGroup h2':'groupView','#blocks':'blocks','#open':'open','#save':'save',
    '#inspect':'inspect','#compile':'compile','#play span':'play','#upload span':'upload','#direct span':window.mobile?'fromTablet':'direct',
    '#connectionTitle':'connect','#stepsToConnect':'portHelp','#connectionReload':'reloadPage',
    'aside h2':'brick','aside .badge':'offline','summary':'sensors','#logHeading':'log',
    '#playable':'onlySound','#checks h2':'checks','#compileHelp':'compileHelp','#pair h2':'pair','#pair p':'addressHint',
    '#pair [value=cancel]':'cancel','#pair [value=ok]':'confirm'
  })) {
    q(selector).textContent = t(key);
  }
  for (const method of ['upload','play','direct']) $(method).title=t(method+'Hint');
  $('play').setAttribute('aria-label',t('play'));
  $('menu').title=$('menu').ariaLabel=t('menu');
  $('lesson').setAttribute('aria-label',t('tools'));
  $('tools').setAttribute('aria-label',t('menu'));
  $('runtime').title=$('runtime').ariaLabel='Python · '+t(editor?'ready':'start');
  $('language').value = language;
  $('guides').textContent = t('guides');
  if (window.browserStudio && window!==parent) parent.postMessage({studioLanguage:id},location.origin);
  renderConnection();
  q('#simulate span').textContent = '  '+t('simulate');
  $('convert').textContent = t(python ? 'toBlocks':'toCode');
  ['examples','chime','touchDemo','loops','message','empty'].forEach((key,i) =>
    $('sample').options[i].text = t(key));
  q('#sample optgroup').label = t('readyMade');
  for (const key of ['port','button','limit']) $(key).parentNode.firstChild.nodeValue = t(key)+' ';
  for (const key of ['language','simulate','pan','code','undo','redo','close','screen',
                     'address','smaller','larger','fewer','more','fit','blockZoom']) {
    $(key).setAttribute('aria-label',t(key));
  }
  $('sample').setAttribute('aria-label',t('examples'));
  q('.scale').setAttribute('aria-label',t('appZoom'));
  $('smaller').title = t('smaller')+' (Ctrl −)';
  $('larger').title = t('larger')+' (Ctrl +)';
  $('scale').title = t('resetZoom')+' (Ctrl 0)';
  $('palette').textContent = t($('palette').value === 'hidden' ? 'showList' : 'hideList');
  $('fit').title = t('fit');
  labelBin();
  $('button').replaceChildren();
  ['none','left','center','right','up','down'].forEach((v,i) =>
    $('button').add(new Option(choice(v),i)));
  $('button').value = String(inputs.button0 || 0);
  q('.keypad').setAttribute('aria-label',t('button'));
  for (const key of document.querySelectorAll('.keypad button'))
    key.title = key.ariaLabel = $('button').options[key.dataset.key].text;
  fields();
}

function warning(issue, advice=[]) {
  const el = $('warning');
  el.hidden = !issue && !advice.length;
  el.replaceChildren();
  if (!issue) {
    el.textContent = advice.join(' ');
    return;
  }
  const heading = issue.line ? t('line',{number:issue.line})+' · ' : '';
  el.append(heading+t(issue.kind === 'syntax' ? 'syntax' : 'unsupported'));
  if (advice.length) el.append(' · '+advice.join(' '));
  const detail = document.createElement('details'), summary = document.createElement('summary');
  summary.textContent = t('details');
  detail.append(summary,issue.message);
  el.append(detail);
}

function eventLabel(what,data) {
  if (what === 'tone') return data[0] === null ? t('silence') :
    data[0]+' '+t('hz')+' · '+(data[1] === null ? t('on') : data[1]+' '+t('second'))+' · '+data[2]+'%';
  const translated = data.filter(x => x !== null).map((v,i) => {
    const label = ['led','image','image_for'].includes(what) && !i ||
      what === 'stop' && i === 1 || ['write','draw'].includes(what) && i === 3;
    return label ? choice(v) : v;
  });
  const key = ({draw:'write',image_for:'image'})[what] || what;
  return t(key)+'  '+translated.join('  ');
}
