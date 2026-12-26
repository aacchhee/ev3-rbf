"""Recheck the corner bores, frame, unpowered gear planes and repeat counts."""
from collections import Counter
from pathlib import Path
import sys
import numpy as np

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parents[1]))
from connections import Library, model, placed

lib = Library(sys.argv[1])
rows = model(lib, here / 'model.ldr')
assert len(rows) == 185 and rows[-1][0] == 19
counts = Counter(pid for _, pid, _ in rows)
for pid, qty in [('95658', 4), ('40490', 12), ('3647', 8), ('3649', 4),
                 ('32271', 8), ('64179', 4), ('55615', 4), ('41239', 4)]:
    assert counts[pid+'.dat'] == qty

def seats(pid, point, axis):
    for _, part, transform in rows:
        if part == pid + '.dat':
            for bore in lib.holes(part):
                a, b = placed(np.asarray(bore), transform)
                if np.linalg.norm(np.cross(b-a, axis)) < .001 and np.linalg.norm((a+b)/2-point) < .1:
                    return True
    return False

for s in (-1, 1):
    for t in (-1, 1):
        assert seats('55615', [s*100, 20, t*140], [1,0,0])
        assert seats('32278', [s*120, 20, t*120], [1,0,0])
        for x in (60, 100):
            assert seats('41239', [s*x, 20, t*180], [0,0,1])
        assert seats('64178', [s*20, -80, t*40], [0,1,0])
        assert seats('48989', [s*20, -60, t*40], [0,1,0])
        assert seats('64179', [s*60, -60, t*40], [0,1,0])
        assert seats('64178', [s*60, -80, t*40], [0,1,0])
    for z in (60, 100):
        assert seats('64179', [s*40, -60, z], [0,1,0])

for i in (65, 95, 125, 155):
    _, beam, mount = rows[i-1]
    assert beam == '40490.dat'
    axis = mount[:3, 1]
    face = lib.triangles(beam).reshape(-1,3)[:,1]
    assert np.isclose(max(abs(face)), 10)
    for j in (i+2, i+3):
        _, gear, pose = rows[j-1]
        assert gear == '3647.dat'
        assert np.isclose(abs(axis @ pose[:3,2]), 1)
        distance = abs((pose[:3,3] - mount[:3,3]) @ axis)
        depth = max(abs(lib.triangles(gear).reshape(-1,3)[:,2]))
        assert np.isclose(distance, 20) and np.isclose(depth, 10)
        assert distance - depth - max(abs(face)) >= -1e-6
        print(f'#{i}/#{j}: beam and gear faces meet at 10 LDU')
print('Four arm stacks and centre frame checked. No powered or flight test.')
