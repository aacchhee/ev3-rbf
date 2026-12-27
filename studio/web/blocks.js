// The Python catalogue is the single source of block signatures and menus.
// My Blocks take their shape from the student instead, see own-blocks.js.
function createEditor(blocks, groups) {
  const B = Blockly;
  const isName = x => typeof x === 'string' && x.startsWith('@');
  const field = (x, name) => {
    if (Array.isArray(x)) return {type:'field_dropdown', name, options:x.map(v => [choice(v),v])};
    if (isName(x)) return {type:'field_input', name, text:x.slice(1)};
    return {type:'input_value', name};
  };
  const literal = {
    number: {type:'field_number', value:1},
    string: {type:'field_input', text:'Hello'},
    boolean: {type:'field_dropdown', options:['true','false'].map(v => [choice(v),v])}
  };
  const definitions = Object.entries(literal).map(([type, spec]) => ({
    type:'lit_'+type, message0:'%1', args0:[{...spec, name:'VALUE'}],
    output:type === 'boolean' ? 'Boolean' : null, colour:'#445071'
  }));
  const categories = Object.entries(groups).map(([name, colour]) => ({
    kind:'category', name, colour, contents:[]
  }));
  for (const [op, spec] of Object.entries(blocks)) {
    const {group, args, kind} = spec, label = pack().blocks[op];
    if (OWN.includes(op)) continue;
    const def = {type:'ev_'+op, message0:label.replace(/%(?!\d)/g,'%%'),
      args0:Object.values(args).map((d,i) => field(d,'A'+i)), inputsInline:true, colour:groups[group]};
    if (['bool','value'].includes(kind)) def.output = kind === 'bool' ? 'Boolean' : null;
    else {
      def.nextStatement = null;
      if (kind !== 'hat') def.previousStatement = null;
      if (['loop','branch'].includes(kind)) {
        def.message1 = '%1';
        def.args1 = [{type:'input_statement', name:'BODY'}];
        if (kind === 'branch') {
          def.message2 = t('else')+' %1';
          def.args2 = [{type:'input_statement', name:'OTHER'}];
        }
      }
    }
    if (['angle','reset_angle','gyro_rate'].includes(op)) def.tooltip = t('gyroTip');
    definitions.push(def);
    const argsDefault = Object.values(args).map(x => Array.isArray(x) ? x[0] : isName(x) ? x.slice(1) : x);
    const initial = encode({op, args:argsDefault});
    categories.find(c => c.name === group).contents.push({kind:'block', ...initial});
  }
  for (const key of Object.keys(literal)) {
    categories.find(c => c.name === 'Operators').contents.push({kind:'block', type:'lit_'+key});
  }
  Object.assign(categories.find(c => c.name === 'My Blocks'),{contents:undefined,custom:'OWN',
    cssconfig:{row:'blocklyToolboxCategory ownCategory'}});
  for (const group of categories) group.name = pack().groups[group.name];
  for (const d of definitions) delete B.Blocks[d.type];
  B.defineBlocksWithJsonArray(definitions);
  defineOwnBlocks(blocks);
  const CELL = 22;
  // A frame that has not been seen yet has no width of its own.
  const small = () => (innerWidth || screen.width) < 710;
  const workspace = B.inject('canvas', {
    renderer:'zelos', media:'media/', sounds:false, trashcan:true,
    comments:false, disable:false,
    toolbox:{kind:'categoryToolbox', contents:categories},
    grid:{spacing:CELL, length:2, colour:'#c6cede', snap:false},
    zoom:{controls:false, wheel:false, pinch:true, startScale:small() ? .72 : .95, minScale:.35, maxScale:5},
    move:{scrollbars:true,drag:true,wheel:true}
  });
  // A hidden page has no size, and some browsers measure its texts in the wrong font.
  let away = false;
  const seen = () => document.getElementById('canvas').getClientRects().length>0;
  // The start of the program stands one cell of the grid beside the palette, wherever the student has moved it.
  const home = () => {
    away = !seen();
    const [first] = workspace.getTopBlocks(true), {viewHeight} = workspace.getMetrics(), {scale} = workspace;
    const {x,y} = first?.getRelativeToSurfaceXY() ?? {x:CELL,y:0}, top = y*scale;
    workspace.scroll((CELL-x)*scale,top >= 0 && top < viewHeight/3 ? 0 : CELL*scale-top);
  };
  let inputsOf = {};
  const own = installOwnBlocks(workspace,blocks);
  function stack(body) {
    return body?.length ? {block:body.reduceRight((next,b) => encode(b, next), null)} : undefined;
  }
  const socket = v => typeof v === 'object' ? {shadow:{type:'lit_number',fields:{VALUE:'1'}},block:encode(v)} :
    {shadow:{type:'lit_'+typeof v,fields:{VALUE:String(v)}}};
  function encode(b, next) {
    const fields = {}, inputs = {};
    if (OWN.includes(b.op)) {
      const result = {type:'ev_'+b.op};
      if (b.op === 'define') {
        result.extraState = {name:b.args[0], params:names(b.args[1])};
        next = stack(b.body)?.block;
      } else {
        const known = inputsOf[b.args[0]], values = known && !known.length ? [] : spread(b.args[1]);
        result.extraState = {name:b.args[0], params:values.map((_,i) => known?.[i] || '')};
        result.inputs = Object.fromEntries(values.map((v,i) => ['V'+i,socket(v)]));
      }
      if (next) result.next = {block:next};
      return result;
    }
    b.args.forEach((v,i) => {
      const name = 'A'+i, d = Object.values(blocks[b.op].args)[i];
      if (Array.isArray(d) || isName(d)) fields[name] = v;
      else {
        const value = typeof v === 'object' ? d : v;
        inputs[name] = {shadow:{type:'lit_'+typeof value, fields:{VALUE:String(value)}}};
        if (typeof v === 'object') inputs[name].block = encode(v);
      }
    });
    if (blocks[b.op].kind === 'hat') next = stack(b.body)?.block;
    else if (b.body?.length) inputs.BODY = stack(b.body);
    if (b.otherwise?.length) inputs.OTHER = stack(b.otherwise);
    const result = {type:'ev_'+b.op, fields, inputs};
    if (next) result.next = {block:next};
    return result;
  }
  function sequence(child) {
    const out = [];
    for (let b=child; b; b=b.getNextBlock()) out.push(decode(b));
    return out;
  }
  function decode(b) {
    if (!b) throw Error(t('socket'));
    if (b.type.startsWith('lit_')) {
      const v = b.getFieldValue('VALUE');
      if (b.type === 'lit_number') return Number(v);
      return b.type === 'lit_boolean' ? v === 'true' : v;
    }
    const op = b.type.slice(3), {kind,args} = blocks[op];
    if (op === 'define') return {op, args:[b.own.name,b.own.params.join(', ')], body:sequence(b.getNextBlock())};
    if (OWN.includes(op)) return {op, args:[b.own.name,nest(b.own.params.map((_,i) => decode(b.getInputTargetBlock('V'+i))))]};
    const result = {op, args:Object.values(args).map((x,i) => {
      const name = 'A'+i;
      return Array.isArray(x) || isName(x) ? b.getFieldValue(name) : decode(b.getInputTargetBlock(name));
    })};
    if (kind === 'hat') result.body = sequence(b.getNextBlock());
    if (['loop','branch'].includes(kind)) result.body = sequence(b.getInputTargetBlock('BODY'));
    if (kind === 'branch') result.otherwise = sequence(b.getInputTargetBlock('OTHER'));
    return result;
  }
  function checkWorkspace() {
    // A previously saved workspace can contain state that the Python format
    // cannot express, including notes on reporters and disabled nested blocks.
    const all = workspace.getAllBlocks(false);
    if (all.some(b => !b.isEnabled())) throw Error(t('disabledBlock'));
    if (workspace.getTopComments().length || all.some(b => b.getCommentText() !== null))
      throw Error(t('blockComment'));
  }
  const restore = data => {
    B.serialization.workspaces.load(upgradeOwnBlocks(data),workspace);
    workspace.clearUndo();
    home();
  };
  // Stacks and values that hang under no event have no Python equivalent.
  const attached = b => blocks[b.type.slice(3)]?.kind === 'hat';
  const loose = () => workspace.getTopBlocks(true).filter(b => !attached(b));
  function markLoose(on) {
    const now = new Set(on ? loose() : []);
    for (const b of workspace.getAllBlocks(false)) b.getSvgRoot().classList.toggle('loose',now.has(b));
    return now.size;
  }
  // Follow a place in the program, such as [0,'body',2], to the block on screen.
  function blockAt(path) {
    let b = workspace.getTopBlocks(true).filter(attached)[path[0]];
    for (let i=1; b && i<path.length; i+=2) {
      b = blocks[b.type.slice(3)].kind === 'hat' ? b.getNextBlock() :
        b.getInputTargetBlock(path[i] === 'body' ? 'BODY' : 'OTHER');
      for (let n=path[i+1]; b && n; n--) b = b.getNextBlock();
    }
    return b;
  }
  // The program as a list of what each block says, for a reader without the picture.
  function say(b) {
    return b.inputList.flatMap(input => [...input.fieldRow.map(f => f.getText()),
      input.type === B.inputs.inputTypes.VALUE ? (child => child ?
        child.type.startsWith('lit_') ? say(child) : '('+say(child)+')' : '…')(input.connection.targetBlock()) : ''])
      .filter(Boolean).join(' ').replace(/\s+/g,' ').trim();
  }
  function outline() {
    const rows = [];
    function add(b,depth) {
      for (; b; b = b.getNextBlock()) {
        const {kind} = blocks[b.type.slice(3)];
        rows.push({id:b.id,depth,words:say(b)});
        for (const name of ['BODY','OTHER']) {
          const inner = b.getInputTargetBlock(name);
          if (name === 'OTHER' && kind === 'branch') rows.push({id:b.id,depth,words:t('else')});
          if (inner) add(inner,depth+1);
        }
      }
    }
    workspace.getTopBlocks(true).filter(attached).forEach(b => add(b,0));
    return rows;
  }
  function mark(target) {
    for (const b of workspace.getAllBlocks(false)) b.getSvgRoot().classList.toggle('problem',b === target);
    if (target) workspace.centerOnBlock(target.id,true);
  }
  return {
    commands:blocks, blockAt, outline, own,
    point(id) { mark(workspace.getBlockById(id)); },
    markProblem(path) { mark(path && blockAt(path)); },
    workspace, restore, checkWorkspace, loose, markLoose,
    showLoose() {
      const [first] = loose();
      markLoose(true);
      if (first) workspace.centerOnBlock(first.id);
    },
    home,
    resize() { B.svgResize(workspace); workspace.resize(); },
    // Measure and draw every block again once the page can be seen.
    away:() => away,
    redraw() {
      if (!seen()) return;
      this.resize();
      workspace.refreshTheme();
      for (const block of workspace.getAllBlocks(false)) for (const field of block.getFields()) field.forceRerender();
      if (away) home();
    },
    snapshot:() => B.serialization.workspaces.save(workspace),
    load(program, keep=[]) {
      inputsOf = Object.fromEntries(program.filter(b => b.op === 'define').map(b => [b.args[0],names(b.args[1])]));
      const saved = program.map((b,i) => ({...encode(b), x:small() ? 15 : 55, y:70+i*40}));
      restore({blocks:{languageVersion:0,blocks:saved}});
      let y = 65;
      for (const b of workspace.getTopBlocks(true)) {
        b.moveBy(0, y-b.getRelativeToSurfaceXY().y);
        y += b.getHeightWidth().height+40;
      }
      for (const state of keep) {
        const b = B.serialization.blocks.append(state,workspace);
        const at = b.getRelativeToSurfaceXY();
        b.moveBy((small() ? 15 : 55)-at.x, y-at.y);
        y += b.getHeightWidth().height+40;
      }
      home();
      workspace.clearUndo();
    },
    read(skipLoose=false) {
      checkWorkspace();
      if (!skipLoose && loose().length) throw Error(t('loose'));
      return workspace.getTopBlocks(true).filter(attached).map(decode);
    }
  };
}
