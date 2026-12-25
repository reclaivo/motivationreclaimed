import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset, run
DUR = 9.6
CAPTION = """Start where you are. That's the whole self improvement plan.

Not where you think you should be. Right here, today.

Follow for more.

#selfimprovement #motivation #progress #dailymotivation"""
def frame(t):
    S=Sk(t); gy=1300
    if t<2.0:            # MEDIUM: far away finish sign
        S.ground(gy); sign(S,930,gy,"FINISH",60,200); bear_side(S,260,gy,480,STAND,1,"sad"); S.text(300,["WHERE TO START?"],150)
    elif t<3.2:          # CLOSE
        bear_front(S,W/2,2500,1900,"sad",(0.8,0.2)); S.text(300,["RIGHT HERE?"],180)
    elif t<5.2:          # MEDIUM: plants a START sign at his feet
        S.ground(gy); sign(S,930,gy,"FINISH",60,200); k=ease((t-3.9)/0.8)
        if k>0: sign(S,640,gy,"START",60,230*k)
        bear_side(S,330,gy,480,KNEEL if 3.6<t<4.7 else STAND,1,"neutral"); S.text(300,["RIGHT HERE."],185)
    elif t<6.4:          # CLOSE
        bear_front(S,W/2,2500,1900,"hopeful",(0.6,0.0)); S.text(300,["YES. HERE."],180)
    else:                # MEDIUM: standing at START, arms up
        S.ground(gy); sign(S,280,gy,"START",60,230); bear_side(S,620,gy,480,mix(STAND,ARMS_UP,ease((t-7.0)/0.8)),1,"happy"); S.text(240,["START WHERE","YOU ARE."],175)
    return S.out()
