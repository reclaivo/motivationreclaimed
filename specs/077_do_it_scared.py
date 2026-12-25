import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset, run
DUR = 9.6
CAPTION = """Scared is allowed. Do it anyway, that's how discipline starts.

It never fully goes away. You just get braver each time you open the door.

Save this for tomorrow.

#motivation #discipline #nevergiveup #mentalstrength"""
def door(S,x,gy,w,h,k=0.0):
    S.shape([(x-w/2-16,gy),(x+w/2+16,gy),(x+w/2+16,gy-h-16),(x-w/2-16,gy-h-16)],passes=2)
    if k<0.02:
        S.shape([(x-w/2,gy),(x+w/2,gy),(x+w/2,gy-h),(x-w/2,gy-h)],passes=2); S.ell(x+w/2-30,gy-h*0.45,9,9,WHITE,outline=False)
    else:
        S.fill([(x-w/2,gy),(x+w/2,gy),(x+w/2,gy-h),(x-w/2,gy-h)],WHITE)
        lw=w*(1-0.8*k); S.shape([(x-w/2,gy),(x-w/2+lw,gy-h*0.03*k),(x-w/2+lw,gy-h+h*0.03*k),(x-w/2,gy-h)],passes=2)
def frame(t):
    S=Sk(t); gy=1300
    if t<2.0:            # MEDIUM: a closed door, he hesitates
        S.ground(gy); door(S,820,gy,260,520); bear_side(S,300,gy,480,STAND,1,"sad"); S.text(300,["SCARED?"],190)
    elif t<3.3:          # CLOSE
        bear_front(S,W/2,2500,1900,"sad",(0.8,0.0)); S.text(300,["SO SCARED."],180)
    elif t<5.2:          # MEDIUM: steps up, opens it
        S.ground(gy); u=ease((t-3.3)/1.0); k=ease((t-4.2)/0.8)
        door(S,820,gy,260,520,k); bear_side(S,lerp(300,540,u),gy,480,walk(t*5,18) if u<0.98 else STAND,1,"neutral"); S.text(300,["JUST OPEN IT."],170)
    elif t<6.5:          # CLOSE
        bear_front(S,W/2,2500,1900,"hopeful",(0.9,-0.1)); S.text(300,["IT'S BRIGHT."],175)
    else:                # MEDIUM: arms up in the light
        S.ground(gy); door(S,820,gy,260,520,1.0); bear_side(S,540,gy,480,mix(STAND,ARMS_UP,ease((t-6.9)/0.8)),1,"happy"); S.text(240,["DO IT","SCARED."],185)
    return S.out()
