"""Illustrate the p. 76 alternative after assemble.py. Takes the build directory."""
import json
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root.parent))
from classroom import prepare, stages

prepare.BUILD = Path(sys.argv[1]).resolve()
stem = 'classroom-explor3r-colour-'
groups = [g for _, g in stages(root / 'colour.ldr')]
assert list(map(len, groups[-2:])) == [4, 2]
all_parts = sum(groups, [])
assert len(all_parts) == 79
prepare.geometry(sorted({p[0] for p in all_parts}), prefix=stem)
url = 'https://robotsquare.com/2015/10/06/explor3r-building-instructions/'
jobs = [
    ['colour-hub.png', [1, .52, -.6], groups[-2], 0, 600],
    ['colour-pins.png', [-.85, .4, -1], sum(groups[-2:], []), 4, 600],
    ['colour-reference.png', [.8, -.56, 1], all_parts, 0, 1100],
]
subprocess.run(['node', str(root.parent / 'classroom.cjs'), str(prepare.BUILD / (stem + 'cad.json'))],
               input=json.dumps(dict(jobs=jobs, author='Laurens Valk', url=url,
                                     title='EXPLOR3R, p. 76', folder='explor3r')),
               text=True, check=True)
