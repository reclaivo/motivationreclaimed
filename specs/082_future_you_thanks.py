import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset, run
DUR = 9.6
CAPTION = """Do one tiny habit today, and let future you say thank you.

Not a big change. One block, then another.

Save this for tomorrow.

#habits #consistency #selfimprovement #progress"""
TILT=(0.02,-0.03,0.025,-0.02,0.015)
def stack(S,x,gy,w,h,n):
    for i in range(n): block(S,x+(i%2)*6,gy-h/2-i*h,w,h,TILT[i%5])
def frame(t):
    S=Sk(t); gy=1300
    if t<2.0:            # MEDIUM: one block, a small task
        S.ground(gy); stack(S,820,gy,200,120,1); bear_side(S,330,gy,480,STAND,1,"tired"); S.text(300,["TINY TASK?"],185)
    elif t<3.2:          # CLOSE
        bear_front(S,W/2,2500,1900,"neutral",(0.6,0.3)); S.text(300,["JUST ONE."],190)
    elif t<5.0:          # MEDIUM: places one more
        S.ground(gy); stack(S,820,gy,200,120,2 if t>4.2 else 1)
        bear_side(S,lerp(330,470,ease((t-3.2)/0.8)),gy,480,KNEEL if 3.9<t<4.5 else (walk(t*5,18) if t<3.9 else STAND),1,"neutral" if t<4.5 else "hopeful")
        S.text(300,["THERE."],190)
    elif t<6.4:          # WIDE: days pass
        g=1100; S.ground(g,0,W,0.7); stack(S,850,g,110,64,2+int((t-5.0)/0.5)); moon(S,300,720,60)
        bear_side(S,lerp(300,560,(t-5.0)/1.4),g,180,walk(t*6,14),1,"neutral"); S.text(300,["DAYS PASS."],185)
    else:                # MEDIUM: tall stack, arms up
        S.ground(gy); stack(S,830,gy,200,120,5); bear_side(S,380,gy,480,mix(STAND,ARMS_UP,ease((t-6.9)/0.8)),1,"happy"); S.text(220,["FUTURE YOU","SAYS THANKS."],160)
    return S.out()
