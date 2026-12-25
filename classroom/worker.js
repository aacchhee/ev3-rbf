'use strict';
// The editor worker never evaluates lesson text. Only the fixed Python API runs here.
importScripts('../runtime/full/pyodide.js');
const api = (async()=>{
  const base = new URL('../runtime/full/',location.href).href;
  const py = await loadPyodide({indexURL:base});
  const response = await fetch('compiler.zip');
  if (!response.ok) throw Error('compiler.zip');
  py.unpackArchive(await response.arrayBuffer(),'zip');
  return py.runPython('from studio.api import request_json\nrequest_json');
})();
class Channel {
  constructor(id,shared) {
    this.id=id;
    this.length=new Int32Array(shared,0,1);
    this.packet=new Uint8Array(shared,4);
  }
  timeoutMillis() { return 8000; }
  exchange(request) {
    const bytes=request.toJs();
    Atomics.store(this.length,0,0);
    postMessage({id:this.id,bytes});
    const status=Atomics.wait(this.length,0,0,8500);
    const size=Atomics.load(this.length,0);
    if (status==='timed-out' || size<5 || size>1024) throw Error('interrupted');
    return this.packet.slice(0,size);
  }
}
self.onmessage = async ({data:{id,raw,shared}})=>{
  try {
    const request = await api;
    const result = shared ? request(raw,new Channel(id,shared)) : request(raw);
    postMessage({id,result});
  } catch(error) {
    console.error(error);
    postMessage({id,result:JSON.stringify({error:'problem'})});
  }
};
