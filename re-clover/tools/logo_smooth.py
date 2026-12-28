# the traced logo has a wobbly outline: smooth it along the contour, keep real corners, fit few clean cubics
import re, numpy as np, cv2
from svgelements import Path, Close, Move
from scipy.ndimage import gaussian_filter1d as g1
old=open('/home/claude/w/old/body.html').read(); sym=re.search(r'<symbol id="lg".*?</symbol>',old,re.S).group(0); d=re.search(r' d="([^"]+)"',sym).group(1)
P=Path(d); subs=[]
for sp in P.as_subpaths():
    sp=Path(sp); pts=[]
    for seg in sp:
        if isinstance(seg,Move): pts.append((seg.end.x,seg.end.y)); continue
        n=max(2,int(seg.length()/.5)+1)
        for t in np.linspace(0,1,n+1)[1:]: q=seg.point(t); pts.append((q.x,q.y))
    p=np.array(pts); k=np.r_[True,np.hypot(*np.diff(p,axis=0).T)>1e-6]; p=p[k]
    if np.hypot(*(p[0]-p[-1]))<1e-6: p=p[:-1]
    q=np.vstack([p,p[:1]]); L=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; n=int(L[-1]/.5); s=np.linspace(0,L[-1],n,endpoint=False); subs.append(np.stack([np.interp(s,L,q[:,0]),np.interp(s,L,q[:,1])],1))
def corners(p,w=26,deg=48):
    # turning angle between chords of w samples on both sides, on a lightly smoothed contour
    q=g1(p,5,axis=0,mode='wrap'); a=q-np.roll(q,w,0); b=np.roll(q,-w,0)-q; ang=np.degrees(np.abs(np.arctan2(a[:,0]*b[:,1]-a[:,1]*b[:,0],(a*b).sum(1))))
    # sharpness: the same angle must be there on a short chord as well, otherwise it is just a round end
    w2=11; a2=q-np.roll(q,w2,0); b2=np.roll(q,-w2,0)-q; an2=np.degrees(np.abs(np.arctan2(a2[:,0]*b2[:,1]-a2[:,1]*b2[:,0],(a2*b2).sum(1))))
    c=[]; n=len(p); sc=np.where((ang>deg)&(an2>deg*.80),an2,0)
    while sc.max()>0:
        i=int(sc.argmax()); c.append(i); idx=np.arange(i-22,i+23)%n; sc[idx]=0
    return sorted(c)
def smooth_open(p,s):
    n=len(p)
    if n<8: return p
    m=min(int(4*s),n-1); a=2*p[0]-p[1:m+1][::-1]; b=2*p[-1]-p[-m-1:-1][::-1]; q=g1(np.vstack([a,p,b]),s,axis=0)[m:m+n]; q[0]=p[0]; q[-1]=p[-1]; return q
# Schneider curve fitting
def bez(c,t): t=t[:,None]; return (1-t)**3*c[0]+3*(1-t)**2*t*c[1]+3*(1-t)*t*t*c[2]+t**3*c[3]
def gen(p,u,t1,t2):
    b0=(1-u)**3; b1=3*u*(1-u)**2; b2=3*u*u*(1-u); b3=u**3; A1=t1*b1[:,None]; A2=t2*b2[:,None]; C=np.array([[ (A1*A1).sum(),(A1*A2).sum()],[(A1*A2).sum(),(A2*A2).sum()]]); T=p-(p[0]*(b0+b1)[:,None]+p[-1]*(b2+b3)[:,None]); X=np.array([(A1*T).sum(),(A2*T).sum()]); det=np.linalg.det(C); L=np.hypot(*(p[-1]-p[0]))
    if abs(det)>1e-9: a=np.linalg.solve(C,X)
    else: a=np.array([L/3,L/3])
    if a[0]<1e-3*L or a[1]<1e-3*L: a=np.array([L/3,L/3])
    return np.array([p[0],p[0]+t1*a[0],p[-1]+t2*a[1],p[-1]])
def fit(p,t1,t2,err):
    if len(p)<4: d=np.hypot(*(p[-1]-p[0]))/3; return [np.array([p[0],p[0]+t1*d,p[-1]+t2*d,p[-1]])]
    L=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; u=L/L[-1]; c=None
    for it in range(12):
        c=gen(p,u,t1,t2); q=bez(c,u); e=((q-p)**2).sum(1)
        if e.max()<err*err: return [c]
        d1=3*((1-u)**2)[:,None]*(c[1]-c[0])+6*((1-u)*u)[:,None]*(c[2]-c[1])+3*(u*u)[:,None]*(c[3]-c[2]); d2=6*(1-u)[:,None]*(c[2]-2*c[1]+c[0])+6*u[:,None]*(c[3]-2*c[2]+c[1]); num=((q-p)*d1).sum(1); den=(d1*d1).sum(1)+((q-p)*d2).sum(1); u=np.clip(np.where(np.abs(den)>1e-9,u-num/den,u),0,1); u=np.maximum.accumulate(u)
    i=int(np.clip(e.argmax(),3,len(p)-4)) if len(p)>8 else len(p)//2
    a,b=max(0,i-4),min(len(p)-1,i+4); t=p[a]-p[b]; t=t/(np.hypot(*t)+1e-9); return fit(p[:i+1],t1,t,err)+fit(p[i:],-t,t2,err)
un=lambda v:v/(np.hypot(*v)+1e-9)
SIG=float(__import__('sys').argv[1]) if len(__import__('sys').argv)>1 else 11; out=[]; nseg=0; dbg=[]
for p in subs:
    area=abs(np.sum(p[:,0]*np.roll(p[:,1],-1)-p[:,1]*np.roll(p[:,0],-1))/2)
    if area<30: continue
    c=corners(p); dbg+=[tuple(p[i]) for i in c]
    if not c:
        q=g1(p,SIG,axis=0,mode='wrap'); k=[0]; segs=[np.vstack([q,q[:1]])]; t=un(q[4]-q[-4]); cur=fit(segs[0],t,-t,.7)
    else:
        cur=[]
        for a,b in zip(c,c[1:]+[c[0]+len(p)]):
            q=smooth_open(p[np.arange(a,b+1)%len(p)],SIG); k=min(8,len(q)-1); cur+=fit(q,un(q[k]-q[0]),un(q[-1-k]-q[-1]),.7)
    nseg+=len(cur); f=lambda v:('%.1f'%v).rstrip('0').rstrip('.'); o='M'+' '.join(f(v) for v in cur[0][0])
    for s in cur: o+='C'+' '.join(f(v) for v in s[1:].reshape(-1))
    out.append(o+'z')
nd=''.join(out).replace(' -','-'); print(len(subs),'contours',nseg,'segments',len(dbg),'corners',len(d),'->',len(nd))
open('/home/claude/w/site/logo.svgpart','w').write(re.sub(r' d="[^"]+"',' d="'+nd+'"',sym))
open('/tmp/l.html','w').write('<body style="margin:20px;background:#e3e6eb"><svg width=1880 viewBox="0 0 1672 630"><path fill-rule="evenodd" d="%s"/>%s</svg><br><svg width=1880 viewBox="0 0 1672 630"><path fill-rule="evenodd" d="%s"/></svg>'%(nd,''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="red" opacity=".6"/>' for x,y in dbg),d))
