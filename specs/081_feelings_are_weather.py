import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset, run
DUR = 9.6
CAPTION = """Feelings are weather, not who you are. A kinder mindset starts there.

Storms pass. You're still the same sky.

#mindset #healing #hope #mentalhealth"""
def frame(t):
    S=Sk(t); gy=1300
    if t<2.0:            # MEDIUM: rain over him
        S.ground(gy); cloud(S,440,760,440,rain_t=t); bear_side(S,420,gy,480,FLOOR_SIT,1,"sad"); S.text(300,["STORMY?"],190)
    elif t<3.3:          # CLOSE
        bear_front(S,W/2,2500,1900,"sad",(0.0,-0.7)); S.text(300,["IT POURS."],185)
    elif t<5.0:          # MEDIUM: the cloud moves on
        S.ground(gy); u=ease((t-3.3)/1.7); cloud(S,lerp(440,1350,u),760,440,rain_t=t,raining=u<0.3)
        bear_side(S,420,gy,480,FLOOR_SIT,1,"sad" if u<0.5 else "neutral"); S.text(300,["THEN IT MOVES."],165)
    elif t<6.3:          # CLOSE
        bear_front(S,W/2,2500,1900,"hopeful",(0.8,-0.6)); S.text(300,["BLUE SKY."],185)
    else:                # MEDIUM: sun, arms up
        S.ground(gy); sun(S,860,720,72,ease((t-6.3)/1.0)); bear_side(S,420,gy,480,mix(FLOOR_SIT,STAND,ease((t-6.5)/0.7)) if t<7.5 else mix(STAND,ARMS_UP,ease((t-7.9)/0.8)),1,"happy")
        S.text(240,["FEELINGS ARE","WEATHER."],170)
    return S.out()
