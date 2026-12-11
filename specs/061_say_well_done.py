import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset
DUR = 9.6
CAPTION = """Nobody clapped. Say well done to yourself anyway.

I climbed my own small stairs today with nobody there. Gave myself a star. That counts.

Follow for more.

#motivation #selfimprovement #positivity #progress #youvegotthis"""
def top(x,x0,sw,sh,n):
    s=(x-x0)/sw
    if s<=0: return 0
    if s>=n: return n*sh
    i=int(s); f=s-i; return sh*(i+ease(min(1,f*3)))
def frame(t):
    S=Sk(t)
    if t<2.4:
        g=1150; x0,n,sw,sh=520,3,140,48; S.ground(g,0,W,0.8); stairs(S,x0,g,n,sw,sh)
        x=lerp(110,x0+n*sw-80,ease(t/2.2)); y=g-top(x+10,x0,sw,sh,n)
        bear_side(S,x,y,210,walk(t*6,22),1,"neutral"); S.text(300,["NO APPLAUSE?"],170)
    elif t<3.7:
        bear_front(S,W/2,2500,1900,"tired",(0.3,0.6)); S.text(300,["NOBODY HERE."],165)
    elif t<6.0:
        gy=1300; S.ground(gy); u=t-3.7; a=min(1,u/0.35)
        bear_side(S,W/2,gy,500,mix(STAND,ARMS_UP,ease(a)),1,"happy" if u>0.3 else "neutral")
        for i,(x,y,r) in enumerate(((190,800,40),(540,680,52),(880,800,40))):
            if u>0.5+i*0.45: star(S,x,y,r)
        S.text(230,["WELL DONE,","ME."],170)
    elif t<7.2:
        bear_front(S,W/2,2500,1900,"happy",(0,-0.2)); S.text(300,["SO PROUD."],180)
    else:
        gy=1300; S.ground(gy); u=t-7.2; x=300+110*u; sun(S,W-200,720,56,1)
        bear_side(S,x,gy,500,walk(u*5.5,20),1,"happy"); S.text(250,["BE PROUD","ANYWAY."],175)
    return S.out()
