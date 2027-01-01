import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset, run
DUR = 9.6
CAPTION = """Changed your mind? That's allowed. Choosing again is not failing.

Self improvement includes knowing when to turn around.

For enquiries: mr@reclaivo.com

#selfimprovement #mindset #personalgrowth #motivation"""
def frame(t):
    S=Sk(t); gy=1300
    if t<2.0:            # MEDIUM: a sign pointing on, he walks toward it slowly
        S.ground(gy); sign(S,850,gy,"THIS WAY",60,230); bear_side(S,lerp(150,520,ease(t/2.0)),gy,480,walk(t*6,18),1,"neutral"); S.text(300,["THIS WAY?"],185)
    elif t<3.2:          # CLOSE
        bear_front(S,W/2,2500,1900,"sad",(0.9,0.2)); S.text(300,["NOT SURE."],190)
    elif t<5.0:          # MEDIUM: he turns round and walks back
        S.ground(gy); sign(S,850,gy,"THIS WAY",60,230); k=ease((t-3.5)/1.5)
        bear_side(S,lerp(560,300,k),gy,480,STAND if t<3.5 else walk(t*6,18),-1 if t>3.4 else 1,"neutral"); S.text(300,["CHANGED YOUR","MIND?"],160)
    elif t<6.4:          # CLOSE
        bear_front(S,W/2,2500,1900,"hopeful",(-0.9,0.0)); S.text(300,["THAT'S","ALLOWED."],185)
    else:                # MEDIUM: new sign on other side
        S.ground(gy); sign(S,250,gy,"THIS WAY",60,230); bear_side(S,620,gy,480,mix(STAND,ARMS_UP,ease((t-7.6)/0.8)),-1,"happy"); S.text(240,["CHOOSE","AGAIN."],180)
    return S.out()
