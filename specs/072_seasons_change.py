import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset
DUR = 9.6
CAPTION = """I keep telling myself hard seasons end. Consistency is how I wait. 🌱

Winter doesn't last. Keep walking.

Save this for tomorrow.

#motivation #consistency #patience #hope"""
def snow(S,t,amount):
    r=np.random.default_rng(5); xs=r.uniform(30,1050,70); ys=r.uniform(0,1,70); sp=r.uniform(0.25,0.5,70)
    for i in range(int(70*amount)):
        y=520+((ys[i]+t*sp[i])%1)*780; x=xs[i]+math.sin(t*2+i)*14
        S.stroke([(x-9,y),(x+9,y)],2,0.5,1,a=210); S.stroke([(x,y-9),(x,y+9)],2,0.5,1,a=210)
FX=(560,690,820,950)
def frame(t):
    S=Sk(t); gy=1300
    if t<2.0:            # MEDIUM: snow, a tiny sprout waits
        snow(S,t,1.0); S.ground(gy); plant(S,830,gy,0.0); bear_side(S,300,gy,480,STAND,1,"sad"); S.text(300,["COLD SEASON?"],150)
    elif t<3.3:          # CLOSE
        bear_front(S,W/2,2500,1900,"tired",(0.5,0.6)); S.text(300,["IT'S LONG."],180)
    elif t<5.0:          # WIDE: keeps walking in the snow
        g=1100; snow(S,t,0.8); S.ground(g,0,W,0.7); bear_side(S,lerp(150,560,(t-3.3)/1.7),g,180,walk(t*6,14),1,"tired"); S.text(300,["ONE DAY..."],180)
    elif t<6.6:          # MEDIUM: snow stops, sun, flowers
        u=(t-5.0)/1.6; snow(S,t,max(0,0.5-u)); S.ground(gy)
        if u>0.15: sun(S,830,790,80,ease((u-0.15)/0.85))
        for i,x in enumerate(FX): flower(S,x,gy,ease((u-0.3-i*0.1)/0.4),40)
        bear_side(S,300,gy,480,STAND,1,"hopeful"); S.text(300,["THEN SPRING."],170)
    elif t<7.7:          # CLOSE
        bear_front(S,W/2,2500,1900,"happy",(0.6,-0.3)); S.text(300,["WARM AGAIN."],180)
    else:                # MEDIUM: flowers everywhere
        S.ground(gy); sun(S,830,790,80,1)
        for x in FX: flower(S,x,gy,1.0,40)
        bear_side(S,300,gy,480,STAND,1,"happy"); S.text(240,["SEASONS","CHANGE."],175)
    return S.out()
