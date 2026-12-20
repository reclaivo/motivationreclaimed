import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset
DUR = 9.6
CAPTION = """Hard week? Motivation can wait. You only have to stay until morning.

I didn't feel strong. I just kept going until it got lighter.

Send this to someone who needs it.

#motivation #hope #mindset #healing"""
def frame(t):
    S=Sk(t); gy=1300
    if t<2.0:            # WIDE: tiny bear on a long line under the moon
        g=1100; S.ground(g,0,W,0.7); moon(S,860,760,70)
        bear_side(S,lerp(150,520,t/2.0),g,180,walk(t*5,14),1,"tired"); S.text(300,["HARD WEEK?"],170)
    elif t<3.3:          # CLOSE
        bear_front(S,W/2,2500,1900,"tired",(0.7,0.3)); S.text(300,["SO LONG."],180)
    elif t<5.2:          # MEDIUM: sits down in the dark
        S.ground(gy); moon(S,860,760,80); bear_side(S,330,gy,480,FLOOR_SIT,1,"sad"); S.text(300,["SO TIRED."],180)
    elif t<6.8:          # WIDE: the sun starts to rise
        g=1100; S.ground(g,0,W,0.7); k=ease((t-5.2)/1.6); sun(S,780,lerp(1000,760,k),90,k)
        bear_side(S,300,g,180,FLOOR_SIT,1,"hopeful"); S.text(300,["LIGHT."],190)
    elif t<7.9:          # CLOSE
        bear_front(S,W/2,2500,1900,"hopeful",(0.7,-0.5)); S.text(300,["STILL HERE."],180)
    else:                # MEDIUM: arms up in the sunrise
        S.ground(gy); sun(S,800,820,100,1)
        bear_side(S,330,gy,480,mix(STAND,ARMS_UP,ease((t-8.0)/0.8)),1,"happy"); S.text(300,["YOU MADE IT."],185)
    return S.out()
