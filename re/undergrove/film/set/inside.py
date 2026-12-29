# what is in the can: garden soil, a living taproot cut into nine equal parts, threads, crumbs in the air
from parts import *
SH=np.load(GEO+'/skin_H.npy').astype(np.float32)
def hf(u,v):
    h,w=SH.shape; x=(np.asarray(u)%1)*w; y=(np.asarray(v)%1)*h; a=np.floor(x).astype(int); b=np.floor(y).astype(int); fx=x-a; fy=y-b; g=lambda i,j:SH[(b+j)%h,(a+i)%w]; return (g(0,0)*(1-fx)+g(1,0)*fx)*(1-fy)+(g(0,1)*(1-fx)+g(1,1)*fx)*fy
outline=lambda th,d:1+.034*np.sin(2*th+.6+d*.021)+.021*np.sin(3*th+2.1-d*.034)+.010*np.sin(5*th+d*.05+.7)
SL=[]; _y=0.
for _i in range(9):
    r_=lambda t:18.5-5.5*t/74.6; h_=6.
    for _ in range(30): a_,b_=r_(_y),r_(_y+h_); h_+=(6350-math.pi*h_/3*(a_*a_+a_*b_+b_*b_))/(math.pi*b_*b_)
    SL.append((_y,h_,r_(_y),r_(_y+h_))); _y+=h_
SLEN=_y; Y0=114.; GAP=3.05
TILT=np.radians([13,16,11,15,12,17,12,14,13]); YAW=np.radians([10,-38,24,-12,41,-27,16,-44,30]); ROLL=np.radians([2.2,-3,2.6,-1.6,3.2,-2.4,1.8,-2.8,2.]); SHX=np.array([.6,-1.5,1.2,-.7,1.7,-1.4,.9,-1.6,.8]); FWD=np.array([2.2,3.4,2.0,3.0,2.4,3.8,2.2,3.,2.4])
def nmap(m,path,vec,strength=1.):
    """xy in red and green, sky in blue: rebuild z, hand back normal and sky"""
    t=m.n('TexImage',{'Vector':vec},image=image(path),interpolation='Cubic').outputs[0]; s=m.n('SeparateColor',{0:t}); x=m.math('MULTIPLY_ADD',s.outputs[0],2.,-1.); y=m.math('MULTIPLY_ADD',s.outputs[1],2.,-1.); z=m.math('SQRT',m.math('MAXIMUM',m.math('SUBTRACT',1.,m.math('ADD',m.math('MULTIPLY',x,x),m.math('MULTIPLY',y,y))),.02)); c=m.n('CombineColor',{0:s.outputs[0],1:s.outputs[1],2:m.math('MULTIPLY_ADD',z,.5,.5)}); return m.n('NormalMap',{'Color':c.outputs[0],'Strength':strength}).outputs[0],s.outputs[2]
def m_skin(ss=1.1):
    m=Mat('skin'); u=m.uv(); a=m.n('TexImage',{'Vector':u},image=image(GEO+'/skin_a.png','sRGB'),interpolation='Cubic').outputs[0]; n,sky=nmap(m,GEO+'/skin_n.png',u,1.15); p=m.obj(); f=m.noise(p,3.2,5,.65).outputs[0]; f2=m.noise(p,.35,4,.6).outputs[0]; l=m.n('RGBToBW',{0:a}).outputs[0]; a=m.mul(a,m.mixf(f,.72,1.28)); a=m.mix(m.math('MULTIPLY',m.ramp(f2,.45,.75),.35),a,m.n('VectorMath',{0:a,1:(1.12,.92,.70)},operation='MULTIPLY').outputs[0])
    nn=m.bump(m.math('ADD',f,m.math('MULTIPLY',m.noise(p,11.,3,.6).outputs[0],.4)),.05,.6,n); b=m.bsdf(Base_Color=a,Roughness=m.mixf(m.ramp(l,.05,.42),.85,.42),Specular_IOR_Level=.45,Coat_Weight=.10,Coat_Roughness=.25,Normal=nn); m.set(b.inputs['Subsurface Weight'],m.math('MULTIPLY',m.ramp(l,.08,.4),.22)); m.set(b.inputs['Subsurface Radius'],(1.,.55,.25)); m.set(b.inputs['Subsurface Scale'],ss); return m.done(b)
def m_face():
    """fresh cut: cream flesh, a woody star, juice standing on it"""
    m=Mat('cutface'); u=m.uv(); a=m.n('TexImage',{'Vector':u},image=image(GEO+'/face_a.png','sRGB'),interpolation='Cubic').outputs[0]; n,sky=nmap(m,GEO+'/face_n.png',u,1.2); p=m.obj(); cells=m.n('TexVoronoi',{'Vector':p,'Scale':5.5}).outputs[0]; w=m.noise(p,.16,4,.55).outputs[0]; a=m.n('VectorMath',{0:m.mul(a,m.mixf(cells,1.12,.95)),1:(1.16,1.06,.86)},operation='MULTIPLY').outputs[0]; nn=m.bump(m.math('SUBTRACT',m.math('MULTIPLY',m.noise(p,2.4,4,.6).outputs[0],.8),m.math('MULTIPLY',cells,.5)),.05,.7,n)
    b=m.bsdf(Base_Color=a,Roughness=.44,Specular_IOR_Level=.5,Coat_Weight=m.ramp(w,.40,.60,.15,.95),Coat_Roughness=.07,Coat_IOR=1.34,Normal=nn); m.set(b.inputs['Subsurface Weight'],.55); m.set(b.inputs['Subsurface Radius'],(1.,.72,.40)); m.set(b.inputs['Subsurface Scale'],2.6); return m.done(b)
def m_thread(name='thread',c=(.60,.50,.36),tr=.25):
    m=Mat(name); k=m.attr('k').outputs[0]; col=m.mix(k,(*c,1),(.22,.14,.07,1)); p=m.pos(); col=m.mul(col,m.mixf(m.noise(p,2.6,4,.6).outputs[0],.6,1.3)); b=m.bsdf(Base_Color=col,Roughness=.5); t=m.n('BsdfTranslucent',{0:m.mul(col,1.1)}); return m.done(m.shmix(tr,b,t))
def drum(i,skin,face,NT=720,st=.16):
    y0,h,a,b=SL[i]; n=int(h/st); ys=np.r_[0,.05,.12,.22,np.linspace(.32,h-.32,n),h-.22,h-.12,h-.05,h]; th=np.arange(NT+1)/NT*2*np.pi; T,Y=np.meshgrid(th,ys,indexing='xy'); D_=y0+Y; r=(a+(b-a)*Y/h)*outline(T,D_)+hf(T/(2*np.pi),(40+D_)/120)*.95; e=np.minimum(Y,h-Y); r-=np.where(e<.38,(1-np.sqrt(np.maximum(0,1-(1-e/.38)**2)))*.34,0); co=np.stack([r*np.sin(T),h/2-Y,r*np.cos(T)],-1).reshape(-1,3); uv=np.stack([T/(2*np.pi),1-(40+D_)/120],-1).reshape(-1,2); m=len(ys); f=grid(m,NT+1); g=link(D.objects.new(f'slice{i}',None)); o=mesh(f'drum{i}',B(co),f,skin,uv=uv); o.parent=g
    q=np.r_[0,np.linspace(.04,1,60)]; 
    for up in(True,False):
        R=r[0] if up else r[-1]; Q,TT=np.meshgrid(q,th,indexing='ij'); rr=Q*R[None,:]; rot=i*2.399+(0 if up else 1.1); yy=((1-Q*Q)*.10+(1-Q**6)*.06*np.sin(np.sin(TT)*Q*5+i)*np.cos(np.cos(TT)*Q*4)+.05*fbm(np.stack([rr*np.sin(TT),0*TT+i,rr*np.cos(TT)],-1),.5,3).reshape(Q.shape)*(1-Q**8))*(1 if up else -1); c=np.stack([rr*np.sin(TT),(h/2 if up else -h/2)+yy,rr*np.cos(TT)],-1).reshape(-1,3); uv=np.stack([.5+np.sin(TT+rot)*Q*.476+.012,.5+np.cos(TT+rot)*Q*.476-.008],-1).reshape(-1,2); f=grid(len(q),NT+1); o=mesh(f'cap{i}{up}',B(c),f if up else f[:,::-1],face,uv=uv); o.parent=g
    return g
def juice(g,i,seed):
    """white latex beads out of the rings, clear juice in between"""
    r=np.random.default_rng(seed); y0,h,a,b=SL[i]; m=Mat('latex'); bs=m.bsdf(Base_Color=(.86,.82,.72,1),Roughness=.10,Coat_Weight=.6,Coat_Roughness=.05); m.set(bs.inputs['Subsurface Weight'],.8); m.set(bs.inputs['Subsurface Radius'],(1.,.8,.6)); m.set(bs.inputs['Subsurface Scale'],.6); m.done(bs); lib=drops_lib(f'lx{i}',5,4,seed,0,.72)
    for o in lib.objects: o.data.materials.clear(); o.data.materials.append(m.m)
    n=70; R=a*np.r_[r.normal(.80,.035,n//2),r.normal(.62,.03,n//4),r.uniform(.1,.9,n-n//2-n//4)]; t=r.uniform(0,6.28,n); s=.13*(1-r.random(n)*.96)**(-1/2.3); s=np.minimum(s,.95); o=scatter(f'latex{i}',lib,B(np.stack([R*np.sin(t),np.full(n,h/2+.02),R*np.cos(t)],1)),s,quat_z(np.tile([0,0,1.],(n,1)),r=r),seed=seed); o.parent=g
    n=90; R=a*np.sqrt(r.random(n))*.92; t=r.uniform(0,6.28,n); s=np.minimum(.10*(1-r.random(n)*.97)**(-1/2.0),1.1); o=scatter(f'wet{i}',drops_lib(f'wt{i}',5,4,seed+9,0,.40),B(np.stack([R*np.sin(t),np.full(n,h/2+.06),R*np.cos(t)],1)),s,quat_z(np.tile([0,0,1.],(n,1)),r=r),seed=seed+1); o.parent=g
def sweep(name,rows,mat,NT=720):
    """rows of y, radius, cx, cz, depth on the skin map"""
    q=np.array(rows,float); th=np.arange(NT+1)/NT*2*np.pi; d=q[:,4]; T=np.tile(th,(len(q),1)); D_=np.repeat(d[:,None],NT+1,1); r=q[:,1:2]*outline(T,D_-40); k=np.minimum(1,q[:,1:2]/16.5); u=T/(2*np.pi); r=r+hf(u*np.maximum(k,.25),D_/120)*.95*np.minimum(1,q[:,1:2]/9)**1.2; co=np.stack([q[:,2:3]+r*np.sin(T),np.repeat(q[:,:1],NT+1,1),q[:,3:4]+r*np.cos(T)],-1).reshape(-1,3); return mesh(name,B(co),grid(len(q),NT+1),mat,uv=np.stack([u*np.maximum(k,.25),1-D_/120],-1).reshape(-1,2))
def interp_rows(keys,n,d0,y0): k=np.array(keys,float); t=np.linspace(0,1,n); s=np.linspace(0,1,len(k)); from_=[np.interp(t,s,k[:,j]) for j in range(k.shape[1])]; a=np.stack(from_,1); ker=np.ones(9)/9; a=np.stack([np.convolve(np.pad(a[:,j],4,'edge'),ker,'valid') for j in range(a.shape[1])],1); return np.concatenate([a,(d0+(y0-a[:,:1]))],1)
class Root:
    def __init__(s,q=1.,seed=5):
        s.g=link(D.objects.new('root',None)); sk=m_skin(); fc=m_face(); s.d=[]
        for i in range(9): g=drum(i,sk,fc,int(720*q) if q<1 else 720,.16/q); g.parent=s.g; juice(g,i,300+i*7) if q>.3 else None; s.d.append(g)
        # crown: shoulder, scars of old leaves, fresh leaves above
        rows=interp_rows([(Y0,18.55,0,0),(Y0+3,19.0,.2,0),(Y0+6,18.7,.8,.0),(Y0+9,17.3,1.8,.1),(Y0+11.5,14.8,3.2,.1),(Y0+13.4,11.6,4.8,.2),(Y0+14.8,7.6,6.4,.2),(Y0+15.6,3.2,7.6,.2),(Y0+15.8,.5,8.0,.2)],int(110*q)+20,40.,Y0); s.crown=sweep('crown',rows,sk); s.crown.parent=s.g; r=np.random.default_rng(seed); b=Bag()
        for j in range(int(700*q)):   # threads left of last year's leaves, thin and crossed
            a=r.uniform(0,6.28); e=r.choice([.12,.34,.58,.80])+r.normal()*.045; y=Y0+6.2+9.2*(1-e); R=np.interp(y-Y0,[6,9,11.5,13.4,14.8,15.6],[18.7,17.3,14.8,11.6,7.6,3.2]); cx=np.interp(y-Y0,[6,9,11.5,13.4,14.8,15.6],[.8,1.8,3.2,4.8,6.4,7.6]); d=np.array([math.sin(a),0,math.cos(a)]); t_=np.array([math.cos(a),0,-math.sin(a)]); l=r.uniform(1.1,4.0)*(1 if r.random()<.88 else 1.9); o=d*(R-.35)+[cx,y-.3,0]; s1,s2=r.normal(size=2)*.45; v,f=tube(curve([o,o+d*l*.16+[0,l*.42,0]+t_*s1*l*.3,o+d*l*r.uniform(-.05,.35)+[0,l*r.uniform(.62,.86),0]+t_*(s1*.6+s2*.25)*l,o+d*l*r.uniform(-.1,.75)+[0,l*r.uniform(.50,1.),0]+t_*(s1+s2)*l],14),np.linspace(.095,.022,14)*r.uniform(.55,1.55),5); b.add(v,f,k=np.full(len(v),r.uniform(.15,1)))
        for j in range(int(120*q)):   # and papery sheaths, torn lengthwise
            a=r.uniform(0,6.28); e=r.choice([.12,.34,.58,.80])+r.normal()*.03; y=Y0+6.2+9.2*(1-e); R=np.interp(y-Y0,[6,9,11.5,13.4,14.8,15.6],[18.7,17.3,14.8,11.6,7.6,3.2]); cx=np.interp(y-Y0,[6,9,11.5,13.4,14.8,15.6],[.8,1.8,3.2,4.8,6.4,7.6]); d=np.array([math.sin(a),0,math.cos(a)]); t_=np.array([math.cos(a),0,-math.sin(a)]); l=r.uniform(1.0,2.9); w0=r.uniform(.45,1.5); T=np.linspace(0,1,10); W_=np.linspace(-1,1,6); TT,WW=np.meshgrid(T,W_,indexing='ij'); wd=w0*(1-TT)**r.uniform(.5,1.1)*(1+.18*np.sin(TT*13+WW*4+j)); o=d*(R-.30)+[cx,y-.25,0]; out_=.10*l*TT+r.uniform(-.1,.55)*l*TT**2+.16*w0*WW**2; c_=o+np.array([0,1.,0])*(l*TT*(1-.12*WW**2))[...,None]+d*out_[...,None]+t_*(WW*wd*.5+r.normal()*.15*l*TT**2)[...,None]; b.add(c_.reshape(-1,3),grid(10,6),k=np.full(60,r.uniform(.05,.75)))
        o=b.obj('scales',m_thread('scale',(.42,.30,.17),.35)); o.parent=s.g
        # what is left of the root goes on down
        L=SLEN; rows=interp_rows([(0,13.0,0,0),(-3,12.9,.0,.2),(-9,11.4,.3,1.),(-16,9.4,.8,2.),(-26,7.2,.6,3.2),(-40,5.4,-.6,4.2),(-60,3.9,-1.6,4.2),(-85,2.8,-.4,3.6),(-110,2.0,1.2,3.),(-135,1.2,.6,2.6),(-150,.4,.2,2.4)],int(620*q)+40,40+L,0); s.tail=sweep('tail',rows,sk,480); s.tail.parent=s.g; q0=np.r_[0,np.linspace(.05,1,40)]; th=np.arange(481)/480*2*np.pi; Q,T=np.meshgrid(q0,th,indexing='ij'); RR=13.0*outline(T,L)+hf(T/(2*np.pi),(40+L)/120)*.95; c=np.stack([Q*RR*np.sin(T),.12*(1-Q*Q)+.03*fbm(np.stack([Q*RR*np.sin(T),0*T,Q*RR*np.cos(T)],-1),.5,3).reshape(Q.shape),Q*RR*np.cos(T)],-1).reshape(-1,3); s.tcap=mesh('tcap',B(c),grid(len(q0),481),fc,uv=np.stack([.5+np.sin(T)*Q*.476+.012,.5+np.cos(T)*Q*.476-.008],-1).reshape(-1,2)); s.tcap.parent=s.tail
        s.pose(np.zeros(9))
    def pose(s,p):
        """p: how far each cut has opened, 0..1. a cut slice tips towards you and slides out"""
        y=Y0
        for i,g in enumerate(s.d):
            e=p[i]; h=SL[i][1]; g.location=Vector(B([SHX[i]*e,y-h/2-GAP*e*.5 if i==0 else y-h/2,FWD[i]*e])); g.rotation_mode='ZXY'; g.rotation_euler=(TILT[i]*e,ROLL[i]*e,YAW[i]*e); y-=h+GAP*e
        s.tail.location=Vector(B([0,y,0])); s.ytail=y; return y
def rr(y):
    """radius of the whole root at height y, for the bed it lies in"""
    y=np.asarray(y,float); d=Y0-y; return np.where(d<0,np.interp(-d,[0,3,6,9,11.5,13.4,15.4],[18.5,19,19,18.6,17.6,15.5,0]),np.where(d<100,18.5-5.5*np.minimum(d,100)/100,np.interp(d,[100,108,118,140],[13,11,8,6])))
class Wall:
    """a vertical face of earth inside the can"""
    def __init__(s,q=1.,seed=8,w=28.25,y0=3.5,y1=141.):
        s.cs=.22; s.w=w; s.nx=int(2*w/s.cs)+1; s.ny=int((y1-y0)/s.cs)+1; s.x=np.linspace(-w,w,s.nx); s.y=np.linspace(y0,y1,s.ny); X,Y=np.meshgrid(s.x,s.y,indexing='ij'); s.X,s.Y=X,Y; s.r=np.random.default_rng(seed); s.y0,s.y1=y0,y1; p=np.stack([X.ravel(),Y.ravel(),0*X.ravel()],1); f=lambda k,o,sd,g=.55:fbm(p,k,o,g,2.1,sd).reshape(X.shape); z=-1.6+2.6*f(.055,3,1)+1.5*f(.16,4,2)+.55*f(.6,4,3); z=np.minimum(z,1.6); z-=2.2*sm(24.5,28.2,np.abs(X)); R=rr(Y)+.9+.7*f(.12,3,4); s.R=R; bed=-np.sqrt(np.maximum(R*R-X*X,0))*1.0-.9*0+.35*f(.5,3,5); s.ch=np.abs(X)<R; rim=np.exp(-((np.abs(X)-R)/2.2)**2)*1.5; s.Z=np.where(s.ch,np.minimum(bed,z),z+rim*np.where(s.ch,0,1)); s.deep=sm(96,20,Y+16*f(.03,3,6)); s.cols=lambda x,y:sm(96,20,y+10*np.sin(x*.21)*.6)
    def at(s,x,y): i=np.clip((np.asarray(x)+s.w)/(2*s.w)*(s.nx-1),0,s.nx-1.001); j=np.clip((np.asarray(y)-s.y0)/(s.y1-s.y0)*(s.ny-1),0,s.ny-1.001); a=i.astype(int); b=j.astype(int); u=i-a; v=j-b; Z=s.Z; return (Z[a,b]*(1-u)+Z[a+1,b]*u)*(1-v)+(Z[a,b+1]*(1-u)+Z[a+1,b+1]*u)*v
    def colour(s,x,y,n,stone=0.):
        r=s.r; k=np.clip(s.cols(x,y)+.22*r.normal(size=n),0,1)[:,None]; a=HUM[r.integers(0,5,n)]*1.05; b=np.array([(.150,.088,.042),(.120,.066,.030),(.185,.118,.062),(.100,.055,.028)])[r.integers(0,4,n)]; return np.clip((a*(1-k)+b*k)*(1+.16*r.normal(size=(n,1)))*(1+.05*r.normal(size=(n,3))),.004,1)
    def spread(s,name,c,n,lo,hi,pw,emb,lift=False,inbed=.25,col=None,yr=None):
        r=s.r; u=r.random(n); q=np.sort((lo**(1-pw)+u*(hi**(1-pw)-lo**(1-pw)))**(1/(1-pw)))[::-1]; x=r.uniform(-s.w,s.w,n); y=r.uniform(*(yr or(s.y0,s.y1)),n); R=rr(y)+.9; inn=np.abs(x)<R+q*.7; k=(~inn&(np.abs(x)+q*.8<28.3))|((q<.55)&(r.random(n)<inbed)&(np.abs(x)<R)); x,y,q=x[k],y[k],q[k]; n=len(x); z=np.empty(n)
        if lift:
            for i in range(n):
                i0,i1=np.searchsorted(s.x,[x[i]-q[i],x[i]+q[i]]); j0,j1=np.searchsorted(s.y,[y[i]-q[i],y[i]+q[i]]); d2=(s.X[i0:i1,j0:j1]-x[i])**2+(s.Y[i0:i1,j0:j1]-y[i])**2; S=s.Z[i0:i1,j0:j1]; m=(d2<q[i]**2)&~s.ch[i0:i1,j0:j1]; z[i]=(np.percentile(S[m],55) if m.any() else s.at(x[i],y[i]))+q[i]*r.uniform(*emb); s.Z[i0:i1,j0:j1]=np.where(m,np.maximum(S,z[i]+.82*np.sqrt(np.maximum(q[i]**2-d2,0))),S)
        else: z=s.at(x,y)+q*r.uniform(*emb,n)
        return scatter(name,c,B(np.stack([x,y,z],1)),q,rquat(n,r),s.colour(x,y,n) if col is None else np.clip(np.asarray(col)[r.integers(0,len(col),n)]*(1+.15*r.normal(size=(n,1))),.01,1),seed=int(r.integers(1e6)))
    def base(s,mat): k=s.deep.ravel()[:,None]; c=HUM[0]*(1-k)+np.array([.115,.066,.032])*k; return mesh('wall',B(np.stack([s.X,s.Y,s.Z],-1).reshape(-1,3)),grid(s.nx,s.ny),mat,attrs={'c':('FLOAT_VECTOR',c)})
def threads(w,r,q=1.):
    """side roots with their fur, and fungus threads"""
    b=Bag(); h=Bag(); fur=0
    for j in range(int(58*q)):
        sd=r.choice([-1,1]); y=r.uniform(14,121); R=float(rr(y))+.2; a=r.uniform(-.25,.55); p=[np.array([sd*R*math.cos(a*.4),y,1.+r.uniform(-1,2.5)])]; d=np.array([sd*1.,r.uniform(-.9,.15)]); L=r.uniform(6,24); r0=r.choice([.10,.16,.24,.42],p=[.4,.32,.2,.08]); n=int(L/.55); x,yy=sd*R,y
        for k in range(n):
            d+=r.normal(size=2)*.24; d[1]-=.045; d/=np.linalg.norm(d); x+=d[0]*.55; yy+=d[1]*.55
            if abs(x)>27.6: d[0]*=-.6; x=np.sign(x)*27.6
            if yy<5: break
            z=max(float(w.at(x,yy)),float(w.at(x+d[0]*.8,yy+d[1]*.8))-.2)+r0*.8; p.append(np.array([x,yy,z]))
        if len(p)<6: continue
        P=np.array(p); P[1:-1,2]=np.convolve(P[:,2],[.25,.5,.25],'valid'); P=curve(P,len(P)*3); rad=r0*np.linspace(1,.38,len(P))*(1+.10*np.sin(np.arange(len(P))*.8+j)); v,f=tube(P,rad,8); b.add(v,f,k=np.full(len(v),r.uniform(0,.45)))
        if r0<.3:
            T=nz(np.gradient(P,axis=0)); m=int(L*26*q); t=r.uniform(.30,.97,m); i=(t*(len(P)-1)).astype(int); D_=nz(np.cross(T[i],r.normal(size=(m,3)))); l=r.uniform(.45,1.5,m)*np.minimum(1,(1-t)*5+.15); c0=P[i]; e=D_*l[:,None]; g=r.normal(size=(m,3))*.22*l[:,None]; w0=nz(np.cross(D_,T[i]))*.011; V=np.stack([c0-w0,c0+w0,c0+e*.5+g*.4-w0*.8,c0+e*.5+g*.4+w0*.8,c0+e+g],1); F=(np.arange(m)[:,None,None]*5+np.array([[0,1,3,2],[2,3,4,4]])[None]).reshape(-1,4); h.add(V.reshape(-1,3),F,k=np.zeros(m*5)); fur+=m
    for j in range(int(46*q)):
        x,y=r.uniform(-26,26),r.uniform(12,136); a=r.uniform(0,6.28); p=[]
        for k in range(int(r.uniform(10,40))):
            a+=r.normal()*.45; x+=math.cos(a)*.5; y+=math.sin(a)*.5
            if abs(x)>27.4 or abs(x)<rr(y)+1.2 or not 6<y<139: break
            p.append((x,y,float(w.at(x,y))+.15))
        if len(p)>5: v,f=tube(curve(p,len(p)*3),.028,5); h.add(v,f,k=np.zeros(len(v)))
    b.obj('siderts',m_thread()); h.obj('fur',m_thread('fur',(.80,.76,.68),.6)); log('fur',fur)
def flying(r,t,n=90,seed=4):
    """crumbs knocked loose by the door. t: seconds of a thousand frames a second, stretched"""
    q=np.random.default_rng(seed); sd=q.choice([-1,1],n); p=np.stack([sd*q.uniform(14,31,n),q.uniform(24,142,n),q.uniform(6,34,n)],1); v=np.stack([sd*q.uniform(-2,16,n),q.uniform(-4,16,n),q.uniform(2,26,n)],1); s=.16*(1-q.random(n)*.97)**(-1/1.9); s=np.minimum(s,2.1); p=p+v*t; p[:,1]-=9.*t*t; ax=nz(q.normal(size=(n,3))); a=q.uniform(0,6.28,n)+q.normal(size=n)*1.6*t; Q=np.concatenate([np.cos(a/2)[:,None],ax*np.sin(a/2)[:,None]],1); return p,s,Q,q
def below(q=1.,W=230.,D0=-150.):
    """the cut through the ground under the moss, dark, only the root is bright in it"""
    r=np.random.default_rng(77); nx,ny=460,300; X,Y=np.meshgrid(np.linspace(-W,W,nx),np.linspace(D0,1.,ny),indexing='ij'); p=np.stack([X.ravel(),Y.ravel(),0*X.ravel()],1); Z=(-9+7*fbm(p,.018,4,.55,2.1,1)+3.4*fbm(p,.07,4,.6,2.1,2)+1.1*fbm(p,.3,4,.6,2.1,3)).reshape(X.shape); Z-=7*np.exp(-(X/13)**2); mesh('cutface',B(np.stack([X,Y,Z],-1).reshape(-1,3)),grid(nx,ny),m_soil('soilCut',.6,False),attrs={'c':('FLOAT_VECTOR',np.tile(HUM[1]*.9,(X.size,1)))}); so=m_soil('soilCI',.6); lib=dress(clods('cutc',10,4,2600),so); n=int(5200*q); x=r.uniform(-W,W,n); y=r.uniform(D0,-1.5,n); s=np.minimum(1.1*(1-r.random(n)*.985)**(-1/2.1),8.); k=np.abs(x)>9+s*.7; x,y,s=x[k],y[k],s[k]; i=np.clip(((x+W)/(2*W)*(nx-1)).astype(int),0,nx-1); j=np.clip(((y-D0)/(1.-D0)*(ny-1)).astype(int),0,ny-1); scatter('cutclods',lib,B(np.stack([x,y,Z[i,j]+s*r.uniform(-.4,.3,len(x))],1)),s,rquat(len(x),r),np.clip(HUM[r.integers(0,5,len(x))]*.9,0,1),seed=5); mesh('dark',B(np.array([[-9000,-9000,-60],[9000,-9000,-60],[9000,-12.,-60],[-9000,-12.,-60]],float)),np.array([[0,1,2,3]]),m_soil('darkm',.0,False),attrs={'c':('FLOAT_VECTOR',np.tile([.004,.003,.002],(4,1)))})
def interior(q=1.,cut=None,air=None):
    r=np.random.default_rng(31); so=m_soil('soilW',.62); st=m_stone(); w=Wall(q); big=dress(clods('wA',10,5,1100),so); mid=dress(clods('wB',12,4,1160),so); fine=dress(clods('wC',10,2,1260),so); peb=dress(clods('wP',8,4,1300,'stone'),st); fl=dress(clods('wF',6,3,1700,'flake'),so)
    w.spread('wbig',big,int(260*q),2.0,5.2,2.1,(-.62,-.05),True); w.spread('wpeb',peb,int(150*q),.8,3.6,2.0,(-.55,.05),True,col=STONE,yr=(6,96)); w.spread('wmid',mid,int(5200*q),.62,2.0,2.3,(-.4,.3),True); w.spread('wmid2',mid,int(26000*q),.26,.65,2.3,(-.2,.55)); w.spread('wfine',fine,int(120000*q),.10,.28,2.1,(-.1,.7)); w.spread('wfl',fl,int(500*q),.5,2.2,2.,(.0,.8)); w.spread('wgr',fine,int(9000*q),.10,.34,2.,(.0,.8),col=np.concatenate([STONE*1.5,[(.42,.36,.27)]])); w.base(m_soil('soilWb',.6,False)); log('wall')
    # the cap of the fill, seen from under the lid
    a=np.linspace(math.pi/2,math.pi*1.5,60); R=np.linspace(0,28.2,40); A,RR=np.meshgrid(a,R,indexing='ij'); X=RR*np.sin(A); Z=RR*np.cos(A); Y=140.6+1.2*fbm(np.stack([X.ravel(),0*X.ravel(),Z.ravel()],1),.09,4,.55,2.1,3).reshape(X.shape); mesh('fillcap',B(np.stack([X,Y,Z],-1).reshape(-1,3)),grid(60,40),m_soil('soilC',.5,False),attrs={'c':('FLOAT_VECTOR',np.tile(HUM[0],(2400,1)))})
    threads(w,r,q); R_=Root(q); 
    if cut is not None: R_.pose(cut)
    if air is not None: p,s,Q,_=flying(r,air); scatter('air',mid,B(p),s,Q,HUM[np.random.default_rng(2).integers(0,5,len(p))]*1.2,seed=3)
    return w,R_
if __name__=='__main__':
    sc=reset(); q=E('Q',.6); can(1,1.,name='can'); interior(q,np.ones(9)*E('CUT',1.),.6); plant(None,dew=.3); wd=bpy.context.scene.world; wd.node_tree.nodes['Background'].inputs[0].default_value=(.30,.29,.26,1) if 'Background' in wd.node_tree.nodes else None; area((-150,E('CY',116.)+90,170),(0,E('CY',116.)-4,4),(60,60),E('KEY',2.4e5),(1.,.93,.82)); area((190,120,120),(0,100,0),(60,160),5e4,(.8,.9,1.)); W=E('W',640); camera((E('CX',-15.),E('CY',116.),E('CZ',150.)),(E('CX',-15.)+1,E('CY',116.)-E('DN',3.),0),42,E('F',16.),(0,E('CY',116.),14),W,int(W*9/16)); out(OUT+'/'+E('NAME','inside_t')+'.exr',E('SPP',24),E('THR',0.)); log('done')
