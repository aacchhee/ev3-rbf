// Brick Studio additions to CTM's isolation worker. Private manuals stay in IndexedDB.
const prefix='ev3-classroom-'+self.registration.scope+'-';
const key=prefix+revision;
self.addEventListener('install',event=>event.waitUntil((async()=>{
  const cache=await caches.open(key);
  for (let i=0;i<files.length;i+=12)
    await cache.addAll(files.slice(i,i+12).map(path=>new Request(path,{cache:'reload'})));
})()));
self.addEventListener('activate',event=>event.waitUntil((async()=>{
  for (const name of await caches.keys())
    if(name.startsWith(prefix) && name!==key) await caches.delete(name);
})()));
async function localAsset(request) {
  if (request.method!=='GET' || !request.url.startsWith(self.registration.scope))
    return fetch(request);
  const url=new URL(request.url);
  if (url.pathname.endsWith('/')) url.pathname+='index.html';
  const cache=await caches.open(key);
  const hit=await cache.match(url.href,{ignoreSearch:true});
  if (hit) return hit;
  const response=await fetch(request);
  const pictures=new URL('editor/illustrations/',self.registration.scope);
  const format=url.href.startsWith(pictures.href) && url.pathname.match(/\.(png|webp)$/)?.[1];
  if (response.ok && format && response.headers.get('Content-Type')?.startsWith('image/'+format)) {
    try {await cache.put(url.href,response.clone());} catch {} // Storage pressure must not block reading.
  }
  return response;
}
