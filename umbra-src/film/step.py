# one running step, as numbers. t in milliseconds from the first touch; millimetres; radians
import numpy as np
try: from scipy.interpolate import PchipInterpolator as P
except ImportError: from plain import Pchip as P
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
K=dict( # keyed on a midfoot striker at 3:00 per kilometre
 z=P([-60,-30,-12,0,30,60,110,150,178,200,230,333],[66,33,13.2,0,0,0,0,0,0,13,42,120]),     # height of the lowest point of the sole
 sink=P([-60,0,10,30,60,110,150,172,183,333],[0,0,2.6,4.2,5.0,5.0,4.4,3.0,0,0]),          # how far the ground pushes into the soft rocker
 x=P([-60,-30,0,14,40,110,150,183,230,333],[-52,-25,-3,0,0,0,3,14,60,240]),            # forward travel over the ground
 pitch=P([-60,-30,0,12,60,105,135,160,183,230,333],[.100,.075,.034,0,0,0,-.10,-.33,-.62,-.95,-.70]), # toe up is positive
 roll=P([-60,-30,0,14,60,150,333],[-.17,-.16,-.13,0,0,.02,0]),                         # the outer edge comes down first
 give=P([-60,0,8,25,48,75,110,150,176,183,333],[0,0,1.4,5.2,8.6,9.3,8.2,4.4,.7,0,0]),
 cop=P([-60,0,20,60,110,150,183,333],[108,112,118,142,176,212,236,236]),                # centre of pressure
 flat=P([-60,0,14,60,140,183,333],[0,0,.55,.8,.9,.2,0]),
 shin=P([-60,-30,0,30,60,110,150,183,230,333],[-.10,-.05,.02,.10,.20,.38,.55,.68,.80,.9]),
 toe=P([-60,110,150,176,190,333],[0,0,.16,.34,.05,0]))
def pose(t): return {k:float(f(np.clip(t,-60,333))) for k,f in K.items()}
def frames_a(n=96):
    """scroll position -> time: slow through the splash, faster at the ends"""
    u=np.linspace(0,1,n); t=P([0,.12,.30,.62,.84,1],[-26,-9,3,24,44,66])(u); return t
if __name__=='__main__':
    for t in (-26,-10,0,8,20,48,75,120,150,176,183,230,333): print(t,{k:round(v,3) for k,v in pose(t).items()})
    print(frames_a().round(1))
