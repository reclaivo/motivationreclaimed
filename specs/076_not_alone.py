import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset
DUR = 9.6
CAPTION = """Feeling alone? Keep your mindset soft. You're not as alone as it feels.

Even the quiet nights have a light somewhere.

Send this to someone who needs it.

#mindset #motivation #hope #mentalhealth"""
def frame(t):
    S=Sk(t); gy=1300
    if t<2.0:            # WIDE: alone under the moon
        g=1100; S.ground(g,0,W,0.7); moon(S,860,740,70)
        bear_side(S,lerp(150,520,t/2.0),g,180,walk(t*5,14),1,"sad"); S.text(300,["FEELING","ALONE?"],165)
    elif t<3.3:          # CLOSE
        bear_front(S,W/2,2500,1900,"sad",(0.6,0.5)); S.text(300,["SO QUIET."],180)
    elif t<5.0:          # MEDIUM: a small star appears
        S.ground(gy); bear_side(S,330,gy,480,FLOOR_SIT,1,"sad" if t<4.2 else "neutral")
        k=ease((t-3.7)/0.9)
        if k>0: star(S,700,1000,10+38*k)
        S.text(300,["WHAT'S THAT?"],160)
    elif t<6.3:          # CLOSE
        bear_front(S,W/2,2500,1900,"hopeful",(0.8,-0.4)); S.text(300,["A STAR."],190)
        for x,y,r in ((130,660,28),(950,620,34)): star(S,x,y,r)
    elif t<8.0:          # WIDE: it follows him
        g=1100; S.ground(g,0,W,0.7); moon(S,860,700,60); u=(t-6.3)/1.7; x=lerp(200,680,u)
        bear_side(S,x,g,180,walk(t*6,14),1,"happy"); star(S,x+150,840+8*math.sin(t*5),26); S.text(300,["IT FOLLOWS."],175)
    else:                # MEDIUM: warm and calm together
        S.ground(gy); moon(S,860,760,80); bear_side(S,330,gy,480,STAND,1,"happy"); star(S,620,900+8*math.sin(t*5),50)
        S.text(240,["YOU'RE NOT","ALONE."],180)
    return S.out()
