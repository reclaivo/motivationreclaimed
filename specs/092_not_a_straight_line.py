import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset, run
DUR = 9.6
CAPTION = """Progress isn't a straight line. Some days you slip back and it still counts.

Up, down, up again. That's how consistency really looks.

#consistency #progress #motivation #comeback"""
def frame(t):
    S=Sk(t); gy=1300; sw=150; sh=70
    def on(n,x0=200): return gy-n*sh
    if t<2.2:            # MEDIUM: a slip back down one step
        S.ground(gy); stairs(S,300,gy,4,sw,sh)
        x=lerp(600,450,ease((t-0.6)/1.2)); gg=gy-(2*sh if x>=300+1*sw else 1*sh)
        gg=lerp(gy-2*sh,gy-1*sh,ease((t-0.6)/1.2))
        bear_side(S,x,gg,430,STAND,1,"sad"); S.text(300,["UP. DOWN."],185)
    elif t<3.4:          # CLOSE
        bear_front(S,W/2,2500,1900,"sad",(0.0,0.6)); S.text(300,["BACK A STEP?"],170)
    elif t<5.2:          # WIDE: the long line of steps, a zigzag path
        g=1100; S.ground(g,0,W,0.7); stairs(S,120,g,6,140,45)
        u=(t-3.4)/1.8; x=lerp(200,900,ease(u))
        idx=max(0,min(6,int((x-120)/140))); gg=g-(idx*45)
        bear_side(S,x,gg,170,walk(t*6,14),1,"neutral"); S.text(300,["UP. DOWN.","UP AGAIN."],150)
    elif t<6.5:          # CLOSE
        bear_front(S,W/2,2500,1900,"hopeful",(0.8,-0.3)); S.text(300,["THAT'S","ALLOWED."],180)
    else:                # MEDIUM: on the top step
        S.ground(gy); stairs(S,300,gy,4,sw,sh)
        k=ease((t-6.6)/0.8); bear_side(S,300+3.6*sw,gy-4*sh,430,mix(STAND,ARMS_UP,ease((t-7.6)/0.8)),1,"happy"); S.text(200,["NOT A STRAIGHT","LINE. STILL UP."],150)
    return S.out()
