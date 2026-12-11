import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset
DUR = 9.6
CAPTION = """Too much mess? Start with one corner. That is how motivation actually begins.

Looked at the whole room and froze. Slid two blocks into one corner. It was enough to start.

Save this for a messy day.

#motivation #consistency #habits #mentalhealth #progress"""
BW=130; WALL=1000
REACH=dict(STAND,lean=14,head=6,thF=14,shF=0,thB=-14,shB=-18,uaF=48,faF=86,uaB=40,faB=80)
def hand(x,gy,h,P,f=1):
    J=joints(P,f); u=h/560.0; return (x+J['hF'][0]*u, gy+(J['hF'][1]-ground_offset(J))*u)
X0=480; GY=1300; HX0=hand(X0,GY,480,REACH)[0]
B0=HX0+BW/2+50; A_END=WALL-12-BW/2; D=(A_END-BW-BW/2)-HX0
def blocks(k):
    hx=HX0+k*D; B=max(B0,hx+BW/2); return B,B+BW
def mess(S,gy):
    for x,y,w,h,a in ((110,gy-58,120,116,0.5),(240,gy-52,112,104,-0.4),(370,gy-50,100,100,0.15)): block(S,x,y,w,h,a)
def frame(t):
    S=Sk(t); gy=GY
    if t<2.0:
        S.ground(gy); S.shape([(WALL,gy),(W+60,gy),(W+60,gy-330),(WALL,gy-330)]); mess(S,gy)
        B,A=blocks(0); block(S,B,gy-50,BW,100,0); block(S,A,gy-50,BW,100,0)
        bear_side(S,X0,gy,480,STAND,1,"tired"); S.text(280,["SO MUCH","MESS?"],170)
    elif t<3.3:
        bear_front(S,W/2,2500,1900,"sad",(0.5,0.6)); S.text(300,["ONE CORNER."],170)
    elif t<6.0:
        S.ground(gy); S.shape([(WALL,gy),(W+60,gy),(W+60,gy-330),(WALL,gy-330)]); mess(S,gy)
        u=(t-3.3)/2.7; k=ease((u-0.2)/0.7); B,A=blocks(k)
        block(S,B,gy-50,BW,100,0); block(S,A,gy-50,BW,100,0)
        bear_side(S,X0+k*D,gy,480,mix(STAND,REACH,ease(u/0.2)),1,"neutral"); S.text(300,["SLIDE IT OVER."],150)
    elif t<7.2:
        bear_front(S,W/2,2500,1900,"hopeful",(0.6,0.2)); S.text(300,["THERE."],190)
    else:
        S.ground(gy); S.shape([(WALL,gy),(W+60,gy),(W+60,gy-330),(WALL,gy-330)]); mess(S,gy)
        B,A=blocks(1); block(S,B,gy-50,BW,100,0); block(S,A,gy-50,BW,100,0)
        bear_side(S,560,gy,480,FLOOR_SIT,1,"happy")
        if t>8.0: star(S,(B+A)/2,gy-300,40)
        S.text(240,["ONE CORNER","IS A START."],165)
    return S.out()
