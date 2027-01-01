import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset, run
DUR = 9.6
CAPTION = """Can't see what's ahead? Stack a little, climb a little. The view earns your patience.

One block at a time is a perfectly good plan.

Follow for more.

#motivation #patience #nevergiveup #mindset"""
def frame(t):
    S=Sk(t); gy=1300; wx=620; wh=520
    def garden(k):
        for x,kk in ((780,0.6),(860,0.9),(950,1.0),(1030,0.7)): flower(S,x,gy,k*kk,50)
    if t<2.0:            # MEDIUM: a big wall
        S.ground(gy); wall(S,wx,gy,90,wh); bear_side(S,360,gy,480,STAND,1,"sad"); S.text(300,["WHAT'S OVER","THERE?"],165)
    elif t<3.2:          # CLOSE
        bear_front(S,W/2,2500,1900,"tired",(0.9,-0.4)); S.text(300,["CAN'T SEE."],190)
    elif t<5.6:          # MEDIUM: blocks stack up, he climbs
        S.ground(gy); wall(S,wx,gy,90,wh)
        n=int((t-3.2)/0.6)
        for i in range(min(n,3)): block(S,470,gy-60-i*110,180,110,0)
        bear_side(S,300,gy,480,STAND,1,"neutral"); S.text(300,["A BLOCK","AT A TIME."],165)
    elif t<6.7:          # CLOSE
        bear_front(S,W/2,2500,1900,"hopeful",(0.9,-0.2)); S.text(300,["OH!"],200)
    else:                # MEDIUM: garden revealed, he on blocks
        S.ground(gy); wall(S,wx,gy,90,wh); garden(ease((t-6.7)/0.8))
        for i in range(3): block(S,470,gy-60-i*110,180,110,0)
        bear_side(S,470,gy-3*110,420,mix(STAND,ARMS_UP,ease((t-7.6)/0.8)),1,"happy"); S.text(170,["WORTH THE","CLIMB."],150)
    return S.out()
