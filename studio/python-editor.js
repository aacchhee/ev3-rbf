// Same editor engine as CTM's pyodide-interaktiv. Register Python only.
import * as monaco from 'monaco-editor/esm/vs/editor/editor.api.js';
import {conf, language} from 'monaco-editor/esm/vs/basic-languages/python/python.js';
import 'monaco-editor/esm/vs/editor/contrib/bracketMatching/browser/bracketMatching.js';
import 'monaco-editor/esm/vs/editor/contrib/comment/browser/comment.js';
import 'monaco-editor/esm/vs/editor/contrib/linesOperations/browser/linesOperations.js';
import 'monaco-editor/esm/vs/editor/contrib/hover/browser/hover.js';

monaco.languages.register({id:'python'});
monaco.languages.setLanguageConfiguration('python',conf);
monaco.languages.setMonarchTokensProvider('python',language);
// The code sits on the same ink as the command bar.
monaco.editor.defineTheme('brick',{base:'vs-dark',inherit:true,
  rules:[{token:'comment',foreground:'9fc7a8'}],
  colors:{'editor.background':'#172541','editorLineNumber.foreground':'#8494b3',
    'editorLineNumber.activeForeground':'#e9edf6','editor.lineHighlightBorder':'#2b3d61'}});
let view, setting=false;
const input=document.getElementById('code'), host=document.getElementById('pythonEditor');

export function size(scale) {
  view?.updateOptions({fontSize:Math.round(16*scale),lineHeight:Math.round(25*scale)});
}
export function display(active,label){
  if (active && !view) {
    // Keep the text input usable if an older WebView cannot start Monaco.
    try {
      host.hidden=false;
      view=monaco.editor.create(host,{
        value:input.value, language:'python', theme:'brick', ariaLabel:label,
        automaticLayout:true, minimap:{enabled:false}, contextmenu:false,
        fontFamily:'Consolas, "Cascadia Mono", monospace', lineNumbersMinChars:2,
        detectIndentation:false,insertSpaces:true,tabSize:4,indentSize:4,autoIndent:'full',
        guides:{indentation:true,highlightActiveIndentation:true},
        renderWhitespace:'selection',renderValidationDecorations:'on',
        wordWrap:'on',wrappingIndent:'same',padding:{top:12,bottom:12},
        scrollBeyondLastLine:false,unicodeHighlight:{ambiguousCharacters:false},
        wordBasedSuggestions:'off',stickyScroll:{enabled:false},folding:false,
        overviewRulerLanes:0,hideCursorInOverviewRuler:true
      });
      view.getModel().setEOL(monaco.editor.EndOfLineSequence.LF);
      view.onDidChangeModelContent(()=>{
        if(setting) return;
        input.value=view.getValue();
        input.dispatchEvent(new Event('input',{bubbles:true}));
      });
    } catch {
      view?.dispose();
      view=undefined;
    }
  }
  input.hidden=!active || !!view;
  host.hidden=!active || !view;
  if (!active || !view) return;
  view.updateOptions({ariaLabel:label});
  size(Number(getComputedStyle(document.documentElement).getPropertyValue('--code-size'))||1);
  if (view.getValue()!==input.value) {
    setting=true;
    try {
      view.setValue(input.value);
      view.setPosition({lineNumber:1,column:1});
      view.setScrollTop(0);
    } finally { setting=false; }
  }
  view.layout();
}
export function annotate(notes) {
  if (!view) return;
  const model=view.getModel();
  monaco.editor.setModelMarkers(model,'brick-studio',notes
    .filter(({line})=>line && line<=model.getLineCount())
    .map(({line,text,soft})=>({startLineNumber:line,endLineNumber:line,
      startColumn:model.getLineFirstNonWhitespaceColumn(line)||1,endColumn:model.getLineMaxColumn(line),
      severity:soft ? monaco.MarkerSeverity.Warning : monaco.MarkerSeverity.Error,message:text})));
}
export function reveal(line) {
  if (!view || line>view.getModel().getLineCount()) return;
  view.revealLineInCenterIfOutsideViewport(line);
  view.setPosition({lineNumber:line,column:view.getModel().getLineMaxColumn(line)});
}
