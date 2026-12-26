// Never translate a program value, a student's string or the Python source.
let language = 'en';
try {
  const saved = localStorage.getItem('lesson-language');
  if (Object.hasOwn(Languages.names,saved)) language = saved;
} catch {}
const pack = () => Languages.packs[language];
const t = (key,params={}) => pack().ui[key].replace(/\{(\w+)\}/g,(_,name) => params[name]);
const choice = key => pack().choices[key];

function localize(id) {
  language = id;
  document.documentElement.lang = id;
  try { localStorage.setItem('lesson-language',id); } catch {}
  Object.assign(Blockly.Msg,Languages.messages.en,Languages.messages[id]);
  const q = selector => document.querySelector(selector);
  for (const [selector,key] of Object.entries({
    '#menu':'menu','#blocks':'blocks','#palette':'palette','#open':'open','#save':'save',
    '#practice':'practice','#inspect':'inspect','#fit':'fit','#compile':'compile','#play span':'play','#upload span':'upload','#direct span':window.mobile?'fromTablet':'direct',
    '#connectionTitle':'connect','#stepsToConnect':'portHelp','#connectionReload':'reloadPage',
    'aside h2':'brick','aside .badge':'offline','summary':'sensors','#logHeading':'log',
    'aside small':'onlySound','#pair h2':'pair','#pair p':'addressHint',
    '#pair [value=cancel]':'cancel','#pair [value=ok]':'confirm'
  })) {
    q(selector).textContent = t(key);
  }
  for (const method of ['upload','play','direct']) $(method).title=t(method+'Hint');
  $('play').setAttribute('aria-label',t('play'));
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
  for (const key of ['language','simulate','tools','pan','code','undo','redo','close','screen',
                     'address','smaller','larger','fewer','more','blockZoom']) {
    $(key).setAttribute('aria-label',t(key));
  }
  $('sample').setAttribute('aria-label',t('examples'));
  q('.scale').setAttribute('aria-label',t('appZoom'));
  $('smaller').title = t('smaller')+' (Ctrl −)';
  $('larger').title = t('larger')+' (Ctrl +)';
  $('scale').title = t('resetZoom')+' (Ctrl 0)';
  $('palette').title = t('hide');
  $('fit').title = t('fit');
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
