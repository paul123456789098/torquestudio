# shot 2: every metal thing on the belt, how it lies at the end and how it got there. runs here, not in Blender
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); sys.path.insert(0,os.path.join(H,'..','geo'))
import numpy as np,cv2,math,mujoco,cairocffi as cairo
from geo import *; from glyphs import *; import pose
from scipy.spatial import ConvexHull
R=np.random.default_rng(11)
flat=lambda V:(np.stack([V[:,0],np.zeros(len(V)),-V[:,1]],1),np.repeat([[0,1.,0]],len(V),0))
OBJ=[]    # dict(name, parts, mat, hull list or prim, rest (R,t), kind)
def add(name,parts,kind,x,z,yaw,prims,t=None,Rm=None,lift=None):
    y0=min(p.v[:,1].min() for p in parts); a=math.radians(yaw); c,s=math.cos(a),math.sin(a); Ry=np.array([[c,0,s],[0,1,0],[-s,0,c]]) if Rm is None else Rm
    OBJ.append(dict(name=name,parts=parts,kind=kind,R=Ry,t=np.array([x,-y0+.02,z]) if t is None else np.asarray(t,float),prims=prims))
def hull(P,k=1.): 
    P=np.asarray(P,float); c=(P.max(0)+P.min(0))/2; P=(P-c)*k+c; h=ConvexHull(P); return ('mesh',P[h.vertices])
def letters(lines,cap,x0,z0,lh,T=9.):
    size=cap/.72
    for li,t in enumerate(lines):
        L,w=layout(t,'hb',size,-.012)
        for i,(ch,ox,ops) in enumerate(L):
            lp=loops(ops,size,.5)
            if not lp: continue
            lp.sort(key=lambda P:-abs(area2(P))); outer=[P for P in lp]
            # i, j and . may have two islands: each is a body part of the same letter
            isl=[];holes=[]
            for P in lp:
                if any(inside(Q,P[:1])[0] for Q in isl): holes.append(P)
                else: isl.append(P)
            allp=np.vstack(isl); cen=(allp.max(0)+allp.min(0))/2; ps=[]; pr=[]
            for k,P in enumerate(isl):
                hs=[h-cen for h in holes if inside(P,h[:1])[0]]; ps+=plate([P-cen]+hs,T,.75,.75,flat,f'{ch}{li}{i}{k}','letter',2.2); q=(P-cen); pr.append(hull(np.vstack([np.stack([q[:,0]*.985,np.full(len(q),y),-q[:,1]*.985],1) for y in(-T/2,T/2)])))
            add(f'L{li}_{i}_{ch if ch.isalnum() else "dot"}',ps,'letter',x0+ox+cen[0],z0+li*lh-cen[1],R.normal()*1.1,pr)
def relief(draw,r,px=14):
    n=int(2*r*px)+2; s=cairo.ImageSurface(cairo.FORMAT_ARGB32,n,n); c=cairo.Context(s); c.set_source_rgb(0,0,0); c.paint(); c.set_source_rgb(1,1,1); c.translate(n/2,n/2); c.scale(px,px); draw(c); a=np.ndarray((n,s.get_stride()//4,4),np.uint8,bytes(s.get_data()))[:,:n,0].astype(np.float32)/255; return cv2.GaussianBlur(a,(0,0),px*.13),px
def coin(r,t,draw_a,draw_b,name,mat):
    ps=[]; rr=np.r_[np.linspace(1e-3,r-1.25,int(r*7)),]; na=int(2*math.pi*r*3.4)
    for side,dr in((1,draw_a),(-1,draw_b)):
        im,px=relief(dr,r); rows=[(q,None) for q in rr]+[(r-1.15,.24),(r-1.0,.32),(r-.35,.32),(r-.12,.24),(r,.05)]; a=np.linspace(0,2*pi,na,endpoint=False); P=[]
        for q,h in rows:
            x,y=q*np.cos(a),q*np.sin(a)
            if h is None: u=((x*side)*px+im.shape[1]/2).astype(np.float32)[None]; v=(-y*px+im.shape[0]/2).astype(np.float32)[None]; h=cv2.remap(im,u,v,cv2.INTER_LINEAR)[0]*.26
            P.append(np.stack([x,side*(t/2-.32+h)*np.ones(na),-y],1))
        P=np.stack(P,1); uv=np.stack(np.meshgrid(np.linspace(0,2*pi*r,na+1),np.linspace(0,r,P.shape[1]),indexing='ij'),-1); p=grid(P,True,False,uv,f'{name}{side}',mat,flip=(side<0)); p.uv=np.stack([p.v[:,0],p.v[:,2]],1); p.n=vnormals(p.v,p.f); 
        if (p.n[:,1]*side).sum()<0: p.f=p.f[:,::-1]; p.n=-p.n
        ps.append(p)
    m=int(2*pi*r/.42); a=np.linspace(0,2*pi,m*4,endpoint=False); rad=r+.05*np.cos(a*m); P=np.stack([np.stack([rad*np.cos(a),np.full(len(a),y),-rad*np.sin(a)],1) for y in(-t/2+.27,t/2-.27)],1); uv=np.stack(np.meshgrid(np.linspace(0,2*pi*r,len(a)+1),[0,t],indexing='ij'),-1); p=grid(P,True,False,uv,name+'e',mat); p.n=vnormals(p.v,p.f); o=(p.n*np.stack([p.v[:,0],0*p.v[:,0],p.v[:,2]],1)).sum()
    if o<0: p.f=p.f[:,::-1]; p.n=-p.n
    ps.append(p); return ps
def tube(P,r,name,mat,closed=False,seg=14):
    P=np.asarray(P,float); T=np.roll(P,-1,0)-np.roll(P,1,0) if closed else np.gradient(P,axis=0); T=nrm(T); n=np.array([0,1.,0]); N=[];
    for t in T: n=n-t*(n@t); n=n/np.linalg.norm(n); N.append(n)
    N=np.array(N); Bn=np.cross(T,N); a=np.linspace(0,2*pi,seg,endpoint=False); V=P[:,None]+r*(np.cos(a)[None,:,None]*N[:,None]+np.sin(a)[None,:,None]*Bn[:,None]); s=arclen(P,closed); uv=np.stack(np.meshgrid(s if not closed else s,np.linspace(0,2*pi*r,seg+1),indexing='ij'),-1)
    p=grid(V,closed,True,uv,name,mat); p.n=vnormals(p.v,p.f); c=(p.n*(V.reshape(-1,3)[:len(p.v)]-np.repeat(P,seg,0)[:len(p.v)])).sum() if len(p.v)==len(P)*seg else 1
    if c<0: p.f=p.f[:,::-1]; p.n=-p.n
    return p
def key(name,mat,kind=0,k=1.):
    a=np.linspace(0,2*pi,60,endpoint=False); bow=np.stack([11.5*np.cos(a)*(1.08 if kind==0 else .95),11.5*np.sin(a)],1)*k
    if kind==0: head=[p for p in bow if not(p[0]>9.2*k and abs(p[1])<4.2*k)]
    else: head=[[12*np.sign(math.cos(t))*abs(math.cos(t))**.55*k*.95,12.5*np.sign(math.sin(t))*abs(math.sin(t))**.55*k] for t in a]; head=[p for p in head if not(p[0]>9.2*k and abs(p[1])<4.2*k)]
    head=np.array(head); an=np.arctan2(head[:,1],head[:,0]); head=head[np.argsort(np.where(an<0,an+2*pi,an))]     # from just above the blade round to just below it
    r=np.random.default_rng(int(k*100)+kind*7); x=np.linspace(10,42,9)*k; cut=[[42*k,1.2*k],[39.5*k,3.7*k]]; top=[[39.*k,3.8*k]]
    teeth=[]; xx=38.; 
    while xx>17: d=r.uniform(1.2,3.6); teeth+=[[xx*k,(3.8-0)*k-0.2],[(xx-1.3)*k,(3.8-d)*k],[(xx-2.4)*k,(3.8-d)*k]]; xx-=3.9
    L=np.vstack([[[10*k,-4*k],[40.5*k,-4*k],[42.6*k,-1.6*k],[42.6*k,.2*k]],[[39.6*k,3.6*k]],teeth,[[15.5*k,3.8*k],[14.6*k,5.4*k],[11.*k,5.4*k]],head]); L=resample(L,260,True) if False else L
    th=np.linspace(0,2*pi,40,endpoint=False); hole=np.stack([-5.2*k+2.6*k*np.cos(th),2.6*k*np.sin(th)],1); ps=plate([L,hole],1.5*k,.18,.18,flat,name,mat,1.6)
    rail=np.array([[11*k,-3.4*k],[39.5*k,-3.4*k],[40.6*k,-2.3*k],[11*k,-2.3*k]]); 
    for s in(1,-1):
        for rl in(rail,rail*[1,0]+np.array([0,1.])*(np.array([-.9,-.9,.4,.4])[:,None])*k): q=plate([rl],.62,.2,.05,lambda V,s=s:(np.stack([V[:,0],np.full(len(V),s*(.75*k+.25)),-V[:,1]*1.],1),np.repeat([[0,1.*s,0]],len(V),0)) ,name+'r',mat,1.8); 
        # the rails are turned over on the lower side, so check their winding
        for p in q:
            a0,b0,c0=p.v[p.f[:,0]],p.v[p.f[:,1]],p.v[p.f[:,2]]; 
            if (np.cross(b0-a0,c0-a0)*p.n[p.f].sum(1)).sum()<0: p.f=p.f[:,::-1]
        ps+=q
    V=np.vstack([p.v for p in ps]); return ps,[hull(V[V[:,0]<12*k]),hull(V[V[:,0]>=10*k])]
def tag():
    w,h,t=50.,28.5,1.3; o=rrect(w/2,h/2,h/2-.3,24,(30,2)); th=np.linspace(0,2*pi,40,endpoint=False); hole=np.stack([-w/2+5.2+1.7*np.cos(th),1.7*np.sin(th)],1); px=16; W,Hh=int(w*px),int(h*px); s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,Hh); c=cairo.Context(s); c.set_source_rgb(0,0,0); c.paint(); c.set_source_rgb(1,1,1)
    for i,l in enumerate(('OBSKURA','F-01 NULLA','NOTHING TO','DECLARE')): cairo_text(c,l,11.5*px,(8.2+i*4.7)*px,3.5*px/.72*.86,'hr',.10)
    im=np.ndarray((Hh,s.get_stride()//4,4),np.uint8,bytes(s.get_data()))[:,:W,0].astype(np.float32)/255; im=cv2.GaussianBlur(im,(0,0),px*.16)
    ps=plate([o,hole],t,.5,.5,flat,'tag','steelp',.30)
    for p in ps:
        if p.name.endswith('_f') or p.name.endswith('_b'):
            u=((p.v[:,0]+w/2)*px).astype(np.float32)[None]; v=((p.v[:,2]+h/2)*px).astype(np.float32)[None]; d=cv2.remap(im,u,v,cv2.INTER_LINEAR,borderValue=0)[0]*.42; p.v[:,1]+=d; p.n=vnormals(p.v,p.f)
    return ps,[('box',(w/2-3,t/2,h/2-2),(0,0,0))]
def coindraw(kind):
    def d(c):
        c.set_line_width(.35)
        if kind==0:   # the mark: an eye behind a bar
            c.arc(0,0,8.4,0,6.3); c.stroke(); c.save(); c.scale(1,.62); c.arc(0,0,6.6,0,6.3); c.restore(); c.set_line_width(.9); c.stroke(); c.arc(0,0,2.5,0,6.3); c.fill(); c.rectangle(-9,-1.15,18,2.3); c.set_source_rgb(0,0,0); c.fill(); c.set_source_rgb(1,1,1); c.rectangle(-8.2,-.75,16.4,1.5); c.fill()
        elif kind==1: cairo_text(c,'640',-6.6,3.3,9.6,'hc'); 
        elif kind==2: cairo_text(c,'0',-3.9,5.,14.,'hb')
        else: 
            for i in range(24): c.save(); c.rotate(i*math.pi/12); c.rectangle(3.2,-.22,4.6,.44); c.fill(); c.restore()
            c.arc(0,0,2.1,0,6.3); c.fill()
        n=26
        for i in range(n): a=i*2*math.pi/n; c.arc(9.4*math.cos(a),9.4*math.sin(a),.33,0,6.3); c.fill()
    return d
def scaled(d,k): return lambda c:(c.scale(k,k),d(c))
def nut(af=17.,t=8.,d=10.2):
    a=np.arange(6)*pi/3; o=np.stack([af/2/math.cos(pi/6)*np.cos(a),af/2/math.cos(pi/6)*np.sin(a)],1); o=resample(o,120,True) if False else np.vstack([o[i]+(o[(i+1)%6]-o[i])*np.linspace(0,1,8,endpoint=False)[:,None] for i in range(6)]); th=np.linspace(0,2*pi,60,endpoint=False); h=np.stack([d/2*np.cos(th),d/2*np.sin(th)],1); ps=plate([o,h],t,.9,.9,flat,'nut','steel',2.); V=np.vstack([p.v for p in ps]); return ps,[hull(V)]
def bolt(L=26.,r=3.):
    z=np.linspace(0,L,int(L/.12)); prof=np.stack([r-.42*np.abs(((z/1.15)%1)*2-1),-z],1); prof[-6:,0]=np.linspace(prof[-6,0],1e-3,6); sh=revolve(prof,'bolt','steel',56); hd=screw(5.4,3.2,'hex',(0,0,3.2),(0,0,1),'bolth','steel'); 
    if (sh.n*np.stack([sh.v[:,0],sh.v[:,1],sh.v[:,2]*0],1)).sum()<0: sh.f=sh.f[:,::-1]; sh.n=-sh.n
    ps=[sh,hd]
    for p in ps: p.v=np.stack([p.v[:,2],p.v[:,1],-p.v[:,0]],1); p.n=np.stack([p.n[:,2],p.n[:,1],-p.n[:,0]],1)     # lying on its side
    V=np.vstack([p.v for p in ps]); return ps,[hull(V[V[:,0]>-.5]),hull(V[V[:,0]<=.5])]
def splitring(R0=15.,r=.95):
    a=np.linspace(0,2*pi*1.93,220); P=np.stack([R0*np.cos(a),(a/(2*pi)-.96)*r*2.02,R0*np.sin(a)],1); return [tube(P,r,'ring','steelp')],[('cap',[R0*math.cos(q),0,R0*math.sin(q)],[R0*math.cos(q+.65),0,R0*math.sin(q+.65)],r*1.5) for q in np.arange(10)*2*pi/10]
def clip(k=1.):
    def arc(cx,cz,rr,a0,a1,n=14): t=np.linspace(a0,a1,n); return np.stack([cx+rr*np.cos(t),cz+rr*np.sin(t)],1)
    P=np.vstack([[[-6,4.2]],[[10,4.2]],arc(10,.4,3.8,pi/2,-pi/2),[[-11,-3.4]],arc(-11,.2,3.6,-pi/2,-3*pi/2),[[7.5,3.8-.1]],[[7.5,3.7]]]); P=np.vstack([[[-7.5,1.9]],[[8.6,1.9]],arc(8.6,-.7,2.6,pi/2,-pi/2),[[-12,-3.3]],arc(-12,.55,3.85,-pi/2,-3*pi/2),[[13.,4.4]]])*k; P=resample(P,170,False); y=np.zeros(len(P)); y[:46]=np.linspace(.9,.1,46); return [tube(np.stack([P[:,0],y,P[:,1]],1),.5*k,'clip','steelp',seg=10)],[('box',(13*k,.6*k,3.8*k),(0,0,0))]
def lighter():
    w,h,t=38.,56.,13.; 
    def bx(hh,z,nm): o=rrect(w/2,hh/2,3.2,10,(14,14)); 
    ps=[]; 
    for (z0,z1,nm) in((-h/2,-h/2+21.3,'lid'),(-h/2+21.9,h/2,'body')):
        o=rrect(w/2,t/2,3.6,12,(16,4)); P=[]; Lz=z1-z0; pr=bevel_prof([(3.,z0),(0.,z0),(0.,z1),(3.,z1)],1.2 if nm=='lid' else 1.2,5)
        for d,z in pr: q=rrect(w/2-d,t/2-d,max(3.6-d,.6),12,(16,4)); P.append(np.stack([q[:,0],q[:,1],np.full(len(q),z)],1))
        P=np.stack(P,1); uv=np.stack(np.meshgrid(arclen(P[:,len(pr)//2],True),arclen(pr),indexing='ij'),-1); p=grid(P,True,False,uv,nm,'steelp'); p.n=vnormals(p.v,p.f)
        if (p.n*np.stack([p.v[:,0],p.v[:,1],0*p.v[:,0]],1)).sum()<0: p.f=p.f[:,::-1]; p.n=-p.n
        ps.append(p)
        for z,s in((z0,-1),(z1,1)):
            q=rrect(w/2-3.,t/2-3.,.6,12,(16,4)); k=len(q); V=np.vstack([np.stack([q[:,0],q[:,1],np.full(k,z)],1),[[0,0,z]]]); F=np.array([[j,(j+1)%k,k] for j in range(k)]); F=F if s>0 else F[:,::-1]; ps.append(Part(nm+'c','steelp',V,F,V[:,:2].copy(),np.repeat([[0,0,1.*s]],k+1,0),'front'))
    c=cyl(1.35,15.,(w/2+.5,0,-h/2+21.6),(0,0,1),'hinge','steel'); ps.append(c); return ps,[('box',(w/2,t/2,h/2),(0,0,0))]
def buckle():
    o=rrect(27,21,7,14,(20,16)); i=rrect(19.5,14.5,3.5,14,(20,16)); ps=plate([o,i],4.6,1.7,1.7,flat,'buckle','brass',2.4); P=np.array([[-23.2,0,0],[-22,3.2,0],[-14,4.1,0],[6,3.6,0],[17,3.4,0],[23.6,3.1,0]]); ps.append(tube(resample(spline_open(P,60),60,False),1.75,'prong','brass',seg=16)); return ps,[('box',(27,2.3,3.4),(0,0,17.8)),('box',(27,2.3,3.4),(0,0,-17.8)),('box',(3.6,2.3,15),(23.4,0,0)),('box',(3.6,2.3,15),(-23.4,0,0))]
def band(r=9.6,w=6.,t=1.9):
    pr=bevel_prof([(r-t/2,-w/2),(r+t/2,-w/2),(r+t/2,w/2),(r-t/2,w/2),(r-t/2,-w/2+.01)],.7,5); p=revolve(np.vstack([pr[2:],pr[1:3]]),'band','gold',90); p.n=vnormals(p.v,p.f); m=np.hypot(p.v[:,0],p.v[:,1]); o=(p.n[:,:2]*p.v[:,:2]).sum(1)[m>r+.5].sum()
    if o<0: p.f=p.f[:,::-1]; p.n=-p.n
    return p
def padlock():
    o=rrect(19,14.5,3.2,12,(16,12)); body=plate([o],13.,1.3,1.3,flat,'lock','brass',2.6)
    for p in body: p.v=p.v+[0,0,9.]
    P=np.vstack([[[-11.5,0,-1]],[[-11.5,0,-14]],np.stack([11.5*np.cos(np.linspace(pi,0,24)),np.zeros(24),-14-11.5*np.sin(np.linspace(pi,0,24))],1)[1:-1],[[11.5,0,-14]],[[11.5,0,-1]]]); sh=tube(resample(P,90,False),2.9,'shackle','steelp',seg=18); return body+[sh],[('box',(19,6.5,14.5),(0,0,9.)),('box',(14.4,2.9,13.),(0,0,-13.))]
def pin():
    """safety pin"""
    P=np.vstack([[[17,3.6]],[[-14,3.6]],np.stack([-15.2+3.4*np.cos(np.linspace(pi/2,2.5*pi+pi,40)),.2+3.4*np.sin(np.linspace(pi/2,2.5*pi+pi,40))],1),[[17.5,-3.3]]]); P=resample(P,170,False); y=np.zeros(len(P)); y[55:110]=np.linspace(0,1.3,55); y[110:]=np.linspace(1.3,.2,len(P)-110); w=tube(np.stack([P[:,0],y,P[:,1]],1),.48,'pin','steelp',seg=10); o=rrect(4.6,5.2,3.2,10,(3,4)); cap=plate([o+[19.,0]],2.6,.9,.9,flat,'pincap','steelp',1.2); return [w]+cap,[('box',(20,.8,4.6),(1,0,0)),('box',(4.4,1.3,5.),(19,0,0))]
def bead(r=1.62): 
    pr=np.array([[max(1e-3,r*math.sin(t)),-r*math.cos(t)] for t in np.linspace(0,pi,18)]); p=revolve(pr,'bead','steelp',24); q=p.v.copy(); p.n=nrm(q); 
    A,Bv,C=p.v[p.f[:,0]],p.v[p.f[:,1]],p.v[p.f[:,2]]; 
    if (np.cross(Bv-A,C-A)*(A+Bv+C)).sum()<0: p.f=p.f[:,::-1]
    return [p]
CH=[]        # chains: list of object numbers in order, the last one may hold a tag
def chain(n,x,z,turn,name,seed,tagged=None):
    r=np.random.default_rng(seed); B0=bead(); step=4.05; a=r.random()*6.28; P=[np.array([x,1.64,z])]; w=0.
    for i in range(n-1): w=.93*w+r.normal()*.16+turn*.04; a+=w*.55; P.append(P[-1]+step*np.array([math.cos(a),0,math.sin(a)]))
    ids=[]
    for i,p in enumerate(P): add(f'{name}{i}',B0,'bead',p[0],p[2],0.,[('sph',1.62)],t=p); ids.append(len(OBJ)-1)
    CH.append(ids)
def layout_all():
    letters(['Declare','all metal','objects.'],46.,-262.,-50.,63.); nulla(152.,34.,-33.)
    ca=coin(12.,2.2,coindraw(0),coindraw(1),'ca','nickel'); cb=coin(10.,1.9,scaled(coindraw(2),.83),scaled(coindraw(0),.83),'cb','brass'); cc=coin(8.6,1.7,scaled(coindraw(3),.72),scaled(coindraw(1),.72),'cc','copper'); cd=coin(11.,1.8,scaled(coindraw(1),.92),scaled(coindraw(3),.92),'cd','steel')
    C=[(ca,12.,1.1),(cb,10.,.95),(cc,8.6,.85),(cd,11.,.9)]; q=np.random.default_rng(21); cl=[(-300,-128,40),(-120,-152,34),(-6,-140,30),(262,-122,46),(318,28,34),(-330,24,30),(-268,150,46),(-60,152,40),(42,120,26),(268,150,44),(80,-150,30),(-190,168,30),(330,-60,30)]
    def spot(w=1.):
        for _ in range(400):
            if q.random()<.82: c=cl[int(q.integers(0,len(cl)))]; x,z=c[0]+q.normal()*c[2]*w,c[1]+q.normal()*c[2]*w*.8
            else: x,z=(q.random()-.5)*720,(q.random()-.5)*430
            if -286<x<22 and -112<z<100: continue
            if 48<x<252 and -78<z<150: continue
            if abs(x)<370 and -205<z<215: return x,z
        return 0,-150
    def free(name,parts,kind,prims,flip=False):
        x,z=spot(); y=q.random()*360; o=len(OBJ); add(name,parts,kind,x,z,y,prims); OBJ[-1]['t']=OBJ[-1]['t']+[0,8+q.random()*70,0]; a=q.normal()*.35+(math.pi if flip and q.random()<.5 else 0); OBJ[-1]['R']=OBJ[-1]['R']@np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]]); OBJ[-1]['free']=True
    for i in range(58): m,r,h=C[int(q.choice(4,p=(.3,.26,.26,.18)))]; free(f'c{i}',m,'coin',[('cyl',r,h)],True)
    K=[key('k0','brass',0),key('k1','nickel',1,1.06),key('k2','steelp',0,.86)]
    for i in range(6): a,b=K[i%3]; free(f'key{i}',a,'key',b,True)
    a,b=splitring(); free('ring0',a,'ring',b); a2,b2=splitring(12.,.85); free('ring1',a2,'ring',b2)
    a,b=lighter(); free('lighter',a,'lighter',b); a,b=tag(); free('tag',a,'tag',b); a,b=buckle(); free('buckle',a,'buckle',b); a,b=padlock(); free('lock',a,'lock',b)
    a=band(); free('band0',[a],'band',[('cap',[9.6*math.cos(t),9.6*math.sin(t),0],[9.6*math.cos(t+.63),9.6*math.sin(t+.63),0],1.6) for t in np.arange(10)*.628]); 
    for i in range(9): a,b=clip(1.+.1*(i%3)); free(f'clip{i}',a,'clip',b)
    for i in range(5): a,b=pin() if i==0 else (a,b); free(f'pin{i}',a,'pin',b)
    N=[nut(),nut(13.,6.4,8.)]
    for i in range(8): a,b=N[i%2]; free(f'nut{i}',a,'nut',b)
    Bo=[bolt(22.),bolt(30.)]
    for i in range(7): a,b=Bo[i%2]; free(f'bolt{i}',a,'bolt',b)
    chain(62,-30,-168,.6,'chA',4); chain(54,292,96,-.7,'chB',9); chain(40,-318,96,.8,'chC',12)
def nulla(x=138.,z=42.,yaw=-34.):
    ps=np.load(os.path.join(H,'pose.npz')); a=math.radians(yaw); c,s=math.cos(a),math.sin(a); Ry=np.array([[c,0,s],[0,1,0],[-s,0,c]]); Rm=Ry@ps['nulla_R']; t=Ry@(ps['nulla_t']-[0,2.4,0])+[x,.02,z]
    from settle import hulls
    V=np.vstack([v for _,v in hulls('nulla',0.)]); com=(V.max(0)+V.min(0))/2*[1,1,1]; OBJ.append(dict(name='nulla',parts=[],kind='nulla',R=Rm,t=t+Rm@com,com=com,prims=[('mesh',v-com) for _,v in hulls('nulla',0.)]))
def model(dt,free_only=False):
    """the whole table as one mujoco model; names b<i>"""
    n=len(OBJ); mesh='';body=''; S=' '.join; inch={i for c in CH for i in c}
    q4=lambda M:(lambda q:(mujoco.mju_mat2Quat(q,np.asarray(M,float).ravel()),q)[1])(np.zeros(4))
    def geoms(i,o):
        nonlocal mesh; g=''
        for j,p in enumerate(o['prims']):
            if p[0]=='mesh': mesh+='<mesh name="m%d_%d" vertex="%s"/>'%(i,j,S('%.6f'%v for v in (p[1]*1e-3).ravel())); g+='<geom type="mesh" mesh="m%d_%d"/>'%(i,j)
            elif p[0]=='box': g+='<geom type="box" size="%g %g %g" pos="%g %g %g"/>'%(*[v*1e-3 for v in p[1]],*[v*1e-3 for v in p[2]])
            elif p[0]=='cyl': g+='<geom type="cylinder" size="%g %g" euler="90 0 0"/>'%(p[1]*1e-3,p[2]*1e-3)
            elif p[0]=='sph': g+='<geom type="sphere" size="%g"/>'%(p[1]*1e-3)
            elif p[0]=='cap': g+='<geom type="capsule" size="%g" fromto="%g %g %g %g %g %g"/>'%(p[3]*1e-3,*[v*1e-3 for v in p[1]],*[v*1e-3 for v in p[2]])
        return g
    for i,o in enumerate(OBJ):
        if i in inch: continue
        body+='<body name="b%d" pos="%.7g %.7g %.7g" quat="%.8g %.8g %.8g %.8g">%s%s</body>'%(i,*(o['t']*1e-3),*q4(o['R']),'' if (free_only and not o.get('free')) else '<freejoint/>',geoms(i,o))
    for c in CH:
        s='';e='';prev=None
        for i in c:
            o=OBJ[i]; p=o['t'] if prev is None else (OBJ[prev]['R'].T@(o['t']-OBJ[prev]['t'])); Rr=o['R'] if prev is None else OBJ[prev]['R'].T@o['R']; at=None if prev is None else -(Rr.T@p)*.5
            s+='<body name="b%d" pos="%.7g %.7g %.7g" quat="%.8g %.8g %.8g %.8g">%s%s'%(i,*(p*1e-3),*q4(Rr),'<freejoint/>' if prev is None else '<joint type="ball" pos="%.7g %.7g %.7g" damping="1.5e-6" armature="4e-8"/>'%tuple(at*1e-3),geoms(i,o)); e+='</body>'; prev=i
        body+=s+e
    xml='<mujoco><compiler inertiafromgeom="true" balanceinertia="true" boundinertia="4e-8" boundmass="3e-4"/><option timestep="%g" gravity="0 -9.81 0" integrator="implicitfast"/><size memory="900M"/><default><geom density="5200" friction=".35 .004 .0002" condim="4" solref=".0015 .55" solimp=".95 .99 .0003"/></default><asset>%s</asset><worldbody><geom type="box" size="3 .05 3" pos="0 -.05 0"/>%s</worldbody></mujoco>'%(dt,mesh,body)
    m=mujoco.MjModel.from_xml_string(xml); d=mujoco.MjData(m); mujoco.mj_forward(m,d); return m,d,[m.body(f'b{i}').id for i in range(n)]
def rest(T=1.1,dt=.00025):
    """let the small things fall around the sentence and lie as they like"""
    m,d,ids=model(dt,True); 
    for s in range(int(T/dt)):
        mujoco.mj_step(m,d)
        if s>.6*T/dt: d.qvel[:]*=.99
    for i,b in enumerate(ids): OBJ[i]['t']=d.xpos[b]*1e3; OBJ[i]['R']=d.xmat[b].reshape(3,3).copy()
    y=np.array([o['t'][1] for o in OBJ]); print('rest: highest',y.max().round(1),'lowest',y.min().round(2),'speed',np.abs(d.qvel).max().round(3))
def simulate(T=1.02,dt=.00025,fps_n=97,seed=5):
    R=np.random.default_rng(seed); n=len(OBJ); m,d,ids=model(dt); inch={i:c for c in CH for i in c}
    letters=[i for i,o in enumerate(OBJ) if o['kind']=='letter']; t0=np.zeros(n)
    for i,o in enumerate(OBJ):
        if o['kind']=='nulla': t0[i]=.075
        elif o['kind']=='letter': t0[i]=.13+(1-letters.index(i)/max(1,len(letters)-1))*.40+R.normal()*.012
        elif i in inch: t0[i]=t0[inch[i][0]] if i!=inch[i][0] else .12+R.random()*.35
        else: t0[i]=.05+R.random()**.8*.62
    adr=[m.jnt_dofadr[m.body_jntadr[b]] for b in ids]; hop=.052; N=int(T/dt); out=[]; vis=np.linspace(0,N,fps_n).astype(int); st=np.zeros(n,int); k=0
    for s in range(N+1):
        t=s*dt
        for i,o in enumerate(OBJ):
            if st[i]==2: continue
            a=adr[i]; ch=i in inch
            if ch and inch[i][0]!=i:
                if st[i]<2 and t>=t0[i]: st[i]=2; d.qvel[a:a+3]=R.normal(size=3)*9
                continue
            if st[i]==0 and t>=t0[i]-hop:
                st[i]=1; big=o['kind']=='nulla'; d.qvel[a:a+3]=[R.normal()*.05,(.16 if big else .20+R.random()*.16),R.normal()*.05]; d.qvel[a+3:a+6]=R.normal(size=3)*(1.2 if big else 0. if ch else 5.)
            elif st[i]==1 and t>=t0[i]:
                st[i]=2; p=o['t']; big=o['kind']=='nulla'; vy=2.75 if big else 2.35+R.random()*.85; out_=np.array([p[0]/300.,0,p[2]/200.]); d.qvel[a:a+3]=[out_[0]*.22+R.normal()*.16,vy,out_[2]*.18-.12+R.normal()*.14+(.55 if R.random()<.14 and not big else 0)]; ax=R.normal(size=3); ax/=np.linalg.norm(ax); d.qvel[a+3:a+6]=ax*(4.5 if big else 6+R.random()*16)
        if s==vis[k]:
            out.append(np.concatenate([d.xpos[ids]*1e3,d.xquat[ids]],1).copy()); k+=1
            if k>=len(vis): break
        mujoco.mj_step(m,d)
    return np.array(out),t0
if __name__=='__main__':
    layout_all(); rest(); tr,t0=simulate(); print('objects',len(OBJ),'frames',tr.shape,'max speed',np.abs(np.diff(tr[:,:,:3],axis=0)).max().round(1),'mm a frame')
    out=dict(names=np.array([o['name'] for o in OBJ]),kinds=np.array([o['kind'] for o in OBJ]),traj=tr.astype('f4'),t0=t0,ncom=[o for o in OBJ if o['kind']=='nulla'][0]['com']); nt=0
    seen={}
    for i,o in enumerate(OBJ):
        key_=id(o['parts']); 
        if key_ in seen: out[f'same{i}']=np.array(seen[key_]); continue
        seen[key_]=i; P=o['parts']; 
        for j,p in enumerate(P): out[f'v{i}_{j}']=p.v.astype('f4'); out[f'n{i}_{j}']=p.n.astype('f4'); out[f'f{i}_{j}']=p.f.astype('i4'); out[f'uv{i}_{j}']=p.uv.astype('f4'); out[f'm{i}_{j}']=np.array(p.mat); nt+=len(p.f)
    np.savez_compressed(os.path.join(H,'drop.npz'),**out); print('tris',nt,os.path.getsize(os.path.join(H,'drop.npz'))/1e6,'MB'); print('height at the far end',tr[-1,:,1].min().round(),tr[-1,:,1].max().round())
