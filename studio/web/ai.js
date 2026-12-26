// Ask AI about one problem. The request, the providers and the settings come from the
// feedback library that CTM courses share. It loads only when somebody asks.
const AI = (() => {
  const spoken = {en:'English',nb:'Norwegian Bokmål',ru:'Russian',de:'German'};
  let ready;
  function script(src) {
    return new Promise((resolve,reject) => {
      const el = document.createElement('script');
      el.src = src;
      el.onload = resolve;
      el.onerror = () => { el.remove(); reject(Error(t('aiFailed'))); };
      document.head.append(el);
    });
  }
  function library() {
    return ready ||= (async () => {
      // Shared school computers keep the key only until the tab closes, unless the user chooses otherwise.
      window.__aiFeedbackConfig = {mode:'api',storage:window.browserStudio ? 'session' : 'local',storageKey:'brick-studio'};
      const style = document.createElement('link');
      style.rel = 'stylesheet';
      style.href = 'feedback/ai-feedback.css';
      document.head.prepend(style);
      for (const name of ['feedback/feedback-core.js','feedback/feedback-dom.js','feedback/ai-feedback.js','feedback-ru.js'])
        await script(name);
      // The library speaks of answers and images. Here it is about a program.
      for (const [id,{ui}] of Object.entries(Languages.packs))
        Object.assign(AIFeedback.locales[id],{settings:ui.aiSettings,privacy:ui.aiPrivacy});
      return AIFeedback;
    })().catch(error => { ready = null; throw error; });
  }

  const common = [
    'The reader is a beginner of about 10 to 15 years. Use short sentences and everyday words.',
    'Explain only the problem named in the evidence: first what went wrong, then one thing to try.',
    'The evidence comes from the app\'s own checker and is right. Never suggest anything it says the robot cannot do.'
  ];
  // Block users never see Python, so nothing about it is sent and nothing about it may come back.
  function blockRequest(evidence,linked) {
    const program = editor.outline().map(({depth,words},i) => (i+1)+'. '+'    '.repeat(depth)+words).join('\n');
    return {
      task:'The student builds an EV3 robot program from blocks on a screen. Help with one problem in it.',
      responses:[{id:'program',label:'The blocks, numbered from top to bottom. Indented blocks sit inside the block above.',value:program}],
      materials:[{id:'blocks',role:'reference',text:'Blocks in the app. … marks a value to fill in:\n'+
        Object.values(pack().blocks).map(words => words.replace(/%\d+/g,'…')).join('\n')}],
      evidence, criteria:[...common,
        'The student has never seen written code. Never show or mention Python, code, functions, brackets or method names.',
        'Call every block by its words on the screen, exactly as in the lists.',
        ...(linked ? ['Point to a block of the program by its number in double square brackets, such as [[4]], instead of its words. The app replaces it with the block.'] : ['Do not mention the block numbers. The student cannot see them.'])]
    };
  }
  function pythonRequest(evidence,linked) {
    const numbered = $('code').value.split('\n').map((line,i) => (i+1)+': '+line).join('\n');
    const commands = Object.entries(editor.commands).filter(([,{kind}]) => kind === 'action' || kind === 'value' || kind === 'bool')
      .map(([op,{args}]) => 'robot.'+op+'('+Object.entries(args).map(([name,d]) =>
        name+'='+JSON.stringify(Array.isArray(d) ? d[0] : d)).join(', ')+')').join('\n');
    return {
      task:'The student writes a small Python program for an EV3 robot. Help with one problem in it.',
      responses:[{id:'program',label:'The program with line numbers',format:'code',language:'python',value:numbered}],
      materials:[{id:'commands',role:'reference',text:'Robot commands with example values:\n'+commands}],
      evidence, criteria:[...common,
        'Only the listed commands, if, elif, else, while, for _ in range(3), and names with = exist. There is no import and no print.',
        'Show at most one changed line of code.',
        ...(linked ? ['Point to a line by its number in double square brackets, such as [[8]]. The app replaces it with a link.'] : [])]
    };
  }
  function request(problem) {
    const linked = window.AIFeedback.loadConfig().mode === 'api';
    const where = python && problem.line ? 'Line '+problem.line+': ' : '';
    const number = python ? 0 : editor.outline().findIndex(({id}) => id === editor.blockAt(problem.path || [0])?.id)+1;
    const evidence = [{label:'Problem',text:(number ? 'Block '+number+': ' : where)+problems.words(problem).join(' ')}];
    if (python && problem.detail) evidence.push({label:'Message from the checker',text:problem.detail});
    return {...(python ? pythonRequest : blockRequest)(evidence,linked),
      feedback:{language:spoken[language],maxWords:90,maxIssues:1}};
  }

  // Turn [[4]] into the block or line itself, and any stray robot command into its block.
  function link(body) {
    const walk = document.createTreeWalker(body,NodeFilter.SHOW_TEXT), nodes = [];
    while (walk.nextNode()) nodes.push(walk.currentNode);
    const outline = python ? [] : editor.outline();
    for (const node of nodes) {
      let text = node.data;
      if (!python) text = text.replace(/robot\.(\w+)(\([^()]*\))?/g,(all,op) =>
        Object.hasOwn(pack().blocks,op) ? '“'+problems.label(op)+'”' : all);
      const parts = text.split(/\[\[L?(\d+)\]\]/);
      if (parts.length === 1) { if (text !== node.data) node.data = text; continue; }
      node.replaceWith(...parts.map((part,i) => {
        if (i%2 === 0) return part;
        const number = Number(part), block = outline[number-1];
        if (!python && !block) return '';
        const go = document.createElement('button');
        go.type = 'button';
        go.className = 'place';
        go.textContent = python ? t('line',{number}) : block.words;
        go.onclick = () => python ? window.PythonEditor?.reveal(number) : editor.point(block.id);
        return go;
      }));
    }
  }

  // One button and one answer for each problem. Both survive while the list redraws.
  function helper(problem) {
    const button = document.createElement('button'), output = document.createElement('div');
    let handle, gone = false;
    button.className = 'ask';
    button.textContent = t('askAI');
    output.className = 'answer';
    output.setAttribute('aria-live','polite');
    button.onclick = async () => {
      if (handle) return;
      button.disabled = true;
      try {
        const F = await library(), {mode,baseUrl,model} = F.loadConfig();
        if (gone) return;
        if (mode === 'api' && !(baseUrl && model)) return F.openSettings();
        handle = F.attach({button,output,uiLanguage:language,getRequest:() => request(problem),afterRender:link});
      } catch (error) {
        output.textContent = error.message;
      } finally { button.disabled = false; }
      handle?.request();
    };
    return {button, output, dispose() { gone = true; handle?.dispose(); }};
  }
  return {
    helper, link,
    async settings() {
      try { (await library()).openSettings(); } catch (error) { status(error.message,true); }
    }
  };
})();
