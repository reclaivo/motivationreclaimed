import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset
DUR = 9.6
CAPTION = """Would you say that to a friend? Be your own best friend. Real self improvement starts there.

Spoke to myself like I was the problem. Tried talking to myself like someone I cared about.

Send this to someone who needs it.

#motivation #selfimprovement #mentalhealth #healing #positivity"""
def mirror(S,expr,look=(0,0)):
    pts=[(610,640),(950,640),(950,1262),(610,1262)]; S.shape(pts,w=4,passes=3)
    S.stroke([(626,656),(934,656),(934,1246),(626,1246)],2.2,1.0,2,closed=True)
    bear_front(S,780,1235,330,expr,look)
def frame(t):
    S=Sk(t); gy=1300
    if t<2.2:
        S.ground(gy); mirror(S,"sad",(-0.5,0.4)); bear_front(S,330,gy,430,"sad",(0.5,0.4)); S.text(230,["HARSH WORDS","TO YOURSELF?"],150)
    elif t<3.5:
        bear_front(S,W/2,2500,1900,"tired",(0.2,0.5)); S.text(300,["SAY IT SOFTER."],160)
    elif t<6.0:
        u=(t-3.5)/2.5; e="neutral" if u<0.35 else ("hopeful" if u<0.65 else "happy")
        S.ground(gy); mirror(S,e,(-0.5,0)); bear_front(S,330,gy,430,e,(0.5,0)); S.text(230,["SAY A GOOD","THING."],160)
    elif t<7.2:
        bear_front(S,W/2,2500,1900,"happy",(0,0)); S.text(300,["HELLO, YOU."],175)
    else:
        S.ground(gy); mirror(S,"happy",(-0.4,-0.1)); bear_front(S,330,gy,430,"happy",(0.4,-0.1)); S.text(230,["BE YOUR OWN","BEST FRIEND."],150)
    return S.out()
