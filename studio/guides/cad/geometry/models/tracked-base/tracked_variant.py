"""The 31313 TRACK3R platform and quantity checks used by both tracked derivatives."""
from collections import Counter
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from home_steps import Build, X, Y, Z, U, Vec as V, BLACK as K
from render import stages, pose

BASE = HERE / 'chassis.ldr'
MOTOR = V(-13.3, -7.4, 0)
BAR = MOTOR - .5*X
OMR = 'https://library.ldraw.org/omr/sets/1018'
LICENSE = 'https://creativecommons.org/licenses/by/2.0/'
LEGO = 'https://www.lego.com/cdn/product-assets/product.bi.additional.extra.pdf/31313_X_'
TRACK3R = LEGO+'TRACK3R.pdf'
KIT = 'https://www.lego.com/cdn/product-assets/product.bi.core.pdf/6124045.pdf#page=47'
CREDIT = (f'TRACK3R · [Philippe Hurbain (Philo)]({OMR}) · [CC BY 2.0]({LICENSE}). '
          'Adapted chassis and new mechanism by ev3-rbf contributors. '
          '[LDraw.org](https://library.ldraw.org/documentation/licenses-and-legal/legal-information).')
STOCK = {}
for row in (HERE / 'home-stock.txt').read_text(encoding='utf8').splitlines():
    if row and not row.startswith('#'):
        design, colour, element, count = row.split()
        STOCK[design] = (int(colour), element, int(count))


def quantities(rows):
    counts = Counter()
    for part, colour, *_ in rows:
        stock_part = '53992' if part in ('53992k01', '53992k02') else part
        if STOCK[stock_part][0] != colour:
            raise ValueError(('unexpected colour', part, colour))
        counts[part] += 1
    straight = counts.pop('53992k01', 0)
    curved = counts.pop('53992k02', 0)
    if straight != 2*curved or curved % 12:
        raise ValueError(('partial belt', straight, curved))
    if curved:
        counts['53992'] = curved//12
    for part, count in counts.items():
        if count > STOCK[part][2]:
            raise ValueError(('over stock', part, count, STOCK[part]))
    return counts


def stage(b, words, eye=None, start=None):
    n = len(b.pages)+1
    b.step(str(n), words, eye=eye, start=start)
    b.rows[-1] = f'0 // Stage {n}. '+words.split('|')[0]


def start_model(source, title, last):
    """Preserve the shared stage transforms. Use the AA brick with identical mounting holes."""
    book = Build(source, title=title)
    book.manual = LEGO+book.robot.upper()+'.pdf'
    book.rows = [f'0 {title} - 31313 tracked variant', '0 Name: model.ldr',
                 '0 Author: Philippe Hurbain [Philo] and ev3-rbf contributors',
                 '0 !LICENSE CC BY 2.0 '+LICENSE,
                 '0 // TRACK3R chassis adapted from '+OMR,
                 '0 // AA brick, mount locks and new linkage. See AUDIT.md.']
    words = {int(k): v for k,v in
             (line.split(' ',1) for line in (HERE/'track-actions.txt').read_text(
                 encoding='utf8').splitlines() if line and line[0].isdigit())}
    sections = {
        1: 'Tracked base|Belteunderstell|Гусеничное шасси|Kettenfahrgestell',
        5: 'First track|Første belte|Первая гусеница|Erste Kette',
        10: 'Second track|Andre belte|Вторая гусеница|Zweite Kette',
        15: 'Front motor|Motor foran|Передний мотор|Frontmotor',
        22: 'Rear sensor|Sensor bak|Задний датчик|Hinterer Sensor',
    }
    parts = BASE.read_text().split('\n0 STEP\n')
    if len(parts) != 23:
        raise ValueError('Unexpected TRACK3R grouping')
    for n, body in enumerate(parts[:last], 1):
        if n in sections:
            book.chapter(sections[n])
        first = next((a for a,b in ((5,8),(10,13),(16,19),(22,22)) if a<=n<=b), 1)
        stage(book, words[n], pose('track3r', n), first)
        book.rows.extend(line.replace('95646c01.dat', '95646.dat')
                         for line in body.splitlines() if line.startswith('1 '))
    return book


def mount(b):
    b.chapter('Motor face|Motorfront|Передняя опора|Motorfront')
    stage(b, 'Press a black 2L beam over each pair of exposed pins on the red motor mounts.|'
          'Trykk en svart 2L-bjelke på hvert par frie pinner på de røde motorfestene.|'
          'Соедините каждую пару выступающих штифтов на красных креплениях мотора чёрной балкой 2L.|'
          'Stecke auf jedes freie Stiftpaar der roten Motorhalterungen einen schwarzen 2L-Balken.',
          [-.85,-1.1,.45], 16)
    for s in (-1,1):
        b.part(74695, K, (-10.8,-6.4,3*s), -Z, Y)
    stage(b, 'Put two black pins beside the motor socket. Fit a 9L bar across them. Keep its middle hole clear for the shaft.|'
          'Sett to svarte pinner ved siden av motoruttaket. Fest en 9L-bjelke på tvers. Hold midthullet fritt for akslingen.|'
          'Вставьте два чёрных штифта по бокам от выхода мотора. Установите поперечную балку 9L. Оставьте среднее отверстие для оси.|'
          'Stecke zwei schwarze Stifte neben den Abtrieb. Setze einen 9L-Balken quer darüber. Lasse das mittlere Loch für die Achse frei.',
          [-1,-.45,.3], 16)
    for s in (-1,1):
        b.pin(BAR+.5*X+s*Z, -X)
    b.beam(9, BAR, Z)


def save(b):
    """Write the flat model, reader captions and standalone manuals."""
    from tracked_manual import guide, pictures, base_details
    b.details.update(base_details(23 if b.robot=="gripp3r" else 21))
    out = b.folder
    (out/'model.ldr').write_text('\n'.join(b.rows)+'\n', encoding='utf8',newline='\n')
    groups = stages(out/'model.ldr')
    all_parts = quantities([r for _, rows in groups for r in rows])
    print(b.robot, len(groups), 'steps,', all_parts.total(), 'physical pieces')
    yaml = ['# English, Norwegian Bokmål, Russian and German.', b.robot+':']
    n = 0
    for title, actions in b.chapters:
        yaml.extend(['  - title: '+json.dumps(title,ensure_ascii=False),'    steps:'])
        for texts in actions:
            n += 1
            yaml.extend([f'      - plate: {b.robot}-{n:02}', '        text: '+json.dumps(texts,ensure_ascii=False)])
    if n != len(groups):
        raise ValueError(('missing captions', n, len(groups)))
    (out/'assemblies.yml').write_text('\n'.join(yaml)+'\n',encoding='utf8',newline='\n')
    guide(b, groups, all_parts)
    if '--render' in sys.argv:
        pictures(b, groups)
