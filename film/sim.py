# the player's guess between two pictures against the truth, on flat false colours. no light, no blur: only where things are
import sys,os,json,numpy as np,cv2; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from flow import *; import enc
shot=sys.argv[1] if len(sys.argv)>1 else 'exit'
pl=[p for p in json.load(open(os.path.join(H,'plan.json'))) if p['name']==dict(drop='drop3').get(shot,shot)][0]; pl['spp']=1; mod=__import__(pl['module']); sh=mod.Shot(pl,False)
if shot in('exit','fall'): S=pl['s' if shot=='exit' else 'u']; g0=sh.set; at=lambda f:float(np.interp(f,range(len(S)),S)); sh.set=lambda f:g0(at(f))
fl=Flow(sh,640,360); fb=Flow(sh,1920,1080); hs=np.random.default_rng(3).random((len(fb.ob),3)).astype('f4')*.55+.2
FQ=1.6
def colour(f):
    st=fb.state(f); I,B=st['I'],st['B']; m=I>=0; t=fb.T[I[m]]; w=np.stack([1-B[m][:,0]-B[m][:,1],B[m][:,0],B[m][:,1]],1); k=fb.to[I[m]]; P=(fb.L[t]*w[...,None]).sum(1); 
    if shot=='exit':
        bi=[i for i,o in enumerate(fb.ob) if o.name=='belt'][0]; b=k==bi; P[b,1]+=at(f)*mod.S     # the pattern of the belt rides with it
    c=hs[k]*(1+.45*np.sin(P@np.array([[9.,1,2],[2,8.,1],[1,2,9.]],'f4').T*FQ)); o=np.zeros(I.shape+(3,),'f4'); o[m]=np.clip(c,0,1); return o
def smp(T,x,y):
    return cv2.remap(T,x.astype('f4'),y.astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
W,Hh=1920,1080; YY,XX=np.mgrid[0:Hh,0:W].astype('f4'); Q=np.stack([(XX+.5)/W,(YY+.5)/Hh],-1); R=np.array([W,Hh],'f4'); PW=1.5
q8=lambda v:np.clip(v+.5,0,255).astype(np.uint8).astype('f4')/255.
def enc_v(v,fm): return q8((np.sign(v)*np.abs(v/fm)**(1/PW)*.5+.5)*255)
class Map:
    """motion as the page reads it: eight bits, soft between the cells"""
    def __init__(s,v,fm): s.x=enc_v(v[...,0],fm); s.y=enc_v(v[...,1],fm); s.fm=fm; s.w=v.shape[1]; s.h=v.shape[0]
    def __call__(s,q):
        x=np.clip(q[...,0]*s.w-.5,0,s.w-1); y=np.clip(q[...,1]*s.h-.5,0,s.h-1); a=np.stack([smp(s.x,x,y),smp(s.y,x,y)],-1)*2-1; return np.sign(a)*np.abs(a)**PW*s.fm/R
class One:
    def __init__(s,z): s.z=q8(z*255); s.w=z.shape[1]; s.h=z.shape[0]
    def __call__(s,q): return smp(s.z,np.clip(q[...,0]*s.w-.5,0,s.w-1),np.clip(q[...,1]*s.h-.5,0,s.h-1))
def pic(C,q): return smp(C,q[...,0]*W-.5,q[...,1]*Hh-.5)
def near(zA,zB):
    zA=np.minimum(zA,1e6); zB=np.minimum(zB,1e6); lo=max(1e-3,min(zA.min(),zB.min())); n=lambda v:np.clip(np.log(np.clip(v,lo,lo*8)/lo)/np.log(8),0,1); return 1-n(zA),1-n(zB),lo
RR=dict(exit=4,fall=4,drop=4)[shot]
def pair(a,b,spread=True):
    h=(a+b)/2; f,zA,_=fl.go(a,h); g,zB,_=fl.go(b,h)
    if shot=='exit': f=sh.belt_flow(fl,a,h,f,at); g=sh.belt_flow(fl,b,h,g,at)
    f=f*2; g=g*2
    if spread: f,zA=fl.spread(f,zA,a,RR,False); g,zB=fl.spread(g,zB,b,RR,False)
    for q in(f,g): q[np.abs(q).max(-1)>420]=0
    fm=float(max(4.,np.percentile(np.abs(f),99.95),np.percentile(np.abs(g),99.95)))*1.02; nA,nB,lo=near(zA,zB); return dict(f=Map(f,fm),g=Map(g,fm),zA=One(nA),zB=One(nB),fm=fm,lo=lo)
ln=lambda v:np.sqrt((v*v).sum(-1))
def now(M,CA,CB,F):
    """what the page does today"""
    f,g,zA,zB=M['f'],M['g'],M['zA'],M['zB']; G=1-F; q=Q
    def back(s):
        a=q-F*f(s)
        for _ in range(3): a=q-F*f(a)
        return a
    def fore(s):
        b=q-G*g(s)
        for _ in range(3): b=q-G*g(b)
        return b
    mA=lambda a:ln((a+F*f(a)-q)*R); mB=lambda b:ln((b+G*g(b)-q)*R)
    a,b=back(q),fore(q); ra,rb=mA(a),mB(b); need=(np.maximum(ra,rb)>.7)|(ln((a+f(a)-b)*R)>2.2)
    za=np.where(ra<1.6,zA(a),-1.); zb=np.where(rb<1.6,zB(b),-1.)
    for k in range(8):
        t=k*.7853982; s=q+np.array([np.cos(t),np.sin(t)],'f4')*(13. if k%2==0 else 34.)/R; x,y=back(s),fore(s); rx,ry=mA(x),mB(y); zx,zy=zA(x),zB(y)
        c=need&(rx<1.6)&(zx>za+.004); za=np.where(c,zx,za); a=np.where(c[...,None],x,a); ra=np.where(c,rx,ra); c=need&(ry<1.6)&(zy>zb+.004); zb=np.where(c,zy,zb); b=np.where(c[...,None],y,b); rb=np.where(c,ry,rb)
    return mix(a,b,ra,rb,f(a),zA(a),zB(b),F,CA,CB,q)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def mix(a,b,ra,rb,fa,za,zb,F,CA,CB,q):
    G=1-F; d=ln((a+fa-b)*R); df=ss(2.5,7.,d); n=np.clip((za-zb)*22,-6,6); wa=G*np.exp(-ra*ra*.35)*(1-df+df/(1+np.exp(-n)))+1e-4*G; wb=F*np.exp(-rb*rb*.35)*(1-df+df/(1+np.exp(n)))+1e-4*F
    oa=np.maximum(-a,a-1).max(-1); ob=np.maximum(-b,b-1).max(-1); wa=wa*(1-ss(-.001,.004,oa)+1e-6); wb=wb*(1-ss(-.001,.004,ob)+1e-6); s=wa+wb; wa/=s; wb/=s; sure=ss(.02,.35,np.maximum(np.exp(-ra*ra*.35),np.exp(-rb*rb*.35)))[...,None]
    return sure*(wa[...,None]*pic(CA,a)+wb[...,None]*pic(CB,b))+(1-sure)*(G*pic(CA,q)+F*pic(CB,q))
def score(x,t,name,out=None):
    e=np.abs(x-t).max(-1); bad=e>.14; k=cv2.morphologyEx(bad.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); print(f'{name:26s} wrong {bad.mean()*100:6.3f}%   patches {k.mean()*100:6.3f}%',flush=True)
    if out: cv2.imwrite(out,(np.clip(x,0,1)[...,::-1]*255).astype(np.uint8))
    return k
