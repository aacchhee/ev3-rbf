'use strict';
document.getElementById('guides').onclick = () => {
  if (window.mobile) {
    send('guide',{language}).catch(e=>status(e.message,true));
    return;
  }
  const params = new URLSearchParams({lang:language, app:1,
    zoom:Math.round(100*Number(getComputedStyle(document.documentElement).getPropertyValue('--size')))});
  if (!window.browserStudio) params.set('native',1);
  $('manual').title = t('guides');
  delete $('book').dataset.ready;
  $('manual').src = 'build.html?'+params;
  $('book').showModal();
};
window.addEventListener('message',event=>{
  if (!$('book').open || event.source !== $('manual').contentWindow) return;
  if (event.data?.guide==='ready') $('book').dataset.ready='true';
  if (event.data?.guide==='close') $('book').close();
  if (event.data?.guide==='source' && !window.browserStudio)
    send('guide',{id:event.data.id}).catch(e=>{ $('book').close(); status(e.message,true); });
});
