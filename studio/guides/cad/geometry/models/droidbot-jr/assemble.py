"""Convert the published DroidJR.lxf, preserving all LXF part references."""
from math import cos, sin
from pathlib import Path
import sys
from xml.etree import ElementTree as ET
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
import prepare

prepare.BUILD = Path(sys.argv[1]).resolve()
prepare.PINS['DroidJR.lxf'] = 'F6E3802EF2E7A2C3B3532A980F3A7B43D779FCC090669565459CE66E3BE69F3F'
mapping = ET.parse(prepare.source('ldraw.xml'))
aliases = {b.get('lego'): b.get('ldraw').removesuffix('.dat') for b in mapping.iter('Brick')}
colours = {m.get('lego'): int(m.get('ldraw')) for m in mapping.iter('Material')}
transforms = {t.get('ldraw').removesuffix('.dat'): [
    float(t.get(k)) for k in 'tx ty tz ax ay az angle'.split()
] for t in mapping.iter('Transformation')}
axes = [1,0,0, 0,-1,0, 0,0,-1]


def mul(a, b):
    return [sum(a[i*3+k]*b[j+3*k] for k in range(3)) for i in range(3) for j in range(3)]


def rot(a, v):
    return [sum(a[i*3+k]*v[k] for k in range(3)) for i in range(3)]


def place(part):
    ref = int(part.get('refID'))
    design = part.get('designID')
    material = part.get('materials').split(',')[0]
    frame = list(map(float, part.find('Bone').get('transformation').split(',')))
    mapped = aliases.get(design, design)
    tx, ty, tz, x, y, z, angle = transforms[mapped]
    c, s = cos(-angle), sin(-angle)
    t = 1-c
    matrix = mul([frame[i%3*3+i//3] for i in range(9)], [
        c+x*x*t, x*y*t-z*s, x*z*t+y*s,
        x*y*t+z*s, c+y*y*t, y*z*t-x*s,
        x*z*t-y*s, y*z*t+x*s, c+z*z*t])
    offset = rot(matrix, [tx,ty,tz])
    pos = rot(axes, [25*(a-b) for a,b in zip(frame[9:], offset)])
    matrix = mul(axes, mul(matrix, axes))
    if design == '54725':
        # LDD's shared NXT/EV3 hub needs the matching EV3 mesh and its own axes.
        mapped = '99617c01'
        matrix = mul(matrix, [-1,0,0, 0,-1,0, 0,0,1])
    white = {'95646','95650','95652','99380','74042','74043','74665','95654'}
    return ref, (mapped, 15 if design in white else colours[material], pos, matrix)


with ZipFile(prepare.source('DroidJR.lxf')) as archive:
    model = ET.fromstring(archive.read('IMAGE100.LXFML'))
    pieces = dict(place(part) for part in model.iter('Part'))
assert len(pieces) == 150

# The LXF has no assembly steps. Regroup by the PDF, using the LXF refIDs.
groups = [
    [0, 1, 24, 25, 26, 27, 41, 99, 106],  # through page 7
    [50, 77, 78, 79, 80, 101, 102, 103, 43, 51, 70, 94, 45, 73, 42, 69, 46, 72],  # through page 13
    [44, 47, 48, 49, 71, 74, 75, 76, 95, 96, 97, 98, 104, 105, 107, 108],  # through page 16
    [113, 114, 117, 6, 23, 16, 17],  # through page 21
    [14, 15, 18, 19, 20, 21, 22, 115, 116, 118, 13],  # through page 28
    [28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40],  # through page 36
    [81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93],  # through page 42
    [12, 140, 52, 68, 9, 136, 143, 144, 145, 146, 147, 148, 149, 54, 58, 65, 66],  # through page 47
    [55, 56, 57, 59, 60, 61, 62, 63, 64, 100],  # through page 52
    [53, 67],  # through page 56
    [7, 8, 10, 11, 141, 142],  # through page 58
    [2, 3, 4, 5, 109, 110, 111, 112],  # through page 62
    [119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 137, 138, 139],  # digital file only
]
assert sorted(ref for group in groups for ref in group) == sorted(pieces)
assert len(groups[-1]) == 20 and pieces[127][0] == '95654'
lines = [
    '0 DroidBot Jr - digital variant with optional IR sensor',
    '0 Name: model.ldr',
    '0 Author: Brick Studio, after Sanjay Seshan and Arvind Seshan',
    '0 PDF instructions by Anderson Harayashiki Moreira',
    '0 Original design (c) 2020 EV3Lessons.com. Adaptation CC BY-NC-SA 4.0.',
    '0 https://creativecommons.org/licenses/by-nc-sa/4.0/',
    '0 https://ev3lessons.com/RobotDesigns/instructions/DroidJR.lxf',
    '0 https://ev3lessons.com/RobotDesigns/instructions/DroidJR.pdf',
]
for n, refs in enumerate(groups, 1):
    if n > 1:
        lines.append('0 STEP')
    lines.append('0 // LXF part IDs in order: ' + ' '.join(map(str, refs)))
    for ref in refs:
        pid, colour, pos, matrix = pieces[ref]
        values = ' '.join(f'{v:.7f}'.rstrip('0').rstrip('.') if abs(v) > 1e-6 else '0'
                          for v in (*pos, *matrix))
        lines.append(f'1 {colour} {values} {pid}.dat')
(HERE / 'model.ldr').write_text('\n'.join(lines)+'\n', encoding='utf8', newline='\n')
