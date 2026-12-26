"""Temporary rigid poses and joint close-ups. All keys are HSS placement numbers."""
from math import cos, sin, radians

SIDES = {786, *range(812, 818), *range(820, 849), *range(852, 862),
         *range(901, 909), 975, 976, 998, 999, *range(1013, 1017)}
SLIDES = set(range(1017, 1114))
SHAFTS = {870, 962}


def move(row, dx=0, dy=0, dz=0):
    part, colour, (x, y, z), orientation = row
    return [part, colour, [x+dx, y+dy, z+dz], orientation]


def swing(row):
    # The origin of L beam 819 lies on pin 910. Rotate about that transverse hole.
    part, colour, xyz, matrix = row
    x, y, z = matrix[:3], matrix[3:6], matrix[6:]
    c, s = cos(radians(-60)), sin(radians(-60))
    return [part, colour, xyz, x+[c*a-s*b for a,b in zip(y,z)]+[s*a+c*b for a,b in zip(y,z)]]


def outside(row, distance):
    return move(row, dx=(-distance if row[2][0] < -705 else distance))


def stage(i, row, step):
    if i in SHAFTS and 42 <= step <= 57:
        return move(row, dz=20)
    if i == 819 and 49 <= step <= 57:
        return swing(row)
    if step == 51 and i in SIDES:
        return outside(row, 140)
    if step == 60 and i >= 761:
        return move(row, dx=160)
    return row


def context(step, old, default, order):
    if step in (37, 38, 39):
        return []
    if step == 40:
        return [772, 1130, 1131] + order[36]
    if 41 <= step <= 46:
        return [761] + [i for group in order[40:step-1] for i in group]
    if step == 47:
        return order[37] + order[38]
    if 48 <= step <= 50:
        return [i for i in default if i not in SIDES]
    return default


def approaches(step, mapping, order, old, drawings, images):
    def plate(key, fixed, new, eye, change=lambda i, row: row, size=1220):
        name = f'steps/{step:02d}-{key}.png'
        indices = list(fixed) + list(new)
        assert len(set(indices)) == len(indices)
        assert set(indices) <= set(old + order[step-1])
        drawings.append([name, eye, [change(i, mapping[i]) for i in indices], len(fixed), size])
        images.append(name)

    if step == 40:
        plate('cross', [772,882,883,888,889], [890,891,899], [.59,-.39,-1],
              lambda i,r: move(r,dz=-52) if i==899 else r)
        plate('corner', [804], [911, 912, 913, 914, 938], [.56,-.41,-1],
              lambda i,r: move(r,dx=40) if i != 804 else r)
        plate('frame', [772,1130,1131,882,883,888,889,890,891,899],
              order[36]+[911,912,913,914,938], [1,-.35,-.58],
              lambda i,r: move(r,dz=-62) if i in order[36] or i in (911,912,913,914,938) else r)
    if step == 47:
        plate('eyes', [853,854], [860,999], [-.78,-.35,1],
              lambda i,r: move(r,dz=50) if i in (860,999) else r)
        plate('holes', [853,854,860,999], [858,861], [-.9,-.35,-1],
              lambda i,r: move(r,dz={858:-44,861:40}.get(i,0)))
    if step == 48:
        front = [772,1130,1131]+order[36]+order[39]
        drives = [761] + [i for group in order[40:46] for i in group] + [i for i in order[47] if i != 921]
        plate('wheels', [870,880,892,893], [*range(767,772),*range(871,876)], [-1,-.32,-.31],
              lambda i,r: stage(i,r,48))
        plate('dock', front, drives, [.95,-.41,-.42],
              lambda i,r: move(stage(i,r,48),dz=100) if i in drives else r, 1400)
        plate('depth', [811,893,896,871,865,873,875,867,869], [870,962], [.33,-.65,-1],
              lambda i,r: stage(i,r,48))
    if step == 49:
        plate('hinge', [761], [819,909,910,915], [-1,-.13,-.48],
              lambda i,r: move(stage(i,r,49),dz=-72) if i != 761 else r)
        plate('corners', [761,772], [927,928,929,930,933], [.66,-.46,1],
              lambda i,r: r if i in (761,772) else move(r,dz=64))
        fixed = [911,912,913,914,938,930]
        plate('rail', fixed, [931,932,934,935,936,937,939,940], [.4,-1,-.48],
              lambda i,r: r if i in fixed else move(r,dx=65))
    if step == 50:
        blocks = [778,779,780,781,949,951,958,959,960,961]
        plate('blocks', [870,962,767,762,963], blocks, [-.85,-.5,1],
              lambda i,r: move(stage(i,r,50),dz=116) if i in blocks else stage(i,r,50))
        plate('rear', [933,936]+blocks, list(range(941,949))+[950,952,953,954,955],
              [.29,-.33,1], lambda i,r: outside(r,50) if i not in blocks+[933,936] else r)
    if step == 51:
        wings = [901,904,905,906,1013,1016]
        plate('wings', [i for i in old if i in SIDES], wings, [.35,-.45,-1],
              lambda i,r: outside(r,50) if i in wings else r)
    if step == 58:
        panels = sorted(SLIDES)
        sides = sorted(SIDES)
        centre = [i for i in old if i>=761 and i not in SIDES | SLIDES]
        plate('entry', centre, panels, [.25,-.2,-1],
              lambda i,r: outside(r,160) if i in SLIDES else stage(i,r,57), 1380)
        plate('down', [761,909,910,915,1027,1036,1037,1038,1042,1053,1054,1058,1061],
              [819], [-.89,-.22,-.54])
        plate('sides', centre+panels, sides, [.43,-.3,-1],
              lambda i,r: outside(r,140) if i in SIDES else move(r,dz=20 if i in SHAFTS else 0), 1420)
        plate('pins', [909,910,915,937,819],
              [813,816,817,820,842,902,903,939,940], [.28,-.89,-1],
              lambda i,r: outside(r,54) if i in SIDES else r)
        nose = [854,871,873,875]
        plate('tips', nose, [870], [-.43,-.11,-1],
              lambda i,r: move(r,dz=20) if i in SHAFTS else r)
        plate('seated', nose, [870], [-.43,-.11,-1])
        rail = [853,856,858,859,1003,1005,1006,1009]
        for name, y, z in [('lift',90,20),('align',0,20),('press',0,0)]:
            plate(name, rail, [998,999,1000], [1,.54,-.58],
                  lambda i,r: move(r,dy=y,dz=z) if i==1000 else r)
        plate('tie', [761,772,819,842,909,910,911,912,913,937], [985], [-.37,-.64,-1],
              lambda i,r: move(r,dy=-48) if i==985 else r)
    if step == 59:
        plate('sleeve', [1058,1059,1065,1120,1121], [1123], [.51,-.17,-1],
              lambda i,r: move(r,dy=-30) if i==1123 else r)
        plate('upper', [1058,1059,1065,1116,1120,1121,1123], [1126], [.51,-.17,-1],
              lambda i,r: move(r,dy=-84) if i==1126 else r)
    if step == 62:
        bed = [i for i in old if i<=404]
        bridge = [i for i in old if i>404]+[752]
        def approach(dz):
            return lambda i,r: move(r,dy=-1,dz=dz) if i>404 else r
        plate('start', bed, bridge, [.85,-.85,.45], approach(400), 1480)
        # Isolate the inner lane at the 11L end. The same capture occurs at all four runners.
        track = [3,21,41,42,75,77,93,94,95,96,144,168,169,170,172]
        shoe = [484,485,486,487,488,489,490,491,506,508,518,519,521,757,758,759,760]
        plate('shoe', track, shoe, [1,-.22,-.34], approach(320))
        teeth = [i for i in shoe if i not in range(488,492)]
        plate('first', track, teeth, [1,-.09,.21], approach(240))
        plate('both', track, teeth, [1,-.09,.21], approach(160))
