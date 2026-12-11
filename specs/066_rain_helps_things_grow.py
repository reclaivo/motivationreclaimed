import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset
DUR = 9.6
CAPTION = """Rainy week? Rain helps things grow. Hard seasons build real mental strength.

Nothing looked like progress. Underneath, something was waking up.

Send this to someone who needs it.

#motivation #mentalstrength #patience #growthmindset #hope"""
def frame(t):
    S=Sk(t); gy=1300
    if t<2.1:
        S.ground(gy); plant(S,820,gy,0.0); cloud(S,560,610,520,t,True); bear_side(S,330,gy,470,FLOOR_SIT,1,"sad"); S.text(230,["RAINY WEEK?"],165)
    elif t<3.4:
        bear_front(S,W/2,2500,1900,"tired",(0,0.5)); S.text(300,["IT'S POURING."],160)
    elif t<5.6:
        u=(t-3.4)/2.2; S.ground(gy); plant(S,820,gy,0.5*ease((u-0.1)/0.8)); cloud(S,560,610,520,t,True)
        bear_side(S,330,gy,470,FLOOR_SIT,1,"neutral"); S.text(230,["BE PATIENT."],170)
    elif t<6.9:
        bear_front(S,W/2,2500,1900,"hopeful",(0.5,-0.3)); S.text(300,["IT'S GROWING."],160)
    else:
        u=t-6.9; S.ground(gy); plant(S,820,gy,0.5+0.35*ease(u/1.2),flowers=ease((u-0.8)/1.0))
        cloud(S,1280+u*420,600,420,None,False); sun(S,180,720,56,min(1,u))
        bear_side(S,420,gy,480,STAND,1,"happy"); S.text(230,["RAIN HELPS","THINGS GROW."],150)
    return S.out()
