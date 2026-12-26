// Problems in the open lesson. Python lists them under the code.
// Blocks stay silent until the student runs, sends or checks the program.
const ALTERNATIVES = {
  altLoop:['forever'],
  altWait:['wait_until','wait_color','wait_touch','wait_distance','wait_angle','wait_button'],
  altMotor:['motor_start','motor_start_at','motor_power','start_steer','start_tank','start_drive'],
  altShow:['image','image_for','write','draw'],
  altSound:['start_sound','start_beep','stop_sounds']
};
function installProblems() {
  let list = [], open = false, chosen = -1, message = null, help = new Map();
  const make = (tag,className,text='') => Object.assign(document.createElement(tag),{className,textContent:text});

  // The words on the block, without its menus and sockets.
  const label = op => pack().blocks[op].replace(/(\s*%\d+)+/g,' … ').replace(/^[ …]+|[ …]+$/g,'').trim();
  function step(op) {
    if (python) return op === 'forever' ? 'while True' : 'robot.'+op;
    return label(op) || op;
  }
  function words(problem) {
    const {code,params,advice} = problem;
    if (advice) return [advice,''];
    const values = {...params,step:params.op && step(params.op)};
    if (!python && values.name === problem.op) values.name = step(problem.op);
    const other = code === 'RobotOnly' && Object.keys(ALTERNATIVES).find(k => ALTERNATIVES[k].includes(params.op));
    return [t('p'+code,values),t(other || 'p'+code+'Try',values)];
  }

  function choose(index) {
    chosen = index;
    const {line} = list[index];
    render();
    if (line) window.PythonEditor?.reveal(line);
  }
  function render() {
    const el = $('problems');
    el.hidden = !python || !list.length;
    el.replaceChildren();
    if (el.hidden) return;
    const bar = make('button','bar');
    bar.setAttribute('aria-expanded',String(open));
    bar.append(make('b','',t('problems')),make('span','count',String(list.length)),
      make('span','spacer'),make('span','toggle',t(open ? 'hideProblems' : 'showProblems')));
    bar.onclick = () => { open = !open; render(); $('problems').firstChild.focus(); };
    el.append(bar);
    if (!open) return;
    const rows = make('div','rows');
    list.forEach((problem,i) => {
      const [what,todo] = words(problem);
      const row = make('div','row '+problem.stage), go = make('button','go'), text = make('span','text');
      row.classList.toggle('chosen',i === chosen);
      text.append(make('b','',what),make('small','',todo));
      // Our words cover common mistakes. Keep Python's own for the rest.
      if (['Syntax','Statement','Step'].includes(problem.code) && problem.detail)
        text.append(make('small','exact',t('exact',{detail:problem.detail})));
      go.append(make('span','line',problem.line ? t('line',{number:problem.line}) : t('program')),text);
      go.onclick = () => choose(i);
      row.append(go);
      rows.append(row);
      const ask = help.get(JSON.stringify(problem));
      if (ask) { row.append(ask.button); rows.append(ask.output); }
    });
    el.append(rows);
  }
  function show(problems) {
    if (JSON.stringify(problems) !== JSON.stringify(list)) chosen = -1;
    list = problems;
    // An answer stays as long as its problem does.
    const now = new Map(list.filter(p => p.code).map(p => [JSON.stringify(p),p])), before = help;
    help = new Map([...now].map(([key,p]) => [key,before.get(key) || AI.helper(p)]));
    for (const [key,ask] of before) if (!now.has(key)) ask.dispose();
    window.PythonEditor?.annotate(list.map(p => ({line:p.line,text:words(p).join(' '),soft:p.stage !== 'python'})));
    // Leave focus and scrolling alone while the student types.
    const focus = $('problems').contains(document.activeElement);
    const top = $('problems').querySelector('.rows')?.scrollTop;
    render();
    const rows = $('problems').querySelector('.rows');
    if (rows && top) rows.scrollTop = top;
    if (focus) $('problems').firstChild?.focus();
  }

  function tell(next) {
    message?.ask?.dispose();
    message = next && {...next};
    const el = $('warning');
    el.hidden = !message;
    el.replaceChildren();
    editor?.markProblem(message?.path);
    if (!message) return;
    const [what,todo] = message.text ? [message.text,''] : words(message);
    const text = make('p',''), close = make('button','close','×');
    text.append(make('b','',what),' '+todo);
    close.title = close.ariaLabel = t('dismiss');
    close.onclick = () => tell(null);
    el.append(text);
    if (message.code) {
      message.ask = AI.helper(message);
      el.append(message.ask.button);
    }
    el.append(close);
    if (message.ask) el.append(message.ask.output);
  }
  return {
    show, words, label:op => label(op) || op,
    // The next change answers the message. An AI answer stays, so its advice can be followed.
    clear() {
      if (message?.ask?.output.childElementCount) editor.markProblem(null);
      else if (message) tell(null);
    },
    // Is anything in the way of this lesson? Say so where the student works.
    report(problems) {
      if (!problems.length) { tell(null); return false; }
      if (python) {
        open = true;
        show(problems);
        choose(0);
        status(t('problemsFound',{count:problems.length}),true);
      } else tell(problems[0]);
      return true;
    },
    loose() {
      editor.showLoose();
      tell({text:t('loose')});
      return true;
    },
    render() {
      for (const ask of help.values()) ask.dispose();
      help = new Map();
      show(list);
      if (message) tell(message);
    }
  };
}
