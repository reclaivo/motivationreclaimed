import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset
DUR = 9.6
CAPTION = """Not sure where you are going? Follow the light you can see. Small progress is still direction.

I did not need the whole map. I needed the next bright spot.

We animate for brands too: mr@reclaivo.com

#motivation #hope #progress #personalgrowth #dailymotivation"""
def frame(t):
    S=Sk(t); gy=1300
    if t<2.2:
        S.ground(gy); sign(S,760,gy,"?",110,h=240); bear_side(S,340,gy,480,STAND,1,"sad"); S.text(280,["NOT SURE","WHERE?"],170)
    elif t<3.5:
        bear_front(S,W/2,2500,1900,"hopeful",(0.9,-0.3)); S.text(300,["A LIGHT?"],190)
    elif t<6.3:
        g=1100; S.ground(g,0,W,0.8); u=(t-3.5)/2.8; sun(S,930,g-170,lerp(44,80,u),1)
        bear_side(S,lerp(120,640,ease(u)),g,190,walk(t*5,22),1,"hopeful"); S.text(300,["FOLLOW IT."],175)
    elif t<7.5:
        bear_front(S,W/2,2500,1900,"happy",(0.7,-0.3)); S.text(300,["CLOSER."],190)
    else:
        S.ground(gy); u=t-7.5; sun(S,860,770,80,1)
        bear_side(S,300+120*u,gy,480,walk(u*5.5,20),1,"happy"); S.text(240,["FOLLOW","THE LIGHT."],180)
    return S.out()
