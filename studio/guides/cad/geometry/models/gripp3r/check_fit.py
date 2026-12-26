"""Exercise both roller spindles and the driven jaw up to nominal tyre contact."""
from math import asin, degrees
from assemble import ROOT, O, X, Y, Z, V, turn, build
from tracked_fit import same, parallel, check_crank, sweep

CONTACT = degrees(asin(.55))


def roller(p,n,tip):
    p.seat(n,32073,5,tip,X)
    for i,offset in ((1,.75),(2,-1),(3,-2.25),(6,-3.75)):
        stop = tip+offset*X
        p.bush(n+i,stop,half=i!=2)
        p.seat(n,32073,5,stop,X,1 if i==2 else .5)
    rim,_,_,line = p.part(n+4,42610)
    tyre,_,_,axis = p.part(n+5,50951)
    same(rim,tip-3*X)
    same(tyre,rim)
    parallel(axis,line)
    p.seat(n,32073,5,rim,line)
    return rim


def check(p,a):
    d = turn(Y,-Z,a)
    check_crank(p,209,O-2*X,32524,O-X,3,d)
    bar,_,axis,across = p.part(202,40490)
    corner,short,bore,long = p.part(203,32526)
    for n,i in ((204,2),(205,4)):
        p.seat(n,2780,2,bar+i*across,axis)
        p.seat(n,2780,2,corner+4*long+(4-i)*short,bore)
    fixed,_,post,down = p.part(206,32524)
    for n,i in ((207,1),(208,3)):
        p.seat(n,2780,2,corner+(4-i)*long,bore)
        p.seat(n,2780,2,fixed+(i-3)*down,post)
    moving,_,shaft,arm = p.part(210,32524)
    parallel(shaft,X)
    parallel(post,X)
    left = roller(p,214,fixed+3*down)
    right = roller(p,221,moving+3*arm)
    # Loose 43.2 x 22 tyres stand on the same nominal floor as the tracks.
    bottom,_,_,base = p.part(228,44309)
    top,_,_,normal = p.part(229,44309)
    same(bottom,V(-26,1.40,.35))
    same(top,bottom-2.7*Y)
    same(base,Y)
    same(normal,Y)
    gap = left.z-right.z-1.90
    if gap < 5.4-1e-5 or max(left.y,right.y)+.95 > 2.75:
        raise ValueError(('jaw envelope',a,gap))
    if a==CONTACT:
        target = V(left.x,top.y,top.z)
        for wheel in (left,right):
            if (abs(wheel.x-target.x)>1e-5 or abs(wheel.y-target.y)>1.35
                    or abs(abs(wheel.z-target.z)-(.95+2.7))>1e-5):
                raise ValueError(('missed upper tyre',wheel,target))


if __name__=='__main__':
    sweep(ROOT,build,23,159,[*range(90,33,-3),CONTACT],check)
