import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset, run
DUR = 9.6
CAPTION = """Enjoy the walk. Self improvement isn't only about arriving.

I kept asking if I was there yet. Missed half the flowers.

Save this for tomorrow.

#selfimprovement #positivity #mindset #dailymotivation"""
def frame(t):
    S=Sk(t); gy=1300
    if t<2.0:            # MEDIUM: marching along
        S.ground(gy); bear_side(S,lerp(120,520,t/2.0),gy,480,walk(t*6,22),1,"tired"); S.text(300,["ARE WE THERE YET?"],140)
    elif t<3.2:          # CLOSE
        bear_front(S,W/2,2500,1900,"tired",(0.6,0.0)); S.text(300,["STILL WALKING."],170)
    elif t<5.0:          # MEDIUM: a flower grows by the path
        S.ground(gy); flower(S,760,gy,ease((t-3.2)/1.2),60); bear_side(S,430,gy,480,STAND,1,"hopeful"); S.text(300,["HOW LOVELY."],180)
    elif t<6.3:          # CLOSE
        bear_front(S,W/2,2500,1900,"happy",(0.8,0.5)); S.text(300,["SMELL IT."],190)
    else:                # MEDIUM: flowers all along the way
        S.ground(gy)
        for x,k in ((130,0.8),(250,1.0),(780,1.0),(910,0.9),(1020,0.7)): flower(S,x,gy,k,60)
        bear_side(S,520,gy,480,mix(STAND,ARMS_UP,ease((t-6.9)/0.8)),1,"happy"); S.text(240,["ENJOY THE","WALK."],185)
    return S.out()
