import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset, run
DUR = 9.6
CAPTION = """Cloudy for weeks? The sun didn't leave. It's just behind the grey.

I tell myself that on the heavy days. Somehow it helps.

Send this to someone who needs it.

#hope #motivation #positivity #healing #youvegotthis"""
def frame(t):
    S=Sk(t); gy=1300
    if t<2.0:            # MEDIUM: grey sky, a cloud covers
        S.ground(gy); cloud(S,W/2,620,460,t,False); bear_side(S,430,gy,480,STAND,1,"sad"); S.text(250,["SO GREY."],190)
    elif t<3.2:          # CLOSE
        bear_front(S,W/2,2500,1900,"sad",(0.5,-0.7)); S.text(300,["EVERY DAY?"],185)
    elif t<5.4:          # WIDE: the cloud drifts off, sun behind
        g=1100; S.ground(g,0,W,0.7); sun(S,780,640,60,ease((t-3.4)/1.2)); cloud(S,lerp(780,320,ease((t-3.4)/2.0)),700,420,t,False)
        bear_side(S,320,g,180,STAND,1,"neutral"); S.text(200,["THE SUN IS","STILL THERE."],150)
    elif t<6.6:          # CLOSE
        bear_front(S,W/2,2500,1900,"hopeful",(0.8,-0.8)); S.text(300,["THERE IT IS."],180)
    else:                # MEDIUM: warm
        S.ground(gy); sun(S,850,680,80,ease((t-6.6)/1.0)+1); bear_side(S,430,gy,480,mix(STAND,ARMS_UP,ease((t-7.4)/0.8)),1,"happy"); S.text(240,["STILL SHINING."],175)
    return S.out()
