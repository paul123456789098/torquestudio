import os; _w=os.environ.get('WW'); os.environ['WW']='none'
exec(compile(open(os.path.expanduser('~/claude-blend/assets/re_clover/swatch.py')).read(),'swatch','exec'))
WHICH=(os.environ.get('WO') or 'bag,key,box').split(','); g=G; X,Y=coords(g)
rot2=lambda x,y,a:(x*np.cos(a)+y*np.sin(a),-x*np.sin(a)+y*np.cos(a))
def boxd(x,y,hx,hy,r=0.): ax,ay=np.abs(x)-hx+r,np.abs(y)-hy+r; return np.hypot(np.maximum(ax,0),np.maximum(ay,0))+np.minimum(np.maximum(ax,ay),0)-r
def cd(k,cx=0,cy=0,ang=0.):  # clover mask from guil at scale k
    q=np.load(A+'/guil.npz')['M']; N=q.shape[0]; x,y=rot2(X-cx,Y-cy,ang); u=(x/k+1)/2*N-.5; v=(1-y/k)/2*N-.5; ok=(u>0)*(v>0)*(u<N-1)*(v<N-1); ui=np.clip(u,0,N-2);vi=np.clip(v,0,N-2);i=vi.astype(int);j=ui.astype(int);fy=vi-i;fx=ui-j;b=q.astype(np.float32)/255; return ok*(b[i,j]*(1-fy)*(1-fx)+b[i+1,j]*fy*(1-fx)+b[i,j+1]*(1-fy)*fx+b[i+1,j+1]*fy*fx)
def cord(pts,r,c0,c1,ns=900,nt=22,twist=60.):
    """twisted two ply rope along a 3d polyline"""
    p=np.array(pts,float); s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]); t=np.linspace(0,s[-1],ns); q=np.stack([np.interp(t,s,p[:,k]) for k in range(3)],1); from numpy import convolve
    k=np.hanning(41);k/=k.sum(); q=np.stack([np.convolve(np.pad(q[:,i],20,'edge'),k,'valid') for i in range(3)],1); T=np.gradient(q,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True); U=np.cross(T,[0,0,1.]);U/=np.linalg.norm(U,axis=1,keepdims=True); B=np.cross(U,T); th=np.linspace(0,2*np.pi,nt,endpoint=False); ph=th[None]+t[:,None]*twist; rr=r*(1+.20*np.abs(np.cos(1.5*ph))-.12+.03*np.cos(12*ph))
    v=q[:,None]+U[:,None]*(rr*np.cos(th))[...,None]+B[:,None]*(rr*np.sin(th))[...,None]; idx=np.arange(ns*nt).reshape(ns,nt);a=idx[:-1];b=idx[1:]; f=np.stack([a,np.roll(a,-1,1),np.roll(b,-1,1),b],-1).reshape(-1,4); m=(np.abs(np.cos(1.5*ph))**.6)[...,None]; C=np.array(c0)*(1-m)+np.array(c1)*m; C=C*(1+.10*np.random.default_rng(2).normal(size=(ns,nt,1))); return mk(v.reshape(-1,3).astype(np.float32),f.astype(np.int32),np.clip(C,0,1).reshape(-1,3),np.zeros((ns*nt,2)))
if 'bag' in WHICH:
    reset(RES,40,W); a=-.16; x,y=rot2(X,Y-.0,a); y=y+.16; n1=gn_noise((g,g),3,4,31); n2=gn_noise((g,g),60,3,32); n3=gn_noise((g,g),9,4,33); d=boxd(x,y,.60,.74,.006)+.002*n1; ins=d<0
    crease=lambda u,w=.006:np.exp(-(u/w)**2); z=.060+.007*n1+.0011*n3+.00012*n2; z=z+.030*np.exp(-((x)/.55)**4)*np.exp(-((y-.05)/.60)**4)
    for cx in(-.47,.47): z=z-.010*crease(x-cx,.007)+.005*np.tanh((np.abs(x)-.47)/.02)*(np.sign(cx)==np.sign(x))
    z=z-.013*crease(y+.50,.007)-.006*crease(y+.50+(np.abs(x)-.47)*1.0,.006)*(np.abs(x)>.30)*(y<-.50); z=z+.006*(y>.60)-.007*crease(y-.60,.005); z=np.where(ins,z,-.02)
    paper=np.array([.022,.085,.60])*(1+.022*n3+.030*n2+.03*n1)[...,None]; m=cd(.62,0,0,0)*0
    xx,yy=x,y-.02; k=.40; q=np.load(A+'/guil.npz')['M'];N=q.shape[0];u=(xx/k+1)/2*N-.5;v=(1-yy/k)/2*N-.5;ok=(u>0)*(v>0)*(u<N-1)*(v<N-1);m=ok*q[np.clip(v,0,N-1).astype(int),np.clip(u,0,N-1).astype(int)].astype(np.float32)/255
    C=paper*(1-m[...,None])+np.array([.86,.89,.94])*(1+.02*n2)[...,None]*m[...,None]; w=crease(x-.47,.004)+crease(x+.47,.004)+crease(y+.50,.004); C=C*(1+.35*w[...,None]); holes=np.zeros_like(x)
    for hx in(-.22,.22): e=np.hypot(x-hx,y-.67); holes=np.maximum(holes,(e<.020)); 
    C=np.where(holes[...,None]>.5,.02,C); base=grid(z,np.clip(C,0,1),glo=np.stack([np.full_like(z,.06),0*z],-1))
    def P(px,py,pz): qx,qy=px,py-.16; return (qx*np.cos(a)-qy*np.sin(a),qx*np.sin(a)+qy*np.cos(a),pz)
    t=np.linspace(0,1,60); h1=[P(-.22,.67,.075)]+[P(-.22+.44*s+.02*np.sin(6*s),.67+.36*np.sin(np.pi*s)**.62,.085-.045*np.sin(np.pi*s)) for s in t[1:-1]]+[P(.22,.67,.075)]
    h2=[P(-.20,.72,.04)]+[P(-.20+.46*s,.72+.20*np.sin(np.pi*s)**.55+.05*s,.030) for s in t[1:-1]]+[P(.26,.72,.04)]
    run('bag',[base,cord(h2,.020,(.55,.60,.70),(.80,.84,.90)),cord(h1,.021,(.62,.66,.74),(.90,.92,.95))],att,cut=.0,glo=1)
if 'key' in WHICH:
    W=2.9; X,Y=coords(g); X=X-.42; Y=Y+.02; reset(RES,40,W); a=.62; x,y=rot2(X+.10,Y+.06,a); n1=gn_noise((g,g),4,4,41); n2=gn_noise((g,g),90,3,42); sx=gn_noise((g,g),30,4,43)
    bow=np.hypot(x+.42,y)-.245; bow=np.maximum(bow,-(np.hypot(x+.545,y)-.062)); lob=np.minimum(np.hypot(x+.42,y-.20)-.12,np.hypot(x+.42,y+.20)-.12); neck=boxd(x+.12,y,.09,.085,.02); sh=boxd(x-.36,y,.46,.062,.02); tip=(x-.82)*.7+np.abs(y)*.8+.02; sh=np.maximum(sh,tip)
    teeth=np.full_like(x,9.); 
    for tx,dep in((.18,.052),(.29,.085),(.40,.040),(.51,.095),(.62,.060)): teeth=np.minimum(teeth,np.maximum(np.abs(x-tx)-.030-np.clip(-(y+.062),0,1)*.0,(-(y+.062)-dep)))
    cut=np.full_like(x,-9.)
    for tx,dep in((.235,.040),(.345,.060),(.455,.030),(.565,.055),(.675,.035)): v=np.abs(x-tx)*.95-(.062-(y+0)-0)*0; w=(y-(.062-dep))-np.abs(x-tx)*.95; cut=np.maximum(cut,w)
    d=np.minimum(np.minimum(np.minimum(bow,neck),lob),sh); d=np.maximum(d,-(np.hypot(x+.545,y)-.062)); d=np.maximum(d,cut); hh=.075; ch=np.clip(-d/.022,0,1); z=hh*(1-(1-ch)**2*.55)
    gr=np.exp(-((y+.012)/.012)**2)*(x>.02)*(x<.74); gr2=np.exp(-((y-.026)/.007)**2)*(x>.02)*(x<.70); z=z-.022*gr-.010*gr2; ring=np.abs(np.hypot(x+.42,y)-.185)-.004; z=z-.008*np.exp(-(ring/.006)**2); z=z+.0009*sx*.4+.0007*n1; scr=np.zeros_like(x); r=np.random.default_rng(8)
    for _ in range(140): x0,y0,an,L_=r.uniform(-.7,.8),r.uniform(-.25,.25),r.normal()*.6,r.uniform(.03,.16); u=(x-x0)*np.cos(an)+(y-y0)*np.sin(an); v=-(x-x0)*np.sin(an)+(y-y0)*np.cos(an); scr=np.maximum(scr,(np.abs(u)<L_)*np.exp(-(v/.0016)**2)*r.uniform(.3,1))
    z=z-.0010*scr; z=np.where(d<0,z,-.02); brass=np.array([.78,.57,.27])*(1+.04*n1-.10*scr)[...,None]; C=np.clip(brass,0,1); gl=np.stack([np.clip(.80-.18*scr-.08*np.clip(sx,0,2),0,1),np.ones_like(z)],-1); key=grid(z,C,ext=W/2,glo=gl); key.location=(-.0,0,0)
    # split ring and tag
    def torus(cx,cy,R,rr,tilt=0.,nz=.09,nu=260,nv=26):
        u=np.linspace(0,2*np.pi,nu,endpoint=False);v=np.linspace(0,2*np.pi,nv,endpoint=False);U,V=np.meshgrid(u,v,indexing='ij');px=cx+.42+(R+rr*np.cos(V))*np.cos(U);py=cy-.02+(R+rr*np.cos(V))*np.sin(U);pz=nz+rr*np.sin(V)+tilt*np.cos(U-2.4);idx=np.arange(nu*nv).reshape(nu,nv);f=np.stack([idx,np.roll(idx,-1,0),np.roll(np.roll(idx,-1,0),-1,1),np.roll(idx,-1,1)],-1).reshape(-1,4);vv=np.stack([px,py,pz],-1).reshape(-1,3);return mk(vv.astype(np.float32),f.astype(np.int32),np.tile([.80,.81,.83],(len(vv),1)),np.tile([.88,1.],(len(vv),1)))
    kx,ky=(-.545)*np.cos(a)-.10,(-.545)*np.sin(a)-.06; rx,ry=kx-.12,ky-.10; R1=torus(rx,ry,.165,.013,.045,.075); R2=torus(rx+.004,ry-.003,.165,.013,.045,.101)
    # leather tag
    b=2.35; tx,ty=rx+.165*np.cos(b),ry+.165*np.sin(b); p,q_=rot2(X-tx,Y-ty,b); dt=boxd(p-.30,q_,.36,.170,.045); dt=np.maximum(dt,-(np.hypot(p-.02,q_)-.030)); t1=np.clip(-dt/.016,0,1); zt=.034*(1-(1-t1)**2)+.0012*gn_noise((g,g),70,4,44)+.002*n1; st=np.exp(-((dt+.030)/.004)**2); zt=zt-.006*st; dash=(np.sin((np.where(np.abs(q_)>.10,p,q_))*150)>-.2); zt=zt+.010*st*dash
    k=.135; Nq=np.load(A+'/guil.npz')['M'];N=Nq.shape[0];u=((p-.36)/k+1)/2*N-.5;v=(1-q_/k)/2*N-.5;ok=(u>0)*(v>0)*(u<N-1)*(v<N-1);m=ok*Nq[np.clip(v,0,N-1).astype(int),np.clip(u,0,N-1).astype(int)].astype(np.float32)/255; zt=zt-.007*m; Ct=np.array([.020,.075,.50])*(1+.10*gn_noise((g,g),40,4,45)+.06*n1)[...,None]; Ct=np.where(((st*dash)>.35)[...,None],np.array([.82,.85,.90]),Ct); Ct=Ct*(1-.35*m[...,None]); zt=np.where(dt<0,zt,-.02); tag=grid(zt,np.clip(Ct,0,1),ext=W/2,glo=np.stack([np.full_like(zt,.30),0*zt],-1))
    run('key',[key,tag,R1,R2],att,cut=.0,glo=1); W=2.24; X,Y=coords(g)
if 'box' in WHICH:
    reset(RES,40,W); a=.20; x,y=rot2(X,Y,a); n1=gn_noise((g,g),2.4,4,51); n2=gn_noise((g,g),14,4,52); fib=gn_noise((g,g),110,4,53); d=boxd(x,y,.80,.60,.016)+.0025*n1; t=np.clip(-d/.018,0,1); fl=.5+.5*np.sin(y*2*np.pi/.055); seam=np.exp(-(y/.0045)**2)
    z=.46-.016*(1-t)**2+.0040*n1+.0011*(fl-.5)+.0005*n2+.00018*fib-.014*seam+.0045*np.exp(-(np.abs(y)/.10)**2); z=z-.004*np.exp(-((np.abs(x)-.775)/.005)**2); C=np.array([.50,.345,.205])*(1+.085*fib+.030*n2+.04*n1-.04*(1-fl))[...,None]; ed=np.clip(1+d/.020,0,1)**2; C=C*(1+.30*ed[...,None])
    tp=(np.abs(y)<.105)*(d<0); wr=gn_noise((g,g),6,3,54); z=np.where(tp>.5,z+.0045+.0009*wr,z); tc=np.array([.024,.085,.60])*(1+.05*wr)[...,None]; per=.30; px=((x+.15)%per)-per/2; tri=(px>-.042)*(px<.050)*(np.abs(y)<(.050-px)*.60); tc=np.where(tri[...,None],np.array([.86,.89,.94]),tc); C=np.where(tp[...,None]>.5,tc,C)
    # handling marks
    ax_,ay_=x-.60,y+.36; ar=np.maximum((np.abs(np.abs(ax_)-.048)<.012)*(np.abs(ay_)<.06),(ay_>.045)*(ay_<.105)*(np.abs(np.abs(ax_)-.048)<(.105-ay_)*.55)); ar=np.maximum(ar,(np.abs(ay_+.085)<.009)*(np.abs(ax_)<.095)); C=C*(1-.86*ar[...,None])+np.array([.03,.06,.24])*.86*ar[...,None]
    z=np.where(d<0,z,-.02); run('box',[grid(z,np.clip(C,0,1),glo=np.stack([np.where(tp>.5,.45,.03),0*z],-1))],att,cut=.0,aod=(.05,.3),glo=1)
