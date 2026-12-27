"""Write lengths.json: how long the longer beams and axles in our parts boxes are.

    python studio/guides/lengths.py LDRAW.zip

Run it after a new part picture is added. The lengths come from the LDraw part
descriptions: straight beams from 5 holes, axles from 4 studs, as in LEGO's parts
overview. A part without a length is listed as null, so the build notices a part
that nobody has looked up.
"""
import json
import re
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).parent


def length(description):
    """The number LEGO prints beside a longer straight beam or axle, otherwise None."""
    if found := re.match(r'Technic (Beam|Axle) +([\d.]+)(?: +x +0?\.5)?(?= +[^\s\dx]|$)', description):
        size = float(found[2])
        if size >= (5 if found[1] == 'Beam' else 4):
            return f'{size:g}'.replace('.5', '½')


def main():
    boxes = [json.loads((HERE/'cad'/name).read_text()) for name in ('step-parts.json', 'trays.json')]
    trays = ' '.join(re.findall(r'"([^"]*:\d[^"]*)"', re.sub(r'": ', '"\n', json.dumps(boxes))))
    parts = {re.sub('[gwrd]$', '', part.split(':')[0].split('_')[0]) for part in trays.split()}
    parts |= {path.stem.split('-')[0] for path in (HERE/'own/parts').glob('*.webp')}
    with zipfile.ZipFile(sys.argv[1]) as library:
        names = {name.lower(): name for name in library.namelist()}
        rows = {}
        for part in sorted(parts):
            name = names.get(f'ldraw/parts/{part}.dat')
            rows[part] = length(library.read(name).decode('utf8', 'replace').split('\n')[0][2:].strip()) if name else None
    (HERE/'lengths.json').write_text('{\n' + ',\n'.join(f'{json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}' for k, v in rows.items()) + '\n}\n', 'utf8')
    for part, value in rows.items():
        if value:
            print(part, value)


if __name__ == '__main__':
    main()
