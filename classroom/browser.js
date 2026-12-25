'use strict';
// Only included in the static classroom build. Keep the editor's native API unchanged.
window.browserStudio = true;
(() => {
  const worker = new Worker('worker.js');
  const requests = new Map();
  let serial, id=0;
  worker.onmessage = async ({data}) => {
    const call=requests.get(data.id);
    if (!call) return;
    if (!data.bytes) {
      requests.delete(data.id);
      call.resolve(data.result);
      return;
    }
    const length=new Int32Array(call.shared,0,1);
    try {
      const reply=await call.port.exchange(data.bytes);
      new Uint8Array(call.shared,4).set(reply);
      Atomics.store(length,0,reply.length);
    } catch {
      Atomics.store(length,0,-1);
    }
    Atomics.notify(length,0);
  };
  worker.onerror = () => {
    for (const call of requests.values()) call.resolve(JSON.stringify({error:'problem'}));
    requests.clear();
    serial?.close();
  };
  function invoke(raw,port) {
    const shared=port ? new SharedArrayBuffer(1028) : null;
    return new Promise(resolve=>{
      requests.set(++id,{resolve,port,shared});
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
          resolve(Array.from(source).length>40000?{error:'tooLarge'}:{source});
        } catch {resolve({error:'file'});}
      };
      input.click();
    });
  }
  function release() {
    const old=serial;
    serial=null;
    if (typeof connected!=='undefined') {
      connected=false;
      for (const button of document.querySelectorAll('[data-robot]')) button.disabled=true;
      $('connect').classList.remove('connected');
      $('connect').querySelector('span').textContent=t('connect');
    }
    return old?.close();
  }
  function connectionHelp(error) {
    $('reason').textContent=t(error);
    $('stepsToConnect').hidden=error==='noSerial';
    $('connecting').showModal();
    return JSON.stringify({error});
  }
  async function request(raw) {
    const req=JSON.parse(raw);
    if (req.method==='open') return JSON.stringify(await open());
    if (req.method==='export') {
      download(req.source,'my_lesson.py');
      return '{}';
    }
    if (['connect','upload','play','direct'].includes(req.method)) {
      if (!navigator.serial?.requestPort || !isSecureContext) return connectionHelp('noSerial');
      if (!crossOriginIsolated || !window.SharedArrayBuffer) return connectionHelp('reloadSerial');
      try {
        if (req.method==='connect') {
          const pending=navigator.serial.requestPort({filters:[{bluetoothServiceClassId:0x1101}]});
          const chosen=await pending;
          await release();
          serial=await SerialBrick.open(chosen);
          req.method='battery';
        } else {
          if (!serial) return JSON.stringify({error:'chooseFirst'});
        }
        const result=JSON.parse(await invoke(JSON.stringify(req),serial));
        if (result.error) throw Error(result.error);
        if (req.method==='battery') result.device='EV3';
        return JSON.stringify(result);
      } catch(error) {
        if (error.name==='NotFoundError') return connectionHelp('cancelled');
        if (error.name==='SecurityError') return connectionHelp('noSerial');
        await release();
        return connectionHelp('interrupted');
      }
    }
    if (!['init','check','convert','simulate','compile','practice'].includes(req.method))
      return JSON.stringify({error:'problem'});
    return invoke(raw);
  }
  // The Quarto page already has the same guide as a top-level tab.
  if (parent!==window) {
    document.getElementById('guides').hidden=true;
    document.getElementById('language').hidden=true;
  }
  window.pywebview={api:{request}};
  window.addEventListener('pagehide',release);
  navigator.serial?.addEventListener('disconnect',event=>{if (event.target===serial?.port) release();});
})();
