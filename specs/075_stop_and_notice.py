import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset
DUR = 9.6
CAPTION = """You don't need more motivation. You need one slow minute. 🌼

Look around. Something small is waiting for you.

#motivation #mindset #positivity #dailymotivation"""
def frame(t):
    S=Sk(t); gy=1300
    if t<2.0:            # MEDIUM: rushing past
        S.ground(gy); flower(S,900,gy,1,50); bear_side(S,lerp(150,600,t/2.0),gy,480,run(t*8),1,"tired"); S.text(300,["TOO BUSY?"],185)
    elif t<3.2:          # CLOSE
        bear_front(S,W/2,2500,1900,"tired",(0.6,0.0)); S.text(300,["HURRYING."],180)
    elif t<4.8:          # MEDIUM: slows, notices
        S.ground(gy); flower(S,900,gy,1,50); u=ease((t-3.2)/1.0)
        bear_side(S,lerp(300,540,u),gy,480,walk(t*4,16) if u<0.98 else STAND,1,"neutral"); S.text(300,["WAIT."],190)
    elif t<6.1:          # CLOSE
        bear_front(S,W/2,2500,1900,"hopeful",(0.7,0.6)); S.text(300,["A FLOWER."],180)
    elif t<8.0:          # MEDIUM: kneels to look
        S.ground(gy); flower(S,900,gy,1,60); bear_side(S,540,gy,480,mix(STAND,KNEEL,ease((t-6.1)/0.6)),1,"happy"); S.text(240,["STOP FOR","A MOMENT."],170)
    else:                # MEDIUM: stands up, calm
        S.ground(gy); flower(S,900,gy,1,60); bear_side(S,540,gy,480,mix(KNEEL,STAND,ease((t-8.0)/0.5)),1,"happy"); S.text(240,["NOTICE THE","SMALL THINGS."],165)
    return S.out()
