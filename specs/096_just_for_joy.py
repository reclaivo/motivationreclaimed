import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset, run
DUR = 9.6
CAPTION = """All work and no play? Do one thing today just because it's fun.

Joy is not a reward. It's fuel.

Save this for tomorrow.

#positivity #dailymotivation #mindset #motivation"""
def frame(t):
    S=Sk(t); gy=1300
    if t<2.0:            # MEDIUM: all work, a stack of blocks
        S.ground(gy)
        for i in range(3): block(S,800,gy-60-i*110,200,110,0)
        bear_side(S,420,gy,480,STAND,1,"tired"); S.text(300,["ALL WORK?"],190)
    elif t<3.2:          # CLOSE
        bear_front(S,W/2,2500,1900,"tired",(0.0,0.0)); S.text(300,["SO SERIOUS."],185)
    elif t<5.2:          # MEDIUM: flowers, he spots them
        S.ground(gy)
        for x,k in ((300,1.0),(460,0.8),(620,1.0),(780,0.9)): flower(S,x,gy,ease((t-3.2)/0.8)*k,60)
        bear_side(S,150,gy,480,STAND,1,"hopeful"); S.text(300,["JUST FOR","FUN."],180)
    elif t<6.4:          # CLOSE
        bear_front(S,W/2,2500,1900,"happy",(0.5,0.4)); S.text(300,["WHEEE."],195)
    else:                # MEDIUM: jumps among the flowers
        S.ground(gy)
        for x,k in ((150,0.9),(300,1.0),(460,0.8),(900,1.0),(1020,0.8)): flower(S,x,gy,k,60)
        u=(t-6.4)*2.2; j=abs(math.sin(u*math.pi))*150
        bear_side(S,620,gy-j,480,mix(STAND,ARMS_UP,ease(min(1,j/40))),1,"happy"); S.text(240,["PLAY TOO."],195)
    return S.out()
