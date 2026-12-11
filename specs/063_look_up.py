import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset
DUR = 9.6
CAPTION = """Head down all week? Look up for a second. Mindset shifts when the view does.

I forgot how much sky there was. It was bigger than the problem.

Send this to someone who needs it.

#motivation #mindset #hope #positivity #dailymotivation"""
def sky(S,t,seed=5,n=14,y0=600,y1=1000,k=1.0):
    r=np.random.default_rng(seed)
    for i in range(n):
        x=r.uniform(80,1000); y=r.uniform(y0,y1); rr=r.uniform(14,30)*(0.75+0.25*math.sin(t*4+i))
        if i/n<k: star(S,x,y,rr)
def frame(t):
    S=Sk(t); gy=1300
    if t<2.1:
        S.ground(gy); x=250+120*t; bear_side(S,x,gy,500,dict(walk(t*3.4,16),head=40,lean=14),1,"tired"); S.text(300,["HEAD DOWN?"],180)
    elif t<3.4:
        bear_front(S,W/2,2500,1900,"tired",(0,0.9)); S.text(300,["JUST GROUND."],170)
    elif t<4.9:
        bear_front(S,W/2,2500,1900,"hopeful",(0,-0.9)); S.text(300,["LOOK UP."],190)
        u=t-3.4
        for i,(x,y,r) in enumerate(((120,780,26),(960,700,30),(210,980,18),(900,1000,22))):
            if u>0.3+i*0.25: star(S,x,y,r)
    elif t<7.0:
        g=1150; S.ground(g,0,W,0.8); u=t-4.9; sky(S,t,k=min(1,u/1.3)); moon(S,850,640,60)
        bear_side(S,430,g,200,STAND,1,"hopeful"); S.text(250,["SO MUCH","SKY."],170)
    else:
        sky(S,t,seed=9,n=10,y0=620,y1=900); bear_front(S,330,1300,430,"happy",(0.5,-0.7)); S.ground(1300)
        S.text(240,["THERE'S ALWAYS","LIGHT UP HERE."],140)
    return S.out()
