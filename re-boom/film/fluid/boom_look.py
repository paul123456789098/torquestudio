import numpy as np,cv2,sys,math,os,json;sys.path.insert(0,'..')
from pyro import *
from grade import film
m=np.load('boom/meta.npy');N=tuple(int(v) for v in m[:3]);V=float(m[3]);org=m[4:7]
class G: pass
def load(i):
    q=np.load(f'boom/{i:03d}.npz');s=object.__new__(Sim);s.n=N;s.vox=V;s.org=np.array(org,F);s.d=np.ascontiguousarray(q['d'].astype(F));s.t=np.ascontiguousarray(q['t'].astype(F));return s
NT=128;T=np.linspace(0,1,NT);TM=3.2
def table(gain=1.):
    """colour of the flame by heat: dark soot red, orange, straw, almost white"""
    K=900+T*TM*640;c=blackbody(np.clip(K,900,3000));k=np.clip((T*TM-.16)/.35,0,1)**1.6;return (c*np.array([1.,.86,.62])*k[:,None]*gain).astype(F)
def lights(s,k):
    t=np.clip(s.t-.6,0,None);w=t.sum()+1e-6;P=[]
    zz,yy,xx=np.meshgrid(np.arange(0,N[2],4),np.arange(0,N[1],4),np.arange(0,N[0],4),indexing='ij');q=t[::4,::4,::4];w=q.sum()+1e-6;c=np.array([(q*xx).sum()/w,(q*yy).sum()/w,(q*zz).sum()/w]);r=math.sqrt(((q*((xx-c[0])**2+(yy-c[1])**2+(zz-c[2])**2)).sum()/w))*V if w>1e-3 else .3;h=float(q.sum()*64*V**3);return c*V+org,h,r
if __name__=='__main__':
    H_=[]
    n=len([f for f in os.listdir('boom') if f.endswith('.npz')])
    for i in range(n): s=load(i);c,h,r=lights(s,1);H_.append((h,float(c[2]),r))
    np.save('heat.npy',np.array(H_));print(n,[tuple(round(v,2) for v in H_[i]) for i in range(0,n,5)])
    W,H=560,306;C=Cam((.34,-3.75,.50),(.42,0,.80),28.4,W,H);out=[]
    for i in(1,5,10,16,23,31,38,43):
        if i>=n: continue
        s=load(i);c,h,r=lights(s,1);o=march(s,C,[(c,(5.2*h,2.5*h,.9*h),.45),((-5.6,-1.6,1.4),(5.,.6,1.),1.),((5.8,-.8,1.8),(2.6,1.5,8.),1.)],(.02,.014,.045,.03,.02,.07),7.,table(20.),TM,10.,step=.55,g=.3);bg=np.array([.04,.025,.09],F);x=o[...,:3]+bg*(1-o[...,3:]);out.append((film(x,1.1,grain=0)[...,::-1]*255).astype(np.uint8))
    while len(out)%4: out.append(out[-1]*0)
    cv2.imwrite('/home/claude/work/shots/boom.jpg',np.vstack([np.hstack(out[k:k+4]) for k in range(0,len(out),4)]),[1,90])
