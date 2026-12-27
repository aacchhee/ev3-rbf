'use strict';
// Replay the simulator's timestamped events locally. No serial or native bridge.
let playing=false, clockFrame, audio, oscillator;
function prepareAudio() {
  try {
    audio ??= new AudioContext();
    if (audio.state!=='running') audio.resume().catch(()=>{});
  } catch {} // A muted device still shows every cue.
}
function silence() {
  if (oscillator) oscillator.stop();
  oscillator=null;
}
function tone(hz,seconds,level) {
  silence();
  if (!audio || audio.state!=='running' || !hz || !(seconds>0) || !level) return;
  oscillator=audio.createOscillator();
  const gain=audio.createGain(),at=audio.currentTime;
  oscillator.frequency.value=hz;
  gain.gain.value=0;
  const edge=Math.min(.008,seconds/2);
  gain.gain.linearRampToValueAtTime(.001*level,at+edge);
  gain.gain.setValueAtTime(.001*level,at+seconds-edge);
  gain.gain.linearRampToValueAtTime(0,at+seconds);
  oscillator.connect(gain).connect(audio.destination);
  oscillator.start(at);
  oscillator.stop(at+seconds);
}
function runState(on,badge) {
  playing=on;
  panel.classList.toggle('running',on);
  panel.querySelector('.badge').textContent=t(badge);
  const button=$('simulate'),label=t(on?'stopSim':'simulate');
  button.classList.toggle('stop',on);
  button.querySelector('b').textContent=on?'■':'▷';
  button.querySelector('span').textContent=label;
  button.title=label;
  button.setAttribute('aria-label',label);
}
function stopReplay() {
  if (!playing) return;
  cancelAnimationFrame(clockFrame);
  silence();
  runState(false,'offline');
  $('cue').textContent=t('stoppedSim');
  drawScreen({'8,52':[t('stoppedSim'),'normal']});
  $('led').style.background='';
  $('events').querySelector('.current')?.classList.remove('current');
  $('timeline').hidden=true;
  status(t('stoppedSim'));
}
function replay(result) {
  const {seconds,events}=result, rows=$('events').querySelectorAll('.event');
  const notes=events.filter(e=>e[1]==='tone' && e[2]).map(e=>e[2]+' '+t('hz'));
  const positions={A:0,B:0,C:0,D:0}, speeds={};
  let screen={},i=0,prev=0,led='off',last='';
  const start=performance.now();
  const caption=$('cue'),bar=$('timeline');
  runState(true,'running');
  status(t('running'));
  bar.hidden=caption.hidden=false;
  bar.max=seconds||1;
  bar.setAttribute('aria-label',t('simulate'));
  caption.textContent=t('running');
  $('events').scrollTop=0;
  function advance(to) {
    for (const [port,speed] of Object.entries(speeds)) positions[port]+=speed*10*(to-prev);
    prev=to;
  }
  function show(time) {
    const now=Math.max(0,Math.min(seconds,(time-start)/1000));
    while (i<events.length && events[i][0]<=now) {
      const [at,kind,...args]=events[i];
      advance(at);
      if (i) rows[i-1].classList.remove('current');
      rows[i++].classList.add('current');
      last=eventLabel(kind,args);
      caption.textContent=last;
      const [value,a,b,c]=args;
      if (kind==='tone') tone(value,Math.min(a??seconds,seconds-at),b);
      if (kind==='led') led=value;
      if (kind==='clear') screen={};
      if (kind==='line') screen[args.join(',')]=['','line'];
      if (kind==='pixel') screen[[value,a,value,a].join(',')]=['','line'];
      if (kind==='write'||kind==='draw') screen[a+','+b]=[String(value),c];
      if (kind==='image'||kind==='image_for') screen={image:value};
      if (kind==='move'||kind==='power') Array.from(value).forEach((port,index)=>speeds[port]=a[index]);
      if (kind==='stop') delete speeds[value];
    }
    advance(now);
    bar.value=seconds?now:1;
    const done=now>=seconds;
    const label=done?(result.complete?'completed':'limitReached'):'running';
    if (done) {
      screen=result.display;
      led=result.led;
      Object.assign(positions,result.angles);
    }
    const visible=Object.keys(screen).length ? screen : {
      '8,14':[t(label).slice(0,21),'bold'],
      '8,46':[(done&&notes.length?notes.join(' → '):last||t('simulate')).slice(0,26),'normal'],
      '8,85':[now.toFixed(2)+' / '+seconds.toFixed(2)+' '+t('second'),'normal']
    };
    drawScreen(visible);
    $('led').style.background=({red:'#f44554',green:'#14bd82',orange:'#f59928'})[led.split('_')[0]] || '';
    for (const [idx,span] of [...$('angles').querySelectorAll('span')].entries())
      span.textContent=Math.round(positions['ABCD'[idx]])+'°';
    if (!done) { clockFrame=requestAnimationFrame(show); return; }
    silence();
    runState(false,result.complete?'completed':'offline');
    caption.textContent=notes.length?notes.slice(0,5).join(' → ')+(notes.length>5?' …':''):last||t(label);
    status(t(result.complete?'finished':'limitReached'));
  }
  show(start);
}
window.addEventListener('pagehide',stopReplay);
document.addEventListener('visibilitychange',()=>{ if (document.hidden) stopReplay(); });
