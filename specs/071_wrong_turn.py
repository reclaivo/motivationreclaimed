import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset
DUR = 9.6
CAPTION = """Took a wrong turn? That's part of building a better mindset.

A dead end only means the path goes somewhere else.

#mindset #motivation #selfimprovement #growthmindset"""
def gate(S,x,gy,w=300,h=620):
    for px in (x-w/2,x+w/2): S.shape([(px-14,gy),(px+14,gy),(px+14,gy-h),(px-14,gy-h)],passes=2)
    S.shape([(x-w/2-24,gy-h),(x+w/2+24,gy-h),(x+w/2+24,gy-h-30),(x-w/2-24,gy-h-30)],passes=2)
def frame(t):
    S=Sk(t); gy=1300
    if t<2.0:            # MEDIUM: walks up to a wall
        S.ground(gy); wall(S,800,gy,200,430); bear_side(S,lerp(180,520,ease(t/2.0)),gy,480,walk(t*5,20),1,"neutral"); S.text(300,["LOST?"],190)
    elif t<3.2:          # CLOSE
        bear_front(S,W/2,2500,1900,"sad",(0.8,0.0)); S.text(300,["DEAD END."],180)
    elif t<4.7:          # MEDIUM: turns round
        S.ground(gy); wall(S,800,gy,200,430); f=1 if t<3.8 else -1
        bear_side(S,520,gy,480,STAND,f,"sad" if t<3.8 else "neutral"); S.text(300,["TURN BACK."],180)
    elif t<6.4:          # WIDE: walks back, a gate appears
        g=1100; S.ground(g,0,W,0.7); wall(S,900,g,80,170)
        if t>5.2: gate(S,230,g,140,250)
        bear_side(S,lerp(800,520,ease((t-4.7)/1.7)),g,180,walk(t*6,14),-1,"neutral"); S.text(300,["WALK BACK."],175)
    elif t<7.5:          # CLOSE
        bear_front(S,W/2,2500,1900,"hopeful",(-0.8,-0.2)); S.text(300,["A GATE!"],190)
    else:                # MEDIUM: heads for the gate
        S.ground(gy); gate(S,230,gy,300,620); u=ease((t-7.5)/1.2)
        bear_side(S,lerp(860,560,u),gy,480,walk(t*5,20) if u<0.98 else STAND,-1,"happy"); S.text(240,["WRONG TURN?","IT'S OKAY."],160)
    return S.out()
