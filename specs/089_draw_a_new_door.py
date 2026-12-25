import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset, run
DUR = 9.6
CAPTION = """Stuck at a wall? Draw a new door. That's a mindset worth having.

No way in? Make one.

For enquiries: mr@reclaivo.com

#mindset #motivation #hope #comeback"""
def part(pts,f):
    L=[math.dist(pts[i],pts[i+1]) for i in range(len(pts)-1)]; tot=sum(L); d=f*tot; out=[pts[0]]
    for i,l in enumerate(L):
        if d>=l: out.append(pts[i+1]); d-=l
        else:
            a,b=pts[i],pts[i+1]; out.append((a[0]+(b[0]-a[0])*d/l,a[1]+(b[1]-a[1])*d/l)); break
    return out
DX,DW,DH=910,120,300
def doorline(S,gy,f,open_=0.0):
    pts=[(DX-DW/2,gy),(DX-DW/2,gy-DH),(DX+DW/2,gy-DH),(DX+DW/2,gy)]
    if open_>0: S.fill([(DX-DW/2,gy),(DX+DW/2,gy),(DX+DW/2,gy-DH),(DX-DW/2,gy-DH)],WHITE)
    if f>0.02: S.stroke(part(pts,f),None,None,3)
    if open_>0:
        lw=DW*(1-0.8*open_); S.shape([(DX-DW/2,gy),(DX-DW/2+lw,gy-6),(DX-DW/2+lw,gy-DH+6),(DX-DW/2,gy-DH)],passes=2)
def frame(t):
    S=Sk(t); gy=1300
    if t<2.0:            # MEDIUM: a wall, no way in
        S.ground(gy); wall(S,780,gy,260,430); bear_side(S,lerp(150,520,ease(t/2.0)),gy,480,walk(t*5,20),1,"sad"); S.text(300,["STUCK?"],190)
    elif t<3.2:          # CLOSE
        bear_front(S,W/2,2500,1900,"sad",(0.8,0.0)); S.text(300,["NO DOOR."],185)
    elif t<5.2:          # MEDIUM: draws one
        S.ground(gy); wall(S,780,gy,260,430); f=ease((t-3.4)/1.4); doorline(S,gy,f)
        bear_side(S,560,gy,480,mix(STAND,ARMS_UP,0.5*math.sin(min(1,(t-3.2)/1.8)*math.pi)),1,"neutral"); S.text(300,["DRAW ONE."],185)
    elif t<6.4:          # CLOSE
        bear_front(S,W/2,2500,1900,"hopeful",(0.9,-0.2)); S.text(300,["A DOOR."],190)
    else:                # MEDIUM: it opens
        S.ground(gy); wall(S,780,gy,260,430); doorline(S,gy,1.0,ease((t-6.5)/0.8))
        bear_side(S,560,gy,480,mix(STAND,ARMS_UP,ease((t-7.4)/0.8)),1,"happy"); S.text(240,["DRAW A NEW","DOOR."],185)
    return S.out()
