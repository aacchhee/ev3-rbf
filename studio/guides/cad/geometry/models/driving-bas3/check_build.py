"""Check the generated models, independent of the rendering software."""
from collections import Counter
from pathlib import Path
import json

here = Path(__file__).resolve().parent
groups = (here / 'model.ldr').read_text(encoding='utf8').split('\n0 STEP\n')
notes = json.loads((here / 'steps.json').read_text(encoding='utf8'))
parts = []
for n, (group, note) in enumerate(zip(groups, notes, strict=True), 1):
    assert f"0 // Page {note['page']}." in group
    assert len(note["text"]) == 4 and all(t.strip() for t in note["text"])
    assert 1 <= note.get('first', 1) <= n
    additions = [line.split() for line in group.splitlines() if line.startswith('1 ')]
    assert additions, n
    for fields in additions:
        parts.append((fields[-1][:-4], tuple(map(float, fields[2:5])), tuple(map(float, fields[5:14]))))

assert (len(groups), len(parts)) == (37, 128)
counts = Counter(pid for pid, _, _ in parts)
# LEGO 31313 booklet 6124045 p.47. Count shared stock across all subassemblies.
for pid, used, available in (
        ('32073', 5, 9), ('4519', 3, 22), ('6538b', 3, 3), ('55013', 2, 6),
        ('87083', 2, 4), ('43093', 14, 28), ('2780', 26, 95), ('6558', 6, 38),
        ('32054', 6, 10), ('32009', 4, 12), ('32526', 4, 6), ('40490', 1, 8),
        ('64179', 1, 2), ('64178', 1, 2), ('95658', 2, 2), ('99455', 1, 1)):
    assert counts[pid] == used <= available, pid

def transverse(y, z, lengths):
    spans = []
    for pid, (x, py, pz), rot in parts:
        if pid in lengths and (py, pz) == (y, z):
            assert abs(rot[0]) == 1
            spans.append((x - lengths[pid]*10, x + lengths[pid]*10))
    return sorted(spans)

assert transverse(-60, -80, {'32073': 5, '4519': 3}) == [(-130, -30), (-30, 30), (30, 130)]
assert transverse(-80, 160, {'32073': 5, '3706': 6}) == [(-110, 10), (10, 110)]
assert sorted(pos for pid, pos, rot in parts if pid == '6538b' and abs(rot[2]) == 1) == [
    (-30, -60, -80), (10, -80, 160), (30, -60, -80)]
print('Driving Bas3: 37 stages, 128 placements, three sleeve joints and selected Home counts checked')
