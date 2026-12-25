import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset, run
DUR = 9.6
CAPTION = """Keep your word to yourself. Discipline is just promises you keep.

The tiny ones count most.

#discipline #selfdiscipline #consistency #motivation"""
def frame(t):
    S=Sk(t); gy=1300
    if t<2.0:            # MEDIUM: a sign, a tiny promise
        S.ground(gy); sign(S,780,gy,"DAY 1",64,230); bear_side(S,300,gy,480,STAND,1,"neutral"); S.text(300,["A TINY PROMISE."],165)
    elif t<3.2:          # CLOSE
        bear_front(S,W/2,2500,1900,"neutral",(0.5,0.0)); S.text(300,["I'LL SHOW UP."],170)
    elif t<5.2:          # WIDE: past a row of day signs
        g=1100; S.ground(g,0,W,0.7)
        for i,x in enumerate((300,500,700,900)): sign(S,x,g,str(i+2),40,120)
        bear_side(S,lerp(120,950,(t-3.2)/2.0),g,180,walk(t*6,14),1,"neutral"); S.text(300,["KEEP SHOWING UP."],155)
    elif t<6.4:          # CLOSE
        bear_front(S,W/2,2500,1900,"happy",(0.4,-0.2)); S.text(300,["KEPT IT."],190)
    else:                # MEDIUM: day 7
        S.ground(gy); sign(S,830,gy,"DAY 7",64,230); bear_side(S,430,gy,480,mix(STAND,ARMS_UP,ease((t-7.0)/0.8)),1,"happy"); S.text(240,["KEEP YOUR WORD","TO YOU."],160)
    return S.out()
