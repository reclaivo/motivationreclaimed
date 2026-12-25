import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset, run
DUR = 9.6
CAPTION = """Too big to start? Break it up. That's how motivation turns into action.

Smaller pieces. Easier first move.

Send this to someone who needs it.

#selfdiscipline #personalgrowth #motivation #habits"""
def pieces(S,k):
    xs=(600,780,960)
    for i in (0,1,2):
        sx=780; sy=1300-72-143*i; tx=xs[i]; ty=1300-72
        e=ease(k) if i else 0; x=lerp(sx,tx,e) if i==0 else lerp(sx,tx,e); y=lerp(sy,ty,e)-(120*math.sin(math.pi*e) if i else 0)
        if i==0: x=lerp(780,600,ease(k)); y=sy
        block(S,x,y,170,143,0.01*i)
def frame(t):
    S=Sk(t); gy=1300
    if t<2.0:            # MEDIUM: a big wall
        S.ground(gy); pieces(S,0); bear_side(S,330,gy,480,STAND,1,"sad"); S.text(300,["TOO BIG?"],190)
    elif t<3.2:          # CLOSE
        bear_front(S,W/2,2500,1900,"tired",(0.7,0.2)); S.text(300,["SO BIG."],190)
    elif t<5.2:          # MEDIUM: it comes apart into pieces
        S.ground(gy); pieces(S,(t-3.3)/1.6); bear_side(S,330,gy,480,STAND,1,"neutral"); S.text(300,["SMALLER PIECES."],160)
    elif t<6.4:          # CLOSE
        bear_front(S,W/2,2500,1900,"hopeful",(0.8,0.2)); S.text(300,["ONE PIECE."],185)
    else:                # MEDIUM: three little blocks, he is smiling
        S.ground(gy); pieces(S,1); bear_side(S,330,gy,480,mix(STAND,ARMS_UP,ease((t-7.0)/0.8)),1,"happy"); S.text(300,["BREAK IT UP."],185)
    return S.out()
