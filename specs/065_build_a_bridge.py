import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset
DUR = 9.6
CAPTION = """Big gap ahead? Build one plank at a time. That is all discipline ever is.

I could not see the other side. I could see the next plank, so I laid that one.

Follow for more.

#motivation #discipline #consistency #progress #mindset"""
PX=(490,560,630,700)
def gap(S,gy):
    S.ground(gy,0,450); S.ground(gy,750,W)
    for x in range(470,750,34): S.stroke([(x,gy+14),(x+8,gy+110+(x%3)*14)],2.0,1.0,1,a=150)
def planks(S,gy,x):
    for px in PX:
        if x>px-130: S.shape([(px-33,gy-2),(px+33,gy-2),(px+33,gy+14),(px-33,gy+14)],passes=2)
def frame(t):
    S=Sk(t); gy=1300
    if t<2.0:
        gap(S,gy); bear_side(S,330,gy,480,STAND,1,"sad"); S.text(300,["A BIG GAP?"],170)
    elif t<3.3:
        bear_front(S,W/2,2500,1900,"tired",(0.7,0.3)); S.text(300,["TOO WIDE."],180)
    elif t<6.3:
        gap(S,gy); u=(t-3.3)/3.0; x=lerp(360,860,ease(u*1.05)); planks(S,gy,x)
        bear_side(S,x,gy,480,walk(t*4.4,18),1,"neutral" if u<0.8 else "hopeful"); S.text(250,["ONE PLANK","AT A TIME."],155)
    elif t<7.4:
        bear_front(S,W/2,2500,1900,"happy",(0.3,-0.1)); S.text(300,["MADE IT."],190)
    else:
        gap(S,gy); planks(S,gy,2000); sun(S,200,760,52,1); bear_side(S,880,gy,480,STAND,-1,"happy")
        S.text(240,["YOU'LL GET","THERE."],180)
    return S.out()
