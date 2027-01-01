import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset, run
DUR = 9.6
CAPTION = """Think you're doing badly? You're probably doing better than you think.

Look at what's grown while you weren't counting.

Follow for more.

#mentalstrength #personalgrowth #progress #motivation"""
def frame(t):
    S=Sk(t); gy=1300
    if t<2.0:            # MEDIUM: sad, head low, a small sprout in view
        S.ground(gy); plant(S,800,gy,0.05); bear_side(S,420,gy,480,STAND,1,"sad"); S.text(300,["DOING","BADLY?"],185)
    elif t<3.2:          # CLOSE
        bear_front(S,W/2,2500,1900,"sad",(0.0,0.6)); S.text(300,["NOT ENOUGH."],185)
    elif t<5.0:          # WIDE: time passes, the plant grows behind him
        g=1100; S.ground(g,0,W,0.7); gr=0.05+0.45*ease((t-3.2)/1.6); plant(S,780,g,gr*0.55)
        bear_side(S,320,g,180,STAND,1,"sad"); S.text(300,["DAYS PASS."],180)
    elif t<6.4:          # CLOSE: he turns to see it
        bear_front(S,W/2,2500,1900,"hopeful",(0.9,-0.5)); S.text(300,["WAIT."],200)
    else:                # MEDIUM: turns around, plant bigger
        S.ground(gy); plant(S,860,gy,0.5); bear_side(S,430,gy,480,mix(STAND,ARMS_UP,ease((t-7.4)/0.8)),1,"happy"); S.text(240,["BETTER THAN","YOU THINK."],160)
    return S.out()
