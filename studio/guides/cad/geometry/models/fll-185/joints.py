"""Draw only the parts present before the gear and both cheeks close.

Run python -B fll-185/joints.py SCRATCH after the normal assembly render.
The 1-based numbers below refer to physical occurrences in transforms.json.
"""
from pathlib import Path
import base64, html, json, re, subprocess, sys, tempfile

root = Path(__file__).resolve().parent
data = Path(sys.argv[1]).resolve() / 'fll-185-cad.json'
rows = json.loads((root/'transforms.json').read_text('utf8'))
steps = json.loads((root/'steps.json').read_text('utf8'))
source = re.search(r'\[Original\]\((https://[^)]+)\)', (root/'BUILD.md').read_text('utf8'))[1]
metadata = dict(Source=source, Copyright='ev3-rbf contributors. Challenge by FLLCasts.',
                License='LDraw geometry CC BY 2.0 / CC BY 4.0 per credits.json')
jobs, captions = [], []


def add(label, eye, old, new, parts, text):
    stage = steps[int(label[:2])-1]
    assert all(i < stage['first'] for i in old)
    assert all(stage['first'] <= i <= stage['last'] for i in new)
    sub = [rows[i-1] for i in old + new]
    assert [r[0] for r in sub] == parts.split()
    jobs.append([label+'.png', eye, sub, len(old), 880])
    captions.append((label, text.split('|')))


add('15a', [1, .82, .48], [115], [136], '99455 32062',
    'Fit the red 2L axle before the black knob wheel. The hub faces down.'
    '|Sett inn den røde 2L-akselen før det svarte knasthjulet. Navet vender ned.'
    '|Вставьте красную ось 2L перед установкой чёрной шестерни. Ступица направлена вниз.'
    '|Stecke die rote 2L-Achse vor dem schwarzen Knopfrad ein. Die Nabe zeigt nach unten.')

for label, i, sensor, outer in [('21', 231, '95652', '32523'), ('22', 248, '95650', '32316')]:
    add(label+'a', [1, .52, -.68], [], [i, i+1, i+2], sensor+' 6558 6558',
        'Put blue 3L pins in the top and bottom holes. The middle stays open.'
        '|Sett blå 3L-pinner i øverste og nederste hull. La midthullet stå åpent.'
        '|Вставьте синие штифты 3L в верхнее и нижнее отверстия. Среднее оставьте свободным.'
        '|Setze blaue 3L-Stifte oben und unten ein. Die Mitte bleibt offen.')
    add(label+'b', [1, .5, -.64], [], [i+10, i+12], '32523 2780',
        'First cheek. Fit the middle pin before the next beam. Repeat on both sides.'
        '|Første sidebjelke. Sett inn midtpinnen før neste bjelke. Gjenta på begge sider.'
        '|Первая боковина. Вставьте средний штифт до следующей балки. Повторите с обеих сторон.'
        '|Erster Seitenbalken. Setze den Mittelstift vor dem nächsten Balken ein. Wiederhole dies beidseitig.')
    add(label+'c', [1, .5, -.64], [], [i+j for j in (10, 12, 11, 13, 14)],
        '32523 2780 32523 2780 2780',
        'One side shown. Trap the middle pin between the first two beams. Add the top and bottom pins. Mirror this on the other side.'
        '|Én side vises. Fest midtpinnen mellom de to første bjelkene. Sett i øvre og nedre pinne. Speil på motsatt side.'
        '|Показана одна сторона. Зажмите средний штифт между двумя балками. Добавьте верхний и нижний штифты. Соберите вторую сторону зеркально.'
        '|Eine Seite ist gezeigt. Halte den mittleren Stift zwischen den ersten beiden Balken fest. Setze die äußeren Stifte ein. Spiegle den Aufbau auf der Gegenseite.')
    slot = ('middle|midten|середина|Mitte' if label == '21' else 'top|øverst|верх|oben').split('|')
    add(label+'d', [1, .5, -.65], [], [i+15, i+16], outer+' 2780',
        '|'.join(a+b for a,b in zip(('Last pin on each side, ', 'Siste pinne på hver side, ',
                                    'Последний штифт с каждой стороны, ', 'Letzter Stift auf jeder Seite, '),slot)))

title = ['Before closing', 'Før du lukker', 'До закрытия узлов', 'Vor dem Schließen']
intro = ['Details only. Use the parts already counted for steps 15, 21 and 22.',
         'Detaljbilder. Bruk delene som allerede er telt i trinn 15, 21 og 22.',
         'Крупные планы. Детали уже учтены на шагах 15, 21 и 22.',
         'Detailansichten. Die Teile sind bereits in den Schritten 15, 21 und 22 enthalten.']
languages = ('en', 'nb', 'ru', 'de')


def localized(strings):
    assert len(strings) == 4
    return ''.join('<span lang="'+lang+'"'+(' hidden' if i else '')+'>'+html.escape(s)+'</span>'
                   for i, (lang, s) in enumerate(zip(languages, strings)))


page = ['''<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>185 · 15 / 21 / 22</title><style>
body{margin:0 auto;max-width:1060px;padding:4vw;color:#132e40;background:#f2f6f5;font:17px/1.45 system-ui}
header{display:flex;align-items:center;justify-content:space-between}select{font:inherit;padding:6px}
a,b{color:#07586a}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(300px,100%),1fr));gap:15px}
figure{background:white;border-radius:12px;padding:18px;margin:0;break-inside:avoid}
img{width:100%;height:220px;object-fit:contain}h1{line-height:1.1}footer{margin-top:24px}</style>
<header><a href="guide.html">← 185</a><select id="loc" aria-label="Language"><option value="en">English</option><option value="nb">Bokmål</option><option value="ru">Русский</option><option value="de">Deutsch</option></select></header><h1>''',
        localized(title), '</h1><p>', localized(intro), '</p><main>']
with tempfile.TemporaryDirectory() as temp:
    subprocess.run(['node', str(root.parent/'fieldplates.cjs'), str(data), temp],
                   input=json.dumps([metadata, jobs]).encode(), check=True)
    for label, text in captions:
        png = (Path(temp)/(label+'.png')).read_bytes()
        assert b'Source\0'+source.encode() in png
        page += [f'<figure id="s{label}"><img alt="{label}" src="data:image/png;base64,',
                 base64.b64encode(png).decode(), f'"><figcaption><b>{label}</b> · ',
                 localized(text), '</figcaption></figure>']
page.append('''</main><footer>ev3-rbf · <a href="credits.json">LDraw · CC BY 2.0 / 4.0</a></footer>
<script>const sel=document.getElementById('loc');
function update(){document.documentElement.lang=sel.value;
document.querySelectorAll('span[lang]').forEach(p=>p.hidden=p.lang!==sel.value)}
sel.onchange=update;
if(location.hash.match(/^#(nb|de|ru|en)$/))sel.value=location.hash.slice(1);
update();</script></html>''')
(root/'JOINTS.html').write_text(''.join(page), encoding='utf8', newline='\n')
