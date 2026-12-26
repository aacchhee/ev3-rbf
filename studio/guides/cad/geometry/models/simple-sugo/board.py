"""Approximate the separate SumoEyes v2 envelope from manual pages 8 and 9."""
from math import cos, sin, pi


def board():
    lines = [
        '0 SumoEyes v2 - external envelope for the Simple SuGo Bot drawing',
        '0 Name: sugoeyes.dat',
        '0 Author: Brick Studio',
        '0 Geometry inferred from photographs by Phil Malone, GEARS.',
        '0 https://ev3lessons.com/RobotDesigns/instructions/EV3SuGo.pdf#page=8',
        '0 http://mindsensors.com/pdfs/SumoEyes-User-Guide.pdf',
        '0 BFC NOCERTIFY',
    ]

    def quad(ink, *vertices):
        lines.append('4 ' + str(ink) + ' ' + ' '.join(f'{c:.4f}' for v in vertices for c in v))

    def slab(x0, x1, y0, y1, z0, z1, ink):
        a, b, c, d = (x0,y0,z0), (x1,y0,z0), (x1,y0,z1), (x0,y0,z1)
        e, f, g, h = (x0,y1,z0), (x1,y1,z0), (x1,y1,z1), (x0,y1,z1)
        for face in ((a,b,c,d),(h,g,f,e),(a,e,f,b),(b,f,g,c),(c,g,h,d),(d,h,e,a)):
            quad(ink, *face)

    # Two plates with holes eight pitches apart. Only the exterior is represented.
    for y in (-10, 7):
        slab(-70,70,y,y+3,-20.5,20.5,16)
        for s in (-1, 1):
            def ring(index, level, outer):
                # Trace every inside and outside corner of the keyed opening and outer plate.
                from math import atan2
                near = atan2(2.65,6.15)
                corner = atan2(20.5,10)
                angles = (0, near, pi/4, corner, pi/2-near, pi/2, pi/2+near, pi-corner, 3*pi/4, pi-near)
                a = (index//10) * pi + angles[index%10]
                x, z = cos(a), sin(a)
                r = min(10/max(abs(x),1e-6),20.5/max(abs(z),1e-6)) if outer else min(
                    6.15/max(abs(x),abs(z)),2.65/max(min(abs(x),abs(z)),1e-6))
                return (s*(80+x*r), level, z*r)
            for i in range(20):
                for h in (y, y+3):
                    quad(16, ring(i,h,True), ring(i+1,h,True), ring(i+1,h,False), ring(i,h,False))
                for edge in (True, False):
                    quad(16, ring(i,y,edge), ring(i,y+3,edge), ring(i+1,y+3,edge), ring(i+1,y,edge))
    slab(-18,18,-7,7,-14,14,72)
    slab(-15,15,10,52.5,-13,10,71)
    for x in (-46,0,46):
        slab(x-6,x+6,-6,6,7,18,72)
    return '\n'.join(lines)+'\n'
