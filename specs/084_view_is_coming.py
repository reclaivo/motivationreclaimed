import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset, run
DUR = 9.6
CAPTION = """Tired legs, still climbing. Discipline gets you to the view.

I almost turned back on the last few steps. Glad I didn't.

For enquiries: mr@reclaivo.com

#discipline #motivation #nevergiveup #consistency"""
X0,N,SW,SH=380,3,140,40
def H(s):
    if s<0: return 0
    i=math.floor(s); f=s-i; return SH*min(N,i+ease((f-0.6)/0.4)) if s<N else SH*N
def frame(t):
    S=Sk(t); gy=1300
    if t<2.0:            # MEDIUM: at the bottom of the stairs
        S.ground(gy); stairs(S,X0,gy,N,SW,SH); bear_side(S,230,gy,480,STAND,1,"tired"); S.text(300,["STILL CLIMBING?"],160)
    elif t<3.2:          # CLOSE
        bear_front(S,W/2,2500,1900,"tired",(0.4,-0.6)); S.text(300,["LEGS ACHE."],185)
    elif t<5.2:          # MEDIUM: climbs
        S.ground(gy); stairs(S,X0,gy,N,SW,SH); u=ease((t-3.2)/1.9); x=lerp(230,X0+N*SW-130,u); s=(x-X0)/SW
        bear_side(S,x,gy-H(s),480,walk(t*5,16) if u<0.98 else STAND,1,"neutral"); S.text(300,["ONE MORE."],185)
    elif t<6.4:          # CLOSE
        bear_front(S,W/2,2500,1900,"hopeful",(0.9,-0.3)); S.text(300,["SO BRIGHT."],185)
    else:                # MEDIUM: at the top, sunrise
        S.ground(gy); stairs(S,X0,gy,N,SW,SH); sun(S,960,780,52,ease((t-6.4)/1.2))
        bear_side(S,X0+N*SW-130,gy-SH*N,480,mix(STAND,ARMS_UP,ease((t-7.4)/0.8)),1,"happy"); S.text(240,["THE VIEW IS","COMING."],175)
    return S.out()
