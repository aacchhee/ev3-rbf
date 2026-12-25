"""Shared placement helpers. Each generator still exports a complete, flat LDraw file."""
from math import cos, sin, radians



def basis(code):
    """Three local axes in world coordinates. Uppercase denotes a negative direction."""
    columns = [[(1 if k.islower() else -1) * int(k.lower() == c) for c in 'xyz'] for k in code]
    return sum(zip(*columns), ())


def tilt(code, degrees):
    """Pitch the assembly around its transverse X axis."""
    c, s = cos(radians(degrees)), sin(radians(degrees))
    m = basis(code)
    return (*m[:3], *(c*a - s*b for a, b in zip(m[3:6], m[6:])),
            *(s*a + c*b for a, b in zip(m[3:6], m[6:])))


def part(rows, number, color, x, y, z, orientation='xyz'):
    matrix = basis(orientation) if isinstance(orientation, str) else orientation
    a,b,c,d,e,f,g,h,i = matrix
    assert abs(a*(e*i-f*h) + b*(f*g-d*i) + c*(d*h-e*g) - 1) < 1e-7, (number, orientation)
    values = ' '.join(f'{v:.6f}'.rstrip('0').rstrip('.') if abs(v) > 1e-6 else '0'
                      for v in (x, y, z, *matrix))
    line = f'1 {color} {values} {number}.dat'
    assert line not in rows
    rows.append(line)


# For 43093 the first letter gives the axle direction. The round pin faces the opposite way.
black, blue, red, yellow, white, orange, grey, dark = 0, 1, 4, 14, 15, 25, 71, 72


def nxt_motor(part, side):
    part(53787, white, side*60, 0, 0, 'XYz')


def outer_bearing(part, side):
    part(32523, dark, side*120, 0, 0, 'zxy')
    part(2780, black, side*110, -20, 0)


def driven_wheel(part, side, distance=158, height=0, depth=0, rim=grey):
    part(56145, rim, side*distance, height, depth, 'zyX' if side == 1 else 'Zyx')
    part(44309, black, side*distance, height, depth, 'Zyx')
