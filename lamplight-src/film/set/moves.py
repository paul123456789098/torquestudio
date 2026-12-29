# the moves between the places: where everything is at every moment
import math
from mathutils import Vector
import film as FI
from film import SH,LC,TURN,CELL,MIX,AIM,cam,setcam,lights,aim,reels,D2R
import json as _j,os as _o
U=_j.load(open(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'frames.json'))); N={k:len(v) for k,v in U.items()}      # where the frames of every move stand
ss=lambda x: (lambda t:t*t*(3-2*t))(max(0,min(1,x)))
def lin(a,b,t): return a+(b-a)*t
def lg(a,b,t): return math.exp(lin(math.log(a),math.log(b),t))
def pol(k,near):
    """a place as seen from the machine: direction to it, distance, height"""
    c=cam(k); x,y=LC.x-c['p'][0],LC.y-c['p'][1]; az=math.degrees(math.atan2(y,x))
    while az-near>180: az-=360
    while az-near<-180: az+=360
    yaw=c['yaw']
    while yaw-az>180: yaw-=360
    while yaw-az<-180: yaw+=360
    return dict(az=az,r=math.hypot(x,y),h=c['p'][2],aim=yaw-az,pit=c['pit'],mm=c['mm'],sx=c['sx'],sy=c['sy'],f=c['f'],N=c['N'])
def ch(v,K):
    """smooth curve through values K=[(s,value)..]"""
    K=sorted(K); n=len(K)
    if v<=K[0][0]: return K[0][1]
    if v>=K[-1][0]: return K[-1][1]
    i=max(j for j in range(n) if K[j][0]<=v); (x0,y0),(x1,y1)=K[i],K[i+1]; h=x1-x0; d=lambda j:(K[j+1][1]-K[j][1])/(K[j+1][0]-K[j][0])
    def m(j):
        if j==0: return d(0)
        if j==n-1: return d(n-2)
        a,b=d(j-1),d(j); return 0 if a*b<=0 else 2*a*b/(a+b)
    t=(v-x0)/h; return (2*t**3-3*t**2+1)*y0+(t**3-2*t**2+t)*h*m(i)+(-2*t**3+3*t**2)*y1+(t**3-t**2)*h*m(i+1)
Z=dict(H=pol('H',30)); Z['V']=pol('V',Z['H']['az']); Z['C']=pol('C',Z['V']['az']); Z['G']=pol('G',Z['C']['az']); Z['R']=pol('R',Z['G']['az']); Z['M']=pol('M',Z['R']['az']); Z['T']=pol('T',Z['M']['az']); Z['F']=pol('F',Z['T']['az']+100)
TN=dict(H=TURN['H']); 
for a,b in ('HV','VC','CG','GR','RM','MT','TF','FX'):
    t=TURN[b]
    while t-TN[a]>180: t-=360
    while t-TN[a]<-180: t+=360
    TN[b]=t
W0=[1.6]+[.05]*7; W7=[.45]*7+[1.6]                                    # windows when the camera comes to the wall and when it leaves
def at(A,B,s):
    """state of the film between the places A and B"""
    k=A+B; o={}
    if k!='FX':
        a,b=Z[A],Z[B]; c={q:lin(a[q],b[q],s) for q in a}; c['r']=lg(a['r'],b['r'],s); c['f']=lg(a['f'],b['f'],s); c['N']=lg(a['N'],b['N'],s); c['mm']=lg(a['mm'],b['mm'],s)
        if k=='HV': c['r']-=.45*math.sin(math.pi*s); c['h']+=.30*math.sin(math.pi*s)
        if k=='CG': c['h']=ch(s,[(0,a['h']),(.35,1.55),(.75,.72),(1,b['h'])]); c['r']-=.35*math.sin(math.pi*s); c['f']=ch(s,[(0,a['f']),(.6,3.2),(1,b['f'])])
        if k=='GR': c['h']=ch(s,[(0,a['h']),(.5,1.55),(1,b['h'])]); c['r']-=1.0*math.sin(math.pi*s)
        if k=='RM': c['aim']=lin(a['aim'],b['aim'],ss(s)); c['pit']=ch(s,[(0,a['pit']),(.45,-9),(1,b['pit'])])
        if k=='MT': c['h']=ch(s,[(0,a['h']),(.45,1.98),(.86,1.60),(1,b['h'])]); c['pit']=ch(s,[(0,a['pit']),(.45,-2),(1,b['pit'])]); c['r']=lg(a['r'],b['r'],s); c['f']=ch(s,[(0,a['f']),(.45,4.2),(.72,4.6),(1,b['f'])]) if s<.72 else lg(4.6,b['f'],ss((s-.72)/.28)); c['mm']=ch(s,[(0,a['mm']),(.5,34),(1,b['mm'])]); c['aim']=ch(s,[(0,a['aim']),(.55,-1),(1,b['aim'])])
        if k=='TF': c['r']=ch(s,[(0,a['r']),(.10,5.35),(.45,2.75),(.62,2.75),(1,b['r'])]); c['h']=ch(s,[(0,a['h']),(.07,1.42),(.45,3.35),(1,b['h'])]); c['pit']=ch(s,[(0,a['pit']),(.45,-14),(.75,-6),(1,0)]); c['f']=lg(a['f'],4.6,ss(s/.16)) if s<.16 else ch(s,[(.16,4.6),(.5,2.7),(1,b['f'])]); c['mm']=ch(s,[(0,a['mm']),(.4,24),(1,b['mm'])]); c['sx']=lin(0,b['sx'],ss((s-.4)/.6)); c['sy']=lin(0,b['sy'],ss((s-.4)/.6)); c['aim']=ch(s,[(0,a['aim']),(.45,-4),(1,b['aim'])])
        x=D2R(c['az']); c['p']=(LC.x-c['r']*math.cos(x),LC.y-c['r']*math.sin(x),c['h']); c['yaw']=c['az']+c['aim']
    else:
        a,b=cam('F'),cam('X'); e=lin(s,ss(s),.35); c={q:lin(a[q],b[q],e) for q in('mm','sx','sy','f','N')}; c['sx']=lin(a['sx'],0,ss(s/.6)); c['sy']=lin(a['sy'],0,ss(s/.6)); c['p']=tuple(ch(s,K) for K in([(0,a['p'][0]),(.40,-16.2),(1,b['p'][0])],[(0,a['p'][1]),(.40,-13.6),(1,b['p'][1])],[(0,a['p'][2]),(.40,9.0),(1,b['p'][2])])); c['yaw']=lin(a['yaw'],b['yaw'],lin(s,ss(s),.6)); c['pit']=ch(s,[(0,0),(.45,-24),(1,b['pit'])]); c['f']=lg(a['f'],b['f'],s)
    o['cam']=c; o['turn']=lin(TN[A],TN[B],ss(s) if k in('RM','MT','FX') else s)
    # drums: one picture on, the left one first
    d=(CELL[B]-CELL[A])/4
    if d<0: d+=1
    o['th']=[CELL[A]/4+d*ss((s-.18-.11*i)/.46) for i in range(3)]
    # throw
    ya,pa,ha,wa=AIM[A]; yb,pb,hb,wb=AIM[B]
    if k=='CG': yb-=360
    if k=='GR': ya-=360; yb-=0; yb=yb if yb<0 else yb-360
    if wa==0: ya,pa,ha=yb+24,pb,hb
    if wb==0: yb,pb,hb=ya-10,pa,ha
    w=lin(wa,wb,s) if wa and wb else (wb*ss((s-.30)/.45) if wb else wa*(1-ss(s/.55))); e=ss(s); o['aim']=(lin(ya,yb,e),lin(pa,pb,e),lin(ha,hb,e),w) if k!='FX' else (*AIM['X'][:3],AIM['X'][3]*ss((s-.35)/.55)); o['four']=k=='FX'
    m={}
    for g in set(MIX[A])|set(MIX[B]): m[g]=lin(MIX[A].get(g,0),MIX[B].get(g,0),ss(s))
    if k=='TF':
        for i in range(8): m['w%d'%i]=lin(MIX['T'].get('w%d'%i,0),W0[i],ss((s-.35-.04*i)/.35))
    if k=='FX':
        for i in range(8): m['w%d'%i]=lin(W7[i],MIX['X'].get('w%d'%i,1),ss(s))
    if k=='MT':
        for i in range(8): m['w%d'%i]=MIX['T'].get('w%d'%i,0)*ss(s/.4)
    o['mix']=m; o['coins']=None if k in('HV','VC') else (max(0,(s-.10)/.90)*128 if k=='CG' else 130); return o
def put(F,o):
    import coins as CN
    F.E.rotation_euler=(0,0,D2R(o['turn'])); reels(F,o['th']); aim(F,*o['aim'],o['th'],bounce=not o['four']); lights(F,**o['mix'])
    if getattr(F,'coins',None): CN.show(F,F.coins,o['coins'])
    setcam(o['cam']); FI.bpy.context.view_layer.update()
def meta(o):
    """what the page has to know about a frame"""
    c=FI.bpy.context.scene.camera; k=c.data; return dict(p=[round(v,5) for v in c.matrix_world.translation],m=[[round(v,6) for v in r[:3]] for r in list(c.matrix_world)[:3]],mm=round(k.lens,4),sx=round(k.shift_x,5),sy=round(k.shift_y,5),turn=round(o['turn'],4),th=[round(v,5) for v in o['th']],aim=[round(v,4) for v in o['aim']],four=o['four'])
