'use strict';
// Several programs can be open. The editor shows one, and the others wait here with their own state.
function installFiles({capture, show, renamed}) {
  const bar = $('tabs');
  let list = [{name:'my_lesson.py', dirty:false}], current = 0;
  const valid = tab => tab && typeof tab.name === 'string';
  try {
    const saved = JSON.parse(localStorage.getItem('lesson-tabs'));
    if (Array.isArray(saved?.list) && saved.list.length && saved.list.every(valid) && saved.list[saved.current]) {
      ({list,current} = saved);
      // Only the open program is kept in lesson-v1. Drop a tab whose contents did not survive.
      const open = list[current];
      list = list.filter(tab => tab === open || tab.state?.blocks);
      current = list.indexOf(open);
    }
  } catch {}
  function clean(text) {
    const name = text.replace(/\.py$/i,'').replace(/[\\/:*?"<>|\u0000-\u001f]/g,' ').trim().slice(0,60);
    return name && name+'.py';
  }
  function unused(name) {
    const stem = name.replace(/\.py$/,'');
    let next = name;
    for (let i=2; list.some(tab => tab.name === next); ++i) next = `${stem}_${i}.py`;
    return next;
  }
  function store() {
    try {
      localStorage.setItem('lesson-tabs',JSON.stringify({current,
        list:list.map((tab,i) => ({name:tab.name, dirty:tab.dirty, state:i === current ? undefined : tab.state}))}));
    } catch { status(t('local'),true); }
  }
  function rename(tab,button) {
    const input = document.createElement('input');
    input.value = tab.name.replace(/\.py$/,'');
    input.maxLength = 60;
    input.setAttribute('aria-label',t('rename'));
    button.replaceWith(input);
    input.select();
    let done = false;
    const finish = keep => {
      if (done) return;
      done = true;
      const name = keep && clean(input.value);
      if (name && name !== tab.name) { tab.name = name; renamed(name); }
      render();
    };
    input.onblur = () => finish(true);
    input.onkeydown = event => {
      if (event.key === 'Enter' || event.key === 'Escape') { event.stopPropagation(); finish(event.key === 'Enter'); }
    };
  }
  function render() {
    store();
    // One program needs no tabs, so beginners never see them.
    bar.hidden = list.length < 2;
    bar.setAttribute('aria-label',t('openFiles'));
    bar.replaceChildren(...list.map((tab,i) => {
      const item = document.createElement('span'), name = document.createElement('button'), close = document.createElement('button');
      item.className = 'tab';
      name.textContent = (tab.dirty ? '• ' : '')+tab.name;
      name.title = tab.dirty ? tab.name+' · '+t('unsaved') : tab.name;
      name.setAttribute('aria-label',name.title);
      if (i === current) {
        item.classList.add('current');
        name.setAttribute('aria-current','true');
        name.title += ' · '+t('rename');
      }
      name.onclick = () => { if (!busy) i === current ? rename(tab,name) : go(i); };
      close.className = 'closeTab';
      close.textContent = '×';
      close.title = close.ariaLabel = t('closeFile',{name:tab.name});
      close.onclick = () => { if (!busy) remove(i); };
      item.append(name,close);
      return item;
    }));
    bar.querySelector('.current')?.scrollIntoView({block:'nearest',inline:'nearest'});
  }
  function go(next) {
    list[current].state = capture();
    current = next;
    const {state} = list[current];
    delete list[current].state;
    show(state);
    render();
  }
  function remove(i) {
    if (list[i].dirty && !confirm(t('closeUnsaved',{name:list[i].name}))) return;
    if (i === current) go(i ? i-1 : 1);
    list.splice(i,1);
    if (i < current) --current;
    render();
  }
  return {
    render,
    get name() { return list[current].name; },
    // Put a program in a tab of its own. An untouched single program gives up its place.
    add(name, fill) {
      name = clean(name) || 'my_lesson.py';
      if (!list[current].starter || list[current].dirty) {
        name = unused(name);
        list[current].state = capture();
        list.push({name});
        current = list.length-1;
      }
      list[current] = {name, dirty:false};
      fill();
      render();
    },
    // Change the text of the programs that wait in other tabs.
    async rewrite(change) {
      for (const {state} of list) if (state?.code) state.code = await change(state.code);
      store();
    },
    starter() { list[current].starter = true; },
    restored() { list[current].dirty = true; },
    touch() {
      if (list[current].dirty) return;
      list[current].dirty = true;
      render();
    },
    saved(name) {
      list[current].name = clean(name || '') || list[current].name;
      list[current].dirty = false;
      render();
    }
  };
}
