import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset
DUR = 9.6
CAPTION = """Heavy head today? Shake it off and start again. Self discipline is also knowing when to let go.

I carried that cloud for days. Turns out it was never mine to keep.

Save this for tomorrow.

#motivation #selfdiscipline #mentalhealth #comeback #positivity"""
def frame(t):
    S=Sk(t); gy=1300
    if t<2.2:
        S.ground(gy); cloud(S,330,690,340,t,True); bear_front(S,330,gy,430,"sad",(0,0.5)); S.text(230,["HEAVY HEAD?"],170)
    elif t<3.5:
        bear_front(S,W/2,2500,1900,"tired",(0,0.3)); S.text(300,["ALL WEEK."],180)
    elif t<5.9:
        u=(t-3.5)/2.4; S.ground(gy); sh=18*math.sin(t*36)*(1-0.5*ease(u))
        l=ease((u-0.25)/0.6); cloud(S,330+l*760,690-l*120,340,t,l<0.5)
        bear_front(S,330+sh,gy,430,"neutral" if u<0.7 else "hopeful",(0,0)); S.text(230,["GIVE IT A SHAKE."],140)
    elif t<7.1:
        bear_front(S,W/2,2500,1900,"happy",(0,-0.2)); S.text(300,["THERE YOU GO."],160)
    else:
        S.ground(gy); sun(S,820,700,64,1); flower(S,640,gy,1.0,30); flower(S,980,gy,1.0,26)
        bear_front(S,330,gy,430,"happy",(0.5,-0.2)); S.text(230,["YOU CAN SHAKE","IT OFF."],150)
    return S.out()
