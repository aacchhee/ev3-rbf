// Scale HTML controls and Blockly independently. CSS scaling the workspace SVG
// would displace Blockly's pointer targets and its floating field editors.
function installZoom(editor) {
  const levels = [1,1.25,1.5,1.75,2,2.5,3];
  const workspace = editor.workspace, toolbox = workspace.getToolbox();
  let scale = 1, visible = true;
  const root = document.documentElement;
  const android = Boolean(window.mobile);
  root.classList.toggle('android-app',android);
  const tools = $('tools'), language = $('language'), appZoom = $('scale').parentElement;
  const modes = $('blocks').parentElement, convert = $('convert');
  const listeners = new AbortController();
  function menu(open) {
    root.classList.toggle('expanded',open);
    $('menu').setAttribute('aria-expanded',String(open));
    if (!open) editor.resize();
  }
  $('menu').onclick = () => menu(!root.classList.contains('expanded'));
  tools.addEventListener('click', e => {
    if (e.target.closest('button') && !appZoom.contains(e.target)) menu(false);
  }, listeners);
  tools.addEventListener('change', () => menu(false), listeners);
  $('fewer').onclick = () => workspace.zoomCenter(-1);
  $('more').onclick = () => workspace.zoomCenter(1);
  $('fit').onclick = () => workspace.zoomToFit();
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
  function layout() {
    const drawer = innerWidth/scale <= 1120;
    if (drawer && !root.classList.contains('drawer')) showPanel(false);
    root.classList.toggle('drawer',drawer);
    const width = innerWidth/scale;
    const narrow = android || width < 1000 || innerHeight/scale < 450;
    root.classList.toggle('narrow',narrow);
    if (narrow && $('robotCommands').parentNode !== tools) tools.append($('robotCommands'));
    if (!narrow && $('robotCommands').parentNode === tools) $('simulate').before($('robotCommands'));
    const guides = $('guides');
    if (narrow && guides.parentNode !== tools) tools.prepend(guides);
    if (!narrow) {
      if (guides.parentNode === tools) $('menu').before(guides);
      menu(false);
    }
    if (android) {
      if (language.parentNode !== tools) guides.after(language,appZoom);
      if (width >= 720 && modes.parentNode === tools) $('menu').after(modes);
      if (width < 720 && modes.parentNode !== tools) appZoom.after(modes);
      if (width >= 1100 && convert.parentNode === tools) modes.after(convert);
      if (width < 1100 && convert.parentNode !== tools) $('palette').before(convert);
    }
    root.classList.toggle('tiny',width < 490);
    if (!$('canvas').hidden) {
      editor.resize();
      sizeDrawer();
    }
  }
  function set(next) {
    if (!levels.includes(next)) return;
    const factor = next/scale;
    scale = next;
    window.PythonEditor?.size(scale);
    document.documentElement.style.setProperty('--size',String(scale));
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
    $('palette').setAttribute('aria-pressed',String(visible));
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
    if (event.type === Blockly.Events.TOOLBOX_ITEM_SELECT || event.type === Blockly.Events.VIEWPORT_CHANGE)
      requestAnimationFrame(sizeDrawer);
  });
  let saved;
  try { saved = Number(localStorage.getItem('app-zoom')); } catch {}
  set(levels.includes(saved) ? saved : 1);
  return () => listeners.abort();
}
