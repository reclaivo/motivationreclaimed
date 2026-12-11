import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset
DUR = 9.6
CAPTION = """Nothing is happening yet. Give it a day.

Growth you cannot see is still growth. Water it, wait, and let the next morning do its part.

We animate for brands too: mr@reclaivo.com

#motivation #patience #consistency #growthmindset #hope"""
def frame(t):
    S=Sk(t); gy=1300
    if t<2.1:
        S.ground(gy); plant(S,800,gy,0.0); bear_side(S,400,gy,480,FLOOR_SIT,1,"sad"); S.text(280,["NOTHING","YET?"],175)
    elif t<3.4:
        bear_front(S,W/2,2500,1900,"sad",(0.5,0.6)); S.text(300,["STILL WAITING."],160)
    elif t<5.2:
        S.ground(gy); plant(S,800,gy,0.0); moon(S,880,700,70)
        for x,y,r in ((160,640,22),(480,700,18),(640,610,26)): star(S,x,y,r*(0.8+0.2*math.sin(t*5+x)))
        bear_front(S,330,gy,430,"tired",(0,0),blink=1.0); S.text(260,["ONE NIGHT."],175)
    elif t<6.9:
        u=(t-5.2)/1.7; S.ground(gy); plant(S,800,gy,0.22*ease((u-0.2)/0.6)); sun(S,880,700,60,ease(u/0.5))
        bear_front(S,330,gy,430,"hopeful" if u>0.5 else "neutral",(0.8,0.2)); S.text(260,["A NEW LEAF."],175)
    elif t<7.9:
        bear_front(S,W/2,2500,1900,"happy",(0.4,0.2)); S.text(300,["THERE IT IS."],170)
    else:
        S.ground(gy); plant(S,800,gy,0.22); sun(S,900,700,56,1); bear_side(S,420,gy,480,FLOOR_SIT,1,"happy")
        S.text(240,["GIVE IT","A DAY."],185)
    return S.out()
