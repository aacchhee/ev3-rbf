"""Localise build actions and render the actual CAD, including parts before fitting."""
from html import escape
from pathlib import Path
from struct import pack
from zlib import crc32
import math
import sys

from tracked_variant import STOCK, CREDIT, KIT, TRACK3R, quantities

LANG = ('en', 'nb', 'ru', 'de')
STEPS = 'Stages|Trinn|Этапы|Schritte'
STAGE = 'Stage|Trinn|Этап|Schritt'
TRAY = 'Loose parts|Løse deler|Детали|Einzelteile'
STOCK_LABEL = 'Parts used|Deler i bruk|Расход деталей|Teilebedarf'
HOOKS = {
    '19': 'tan|beige|бежевый|beige',
    '0': 'black|svart|чёрный|schwarz',
    '1': 'blue|blå|синий|blau',
    '4': 'red|rød|красный|rot',
    '14': 'yellow|gul|жёлтый|gelb',
    '15': 'white|hvit|белый|weiß',
    '28': 'dark tan|mørk beige|тёмно-бежевый|dunkelbeige',
    '71': 'grey|grå|серый|grau',
    '72': 'dark grey|mørk grå|тёмно-серый|dunkelgrau',
    '256': 'rubber|gummi|резина|Gummi',
}
HEADER = """---
lang: en
format:
  html:
    embed-resources: true
    toc: false
---

<style>
:root { --track-ink: #153951; --track-accent: #00605c }
main { color: var(--track-ink); max-width: 56rem; margin: auto; }
h2,h3 { scroll-margin-top: 5rem }
section[id^="step-"], #parts { scroll-margin-top: 6rem }
#toolrow { position: sticky; top: 0; z-index: 5; display: flex; flex-wrap: wrap; align-items: center; gap: .65rem; background: white; padding: .5rem 0; border-bottom: 2px solid var(--track-accent) }
#toolrow select, #toolrow a { display:inline-flex; align-items:center; min-height:44px; padding-inline:.55rem; color:var(--track-accent) }
#step-list { scroll-margin-top:6rem; display: flex; flex-wrap: wrap; gap: .3rem }
#step-list a { min-width: 44px; min-height: 44px; background: #e7f4f2; color: var(--track-accent); border-radius:.45rem; display:grid; place-items:center; font-weight:600; text-decoration:none }
main img { max-width: 100%; height: auto; object-fit: contain; display:block; margin:auto }
main img.tray { max-height: 10rem; }
main img.build { max-height: 62vh; }
.pieces { color:#145653; font-weight:600; overflow-wrap:anywhere }
#stock-table td, #stock-table th { text-align:left; padding: .35rem .65rem; border-bottom:1px solid #cad9de }
#stock-table {font-size: .92em; width:100%; }
@media(max-width:590px) { #toolrow { font-size:.85rem; gap:.15rem } #stock-table td,#stock-table th { padding:.2rem; overflow-wrap:anywhere } }
@media print { #toolrow { display:none } h3 { break-before:page } }
</style>

<div id="toolrow">
<select id="guide-language" aria-label="Language · Språk · Язык · Sprache">
<option value="en">English</option>
<option value="nb">Norsk bokmål</option>
<option value="ru">Русский</option>
<option value="de">Deutsch</option>
</select>"""
FOOTER = """<script>
const language = document.getElementById('guide-language');
function translate() {
  document.documentElement.lang = language.value;
  document.querySelectorAll('[data-guide-caption]').forEach(
    p => p.hidden = p.dataset.guideCaption !== language.value);
}
language.addEventListener('change', translate);
translate();
</script>
"""


def local(words):
    if isinstance(words,str):
        words=words.split('|')
    return ''.join(f'<span lang="{lang}" data-guide-caption="{lang}"'
                   + (' hidden' if lang != 'en' else '') + '>'+escape(t)+'</span>'
                   for lang,t in zip(LANG,words,strict=True))


def guide(b, groups, inventory):
    title = b.robot.upper()+' · '+b.title
    count = len(groups)
    refs = f'[LEGO {b.robot.upper()}]({b.manual}) · [LEGO TRACK3R]({TRACK3R}) · [31313, p. 47]({KIT})'
    intro = 'Start with loose pieces from one 31313 set. Fit each dark part to the pale assembly. A single belt is one piece.|Bruk løse deler fra ett sett 31313. Monter delene i sterk farge på den lyse modellen. Et helt belte er én del.|Начните с отдельных деталей одного набора 31313. Новые детали показаны ярко, ранее установленные бледно. Каждая гусеница считается одной деталью.|Beginne mit den Einzelteilen eines Sets 31313. Setze die kräftig gefärbten Teile auf die blasse Baugruppe. Jedes Kettenband zählt als ein Teil.'
    total = inventory.total()
    doc = [HEADER, f'<a href="#step-list">{local(STEPS)}</a>',
           f'<a href="#parts">{local(STOCK_LABEL)} · {total}</a>', '</div>', '',
           '# '+b.robot.upper()+' · '+local(b.variant), '', local(b.summary), '', local(intro), '',
           f'![]({"overview.png"}){{.build}}','', refs,'', CREDIT,'',
           '<nav id="step-list" aria-label="Steps">',
           *(f'<a href="#step-{i}">{i}</a>' for i in range(1, count+1)), '</nav>', '']
    build = ['# '+title,'', b.summary.split('|')[0], '',intro.split('|')[0], '',
             f'{total} physical pieces · [LDraw](model.ldr) · [Guide](guide.qmd) · [Checks](AUDIT.md)',
             '',refs,'',CREDIT,'','![Overview](overview.png)','',
             '[Front](front.png) · [Rear](back.png) · [Side](side.png)','']
    n = 0
    for chapter, actions in b.chapters:
        doc.extend(['## '+local(chapter), ''])
        build.extend(['## '+chapter[0], ''])
        for words in actions:
            n += 1
            rows=groups[n-1][1]
            pieces = ' · '.join(f'{q} × {p}' for p,q in quantities(rows).items())
            plate = f'steps/{b.robot}-{n:02}.png'
            tray = f'parts/{n:02}.png'
            doc.extend(['### '+local(STAGE)+f' {n} {{#step-{n}}}', '',local(words),'',
                        f'<p class="pieces">{local(TRAY)} · {pieces}</p>', '',
                        '![]('+tray+'){.tray}', ''])
            build.extend([f'### {n}', '',words[0], '',pieces, '',f'![Loose parts]({tray})',''])
            for i, (caption, *_) in enumerate(b.details.get(n, ())):
                name = f'details/{n:02}-{i+1}.png'
                doc.extend([local(caption), '',f'![]({name}){{.build}}',''])
                build.extend([caption.split('|')[0], '',f'![Detail]({name})',''])
            doc.extend([f'![]({plate}){{.build}}',''])
            build.extend([f'![{words[0]}]({plate})',''])
    for words in b.test:
        doc.extend([local(words), ''])
        build.extend([words.split('|')[0], ''])
    doc.extend(['## '+local(STOCK_LABEL)+' {#parts}', '', f'**{total}** · [31313]({KIT})','',
                '<table id="stock-table"><thead><tr><th>LDraw</th><th>LEGO</th><th>'+
                local('Colour|Farge|Цвет|Farbe')+'</th><th>'+
                local('Used / set|Brukt / sett|Нужно / есть|Bedarf / Set')+'</th></tr></thead><tbody>'])
    for pid, used in sorted(inventory.items()):
        col, element, limit = STOCK[pid]
        doc.append(f'<tr><td>{pid}</td><td>{element}</td><td>{local(HOOKS[str(col)])}</td><td>{used} / {limit}</td></tr>')
    doc.extend(['</tbody></table>', '', refs, '', CREDIT, '',FOOTER])
    for filename, lines in (('guide.qmd',doc),('BUILD.md',build)):
        (b.folder/filename).write_text('\n'.join(lines).rstrip()+'\n',encoding='utf8',newline='\n')

def tray(library, rows):
    """Arrange one example per printed number using the projected mesh bounds."""
    import numpy as np
    from connections import placed
    eye = np.array([-1.,-.72,1.23])
    face = eye / np.linalg.norm(eye)
    right = np.cross([0,-1,0],face)
    right /= np.linalg.norm(right)
    down = np.cross(right,face)
    result = []
    x = 0
    for part in quantities(rows):
        if part=='53992':
            sample=[r for r in rows if r[0].startswith('53992k')]
        else:
            sample=[next(r for r in rows if r[0]==part)]
        clouds=[]
        for pid,col,pos,m in sample:
            t = np.eye(4)
            t[:3,:3] = np.array(m).reshape(3,3)
            t[:3,3] = pos
            clouds.append(placed(library.triangles(pid+'.dat').reshape(-1,3), t))
        pts = np.concatenate(clouds)
        u, v = pts@right, pts@down
        offset = right*(x-u.min())-down*((v.max()+v.min())*.5)
        x += u.max()-u.min()+22
        result.extend([[pid, col, (offset+pos).tolist(), m] for pid,col,pos,m in sample])
    return eye.tolist(), result


def credit(path):
    """Keep the renderer's source record and add attribution for the imported chassis."""
    image = path.read_bytes()
    data = b'tEXtAttribution\0TRACK3R by Philippe Hurbain (Philo). https://library.ldraw.org/omr/sets/1018 CC BY 2.0 https://creativecommons.org/licenses/by/2.0/ Adapted chassis and new mechanism by ev3-rbf contributors.'
    packet = pack('>I',len(data)-4) + data + pack('>I',crc32(data))
    path.write_bytes(image[:-12]+packet+image[-12:])


def pictures(b, groups):
    from plates import render_jobs, prepare
    sys.path.insert(0,str(b.folder.parents[1]))
    from connections import Library
    directory = prepare.BUILD
    if '--library' in sys.argv:
        directory = Path(sys.argv[sys.argv.index('--library')+1]).resolve()
    library=Library(directory/'ldraw-library.zip')
    jobs = []
    rows, starts = [], {}
    for n,(_,new) in enumerate(groups,1):
        starts[n] = len(rows)
        first = starts[b.starts.get(n,1)]
        old = len(rows)-first
        eye = b.eyes.get(n,[-1,-.35,.62])
        rows.extend(new)
        jobs.append([f'steps/{b.robot}-{n:02}.png',eye,rows[first:],old,850])
        angle, pieces = tray(library,new)
        jobs.append([f'parts/{n:02}.png',angle,pieces,0,840 if len(pieces)>1 else 460])
        for i, (_, ids, angle) in enumerate(b.details.get(n,())):
            jobs.append([f'details/{n:02}-{i+1}.png',angle,[rows[k-1] for k in ids],0,700])
    for name,eye in (('front',[-1,0,0]),('back',[1,0,0]),('side',[0,0,1]),('overview',[-1,-.51,.77])):
        jobs.append([name+'.png',eye,rows,0,1050])
    render_jobs(b.folder, jobs, library=directory)
    for name,*_ in jobs:
        credit(b.folder/name)

def base_details(limit):
    views = {
        3: [('Seat the red pins before adding the EV3. The four black pins point up.|Monter røde pinner før EV3. De fire svarte pinnene peker opp.|Вставьте красные штифты до установки EV3. Четыре чёрных штифта направлены вверх.|Setze die roten Stifte vor dem EV3 ein. Die vier schwarzen Stifte zeigen nach oben.', [1,2,3,12,13,19,20,21,22,23,24], [.34,-1,.43])],
        4: [('View from the second motor side with the motor removed.|Sett fra siden til den andre motoren uten motor.|Вид со стороны второго мотора, мотор снят.|Blick von der zweiten Motorseite ohne Motor.', [1,2,3,12,13,21,22,23,24,25,26], [.34,-1,-.43])],
        5: [('Place the blue pin four holes from the rear end.|Sett den blå pinnen i fjerde hull bakfra.|Вставьте синий штифт в четвёртое отверстие сзади.|Stecke den blauen Stift von hinten ins vierte Loch.',[29,30,31,32],[.22,-.51,1])],
        7: [('Red bush between the two gears.|Rød bøssing mellom tannhjulene.|Красная втулка между шестернями.|Rote Buchse zwischen den Zahnrädern.',[43,44,45,46],[1,-.4,.26])],
        9: [('The black pin and two long axle ends face the body.|Den svarte pinnen og de to lange akselendene vender mot kroppen.|Чёрный штифт и две длинные оси обращены к корпусу.|Der schwarze Stift und die beiden langen Achsenden zeigen zum Rumpf.',[35,40,50,51],[.3,-.47,1])],
        10: [('Mirror the three pins.|Speil de tre pinnene.|Установите три штифта зеркально.|Spiegle die drei Stifte.',[88,89,90,91],[.22,-.51,-1])],
        12: [('Secure the stack of three spacers.|Fest stabelen med tre avstandsstykker.|Закрепите три проставки вместе.|Sichere die drei übereinanderliegenden Abstandhalter.',[88,91,97,98,99,100,101],[.63,-.92,-.4])],
        14: [('Turn this face toward the second motor.|Vend denne siden mot den andre motoren.|Поверните эту сторону ко второму мотору.|Drehe diese Seite zum zweiten Motor.',[94,99,109,110],[.3,-.47,-1])],
        15: [('Insert the red pins from the outside.|Før de røde pinnene inn fra utsiden.|Вставьте красные штифты снаружи.|Stecke die roten Stifte von außen ein.',[18,27,147,148],[-.52,-1,.14])],
        16: [('Fit the short blue axle pins into the side holes first.|Sett de korte blå akselpinnene i sidehullene først.|Сначала поставьте короткие синие штифты в боковые отверстия.|Stecke zuerst die kurzen blauen Achsstifte in die seitlichen Löcher.',[149,150,151,152],[.62,.89,.34])],
        17: [('Keep the black pins accessible for the two locks.|Hold de svarte pinnene frie for de to låsene.|Оставьте чёрные штифты свободными для двух фиксаторов.|Lass die schwarzen Stifte für die zwei Riegel frei.',list(range(153,165)),[-.38,-.67,.96])],
        18: [('Leave room in each joiner for a 3L axle.|La det være plass i hver skjøtehylse til en 3L-aksling.|Оставьте в каждой муфте место для оси 3L.|Lass in jedem Verbinder Platz für eine 3L-Achse.',[165,166,167,168,169],[-1,-.51,.24])],
        19: [('Insert the two black pins at the bends.|Sett begge svarte pinner i knekkene.|Вставьте два чёрных штифта в изгибы.|Setze die beiden schwarzen Stifte an den Knicken ein.',[168,169,170,171,172,173,174,175],[-.45,-1,.28])],
        20: [('Join the bent beams in pairs before fitting them to the motors.|Koble knekkbjelkene parvis før de festes til motorene.|Соедините угловые балки попарно перед установкой на моторы.|Verbinde die Winkelbalken paarweise, bevor du sie an den Motoren befestigst.',[172,173,174,175,178,179,180,181],[.23,-1,-.5])],
        21: [('Prepare two identical axles.|Gjør klar to like akslinger.|Подготовьте две одинаковые оси.|Bereite zwei gleiche Achsen vor.',[182,183],[.4,-1,.17])],
        23: [('Press the rear fork onto both red mounts.|Trykk den bakre gaffelen på begge røde fester.|Установите заднюю вилку на обе красные опоры.|Drücke die hintere Gabel auf beide roten Halter.',[190,193,194,195,196,197],[.9,-.52,.45])],
    }
    return {n:job for n,job in views.items() if n<=limit}
