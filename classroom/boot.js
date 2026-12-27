'use strict';
const entry = new URL(location.href);
window.addEventListener('DOMContentLoaded', () => {
  const tabs = document.querySelector('.panel-tabset .nav-tabs');
  if (tabs) tabs.after(siteLanguage,siteAI);
  // What is loading, or what went wrong, stands right after the guides.
  tabs?.append(siteState);
  if (tabs) new ResizeObserver(() => {
    document.documentElement.style.setProperty('--tabs', tabs.getBoundingClientRect().bottom+window.scrollY+'px');
  }).observe(tabs);
  if (entry.searchParams.get('view')==='guides') tabs?.querySelector('.nav-item:nth-child(2) .nav-link')?.click();
  const credits = document.getElementById('credits');
  document.addEventListener('keydown', e => { if (e.key==='Escape') credits.open=false; });
  document.addEventListener('click', e => { if (!credits.contains(e.target)) credits.open=false; });
});

// Only these two same-origin frames can synchronize a language choice.
const editorFrame=document.getElementById('studioFrame'),guideFrame=document.getElementById('buildFrame');
const labels={
  en:['Build guides','About Brick Studio','Brick Studio source','changes','Isolation worker','Manuals and redraws based on'],
  nb:['Byggeveiledninger','Om Brick Studio','Kildekode for Brick Studio','endringer','Isolasjonsmodul','Byggeveiledninger og nye tegninger basert på'],
  ru:['Инструкции','О Brick Studio','Исходный код Brick Studio','изменения','Модуль изоляции','Инструкции и новые иллюстрации по материалам'],
  de:['Anleitungen','Über Brick Studio','Quellcode von Brick Studio','Änderungen','Isolationsmodul','Anleitungen und neue Zeichnungen nach Vorlagen von']
};
const loading={
  en:['Loading the editor…','The editor could not load. Check the internet connection.','Reload Brick Studio'],
  nb:['Laster redigeringen …','Redigeringen kunne ikke lastes. Sjekk nettforbindelsen.','Last Brick Studio på nytt'],
  ru:['Загружается редактор…','Редактор не загрузился. Проверьте подключение к интернету.','Перезагрузить Brick Studio'],
  de:['Editor wird geladen …','Der Editor konnte nicht geladen werden. Prüfe die Internetverbindung.','Brick Studio neu laden']
};
const siteState=document.getElementById('siteState');
siteState.lastChild.onclick=()=>location.reload();
let heard=false;
function showState({text,failed,ready,reload}) {
  siteState.firstChild.textContent=siteState.title=text;
  siteState.className=failed ? 'failed' : ready ? 'ready' : '';
  siteState.hidden=!text;
  siteState.lastChild.hidden=!failed;
  siteState.lastChild.textContent=reload;
}
// An editor that arrives without its scripts can't explain itself.
document.getElementById('studioFrame').addEventListener('load',()=>setTimeout(()=>{
  if (!heard) showState({text:loading[current][1],failed:true,reload:loading[current][2]});
},1500));
const siteLanguage=document.getElementById('siteLanguage');
siteLanguage.onchange=()=>{
  setLanguage(siteLanguage.value);
  try { localStorage.setItem('lesson-language',current); } catch {}
  for (const frame of [editorFrame,guideFrame])
    frame.contentWindow.postMessage({studioLanguage:current},location.origin);
};
// The settings belong to the editor, where the questions are asked.
const siteAI=document.getElementById('siteAI');
siteAI.onclick=()=>{
  document.querySelector('.nav-tabs .nav-link').click();
  editorFrame.contentWindow.postMessage({studioAI:true},location.origin);
};
let current='en';
function setLanguage(id) {
  if (typeof id!=='string' || !Object.hasOwn(labels,id)) return;
  siteLanguage.value=current=document.documentElement.lang=id;
  siteLanguage.title={en:'Language',nb:'Språk',ru:'Язык',de:'Sprache'}[id];
  siteLanguage.setAttribute('aria-label',siteLanguage.title);
  siteAI.title=siteAI.ariaLabel={en:'AI settings',nb:'KI-innstillinger',ru:'Настройки ИИ',de:'KI-Einstellungen'}[id];
  const [guides,about,...links]=labels[id];
  document.querySelector('.nav-tabs .nav-item:nth-child(2) .nav-link').textContent=guides;
  document.querySelector('#credits summary').setAttribute('aria-label',about);
  guideFrame.title='EV3 · '+guides;
  ['sourceLabel','changesLabel','workerLabel','manualLabel'].forEach((key,i)=>{
    document.getElementById(key).textContent=links[i];
  });
}
try {
  const requested=entry.searchParams.get('lang');
  setLanguage(requested || localStorage.getItem('lesson-language'));
  if (requested && Object.hasOwn(labels,requested)) {
    localStorage.setItem('lesson-language',current);
    entry.searchParams.delete('lang');
    history.replaceState(history.state,'',entry);
  }
} catch {}
if (!heard) showState({text:loading[current][0]});
window.addEventListener('message',event=>{
  if (event.origin!==location.origin) return;
  const fromEditor=event.source===editorFrame.contentWindow;
  if (fromEditor && event.data?.studioState) {
    heard=true;
    showState(event.data.studioState);
    return;
  }
  if (!fromEditor && event.source!==guideFrame.contentWindow) return;
  if (!fromEditor && event.data?.guide==='compact') {
    document.documentElement.classList.toggle('compact-guide',event.data.active===true);
    return;
  }
  if (!fromEditor && event.data?.guide==='close') {
    const editorTab=document.querySelector('.nav-tabs .nav-link');
    editorTab.click();
    editorTab.focus();
    return;
  }
  if (event.data?.guide!=='ready') setLanguage(event.data?.studioLanguage);
  const frame=event.data?.guide==='ready'||fromEditor ? guideFrame : editorFrame;
  frame.contentWindow.postMessage({studioLanguage:current},location.origin);
});

function setConnectionSetup(state) {
  window.studioConnectionSetup = state;
  window.dispatchEvent(new Event('studio-connection-setup'));
}

// Pages cannot set the isolation headers needed by the synchronous serial bridge.
// Let the worker install the offline cache first. Never reload over student edits.
if ('serviceWorker' in navigator && isSecureContext) {
  const serviceWorker = navigator.serviceWorker;
  const retry = 'studio-isolation-reload';
  let touched = false;
  const mark = () => { touched = true; };
  for (const name of ['keydown','pointerdown','input','blur','studio-interaction']) {
    window.addEventListener(name,mark,{once:true,capture:true});
  }
  setConnectionSetup('preparing');
  serviceWorker.register('./coi-serviceworker.js').then(registration=>{
    const watch = () => {
      const worker = registration.installing;
      if (!worker) return;
      worker.addEventListener('statechange',()=>{
        if (worker.state==='redundant' && !registration.active)
          setConnectionSetup('blocked');
      });
    };
    watch();
    registration.addEventListener('updatefound',watch);
    return serviceWorker.ready;
  }).then(()=>{
    if (crossOriginIsolated) {
      setConnectionSetup('ready');
      try { sessionStorage.removeItem(retry); } catch {}
      return;
    }
    const failedReload = performance.getEntriesByType('navigation')[0]?.type==='reload';
    try {
      if (failedReload && sessionStorage.getItem(retry)) {
        setConnectionSetup('blocked');
        return;
      }
      setConnectionSetup('reload');
      if (window===top && !touched && !sessionStorage.getItem(retry)) {
        sessionStorage.setItem(retry,'1');
        location.reload();
      }
    } catch {
      setConnectionSetup('reload');
    } // If session storage is unavailable, keep the explicit reload action.
  }).catch(()=>setConnectionSetup('blocked'));
} else {
  setConnectionSetup('blocked');
}
