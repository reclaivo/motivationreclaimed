import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset, run
DUR = 9.6
CAPTION = """You've cleared harder things than this. Remember that when your motivation dips.

I forget on bad days. So I wrote it down.

Send this to someone who needs it.

#motivation #mentalstrength #comeback #youvegotthis"""
def jumpx(t0,t):   # (x, lift, run?) for the hop over the wall
    return None
def frame(t):
    S=Sk(t); gy=1300
    if t<2.0:            # MEDIUM: a low wall ahead
        S.ground(gy); wall(S,640,gy,100,110); bear_side(S,lerp(150,300,ease(t/2.0)),gy,480,walk(t*5,20),1,"neutral"); S.text(300,["ANOTHER WALL."],170)
    elif t<3.2:          # CLOSE
        bear_front(S,W/2,2500,1900,"neutral",(0.8,-0.3)); S.text(300,["JUMP."],190)
    elif t<5.0:          # MEDIUM: run up and over
        S.ground(gy); wall(S,640,gy,100,110); u=(t-3.2)/1.8
        if u<0.4: x=lerp(200,420,u/0.4); lift=0; P=run(t*10.5)
        else:
            v=(u-0.4)/0.6; x=lerp(420,940,v); lift=280*math.sin(math.pi*v); P=mix(run(t*10.5),ARMS_UP,0.5*math.sin(math.pi*v))
        bear_side(S,x,gy-lift,480,P,1,"neutral"); S.text(300,["UP AND OVER."],170)
    elif t<6.3:          # CLOSE
        bear_front(S,W/2,2500,1900,"happy",(0.5,-0.3)); S.text(300,["OVER IT."],185)
    else:                # WIDE: the bigger ones behind him
        g=1100; S.ground(g,0,W,0.7); wall(S,90,g,120,430); wall(S,300,g,100,320)
        f=1 if t<7.4 else -1; P=mix(STAND,ARMS_UP,ease((t-8.0)/0.7))
        bear_side(S,800,g,180,P,f,"happy"); S.text(240,["YOU'VE CLEARED","BIGGER."],160)
    return S.out()
