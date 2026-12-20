import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset
DUR = 9.6
CAPTION = """Enough for today is a real kind of discipline.

Stopped when it got dark. Looked at what I'd built. Not bad.

For enquiries: mr@reclaivo.com

#discipline #motivation #habits #positivity"""
TILT=(0.02,-0.03,0.025,-0.02)
def stack(S,x,gy,w,h,n=4):
    for i in range(n): block(S,x+(i%2)*6,gy-h/2-i*h,w,h,TILT[i])
def stars(S,t,t0):
    for i,(x,y,r) in enumerate(((140,640,24),(930,600,30),(640,700,18),(1000,860,20))):
        if t>t0+i*0.25: star(S,x,y,r)
def frame(t):
    S=Sk(t); gy=1300
    if t<2.0:            # MEDIUM: a tall stack, he is worn out
        S.ground(gy); stack(S,800,gy,220,120); bear_side(S,330,gy,480,STAND,1,"tired"); S.text(300,["DONE YET?"],185)
    elif t<3.3:          # CLOSE
        bear_front(S,W/2,2500,1900,"tired",(0.5,0.5)); S.text(300,["I'M TIRED."],180)
    elif t<5.0:          # WIDE: night comes
        g=1100; S.ground(g,0,W,0.7); stack(S,850,g,110,60); moon(S,300,700,60); stars(S,t,3.6)
        bear_side(S,lerp(200,560,(t-3.3)/1.7),g,180,walk(t*6,14),1,"neutral"); S.text(300,["IT'S NIGHT."],180)
    elif t<6.4:          # CLOSE
        bear_front(S,W/2,2500,1900,"hopeful",(0.4,-0.7)); S.text(300,["IT'S ALRIGHT."],165)
        for x,y,r in ((130,660,28),(950,620,34)): star(S,x,y,r)
    else:                # MEDIUM: sits with the moon and what he built
        S.ground(gy); stack(S,830,gy,220,120); moon(S,300,720,85); stars(S,t,0)
        bear_side(S,520,gy,480,FLOOR_SIT,1,"happy")
        S.text(300,["LOOK AT IT."],185) if t<8.0 else S.text(240,["ENOUGH","FOR TODAY."],175)
    return S.out()
