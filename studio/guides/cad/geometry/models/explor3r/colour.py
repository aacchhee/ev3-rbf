"""Illustrate and verify the p. 76 alternative after assemble.py and classroom.py."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root.parent))
from classroom import INTRO, LANG, count, prepare, stages, write

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('library', nargs='?', type=Path)
parser.add_argument('--check', action='store_true')
args = parser.parse_args()
url = 'https://robotsquare.com/2015/10/06/explor3r-building-instructions/'
source = 'https://robotsquare.com/wp-content/uploads/2015/10/LEGOMINDSTORMSEV3DiscoveryBook-p76.jpg'
stem = 'classroom-explor3r-colour-'
groups = [g for _, g in stages(root / 'colour.ldr')]
assert list(map(len, groups[-2:])) == [4, 2]
assert groups[:-2] == [g for _, g in stages(root / 'model.ldr')][:13]
all_parts = sum(groups, [])
assert len(all_parts) == 79

jobs = [
    ['colour-hub.png', [1, .52, -.6], groups[-2], 0, 600],
    ['colour-pins.png', [-.85, .4, -1], sum(groups[-2:], []), 4, 600],
    ['colour-reference.png', [.8, -.56, 1], all_parts, 0, 1100],
    ['colour-rear-reference.png', [-.8, -.56, -1], all_parts, 0, 1100],
    ['colour-underside-reference.png', [.8, 1.5, 1], all_parts, 0, 1100],
]
if args.library:
    prepare.BUILD = args.library.resolve()
    prepare.geometry(sorted({p[0] for p in all_parts}), prefix=stem)
    subprocess.run(['node', str(root.parent / 'classroom.cjs'), str(prepare.BUILD / (stem + 'cad.json'))],
                   input=json.dumps(dict(jobs=jobs, author='Laurens Valk', url=url,
                                         title='EXPLOR3R, p. 76', folder='explor3r')),
                   text=True, check=True)
for name, *_ in jobs:
    png = (root / name).read_bytes()
    assert png.startswith(b'\x89PNG\r\n\x1a\n')
    assert b'Source\0' + url.encode() in png and b'Laurens Valk' in png and b'LDraw.org' in png

extra = [
    [
        "Start after step 13 with the bumper removed and IR still on 4. Centre the colour sensor on a grey 5L axle through the cross hole. The lens points down. Slide a grey #1 connector onto each side through the round hole. Both sockets point down. Check the axle projects equally at both ends.",
        "Begynn etter trinn 13 uten støtfanger og med IR fortsatt på 4. Sentrer fargesensoren på en grå 5L-aksel gjennom krysshullet. Linsen peker ned. Skyv en grå kobling nr. 1 på hver side gjennom det runde hullet. Begge hylser peker ned. Sjekk at akselen stikker like langt ut på hver side.",
        "Начните после шага 13 без бампера, ИК-датчик остаётся на 4. Установите датчик цвета по центру серой оси 5L через крестовое отверстие линзой вниз. С каждой стороны наденьте серый соединитель № 1 круглым отверстием. Обе муфты направлены вниз. Проверьте, что концы оси выступают одинаково.",
        "Beginne nach Schritt 13 ohne Stoßfänger. IR bleibt an 4. Zentriere den Farbsensor mit seinem Kreuzloch auf einer grauen 5L-Achse, Linse nach unten. Schiebe je einen grauen Verbinder Nr. 1 mit dem Rundloch auf jede Seite. Beide Hülsen zeigen nach unten. Prüfe, ob die Achse beidseitig gleich weit herausragt.",
    ],
    [
        "Push the blue cross ends up into both grey sockets. The round ends point down in parallel. The sensor body goes ahead of the axle.",
        "Trykk de blå kryssendene opp i begge grå hylser. De runde endene peker parallelt ned. Sensorhuset skal foran akselen.",
        "Вставьте синие штифты крестовыми концами вверх в серые муфты. Круглые концы параллельны и смотрят вниз. Корпус датчика перед осью.",
        "Drücke die blauen Kreuzenden nach oben in beide grauen Hülsen. Die runden Enden zeigen parallel nach unten. Das Sensorgehäuse sitzt vor der Achse.",
    ],
    [
        "Press the pins into the two vertical frame holes nearest the centre of the front edge. Connect a short lead to input 3. Keep the lens above the surface. Compare light and dark samples in Port View before running.",
        "Trykk pinnene ned i de to loddrette rammehullene nærmest midten av forkanten. Koble en kort kabel til inngang 3. Hold linsen over underlaget. Sammenlign lyse og mørke prøver i Port View før kjøring.",
        "Вставьте штифты в два вертикальных отверстия у середины переднего края рамы. Подключите короткий кабель ко входу 3. Между линзой и поверхностью нужен зазор. Перед запуском сравните светлый и тёмный образцы в Port View.",
        "Drücke die Stifte in die beiden senkrechten Löcher direkt neben der Mitte der Rahmenvorderkante. Schließe das kurze Kabel an Eingang 3 an. Die Linse muss frei über der Fläche liegen. Vergleiche vor der Fahrt helle und dunkle Proben in Port View.",
    ],
]
base = json.loads((root / 'stages.json').read_text(encoding='utf8'))[:13]
captions = [[note[k] for k in LANG] for note in base]
captions[-1] = [line.removesuffix(' [p. 76](COLOUR.md)') for line in captions[-1]]
captions.extend(extra)
sources = [note['source'] for note in base] + [f'[p. 76]({source})'] * 3
pictures = [f'steps/explor3r-reference-{i:02}.png' for i in range(1, 14)] + [j[0] for j in jobs[:3]]
titles = ['EXPLOR3R · Colour', 'EXPLOR3R · Farge', 'EXPLOR3R · Цвет', 'EXPLOR3R · Farbe']
yaml = ['explor3r-colour:', '  - title: ' + json.dumps(titles, ensure_ascii=False), '    steps:']
lines = ['# EXPLOR3R · 3',
         f'Laurens Valk · [Original]({url}) · [LDraw × 79](colour.ldr) · [Notes](AUDIT.md)',
         *[f'**{k.upper()}** · {t}' for k,t in zip(LANG, INTRO)],
         '![EXPLOR3R · 3 + 4](colour-reference.png)',
         '[↶ 180°](colour-rear-reference.png) · [↑](colour-underside-reference.png)']
for i, (src, pic, texts) in enumerate(zip(sources, pictures, captions, strict=True), 1):
    assert len(texts) == 4 and all(line.strip() for line in texts)
    assert (root / pic).is_file()
    parts = ' · '.join(f'{n} × `{pid}` ({col})' for (pid,col),n in count(groups[i-1]).items()) if i <= 15 else '1 × 25 cm'
    lines += [f'## {i} / 16', src, *[f'**{k.upper()}** · {t}' for k,t in zip(LANG, texts)],
              parts, f'![EXPLOR3R · {i}]({pic})']
    extra_view = pic.replace('.png', '-detail.png')
    if (root / extra_view).is_file():
        lines.append(f'![EXPLOR3R · {i} +]({extra_view})')
    yaml.extend(['      - plate: ' + Path(pic).stem, '        text: ' + json.dumps(texts, ensure_ascii=False)])
write(root / 'COLOUR.md', '\n\n'.join(lines), args.check)
write(root / 'colour.yml', '\n'.join(yaml), args.check)
print('explor3r/colour', len(all_parts), 'references,', len(captions), 'steps including wiring')
