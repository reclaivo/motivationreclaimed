"""Pose system for the rigged side view (angles in degrees from straight down, + = forward)."""
import math
def lerp(a, b, u): return a + (b - a) * u
def mix(a, b, k): return {key: lerp(a.get(key, 0), b.get(key, 0), k) for key in set(a) | set(b)}
STAND = dict(lean=0, thB=3, shB=3, thF=-3, shF=-3, uaB=-8, faB=-4, uaF=8, faF=10, head=0)
SIT = dict(lean=8, thB=88, shB=4, thF=84, shF=2, uaB=20, faB=60, uaF=25, faF=65, head=10)
SIT_SAD = dict(SIT, lean=24, head=30, uaB=50, faB=95, uaF=55, faF=100)
ARMS_UP = dict(STAND, uaB=-138, faB=-150, uaF=132, faF=150, head=-14)
def walk(p, amp=26):
    s = math.sin(p)
    return dict(lean=4, thB=amp * s, shB=amp * s - 18 * (0.5 + 0.5 * math.cos(p)), thF=-amp * s,
                shF=-amp * s - 18 * (0.5 - 0.5 * math.cos(p)), uaB=-amp * 0.9 * s, faB=-amp * 0.9 * s + 25,
                uaF=amp * 0.9 * s, faF=amp * 0.9 * s + 25, head=0)
def run(p): return dict(walk(p, 42), lean=14, faB=-38 * math.sin(p) + 80, faF=38 * math.sin(p) + 80)
