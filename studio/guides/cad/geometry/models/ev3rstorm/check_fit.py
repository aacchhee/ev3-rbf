"""Check the EV3RSTORM variant as assembled and at sampled operating poses."""
from argparse import ArgumentParser
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from assemble import BAR, ROOT, SHOULDER, WRIST, build
from check_lego import check_samples, check_sleeves
from home_steps import X, Y, Z
from tracked_fit import Pose, check_base, parallel, same
from tracked_variant import MOTOR, quantities

sys.path.insert(0, str(ROOT.parents[1]))
from connections import Library, issues, model


def attachment(pose, wrist, shoulders):
    bar, _, bore, _ = pose.part(190, 40490)
    same(bar, BAR)
    parallel(bore, X)
    frame, _, front, _ = pose.part(197, 32524)
    same(frame, SHOULDER)
    parallel(front, X)
    for i, side in enumerate((-1, 1)):
        leg, _, forward, _ = pose.part(191+i, 60484)
        joined = SHOULDER+X+3*side*Z
        same(leg, joined)
        parallel(forward, X)
        for j, offset in enumerate((3*side-1, 3*side+1)):
            pin = 193+2*i+j
            pose.seat(pin, 2780, 2, BAR+offset*Z, X)
            pose.seat(pin, 2780, 2, BAR-X+offset*Z, X)
        joint = SHOULDER+3*side*Z
        for depth in (-1, 0, 1):
            pose.seat(198+i, 6558, 3, joint+depth*X, X)
        arm, _, socket, direction = pose.part(200+i, 32316)
        parallel(socket, X)
        same(arm-2*direction, joint-X)
        pose.seat(202+i, 2780, 2, SHOULDER+side*Z, X)
        pose.seat(202+i, 2780, 2, SHOULDER-X+side*Z, X)
    ir, keyed_hole, vertical, lens_back = pose.part(206, 95654)
    same(ir, SHOULDER-X-Y)
    same(keyed_hole, -Z)
    same(vertical, Y)
    # The 95654 eyes face local -Z and the jack faces local +Z.
    same(lens_back, X)
    head_axle, head_axis, key, _ = pose.part(207, 32073)
    same(head_axle, ir)
    parallel(head_axis, keyed_hole)
    same(key, vertical)
    pose.seat(207, 32073, 5, ir, Z)
    for i, side in enumerate((-1, 1)):
        bracket, keyed, upright, pin_hole = pose.part(204+i, 6536)
        nearby = ir+side*Z
        same(bracket, nearby)
        parallel(keyed, Z)
        pose.seat(202+i, 2780, 2, bracket+upright, pin_hole)
        pose.seat(207, 32073, 5, nearby, keyed)
        pose.bush(208+i, ir+side*2*Z, Z, half=False)
    shaft, axis, key, _ = pose.part(210, 99008)
    crank, bore, hand, side = pose.part(211, 32184)
    ball, pin_axis, _, _ = pose.part(212, 6628)
    same(crank-hand, WRIST)
    same(axis, -X)
    same(bore, X)
    same(key, hand)
    same(shaft, BAR-.5*X)
    same(ball, crank+.5*side)
    same(pin_axis, -side)
    if wrist == 0:
        same(key, Y)
    # The long keyed end fills the round guide and the blind socket. The short
    # keyed end fills the 20 LDU wide crank.
    same(shaft+2*X, MOTOR+X)
    same(shaft-2*X, WRIST-.5*X)
    if any(abs(angle)>20 for angle in (wrist,*shoulders)):
        raise ValueError('Operating angle out of range')


def check(library):
    path = ROOT/'model.ldr'
    neutral = build()
    if path.read_text(encoding='utf-8').splitlines() != neutral.rows:
        raise ValueError('Regenerate model.ldr')
    p = Pose(path)
    check_base(p, 21)
    if len(p.groups)!=28 or len(p.rows)!=212 or quantities(p.rows).total()!=142:
        raise ValueError('Unexpected inventory or stage total')
    faults = list(issues(library, model(library, path)))
    if faults:
        raise ValueError(('neutral pose', faults))

    poses = [(0, (0, 0))]
    poses.extend((angle, (0, 0)) for angle in range(-20, 21, 5) if angle)
    poses.extend((w, (l, r)) for w in (-20, 0, 20) for l in (-20, 20) for r in (-20, 20))
    with TemporaryDirectory() as temp:
        sweep = Path(temp)/'model.ldr'
        for wrist, shoulders in poses:
            sweep.write_text('\n'.join(build(wrist, shoulders).rows)+'\n', encoding='utf8')
            p = Pose(sweep)
            attachment(p, wrist, shoulders)
            check_sleeves(p.rows)
            # At a nonzero wrist angle the motor rotor turns with the key.
            # Its stock LDraw mesh is a single shape with the rotor at neutral.
            # Omit only that fixed mesh from moving interference checks.
            checked = p.rows if wrist == 0 else p.rows[:148]+p.rows[149:]
            samples, contacts, collisions = check_samples(checked)
            if contacts or collisions:
                raise ValueError((wrist, shoulders, contacts, collisions))
            if shoulders != (0, 0) or wrist in (-20, 20):
                rows = model(library,sweep)
                if wrist:
                    rows = rows[:148]+rows[149:]
                problems = list(issues(library,rows))
                if problems:
                    raise ValueError((wrist,shoulders,problems))
    print(f'28 stages, 212 placements, 142 pieces, 0 neutral faults. {len(poses)} operating poses passed.')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--library', type=Path, required=True)
    check(Library(parser.parse_args().library))
