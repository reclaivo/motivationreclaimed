import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset, run
DUR = 9.6
CAPTION = """Not where you planned to be? Bloom anyway. Growth doesn't wait for perfect ground.

I'm learning to grow where I am.

Send this to someone who needs it.

#growthmindset #personalgrowth #hope #motivation #healing"""
def frame(t):
    S=Sk(t); gy=1300
    if t<2.0:            # MEDIUM: tall wall, a tiny crack at its foot, bear looks at it
        S.ground(gy); wall(S,620,gy,420,560); bear_side(S,300,gy,480,STAND,1,"sad"); S.text(300,["WRONG PLACE?"],170)
    elif t<3.2:          # CLOSE
        bear_front(S,W/2,2500,1900,"sad",(0.8,0.7)); S.text(300,["NO ROOM."],190)
    elif t<5.4:          # MEDIUM: a sprout pushes up by the wall
        S.ground(gy); wall(S,620,gy,420,560); plant(S,560,gy,0.15*ease((t-3.2)/1.5)); bear_side(S,250,gy,480,STAND,1,"neutral" if t<4.2 else "hopeful"); S.text(300,["LOOK."],195)
    elif t<6.6:          # CLOSE
        bear_front(S,W/2,2500,1900,"hopeful",(0.9,0.7)); S.text(300,["IT'S TRYING."],180)
    else:                # MEDIUM: a flower opens
        S.ground(gy); wall(S,620,gy,420,560); flower(S,560,gy,ease((t-6.6)/1.0),70)
        bear_side(S,250,gy,480,mix(STAND,ARMS_UP,ease((t-7.6)/0.8)),1,"happy"); S.text(240,["BLOOM","ANYWAY."],185)
    return S.out()
