import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset
DUR = 9.6
CAPTION = """The first step is the hardest part of any habit. Take it anyway.

Then the next one is easier.

Follow for more.

#motivation #habits #progress #youvegotthis"""
X0,N,SW,SH=470,3,200,70
def H(s,sh):   # height of the walker on a staircase, s = steps along (smooth at each edge)
    if s<0: return sh*ease((s+0.3)/0.3)
    i=math.floor(s); f=s-i; return sh*(i+1+ease((f-0.7)/0.3))
def frame(t):
    S=Sk(t); gy=1300
    if t<2.0:            # MEDIUM: looks up at the stairs
        S.ground(gy); stairs(S,X0,gy,N,SW,SH); bear_side(S,300,gy,480,STAND,1,"sad"); S.text(300,["TOO STEEP?"],180)
    elif t<3.2:          # CLOSE
        bear_front(S,W/2,2500,1900,"tired",(0.3,-0.8)); S.text(300,["SO MANY."],180)
    elif t<4.9:          # MEDIUM: just the first one
        S.ground(gy); stairs(S,X0,gy,N,SW,SH); a=ease((t-3.2)/0.8); b=ease((t-4.0)/0.7)
        x=lerp(lerp(230,440,a),570,b); g=gy-SH*b
        bear_side(S,x,g,480,walk(t*5,18) if (a<1 or 0<b<1) else STAND,1,"neutral" if b<1 else "hopeful"); S.text(300,["JUST THE FIRST."],150)
    elif t<6.1:          # CLOSE
        bear_front(S,W/2,2500,1900,"hopeful",(0.6,0.0)); S.text(300,["THAT WAS IT?"],160)
    elif t<7.8:          # WIDE: the rest, one at a time
        g=1100; sw,sh,x0=60,32,500; S.ground(g,0,W,0.7); stairs(S,x0,g,6,sw,sh)
        u=ease((t-6.1)/1.7); x=lerp(450,x0+5.4*sw,u); s=(x-x0)/sw
        bear_side(S,x,g-H(s,sh),180,walk(t*7,14),1,"hopeful"); S.text(300,["THEN THE NEXT."],155)
    else:                # MEDIUM: on step one, arms up
        S.ground(gy); stairs(S,X0,gy,N,SW,SH)
        bear_side(S,570,gy-SH,480,mix(STAND,ARMS_UP,ease((t-8.0)/0.8)),1,"happy"); S.text(300,["IT GETS","EASIER."],175)
    return S.out()
