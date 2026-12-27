// Scale HTML controls and Blockly independently. CSS scaling the workspace SVG
// would displace Blockly's pointer targets and its floating field editors.
function installZoom(editor) {
  const levels = [1,1.25,1.5,1.75,2,2.5,3];
  const workspace = editor.workspace, toolbox = workspace.getToolbox();
  let scale = 1, visible = true;
  const root = document.documentElement;
  const android = Boolean(window.mobile);
  root.classList.toggle('android-app',android);
  const tools = $('tools'), appZoom = $('scale').parentElement;
  const bar = document.querySelector('header');
  const files = $('files'), view = $('view'), sample = $('sample');
  let codeZoom = 1;
  const listeners = new AbortController();
  function menu(open) {
    root.classList.toggle('expanded',open);
    $('menu').setAttribute('aria-expanded',String(open));
  }
  $('menu').onclick = () => menu(!root.classList.contains('expanded'));
  tools.addEventListener('click', e => {
    if (e.target.closest('button') && !appZoom.contains(e.target)) menu(false);
  }, listeners);
  tools.addEventListener('change', () => menu(false), listeners);
  window.addEventListener('pointerdown', e => {
    if (!tools.contains(e.target) && !$('menu').contains(e.target)) menu(false);
  }, {capture:true, signal:listeners.signal});
  // The zoom in the bar follows what is on screen: blocks, or the size of the Python text.
  function zoomCode(next) {
    codeZoom = Math.min(3,Math.max(.75,next));
    root.style.setProperty('--code-size',String(scale*codeZoom));
    window.PythonEditor?.size(scale*codeZoom);
  }
  const zoomBy = direction => $('canvas').hidden ? zoomCode(codeZoom+direction/4) : workspace.zoomCenter(direction);
  $('fewer').onclick = () => zoomBy(-1);
  $('more').onclick = () => zoomBy(1);
  $('fit').onclick = () => $('canvas').hidden ? zoomCode(1) : workspace.zoomToFit();
  const pan = $('pan'), surface = $('surface');
  // Moving focus to our horizontal slider is still part of browsing the
  // open drawer. Blockly normally closes it on the toolbox's focusout.
  const flyout = workspace.getFlyout();
  window.addEventListener('focusout', event => {
    if (event.relatedTarget !== pan || !flyout.isVisible() || !flyout.autoClose) return;
    flyout.autoClose = false;
    // Only suppress the automatic close during this focus transition.
    setTimeout(() => { flyout.autoClose = true; }, 0);
  }, {capture:true, signal:listeners.signal});
  pan.oninput = () => { surface.scrollLeft = Number(pan.value); };
  surface.onscroll = () => { pan.value = String(surface.scrollLeft); };
  function sizeDrawer() {
    if (listeners.signal.aborted || $('canvas').hidden) return;
    const drawer = workspace.getFlyout();
    // A long block can be wider than the tablet. Keep its entire row reachable.
    const needed = drawer?.isVisible() ? toolbox.getWidth()+drawer.getWidth()+75 : 0;
    const width = needed > $('surface').clientWidth ? Math.ceil(needed)+'px' : '100%';
    pan.hidden = width === '100%';
    pan.max = String(Math.max(0, Math.ceil(needed)-surface.clientWidth));
    if ($('canvas').style.width !== width) {
      $('canvas').style.width = width;
      editor.resize();
    }
  }
  // One row holds all of it. A narrow window keeps files, examples and the view in the menu.
  // A wide one moves them there only when they do not fit, and then shortens words to symbols.
  const homes = [[sample,'codeGroup',$('robot')],[files,'codeGroup',view],[view,'modeGroup',$('blockZoom')]];
  function place(inMenu) {
    for (const [i,[part,group,next]] of [...homes.entries()].reverse()) {
      if (i < inMenu) { if (part.parentNode === bar) $(group)[part === files ? 'prepend' : 'append'](part); }
      else if (part.parentNode !== bar) bar.insertBefore(part,next);
    }
    $('codeGroup').prepend($('codeGroup').querySelector('h2'));
  }
  function fitBar(narrow) {
    const over = () => bar.scrollWidth > bar.clientWidth;
    root.classList.remove('snug','quiet','short','symbols','tight');
    place(narrow ? 3 : 0);
    const steps = narrow ? [] : ['snug','quiet',1,2,3];
    for (const step of [...steps,'quiet','short','symbols','tight']) {
      if (!over()) break;
      if (typeof step === 'number') place(step); else root.classList.add(step);
    }
  }
  // The battery, a stop button or another language changes how much room the buttons need.
  const fitting = new ResizeObserver(() => fitBar(root.classList.contains('narrow')));
  for (const id of ['robot','runtime']) fitting.observe($(id));
  function layout() {
    // The virtual brick stands beside the code wherever both fit. Elsewhere a simulation opens it.
    const drawer = innerWidth/scale < 900;
    if (drawer && !root.classList.contains('drawer')) showPanel(false);
    root.classList.toggle('drawer',drawer);
    const narrow = innerWidth/scale < (android ? 1100 : 1000) || innerHeight/scale < 450;
    const tiny = innerWidth/scale < 490;
    // Phones get the same single command row in the browser and in the apps.
    const compact = narrow && (android || tiny);
    if (!narrow && root.classList.contains('narrow')) menu(false);
    root.classList.toggle('narrow',narrow);
    root.classList.toggle('android-compact',compact);
    root.classList.add('laid');
    root.classList.toggle('tiny',tiny);
    fitBar(narrow);
    if (!$('canvas').hidden) {
      editor.resize();
      sizeDrawer();
    }
  }
  function set(next) {
    if (!levels.includes(next)) return;
    const factor = next/scale;
    scale = next;
    document.documentElement.style.setProperty('--size',String(scale));
    zoomCode(codeZoom);
    $('smaller').disabled = scale === levels[0];
    $('larger').disabled = scale === levels.at(-1);
    $('scale').textContent = Math.round(scale*100)+'%';
    $('scale').setAttribute('aria-label',t('appZoom')+' '+$('scale').textContent+'. '+t('resetZoom'));
    layout();
    const x = workspace.scrollX, y = workspace.scrollY;
    workspace.setScale(workspace.scale*factor);
    workspace.scroll(x*factor,y*factor);
    sizeDrawer();
    try { localStorage.setItem('app-zoom',String(scale)); } catch {}
  }
  function step(direction) {
    set(levels[levels.indexOf(scale)+direction]);
  }
  $('larger').onclick = () => step(1);
  $('smaller').onclick = () => step(-1);
  $('scale').onclick = () => set(1);
  $('palette').onclick = () => {
    toolbox.clearSelection();
    visible = !visible;
    toolbox.setVisible(visible);
    $('palette').value = visible ? '' : 'hidden';
    $('palette').textContent = t(visible ? 'hideList' : 'showList');
    layout();
  };
  window.addEventListener('keydown',event => {
    if (event.key === 'Escape') { menu(false); showPanel(false); }
    if (!(event.ctrlKey || event.metaKey)) return;
    if (['+','=','-','0'].includes(event.key)) {
      event.preventDefault();
      if (event.key === '0') set(1);
      else step(event.key === '-' ? -1 : 1);
    }
  }, listeners);
  window.addEventListener('resize',layout,listeners);
  workspace.addChangeListener(event => {
    if (event.type === Blockly.Events.BLOCK_DRAG) {
      root.classList.toggle('dragging',event.isStart);
      if (event.isStart) status(t('bin'));
    }
    if (event.type === Blockly.Events.TOOLBOX_ITEM_SELECT || event.type === Blockly.Events.VIEWPORT_CHANGE)
      requestAnimationFrame(sizeDrawer);
  });
  let saved;
  try { saved = Number(localStorage.getItem('app-zoom')); } catch {}
  set(levels.includes(saved) ? saved : 1);
  return () => listeners.abort();
}
