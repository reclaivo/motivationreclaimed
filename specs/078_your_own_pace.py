import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset, run
DUR = 9.6
CAPTION = """Slow down. Consistency beats speed, and your own pace is allowed.

Burning out on day three doesn't get you there faster.

Follow for more.

#motivation #consistency #habits #selfimprovement"""
def frame(t):
    S=Sk(t); gy=1300
    if t<2.0:            # WIDE: sprinting
        g=1100; S.ground(g,0,W,0.7); bear_side(S,lerp(100,560,t/2.0),g,180,run(t*10.5),1,"neutral"); S.text(300,["TOO FAST?"],185)
    elif t<3.2:          # CLOSE
        bear_front(S,W/2,2500,1900,"tired",(0.3,0.5)); S.text(300,["OUT OF BREATH."],165)
    elif t<5.0:          # MEDIUM: stops, hands on knees feel
        S.ground(gy); bear_side(S,450,gy,480,STAND,1,"tired" if t<4.0 else "neutral"); S.text(300,["SLOW DOWN."],180)
    elif t<6.3:          # CLOSE
        bear_front(S,W/2,2500,1900,"hopeful",(0.6,0.0)); S.text(300,["THAT'S BETTER."],165)
    elif t<7.8:          # WIDE: steady walk
        g=1100; S.ground(g,0,W,0.7); bear_side(S,lerp(150,600,(t-6.3)/1.5),g,180,walk(t*5,14),1,"happy"); S.text(300,["STEADY."],185)
    else:                # MEDIUM: walking happily
        S.ground(gy); bear_side(S,lerp(150,620,ease((t-7.8)/1.8)),gy,480,walk(t*5,20),1,"happy"); S.text(240,["YOUR OWN","PACE."],185)
    return S.out()
