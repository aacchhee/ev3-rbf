"""Kinematics of the independent MINDCUB3R linkage. Dimensions in stud pitches.
Positive Y is down. Angles are clockwise in the XY plane viewed from the front.
"""
from math import acos, asin, atan2, cos, degrees, dist, radians, sin

SCAN_BASE = (11, -3)
SCAN_AXIS = (13, -7)
SCAN_PARK = -66.0
SCAN_CENTRE = -90 - degrees(asin(1/12))
CUBE_TOP = -12.5


def point(origin, radius, angle):
    a = radians(angle)
    return origin[0]+radius*cos(a), origin[1]+radius*sin(a)


def angle(p, q):
    return degrees(atan2(q[1]-p[1], q[0]-p[0]))


def joint(a, b, ar, br, branch):
    """Intersection of two pin circles. Reject dead-centre or impossible assemblies."""
    r = dist(a,b)
    if not abs(ar-br) < r < ar+br:
        raise ValueError((a,b,ar,br))
    offset = degrees(acos((ar*ar + r*r - br*br) / (2*ar*r)))
    return point(a, ar, angle(a,b)+branch*offset)


def scan(rocker=SCAN_PARK):
    upper = point(SCAN_BASE, 12, rocker)
    takeoff = point(SCAN_BASE, 3, rocker)
    crank = joint(SCAN_AXIS, takeoff, 2, 3, -1)
    # The two window centres on 11014p01 lie 46.5 and 33.5 LDU left of the lug.
    lens = (upper[0]-8-2, upper[1]-3+3.5)
    return upper, takeoff, crank, lens


HUB = (-22, -7)
PIVOT = (-16, -5)
RETURN = (-10, -5)
PARK = -48


def fork_points(tilt=PARK):
    tail = point(PIVOT, -3, tilt)
    driver = joint(HUB, tail, 2, 5, 1)
    tip = point(point(PIVOT, 16, tilt), 3, tilt+90)
    pick = point(PIVOT, 9, tilt)
    follower = joint(RETURN, pick, 2, 6, 1)
    return tail, driver, tip, pick, follower
