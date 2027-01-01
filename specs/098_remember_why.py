import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset, run
DUR = 9.6
CAPTION = """Lost your why? Look up. It's still out there, a bit further than you thought.

Motivation fades. Remembering why you started is what brings it back.

#motivation #discipline #dailymotivation #nevergiveup"""
def frame(t):
    S=Sk(t); gy=1300
    if t<2.0:            # MEDIUM: head down, walking, no idea why
        S.ground(gy); bear_side(S,lerp(150,500,t/2.0),gy,480,walk(t*6,16),1,"tired"); S.text(300,["LOST YOUR","WHY?"],175)
    elif t<3.2:          # CLOSE
        bear_front(S,W/2,2500,1900,"tired",(0.0,0.7)); S.text(300,["WHY AGAIN?"],185)
    elif t<5.0:          # MEDIUM: he stops and looks up, a star appears
        S.ground(gy); k=ease((t-3.4)/1.0); bear_side(S,430,gy,480,STAND,1,"neutral" if t<3.8 else "hopeful"); star(S,880,560,70*k)
        S.text(250,["LOOK UP."],195)
    elif t<6.3:          # CLOSE
        bear_front(S,W/2,2500,1900,"hopeful",(0.9,-0.9)); S.text(300,["THERE IT IS."],180)
    else:                # WIDE: walks toward the star
        g=1100; S.ground(g,0,W,0.7); star(S,900,560,60); bear_side(S,lerp(150,620,ease((t-6.3)/2.2)),g,180,walk(t*6,14),1,"happy"); S.text(300,["REMEMBER","WHY."],170)
    return S.out()
