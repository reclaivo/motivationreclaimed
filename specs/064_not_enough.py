import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset
DUR = 9.6
CAPTION = """Not enough? Check behind you first. You are enough where you are.

Spent years jumping for a sign set too high. The one at my height was behind me all along.

Save this for tomorrow.

#motivation #selfimprovement #mentalstrength #personalgrowth #hope"""
def frame(t):
    S=Sk(t); gy=1300
    if t<2.5:
        S.ground(gy); sign(S,830,gy,"ENOUGH",72,h=600)
        a=(t%1.0); j=150*4*a*(1-a) if t>0.3 else 0
        bear_side(S,460,gy-j,480,mix(STAND,ARMS_UP,ease(min(1,j/40))),1,"tired"); S.text(250,["NOT","ENOUGH?"],165)
    elif t<3.8:
        bear_front(S,W/2,2500,1900,"sad",(0.6,-0.5)); S.text(300,["TOO FAR UP."],170)
    elif t<5.9:
        S.ground(gy); sign(S,170,gy,"ENOUGH",72,h=330); u=(t-3.8)/2.1; x=lerp(700,400,ease(u))
        bear_side(S,x,gy,480,walk(t*4.5,18),-1,"neutral" if u<0.8 else "hopeful"); S.text(300,["LOOK BEHIND."],170)
    elif t<7.1:
        bear_front(S,W/2,2500,1900,"happy",(-0.6,0)); S.text(300,["ALREADY."],190)
    else:
        S.ground(gy); sign(S,170,gy,"ENOUGH",72,h=330); sun(S,860,720,56,1)
        bear_side(S,420,gy,480,STAND,-1,"happy"); S.text(240,["YOU ARE","ENOUGH."],185)
    return S.out()
