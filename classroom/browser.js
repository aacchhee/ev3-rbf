'use strict';
// Only included in the static classroom build. Keep the editor's native API unchanged.
window.browserStudio = true;
(() => {
  const worker = new Worker('worker.js');
  const requests = new Map();
  let serial, id=0;
  let loaded = false;
  // The first message can arrive before the editor's own scripts have run.
  function stage(key) {
    window.studioStage = key;
    if (typeof setRuntime==='function') setRuntime(key);
  }
  worker.onmessage = async ({data}) => {
    if (data.stage) return stage(data.stage);
    loaded = true;
    const call=requests.get(data.id);
    if (!call) return;
    if (!data.bytes) {
      requests.delete(data.id);
      if (call.interrupted) call.reject(Error('interrupted'));
      else call.resolve(data.result);
      return;
    }
    const length=new Int32Array(call.shared,0,1);
    try {
      const reply=await call.port.exchange(data.bytes);
      new Uint8Array(call.shared,4).set(reply);
      Atomics.store(length,0,reply.length);
    } catch {
      call.interrupted=true;
      Atomics.store(length,0,-1);
    }
    Atomics.notify(length,0);
  };
  worker.onerror = () => {
    const key = loaded ? 'stopped' : 'noPython';
    for (const call of requests.values()) call.reject(Object.assign(Error(t(key)),{key}));
    stage(key);
    requests.clear();
    release();
  };
  function invoke(raw,port) {
    const shared=port ? new SharedArrayBuffer(1028) : null;
    return new Promise((resolve,reject)=>{
      requests.set(++id,{resolve,reject,port,shared});
      worker.postMessage({id,raw,shared});
    });
  }
  function download(data,name) {
    const a=document.createElement('a');
    a.href=URL.createObjectURL(new Blob([data],{type:'application/octet-stream'}));
    a.download=name;
    a.click();
    setTimeout(()=>URL.revokeObjectURL(a.href),30000);
  }
  function open() {
    return new Promise(resolve=>{
      const input=document.createElement('input');
      input.type='file';
      input.accept='.py,text/plain';
      input.oncancel=()=>resolve({error:'cancelled'});
      input.onchange=async()=>{
        const file=input.files[0];
        if (!file) return resolve({error:'cancelled'});
        if (!/\.py$/i.test(file.name)) return resolve({error:'file'});
        if (file.size>160003) return resolve({error:'tooLarge'});
        try {
          const source=new TextDecoder('utf-8',{fatal:true}).decode(await file.arrayBuffer());
          resolve(Array.from(source).length>40000?{error:'tooLarge'}:{source,name:file.name});
        } catch {resolve({error:'file'});}
      };
      input.click();
    });
  }
  function release() {
    const old=serial;
    serial=null;
    if (typeof connected!=='undefined') {
      connected=null;
      renderConnection();
    }
    return old?.close();
  }
  let classroom = window;
  try {
    if (parent.location.origin===location.origin) classroom = parent;
  } catch {} // A standalone editor may be embedded by a different site.
  for (const name of ['keydown','pointerdown','input']) {
    window.addEventListener(name,()=>classroom.dispatchEvent(new Event('studio-interaction')),
      {once:true,capture:true});
  }
  function setupMessage() {
    const state = classroom.studioConnectionSetup;
    if (state==='preparing') return 'prepareSerial';
    if (state==='reload') return 'reloadSerial';
    return 'blockedSerial';
  }
  function showConnectionHelp(error) {
    $('reason').textContent=t(error);
    $('stepsToConnect').hidden=!['interrupted','noPort','portOpenFailed','noBatteryReply'].includes(error);
    $('connectionReload').hidden=error!=='reloadSerial';
  }
  function connectionHelp(error,preparing=false) {
    showConnectionHelp(error);
    const dialog = $('connecting');
    if (preparing) {
      const controller = new AbortController();
      classroom.addEventListener('studio-connection-setup',()=>{
        const footer = document.querySelector('footer');
        const replaceStatus = footer.textContent===$('reason').textContent;
        const message = setupMessage();
        showConnectionHelp(message);
        if (replaceStatus) status(t(message),message!=='prepareSerial');
      },{signal:controller.signal});
      dialog.addEventListener('close',()=>controller.abort(),{once:true});
    }
    dialog.showModal();
    return JSON.stringify({error});
  }
  document.getElementById('connectionReload').onclick=()=>{
    if (!persist()) {
      showConnectionHelp('saveBeforeReload');
      return;
    }
    try { sessionStorage.setItem('studio-isolation-reload','1'); } catch {}
    classroom.location.reload();
  };
  async function request(raw) {
    const req=JSON.parse(raw);
    if (req.method==='open') return JSON.stringify(await open());
    if (req.method==='export') {
      download(req.source,req.name || 'my_lesson.py');
      return '{}';
    }
    if (['connect','upload','play','direct'].includes(req.method)) {
      if (!navigator.serial?.requestPort || !isSecureContext) return connectionHelp('noSerial');
      if (!crossOriginIsolated || !window.SharedArrayBuffer) return connectionHelp(setupMessage(),true);
      let failure = 'interrupted';
      try {
        if (req.method==='connect') {
          const pending=navigator.serial.requestPort({filters:[{bluetoothServiceClassId:0x1101}]});
          const chosen=await pending;
          status(t('openingPort'));
          failure = 'portOpenFailed';
          await release();
          serial=await SerialBrick.open(chosen);
          failure = 'noBatteryReply';
          status(t('readingBattery'));
          req.method='battery';
        } else {
          if (!serial) return JSON.stringify({error:'chooseFirst'});
        }
        const result=JSON.parse(await invoke(JSON.stringify(req),serial));
        if (result.transportError || (req.method==='battery' && result.error)) throw Error(result.error);
        if (req.method==='battery') result.device='EV3';
        return JSON.stringify(result);
      } catch(error) {
        if (failure==='interrupted' && req.method==='connect' && error.name==='NotFoundError')
          return connectionHelp('noPort');
        if (['SecurityError','NotAllowedError'].includes(error.name)) return connectionHelp('serialDenied');
        await release();
        return connectionHelp(failure);
      }
    }
    if (!['init','check','problems','convert','wrap','unwrap','simulate','compile','practice'].includes(req.method))
      return JSON.stringify({error:'problem'});
    return invoke(raw);
  }
  // The Quarto page already has the same guide as a top-level tab.
  if (parent!==window) {
    document.documentElement.classList.add('embedded');
    document.getElementById('guides').hidden=true;
    document.getElementById('language').hidden=true;
    document.getElementById('ai').hidden=true;
  }
  window.pywebview={api:{request}};
  window.addEventListener('pagehide',release);
  navigator.serial?.addEventListener('disconnect',event=>{
    if (event.target!==serial?.port) return;
    release();
    status(t('interrupted'),true);
  });
})();
