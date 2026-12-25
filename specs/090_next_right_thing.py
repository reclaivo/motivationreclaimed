import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset, run
DUR = 9.6
CAPTION = """No plan? Do the next right thing. Your motivation can catch up later.

I don't need the whole map. Just the next sign.

Send this to someone who needs it.

#motivation #dailymotivation #youvegotthis #habits"""
def frame(t):
    S=Sk(t); gy=1300
    if t<2.0:            # MEDIUM: nothing ahead
        S.ground(gy); bear_side(S,420,gy,480,STAND,1,"sad"); S.text(300,["NO PLAN?"],190)
    elif t<3.2:          # CLOSE
        bear_front(S,W/2,2500,1900,"sad",(0.0,0.5)); S.text(300,["NO IDEA."],190)
    elif t<5.0:          # MEDIUM: a sign appears
        S.ground(gy); k=ease((t-3.5)/0.7)
        if k>0: sign(S,850,gy,"NEXT",70,230*k)
        bear_side(S,420,gy,480,STAND,1,"sad" if t<3.9 else "neutral"); S.text(300,["WHAT'S NEXT?"],175)
    elif t<6.3:          # CLOSE
        bear_front(S,W/2,2500,1900,"hopeful",(0.9,-0.2)); S.text(300,["JUST THAT."],185)
    elif t<7.8:          # WIDE: walks to the sign, another appears ahead
        g=1100; S.ground(g,0,W,0.7); sign(S,500,g,"NEXT",50,160)
        if t>7.0: sign(S,950,g,"NEXT",50,160*ease((t-7.0)/0.6))
        bear_side(S,lerp(150,380,ease((t-6.3)/1.5)),g,180,walk(t*6,14),1,"happy"); S.text(300,["THEN THE NEXT."],165)
    else:                # MEDIUM: beside the sign
        S.ground(gy); sign(S,830,gy,"NEXT",70,230); bear_side(S,430,gy,480,mix(STAND,ARMS_UP,ease((t-8.2)/0.7)),1,"happy"); S.text(240,["DO THE NEXT","RIGHT THING."],165)
    return S.out()
