import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset, run
DUR = 9.6
CAPTION = """A growth mindset starts with a tiny seed and a lot of ordinary days.

Nobody sees the roots. They're doing the work anyway.

For enquiries: mr@reclaivo.com

#mindset #growthmindset #patience #motivation"""
def frame(t):
    S=Sk(t); gy=1300
    if t<2.0:            # MEDIUM: kneels by a tiny sprout
        S.ground(gy); plant(S,760,gy,0.0); bear_side(S,420,gy,480,KNEEL,1,"neutral"); S.text(300,["TINY START?"],180)
    elif t<3.3:          # CLOSE
        bear_front(S,W/2,2500,1900,"neutral",(0.6,0.6)); S.text(300,["SO SMALL."],185)
    elif t<5.2:          # WIDE: days pass, it grows
        g=1100; S.ground(g,0,W,0.7); plant(S,700,g,0.45*ease((t-3.3)/1.9)); bear_side(S,380,g,180,FLOOR_SIT,1,"neutral"); S.text(300,["A LITTLE EACH DAY."],150)
    elif t<6.5:          # CLOSE
        bear_front(S,W/2,2500,1900,"hopeful",(0.8,-0.8)); S.text(300,["IT'S BIG NOW."],170)
    else:                # MEDIUM: a small tree with flowers
        S.ground(gy); plant(S,800,gy,lerp(0.45,0.7,ease((t-6.5)/1.0)),ease((t-7.2)/0.8)); bear_side(S,380,gy,480,mix(STAND,ARMS_UP,ease((t-7.4)/0.8)),1,"happy"); S.text(240,["ALL BIG THINGS","START SMALL."],150)
    return S.out()
