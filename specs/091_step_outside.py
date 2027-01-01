import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset, run
DUR = 9.6
CAPTION = """Head too full? A few minutes outside can reset your whole mindset.

Nothing fixed. Just room to breathe.

Save this for tomorrow.

#mindset #motivation #mentalhealth #positivity"""
def frame(t):
    S=Sk(t); gy=1300
    if t<2.0:            # MEDIUM: sitting, cloud of thoughts overhead
        S.ground(gy); cloud(S,600,760,300,t,False); bear_side(S,330,gy,480,FLOOR_SIT,1,"tired"); S.text(300,["HEAD FULL?"],185)
    elif t<3.2:          # CLOSE
        bear_front(S,W/2,2500,1900,"tired",(0.7,0.2)); S.text(300,["TOO LOUD."],190)
    elif t<5.2:          # MEDIUM: gets up and walks out, cloud stays behind
        S.ground(gy); k=ease((t-3.2)/1.8); cloud(S,lerp(600,250,k),760,300,t,False)
        bear_side(S,lerp(330,760,k),gy,480,walk(t*6,18) if k<1 else STAND,1,"neutral"); S.text(300,["STEP OUTSIDE."],170)
    elif t<6.5:          # CLOSE: sky opens
        bear_front(S,W/2,2500,1900,"hopeful",(0.0,-0.8)); S.text(300,["SO MUCH","SKY."],170)
    else:                # MEDIUM: sun out, he breathes
        S.ground(gy); k=ease((t-6.6)/1.0); sun(S,880,700,70,k); bear_side(S,430,gy,480,mix(STAND,ARMS_UP,ease((t-7.6)/0.8)),1,"happy"); S.text(240,["A LITTLE AIR","HELPS."],170)
    return S.out()
