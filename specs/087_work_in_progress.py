import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset, run
DUR = 9.6
CAPTION = """You're a work in progress, and that's a healthy mindset, not a flaw.

Unfinished doesn't mean failing.

Follow for more.

#mindset #progress #personalgrowth #motivation"""
def frame(t):
    S=Sk(t); gy=1300
    if t<2.0:            # MEDIUM: a half built wall
        S.ground(gy); wall(S,780,gy,200,200); bear_side(S,330,gy,480,STAND,1,"sad"); S.text(300,["UNFINISHED?"],180)
    elif t<3.3:          # CLOSE
        bear_front(S,W/2,2500,1900,"sad",(0.7,0.4)); S.text(300,["NOT DONE YET."],170)
    elif t<5.0:          # MEDIUM: it grows
        S.ground(gy); wall(S,780,gy,200,lerp(200,330,ease((t-3.3)/1.5))); bear_side(S,330,gy,480,STAND,1,"neutral"); S.text(300,["BUT LOOK."],185)
    elif t<6.4:          # CLOSE
        bear_front(S,W/2,2500,1900,"hopeful",(0.7,-0.2)); S.text(300,["TAKING SHAPE."],170)
    else:                # MEDIUM: nearly complete
        S.ground(gy); wall(S,780,gy,200,lerp(330,430,ease((t-6.4)/1.0))); bear_side(S,330,gy,480,mix(STAND,ARMS_UP,ease((t-7.3)/0.8)),1,"happy"); S.text(240,["A WORK IN","PROGRESS."],175)
    return S.out()
