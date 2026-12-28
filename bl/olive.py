# an olive tree grown from rules: gnarled trunk, forked limbs, twigs, narrow leaves
import numpy as np, math
def norm(v): return v/(np.linalg.norm(v)+1e-9)
class Tree:
    def __init__(s,seed=3): s.r=np.random.default_rng(seed); s.v=[]; s.n=[]; s.uv=[]; s.f=[]; s.leaf=[]; s.w=[]
    def tube(s,pts,rad,seg,flex0,flex1):
        pts=np.array(pts); k=len(pts); t=np.gradient(pts,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True); u=norm(np.cross(t[0],[.3,.2,.9])); base=len(s.v); L=0
        for i in range(k):
            if i: L+=np.linalg.norm(pts[i]-pts[i-1])
            u=norm(u-t[i]*(u@t[i])); w=np.cross(t[i],u)
            for j in range(seg):
                a=2*math.pi*j/seg; lump=1+(.16*math.sin(3*a+L*3.1)+.11*math.sin(5*a-L*5.3)+.06*math.sin(9*a+L*8))*min(1,rad[i]/.05)
                d=u*math.cos(a)+w*math.sin(a); s.v.append(pts[i]+d*rad[i]*lump); s.n.append(d); s.uv.append((j/seg,L)); s.w.append(flex0+(flex1-flex0)*i/(k-1))
        for i in range(k-1):
            for j in range(seg):
                a=base+i*seg+j; b=base+i*seg+(j+1)%seg; s.f+= [(a,b,b+seg),(a,b+seg,a+seg)]
    def grow(s,p,d,length,rad,depth,flex):
        r=s.r; n=max(4,int(length/.09)); pts=[p]; rr=[rad]; dd=d.copy(); seg={0:18,1:12,2:8,3:6}.get(depth,4)
        for i in range(n):
            f=(i+1)/n; wob=.30 if depth==0 else .22; dd=norm(dd+r.normal(size=3)*wob*(.55 if depth==0 else 1)*.55+np.array([0,.06 if depth<3 else -.03,0])); p=p+dd*length/n; pts.append(p); rr.append(rad*(1-.62*f) if depth else rad*(1-.42*f))
        if depth==0: rr[0]*=1.75; rr[1]*=1.28
        fl=flex+[.02,.10,.22,.30,.35][min(depth,4)]; s.tube(pts,rr,seg,flex,fl)
        if depth>=3:
            m=len(pts)
            for i in range(1,m):
                for _ in range(r.integers(6,11)):
                    a=r.uniform(0,2*math.pi); t=norm(pts[i]-pts[i-1]); q=norm(np.cross(t,r.normal(size=3))); dl=norm(q*r.uniform(.6,1)+t*r.uniform(.3,1.1)); s.leaf.append((pts[i]+r.normal(size=3)*.012,dl,norm(np.cross(dl,r.normal(size=3))),r.uniform(.048,.082),fl))
            return
        kids={0:5,1:7,2:13}[depth]
        for j in range(kids):
            f=(.72 if depth==0 else .30)+(1-(.72 if depth==0 else .30))*(j+r.uniform(.2,.9))/kids; i=min(len(pts)-1,int(f*n)); t=norm(np.array(pts[i])-np.array(pts[i-1])); a=j*2.4+r.uniform(-.5,.5); q=norm(np.cross(t,[math.cos(a),.2,math.sin(a)])); sp=r.uniform(.6,1.15) if depth else r.uniform(.85,1.35)
            s.grow(pts[i],norm(t*(1-.45*sp)+q*sp+np.array([0,.10 if depth else .22,0])),[1.55,1.05,.50][depth]*r.uniform(.72,1.15),rr[i]*r.uniform(.44,.60),depth+1,flex+(fl-flex)*f)
        s.grow(pts[-1],dd,[1.4,.95,.46][depth],rr[-1]*.9,depth+1,fl)
def make(seed=11,height=1.15):
    t=Tree(seed); t.grow(np.array([0.,0,0]),norm(np.array([.16,1,.05])),height,.125,0,0.0); return t
if __name__=='__main__':
    t=make(); v=np.array(t.v); print(len(t.v),len(t.f),'tris',len(t.leaf),'leaves',v.min(0),v.max(0))
