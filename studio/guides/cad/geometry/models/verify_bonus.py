"""Offline consistency checks for the ten EV3 Home reconstruction chapters."""
from collections import defaultdict
import json
from pathlib import Path
import re
import runpy
from tempfile import TemporaryDirectory

from bonus import HERE, PAGES, generate
from kit_31313 import CALLOUTS, STOCK, inventory
from render import stages

# Sample the nominal occupied stud centres of common fasteners. For ball ends
# sample only the shank. End stops and assembly tolerances are not modelled.
LENGTH = {
    '32556': 3, '32556a': 3, '2780': 2, '43093': 2, '6558': 3,
    '32054': 3, '3673': 2, '6628': 1, '2736': 1, '4519': 3,
    '32073': 5, '3706': 6, '32062': 2, '60485': 9, '55013': 8,
    '99008': 4, '87083': 4, '32209': 5, '44294': 7,
}


def inspect_fasteners(groups):
    holders = defaultdict(list)
    for step, (_, refs) in enumerate(groups, 1):
        for pid, _, position, rotation in refs:
            if pid not in LENGTH:
                continue
            axis = rotation[::3]
            count = LENGTH[pid]
            for i in range(count):
                offset = 10 if pid in ('2736', '6628') else 20*i - 10*(count-1)
                centre = tuple(round((p + offset*d)/20, 3) for p, d in zip(position, axis))
                holders[centre].append((pid, i, axis, step))
    sockets = 0
    for centre, uses in holders.items():
        if len(uses) == 1:
            continue
        # The 32054 bush is hollow at local -X. Only a coaxial axle tip
        # can seat there. The axle end of 43093 is at +X (WACK3M p. 6).
        if len(uses) == 2:
            (a, i, u, _), (b, j, v, _) = sorted(uses)
            if a == '32054' and i == 0 and b in ('4519', '32073', '44294', '43093'):
                dot = sum(x*y for x, y in zip(u, v))
                if ((j == LENGTH[b]-1 and dot > .99999)
                        or (b != '43093' and j == 0 and dot < -.99999)):
                    sockets += 1
                    continue
        raise ValueError(('review shared fastener centre', centre, uses))
    return sockets


def inspect_bobb3e(groups):
    """Check the two lift bearings against the actual LDraw step placements."""
    def seat(step, part, xyz, axis='x', offset=0):
        # All pivot holes run across the truck (world X). A beam's holes
        # are spaced along its local Z, with local Y normal to the beam.
        for pid, _, centre, rot in groups[step-1][1]:
            if pid != part or abs(rot['xyz'.index(axis)]) < .99999:
                continue
            point = tuple(a + offset*b for a, b in zip(centre, rot[2::3]))
            if all(abs(a-b) < .01 for a, b in zip(point, xyz)):
                return rot
        raise ValueError(('BOBB3E lift seat', step, part, xyz))

    # Coordinates in LDraw units for the raised pose on page 72.
    # Pages 41–43. The gear and sleeve sit between the frame cheeks.
    y, z = -220, -220
    frame = seat(19, '64178', (0, y, z))
    seat(19, '44294', (0, y, z))
    seat(19, '75535', (-10, y, z))
    seat(19, '32498', (20, y, z), 'z')
    # The front joint lies ten pitches from the axle along the bed's local Z.
    _, drop, run = frame[2::3]
    front_y, front_z = y + 200*drop, z + 200*run
    for side, tower, arms in ((-1, 13, 27), (1, 15, 24)):
        # Pages 22–24 and 28–30. The top hole must stay free for page 60.
        upright = seat(tower, '32316', (100*side, y+40, z), 'y')
        if abs(upright[5]) < .99999:  # local Z along world Y
            raise ValueError(('BOBB3E bearing must stand vertically', tower))
        for dy in (20, 60):
            seat(tower, '6558', (80*side, y+dy, z))
        seat(tower, '3673', (110*side, y+40, z))
        seat(19, '59443', (70*side, y, z), 'z')
        seat(22, '4519', (100*side, y, z))
        # The long pin goes through the inner T, red rail and outer T.
        seat(2, '60484', (40*side, front_y, front_z), 'y')
        seat(20, '32525', (60*side, front_y, front_z), 'y', 60)
        seat(22, '6558', (60*side, front_y, front_z))
        seat(22, '60484', (80*side, front_y, front_z), 'y')
        # Pages 64–72. Both links start on the outer face of each upright.
        seat(arms, '32271', (120*side, y, z), 'y')
        seat(arms, '32271', (120*side, y, -100), 'y', 120)
        seat(arms, '32316', (120*side, y+40, z), 'y', -40)
        # The 13L rails start three pitches forward of the pivots. The
        # last two holes of the lower 5L and four of the upper lever overlap.
        for h, second in ((y, -100), (y+40, -140)):
            for pin_z in (-160, second):
                seat(arms, '2780', (110*side, h, pin_z))
            seat(arms, '41239', (100*side, h, -160), 'y', -120)
            seat(arms, '41239', (100*side, h, 80), 'y', 120)
            seat(25, '32556', (80*side, h, 80))


def chapter(robot, last_page):
    folder = HERE / robot
    with TemporaryDirectory(prefix=robot+'-check-') as tmp:
        generate(robot, Path(tmp), None, True)
    groups = stages(folder / 'model.ldr')
    steps = runpy.run_path(str(folder / 'assemble.py'))['STEPS']
    first = 3 if robot == 'rac3r' else 2  # RAC3 TRUCK page 2 is an inventory.
    covered = [p for a, b, *_ in steps for p in range(a, b+1)]
    if covered != list(range(first, last_page+1)):
        raise ValueError((robot, 'check source page order'))
    text = (folder / 'assemblies.yml').read_text(encoding='utf8')
    labels = [json.loads(t) for t in re.findall(r'^        text: (.+)$', text, re.M)]
    if labels != [list(step[2]) for step in steps]:
        raise ValueError((robot, 'chapter captions'))
    md = (folder / 'BUILD.md').read_text(encoding='utf8')
    pictures = {path.relative_to(folder).as_posix() for path in folder.rglob('*.png')}
    links = set(re.findall(r'\]\(([^)]+\.png)\)', md))
    if not pictures or links != pictures:
        raise ValueError((robot, 'illustrations', pictures ^ links))
    for page in folder.glob('*.md'):
        for url in re.findall(r'\]\((?!https?://)([^)]+)\)', page.read_text(encoding='utf8')):
            if not (folder / url.split('#')[0]).exists():
                raise ValueError((page, 'broken file link', url))
    if robot == 'bobb3e':
        inspect_bobb3e(groups)
    checks = inventory(robot, groups, steps)
    try:
        sockets = inspect_fasteners(groups)
    except ValueError as issue:
        raise ValueError(robot, issue) from issue
    print(f'  {len(pictures)} illustrations, {sockets} shared axle/bush centres, '
          f'{checks} booklet part counts')
    return len(groups), len(pictures), sum(len(refs) for _, refs in groups)


if __name__ == '__main__':
    if not CALLOUTS.keys() <= PAGES.keys():
        raise ValueError(('unknown booklet', CALLOUTS.keys() - PAGES.keys()))
    totals = [chapter(robot, end) for robot, end in PAGES.items()]
    steps, views, parts = map(sum, zip(*totals))
    print(f'{len(totals)} models, {steps} steps, {views} drawings, {parts} references')
    print(f'{len(STOCK)} stock limits per model, {sum(map(len, CALLOUTS.values()))} '
          f'part counts by stage across {len(CALLOUTS)} booklets')
