# the field of lids in order: no chance colours. Every lid gets the average picture of the colour it should have, its own shine stays
import numpy as np,cv2
P=.965; NX,NY=68,51; KS=['teal','teal2','teal3','vio','vio2','ink','lil']
def ringmask(x,y):
    r=np.hypot(x,y); a=np.degrees(np.arctan2(-y,x))%360; R=21.5; w=6.9; a0,a1=.62*180,.12*180+360; ins=(np.abs(r-R)<w); t=((a-a0)%360)/(a1-a0); on=ins&(t<=1); t=np.where(((a-a0)%360)>(a1-a0+360)/2,0,t)
    for e in (a0,a1): on|=(np.hypot(x-R*np.cos(np.radians(e)),y+R*np.sin(np.radians(e)))<w)
    return on,np.clip(t,0,1)
_S={}
def field(NX=NX,NY=NY):
    """the same dice as in zm.py: colour, shift and place on the ring of every lid"""
    if (NX,NY) in _S: return _S[NX,NY]
    RG=np.random.default_rng(5); K=np.zeros((2*NY+1,2*NX+1),int); G=np.zeros((2*NY+1,2*NX+1,2)); U=-np.ones((2*NY+1,2*NX+1))
    for j in range(-NY,NY+1):
        for i in range(-NX,NX+1):
            on,tt=ringmask(np.array(float(i)),np.array(float(j))); r=RG.random()
            if i==0 and j==0: k='vio'
            elif bool(on): u=float(tt); k='vio' if r<.62-.5*u else 'vio2' if r<.95-.75*u else 'ink'; U[j+NY,i+NX]=u
            else: k='teal' if r<.46 else 'teal2' if r<.74 else 'teal3' if r<.965 else 'lil'
            g=(0,0) if i==0 and j==0 else RG.normal(0,.012,2); G[j+NY,i+NX]=g; RG.normal(0,.006)
            if i or j: RG.normal(0,.026,2)
            RG.uniform(0,6.28); K[j+NY,i+NX]=KS.index(k)
    _S[NX,NY]=(K,G,U); return _S[NX,NY]
_P={}
def paints(up):
    """mean colour of a teal and of a lilac lid, from the picture where there are thousands of them"""
    if up in _P: return _P[up]
    from look import load
    a=load('/home/claude/work/film/mac/%s/0004.exr'%('pzm' if up else 'zm')); K,G,U=field(82,103) if up else field(68,51); NX,NY=(82,103) if up else (68,51); W=width(4,up); h,w=a.shape[:2]; X=((np.arange(w)+.5)/w-.5)*W; Y=(.5-(np.arange(h)+.5)/h)*W*h/w; X,Y=np.meshgrid(X,Y); I=np.clip(np.round(X/P).astype(int),-NX,NX); J=np.clip(np.round(Y/P).astype(int),-NY,NY); k=K[J+NY,I+NX]; r=np.hypot(X-I*P,Y-J*P)<.27; _P[up]=tuple(a[(k==q)&r].mean(0).astype(np.float32) for q in (0,6)); return _P[up]
def tidy(a,W,keep=.22):
    """a: raw picture, W: how many units it is wide. The upright set has more lids"""
    NX,NY=(82,103) if a.shape[0]>a.shape[1] else (68,51)
    K,G,U=field(NX,NY); h,w=a.shape[:2]; X=((np.arange(w,dtype=np.float32)+.5)/w-.5)*W; Y=(.5-(np.arange(h,dtype=np.float32)+.5)/h)*W*h/w; X,Y=np.meshgrid(X,Y); I=np.clip(np.round(X/P).astype(int),-NX,NX); J=np.clip(np.round(Y/P).astype(int),-NY,NY); k=K[J+NY,I+NX]; u=U[J+NY,I+NX]; g=G[J+NY,I+NX]; dx=X-I*P-g[...,0]; dy=Y-J*P-g[...,1]; mid=(I==0)&(J==0)
    px=P/W*w; n=int(np.clip(px*1.0,12,160)); s=(n-1)/(P*1.10); gx=np.clip((dx+P*.55)*s,0,n-1.001); gy=np.clip((dy+P*.55)*s,0,n-1.001); ix,iy=gx.astype(int),gy.astype(int); fx,fy=gx-ix,gy-iy; M={}
    corners=[(0,0,(1-fx)*(1-fy)),(1,0,fx*(1-fy)),(0,1,(1-fx)*fy),(1,1,fx*fy)]
    for q in range(7):
        m=(k==q)&~mid
        if m.sum()<n*n*.8: continue
        A=np.zeros((n*n,3)); Z=np.zeros(n*n)
        for ox,oy,wt in corners: id_=((iy+oy)*n+ix+ox)[m]; np.add.at(A,id_,np.minimum(a[m],3.)*wt[m][:,None]); np.add.at(Z,id_,wt[m])
        M[q]=(A/np.maximum(Z,1e-4)[:,None]).reshape(n,n,3).astype(np.float32); bad=Z.reshape(n,n)<.05
        if bad.any(): M[q][bad]=M[q][~bad].mean(0)
    at=lambda T:sum(T[iy+oy,ix+ox]*wt[...,None] for ox,oy,wt in corners).astype(np.float32); o=a.copy(); inn=(lambda q:q*q*(3-2*q))(np.clip((.462-np.hypot(dx,dy))/.045,0,1)).astype(np.float32)[...,None]; ST={q:at(t) for q,t in M.items()}
    for q in (1,2,6):
        m=(k==q)&~mid
        if W<4.6:   # only a few lids are in the picture: the odd one is dyed, the rest stay as they were shot
            if q==6 and m.any(): T,L_=paints(h>w); y=np.clip(a/L_,0,6); d=T*y; hi=np.clip((y.min(-1,keepdims=True)-1.25)/1.2,0,1); o[m]=(a*(1-inn)+(d*(1-hi)+a*hi)*inn)[m]
        elif q in M: o[m]=(a*(1-inn)+ST[0]*inn)[m] if q==6 else o[m]+((ST[0]-ST[q])*(1-keep)*inn)[m]
    if 3 in M and 5 in M:   # the ring runs smoothly from violet into the deep end of it
        e=np.clip(u,0,1); e=(e*e*(3-2*e)*.62)[...,None]; vi=ST[3]*.5+ST.get(4,ST[3])*.5; to=vi*(1-e)+ST[5]*e
        for q in (3,4,5):
            if q in M: m=(k==q)&~mid&(u>=0); o[m]+=((to-ST[q])*(1-keep*.6)*inn)[m]
    if W<14:   # the floor between the lids has no dust on it
        r=int(round(2560/w*0+max(5,w/2560*(17 if W<2 else 11 if W<6 else 7))))|1; e=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(r,r)); f=np.dstack([cv2.GaussianBlur(cv2.morphologyEx(o[...,i].astype(np.float32),cv2.MORPH_OPEN,e),(0,0),r*.22) for i in range(3)]); fl=(lambda q:q*q*(3-2*q))(np.clip((np.hypot(dx,dy)-.415)/.03,0,1)).astype(np.float32)[...,None]; o=o*(1-fl)+np.minimum(f,o)*fl
    return np.maximum(o,.0005).astype(np.float32)
def width(level,up): return (1.10*81*(1560/720)*.8 if level==4 else 1.10*3**level) if up else 1.42*3**level
