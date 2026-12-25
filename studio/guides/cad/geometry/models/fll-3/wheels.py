"""Rebuild the 45544 wheel option from the pinned LDraw ZIP in the supplied folder."""
import json
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root.parent))
from classroom import prepare, stages

groups = [g for _, g in stages(root / 'wheels.ldr')]
parts = sum(groups, [])
prepare.BUILD = Path(sys.argv[1]).resolve()
stem = 'classroom-fll-3-wheels-'
prepare.geometry(sorted({p[0] for p in parts}), prefix=stem)
jobs = [
    ['wheels-step-06.png', [.96, -.45, .72], sum(groups[:6], []), len(sum(groups[:5], [])), 860],
    ['wheels-reference.png', [-.93, -.78, 1], parts, 0, 1100],
    ['wheels-rear-reference.png', [.67, -.56, -1], parts, 0, 1100],
    ['wheels-underside-reference.png', [.5, 1.35, -1], parts, 0, 1100]
]
url = 'https://www.fllcasts.com/materials/3-easybot-build-with-lego-mindstorms-ev3'
subprocess.run(['node', str(root.parent / 'classroom.cjs'), str(prepare.BUILD / (stem + 'cad.json'))],
               input=json.dumps(dict(jobs=jobs, author='FLLCasts', url=url,
                                     title='EasyBot, proposed 45544 wheel option', folder='fll-3')),
               text=True, check=True)
