import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset, run
DUR = 9.6
CAPTION = """No fresh start? Today will do. Any ordinary day can be day one.

You don't need a new year. You need a Tuesday.

For enquiries: mr@reclaivo.com

#motivation #habits #discipline #selfimprovement"""
def frame(t):
    S=Sk(t); gy=1300
    if t<2.0:            # MEDIUM: bear with bare ground, waits
        S.ground(gy); bear_side(S,430,gy,480,STAND,1,"tired"); S.text(300,["NO FRESH","START?"],175)
    elif t<3.2:          # CLOSE
        bear_front(S,W/2,2500,1900,"sad",(0.0,0.3)); S.text(300,["WAITING FOR","THE RIGHT DAY."],140)
    elif t<5.2:          # MEDIUM: kneels and plants a sprout
        S.ground(gy); bear_side(S,430,gy,480,KNEEL,1,"neutral"); plant(S,790,gy,0.15*ease((t-3.8)/1.2)); S.text(300,["TODAY","WILL DO."],180)
    elif t<6.4:          # CLOSE
        bear_front(S,W/2,2500,1900,"happy",(0.8,0.6)); S.text(300,["THERE."],200)
    else:                # MEDIUM: sprout grows a bit, arms up
        S.ground(gy); plant(S,790,gy,0.15+0.2*ease((t-6.4)/2.0)); bear_side(S,430,gy,480,mix(STAND,ARMS_UP,ease((t-7.4)/0.8)),1,"happy"); S.text(240,["ANY DAY CAN","BE DAY ONE."],150)
    return S.out()
