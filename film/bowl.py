# the whole ground: bowl of seats, track, pitch, goals, towers. every shot of the film is taken inside this one place
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import math, json, numpy as np, bpy
from lib import *; import kit
RI,TR,SP=kit.RI,kit.TR,kit.SP; LS=42.2; R0=52.0; Z0=1.35; ROWS=62; BLK,AIS=26,1.25
def rowz(r): return Z0+r*RI
def colx(c): return (c+.5)*SP+np.floor((c+BLK/2)/BLK)*AIS
def tri(name,V,F,mat,smooth=False,uv=None): return mesh_obj(name,V,F,mat,smooth,uv=uv)
class Bowl:
    def __init__(b,s,K,rows=(0,ROWS),north=True,south=True,east=True,west=True,seed=5,flip=1.0,near=None):
        b.s,b.K=s,K; b.rg=np.random.default_rng(seed); b.pts=[];b.rot=[];b.id=[]; b.rows=range(*rows); b.beam=[]; b.rails=[]
        if north: b.straight(+1)
        if south: b.straight(-1)
        if east: b.curve(+1)
        if west: b.curve(-1)
        P=np.array(b.pts);Rz=np.array(b.rot);n=len(P);var=b.rg.random((n,3));j=b.rg.normal(0,1,(n,4)); b.n=n; b.P=P;b.Rz=Rz;b.ids=np.array(b.id)
        rot=np.c_[j[:,2]*.006,j[:,3]*.004,Rz+j[:,1]*.006]; scatter('seats',K['seat'],P+np.c_[j[:,0]*.003,j[:,1]*.003,0*Rz],rot=rot,var=var)
        fl=np.full(n,flip,float) if np.isscalar(flip) else flip(b.ids,P)
        # the hinge sits a little behind and above the foot point, turned with the seat
        c,sn=np.cos(Rz),np.sin(Rz); off=np.c_[-sn*.018,c*.018,np.full(n,.448)]; ang=-math.radians(80)*fl-j[:,0]*.022*fl+j[:,2]*.012*(1-fl)
        scatter('pans',K['pan'],P+off,rot=np.c_[ang,j[:,3]*.006,Rz+j[:,1]*.005],var=np.roll(var,1,1)*.5+var*.5)
        # rails and beams
        B=np.array(b.beam); src=box('beam',(1,.045,.055),(0,0,0),.004,2,K['black']); hide(src)
        for x,y,z,l,a in b.beam: o=src.copy(); o.location=(x,y,z); o.rotation_euler=(0,0,a); o.scale=(l,1,1); s.collection.objects.link(o)
        if b.rails: b.railing()
    def straight(b,sg):
        K=b.K; c0,c1=-78,78; hw=LS
        cols=[c for c in range(-90,90) if abs(colx(c))<hw-.2]; X=colx(np.array(cols))
        for r in b.rows:
            y=R0+r*TR+.60
            for c,x in zip(cols,X): b.pts.append((x*sg,y*sg,rowz(r))); b.rot.append(0 if sg>0 else math.pi); b.id.append((0 if sg>0 else 1,r,c))
            lo,hi=min(cols),max(cols)
            for k in range(-4,5):
                a=max(lo,k*BLK-BLK//2); e=min(hi,k*BLK-BLK//2+BLK-1)
                if e>a: xl,xr=colx(a)-.27,colx(e)+.27; b.beam.append(((xl+xr)/2*sg,(R0+r*TR+.70)*sg,rowz(r)+.40,xr-xl,0 if sg>0 else math.pi))
        nx=int(2*hw/.2); xs=np.linspace(-hw,hw,nx); prof=b.profile(); V=[(x*sg,y*sg,z) for y,z in prof for x in xs]; b.skin(V,len(prof),nx,sg)
        for k in range(-3,5):
            x=(k*BLK-BLK/2)*SP+(k-.5)*AIS
            if abs(x)<hw-.5: b.aisle(lambda y,dx,x=x:(( x+dx)*sg,y*sg),0 if sg>0 else math.pi)
    def curve(b,sg):
        na=18; r1=R0+b.rows[-1]*TR
        A=np.linspace(-math.pi/2,math.pi/2,na+1)
        for i in range(na):
            a0,a1=A[i],A[i+1]
            for r in b.rows:
                rad=R0+r*TR+.60; L=rad*(a1-a0)-AIS; m=int(L/SP); 
                for q in range(m): a=(a0+a1)/2+(q-(m-1)/2)*SP/rad; b.pts.append((sg*(LS+rad*math.cos(a)),rad*math.sin(a),rowz(r))); b.rot.append(a-math.pi/2 if sg>0 else math.pi/2-a); b.id.append((2 if sg>0 else 3,r,i*60+q))
                L=m*SP+.05; rb=R0+r*TR+.70; k=max(1,int(round(L/3.2)))
                for q in range(k): a=(a0+a1)/2+(q-(k-1)/2)*(L/k)/rb; b.beam.append((sg*(LS+rb*math.cos(a)),rb*math.sin(a),rowz(r)+.40,L/k+.02,a-math.pi/2 if sg>0 else math.pi/2-a))
        nt=420; T=np.linspace(-math.pi/2,math.pi/2,nt); prof=b.profile(); V=[(sg*(LS+y*math.cos(t)),y*math.sin(t),z) for y,z in prof for t in T]; b.skin(V,len(prof),nt,-sg)
        for a in A: b.aisle(lambda y,dx,a=a:(sg*(LS+y*math.cos(a)-dx*math.sin(a)*(1)),y*math.sin(a)+dx*math.cos(a)),a-math.pi/2 if sg>0 else math.pi/2-a)
    def profile(b):
        r0,r1=b.rows[0],b.rows[-1]+1; p=[(R0-.001,rowz(r0)-Z0 if r0==0 else rowz(r0)-RI)]
        for r in range(r0,r1): p+=[(R0+r*TR,rowz(r)),(R0+(r+1)*TR,rowz(r))]
        p+=[(R0+r1*TR+1.6,rowz(r1-1)),(R0+r1*TR+1.6,rowz(r1-1)+1.15),(R0+r1*TR+1.8,rowz(r1-1)+1.15),(R0+r1*TR+1.8,-2)]; return p
    def skin(b,V,m,n,sg):
        F=[]
        for i in range(m-1):
            for j in range(n-1): a=i*n+j; f=(a,a+1,a+n+1,a+n); F.append(f if sg>0 else f[::-1])
        o=tri('steps',V,F,b.K['conc'])
    def aisle(b,at,rz):
        K=b.K; V1=[];F1=[];V2=[];F2=[]
        for r in b.rows:
            y=R0+r*TR; z=rowz(r); w=AIS/2-.05; e=b.rg.normal()*.004
            q=[at(y+TR-.40,-w+e),at(y+TR-.40,w+e),at(y+TR,w+e),at(y+TR,-w+e)]; k=len(V1); V1+=[(*p,z) for p in q]+[(*p,z+RI/2) for p in q]; F1+=[(k+4,k+5,k+6,k+7),(k,k+1,k+5,k+4),(k+1,k+2,k+6,k+5),(k+3,k,k+4,k+7)]
            for yy,zz in((y+.003,z+.002),(y+TR-.397,z+RI/2+.002)):
                q=[at(yy,-w+.02),at(yy,w-.02),at(yy+.05,w-.02),at(yy+.05,-w+.02)]; k=len(V2); V2+=[(*p,zz) for p in q]; F2.append((k,k+1,k+2,k+3))
        tri('half',V1,F1,K['conc']); tri('nose',V2,F2,K['yel'])
        for r in b.rows:
            if r%4==1 and r+3<b.rows[-1]: b.rails.append((at,R0+r*TR+.35,rowz(r)))
    def railing(b):
        V=[];F=[];rad=.021;ns=10
        for at,y0,z0 in b.rails:
            L=2*TR; h=.92; pts=[]
            path=[(0,0),(0,h-.12)]+[(.12-.12*math.cos(a),h-.12+.12*math.sin(a)) for a in np.linspace(.2,math.pi/2,6)]+[(L-.12+.12*math.sin(a),h-.12+.12*math.cos(a)) for a in np.linspace(0,math.pi/2-.1,6)]+[(L,h-.12),(L,0)]
            for q in path: x,y=at(y0+q[0],0); pts.append((x,y,z0+q[1]+q[0]/TR*RI))
            pts=np.array(pts); tn=np.gradient(pts,axis=0); tn/=np.linalg.norm(tn,axis=1)[:,None]; side=np.cross(pts[-1]-pts[0],(0,0,1)); side/=np.linalg.norm(side); base=len(V)
            for p,t in zip(pts,tn):
                u=np.cross(t,side); u/=np.linalg.norm(u)
                for a in range(ns): an=2*math.pi*a/ns; V.append(tuple(p+rad*(math.cos(an)*side+math.sin(an)*u)))
            for i in range(len(pts)-1):
                for a in range(ns): F.append((base+i*ns+a,base+i*ns+(a+1)%ns,base+(i+1)*ns+(a+1)%ns,base+(i+1)*ns+a))
        tri('rails',V,F,b.K['galv'],True)
def oval(r,n=128,ls=LS):
    a=np.linspace(-math.pi/2,math.pi/2,n); E=[(ls+r*math.cos(t),r*math.sin(t)) for t in a]; W=[(-x,-y) for x,y in E]; return E+W
def ring(name,ra,rb,z,mat,n=160):
    A,B=oval(ra,n),oval(rb,n); m=len(A); V=[(*p,z) for p in A]+[(*p,z) for p in B]; F=[(i,(i+1)%m,(i+1)%m+m,i+m)[::-1] for i in range(m)]; return tri(name,V,F,mat)
def grass_far():
    m=M('grassfar'); p=m.pos(); x,y,z=m.sep(p); st=m.math('SINE',m.mul(x,math.pi/5.5)); st=m.rng(st,-.08,.08); a=m.noise(p,.35,6,.6); b=m.noise(p,6,6,.7); f=m.noise(p,95,3,.7)
    c=m.mix(st,(.030,.066,.014),(.046,.092,.019)); c=m.mix(m.rng(a,.4,.75,0,.4),c,(.070,.082,.026)); c=m.mix(m.rng(m.add(b,m.mul(f,.5)),.6,1.0,0,.55),c,(.013,.030,.007))
    m.pbr(Base_Color=c,Roughness=.62,Specular_IOR_Level=.35,Normal=m.bump(m.add(f,m.mul(b,.6)),.03,.9),Sheen_Weight=.25,Sheen_Roughness=.4); return m.m
def tartan():
    m=M('tartan'); p=m.pos(); a=m.noise(p,.5,6,.6); b=m.noise(p,5,6,.65); g=m.voro(p,380); c=m.mix(m.rng(a,.35,.7),(.36,.058,.035),(.44,.095,.058)); c=m.mix(m.rng(b,.5,.75,0,.4),c,(.20,.045,.033)); m.pbr(Base_Color=c,Roughness=m.rng(b,.3,.7,.7,.92),Specular_IOR_Level=.3,Normal=m.bump(m.add(g,m.mul(b,.3)),.0022,.9)); return m.m
def paint(name='paint',tone=(.70,.69,.65),wear=.5):
    m=M(name); p=m.pos(); b=m.noise(p,9,7,.7); f=m.noise(p,120,4,.6); k=m.rng(m.add(b,m.mul(f,.4)),.62+.2*(1-wear),.9,0,1); m.pbr(Base_Color=m.mix(m.mul(k,wear),tone,tuple(t*.42 for t in tone)),Roughness=.7); return m.m
def ground(s,K,near=False):
    g=grass_far(); t=tartan(); w=paint(); ap=K['concrete']('apron',(.16,.15,.14))
    ring('inner',.01,36.4,0,g); ring('track',36.5,46.3,.004,t); ring('apron',46.3,R0+.2,0,ap)
    for i in range(9): ring('lane',36.5+i*1.22-.025,36.5+i*1.22+.025,.0065,w)
    def strip(a,b,wd=.12,z=.012):
        a,b=np.array(a),np.array(b); d=(b-a)/np.linalg.norm(b-a); q=np.array([-d[1],d[0]])*wd/2; tri('ln',[(*(a-q),z),(*(b-q),z),(*(b+q),z),(*(a+q),z)],[(0,1,2,3)],w)
    X,Y=50.0,32.0
    for a,b in(((-X,-Y),(X,-Y)),((-X,Y),(X,Y)),((-X,-Y),(-X,Y)),((X,-Y),(X,Y)),((0,-Y),(0,Y))): strip(a,b)
    for q in(-1,1):
        for d,h in((16.5,20.16),(5.5,9.16)): strip((q*X,-h),(q*(X-d),-h)); strip((q*X,h),(q*(X-d),h)); strip((q*(X-d),-h),(q*(X-d),h))
    a=np.linspace(0,2*math.pi,97); V=[];F=[]
    for k,t_ in enumerate(a[:-1]): V+=[(9.09*math.cos(t_),9.09*math.sin(t_),.012),(9.21*math.cos(t_),9.21*math.sin(t_),.012)]
    F=[(2*i,2*i+1,(2*i+3)%192,(2*i+2)%192) for i in range(96)]; tri('circle',V,F,w)
    # outer land
    m=M('land'); p=m.pos(); c=m.mix(m.noise(p,.02,8,.6),(.05,.055,.03),(.12,.10,.065)); m.pbr(Base_Color=c,Roughness=.95); tri('land',[(-4000,-4000,-2),(4000,-4000,-2),(4000,4000,-2),(-4000,4000,-2)],[(0,1,2,3)],m.m)
def goal(s,K,side=1,x=50.0):
    w=paint('post',(.78,.78,.76),.25); pts=[(x*side,-3.66,0),(x*side,-3.66,2.44),(x*side,3.66,2.44),(x*side,3.66,0)]
    for a,b in zip(pts,pts[1:]): tube('post',[a,b],.06,w)
    n=M('net'); n.pbr(Base_Color=(.7,.7,.68),Roughness=.6); V=[];cu=bpy.data.curves.new('net','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.0022; cu.bevel_resolution=1
    def surf(u,v):   # u along the bar 0..1, v from the bar back and down 0..1
        yy=-3.66+7.32*u; L=1.0+2.6; d=v*L; sag=.10*math.sin(math.pi*u)*math.sin(math.pi*v)
        if d<1.0: return (side*(x+d*.95+.0),yy,2.44-.05*d-sag)
        k=(d-1.0)/2.6; return (side*(x+.95+1.05*k),yy,2.39*(1-k)-sag*.3+.0)
    nu,nv=62,31
    for i in range(nu+1):
        sp=cu.splines.new('POLY'); sp.points.add(nv); sp.points.foreach_set('co',np.array([(*surf(i/nu,j/nv),1) for j in range(nv+1)],'f').ravel())
    for j in range(nv+1):
        sp=cu.splines.new('POLY'); sp.points.add(nu); sp.points.foreach_set('co',np.array([(*surf(i/nu,j/nv),1) for i in range(nu+1)],'f').ravel())
    o=bpy.data.objects.new('net',cu); s.collection.objects.link(o); cu.materials.append(n.m)
    for yy in(-3.66,3.66):
        cu2=cu.copy(); 
def tower(s,K,x,y,h=46,on=0,face=(0,0,6)):
    # lattice mast with a head of 5 x 8 lamps
    g=K['galv']; V=[];o=[]
    legs=[]
    for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1)): legs.append([(x+sx*1.7,y+sy*1.7,-2),(x+sx*.7,y+sy*.7,h)]); tube('leg',legs[-1],.11,g,res=2)
    n=13
    for i in range(n):
        for k in range(4):
            a,b=np.array(legs[k][0]),np.array(legs[k][1]); c,d=np.array(legs[(k+1)%4][0]),np.array(legs[(k+1)%4][1]); t0,t1=i/n,(i+1)/n
            tube('br',[tuple(a+(b-a)*t0),tuple(c+(d-c)*t1)],.04,g,res=1); tube('br',[tuple(a+(b-a)*t1),tuple(c+(d-c)*t1)],.04,g,res=1)
    f=np.array(face,float)-np.array([x,y,h+3]); f[2]=0; f/=np.linalg.norm(f); yaw=math.atan2(-f[0],f[1])+math.pi  # head faces the pitch
    lamp=bpy.data.objects.get('lampsrc')
    if not lamp:
        L1=box('lb',(.62,.34,.62),(0,.10,0),.05,3,K['black']); gm=M('lens'); gm.pbr(Base_Color=(.55,.58,.60),Roughness=.12,Metallic=.0,Specular_IOR_Level=.8,Coat_Weight=1); q=shell('lg',rrect(.54,.54,.08,10),lambda a,b:.02,4,(.004,.02),.002,gm.m,back=False); q.rotation_euler=(math.pi/2,0,0); q.location=(0,-.075,0); bpy.context.view_layer.update(); lamp=join([L1,q],'lampsrc'); hide(lamp)
    pos=[];rot=[]
    for i in range(6):
        for j in range(9): lx,lz=(j-4)*.78,(i-2.5)*.80; c,sn=math.cos(yaw),math.sin(yaw); pos.append((x+lx*c,y+lx*sn,h+3+lz)); rot.append((math.radians(-24+i*1.5),0,yaw))
    scatter('lamps',lamp,pos,rot=np.array(rot)); 
    for i in range(7): lz=(i-3)*.80; c,sn=math.cos(yaw),math.sin(yaw); tube('bar',[(x-3.6*c-(-.32)*sn*-1,y-3.6*sn+.32*c,h+3+lz),(x+3.6*c+.32*sn*-1,y+3.6*sn+.32*c,h+3+lz)],.05,g,res=1)
    return np.array(pos),yaw
