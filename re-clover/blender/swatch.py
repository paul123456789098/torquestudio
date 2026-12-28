import os; exec(compile(open(os.path.expanduser('~/claude-blend/assets/re_clover/cap.py')).read(),'cap','exec'))
RES=int(os.environ.get('WR','1536')); G=int(os.environ.get('WG','1400')); WHICH=os.environ.get('WW','paper,card,bis,wool').split(','); W=2.24
def gn_noise(sh,f,oct=5,seed=0,rough=.55,ang=None):
    """periodic fbm by fourier synthesis"""
    r=np.random.default_rng(seed); h,w=sh; ky=np.fft.fftfreq(h)*h; kx=np.fft.rfftfreq(w)*w; k=np.hypot(ky[:,None],kx[None])/f; a=np.where(k<.7,0,np.maximum(k,.7)**(-1-(1-rough)*1.6))*np.exp(-(k/2**oct)**2); s=np.fft.irfft2(a*np.exp(2j*np.pi*r.random((h,w//2+1))),s=(h,w)); return (s/s.std()).astype(np.float32)
def grid(z,col=None,ext=W/2,glo=None):
    h,w=z.shape; xs=np.linspace(-ext,ext,w); ys=np.linspace(ext,-ext,h); X,Y=np.meshgrid(xs,ys); v=np.stack([X,Y,z],-1).reshape(-1,3).astype(np.float32); i=np.arange(h*w).reshape(h,w); f=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4).astype(np.int32); return mk(v,f,col,glo)
def mk(v,f,col=None,glo=None):
    me=bpy.data.meshes.new('m'); nf=len(f); k=f.shape[1]; me.vertices.add(len(v)); me.vertices.foreach_set('co',v.ravel()); me.loops.add(nf*k); me.loops.foreach_set('vertex_index',f.ravel()); me.polygons.add(nf); me.polygons.foreach_set('loop_start',np.arange(0,nf*k,k,dtype=np.int32)); me.polygons.foreach_set('use_smooth',np.ones(nf,dtype=bool)); me.update(calc_edges=True)
    if col is not None: at=me.attributes.new('C','FLOAT_COLOR','POINT'); at.data.foreach_set('color',np.concatenate([col.reshape(-1,3),np.ones((len(v),1))],1).astype(np.float32).ravel())
    if glo is not None: at=me.attributes.new('G','FLOAT_COLOR','POINT'); at.data.foreach_set('color',np.concatenate([glo.reshape(-1,2),np.zeros((len(v),1)),np.ones((len(v),1))],1).astype(np.float32).ravel())
    o=bpy.data.objects.new('m',me); bpy.context.scene.collection.objects.link(o); return o
def run(tag,objs,albfn,cut=None,aod=(.05,.25),glo=None):
    def use(m):
        def f():
            for o in objs: o.data.materials.clear(); o.data.materials.append(m)
        return f
    c=shoot(tag+'_a',use(emis('a',albfn)),40); n=shoot(tag+'_n',use(emis('n',geo_normal)),24); z=shoot(tag+'_z',use(emis('z',geo_height)),10); q=shoot(tag+'_o',use(emis('o',lambda n:n('ShaderNodeCombineXYZ',{0:ao(n,aod[0],24),1:ao(n,aod[1],24),2:0.}))),48); g_=shoot(tag+'_g',use(emis('g',lambda n:n('ShaderNodeAttribute',None,None,attribute_name='G').outputs[0])),16) if glo else np.zeros_like(c)
    al=c[...,3:4]; d=lambda x,k:x[...,:k]/np.maximum(x[...,3:4],1e-3); a=al if cut is None else al*np.clip((z[...,:1]/np.maximum(z[...,3:4],1e-3)-cut)/.004,0,1); save16('sw_'+tag,np.concatenate([d(c,3),d(n,3),d(z,1),a,d(q,2),d(g_,2)],-1)); print('SW',tag,'ok',flush=True)
att=lambda n:n('ShaderNodeAttribute',None,None,attribute_name='C').outputs[0]
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def coords(g=G): x=np.linspace(-W/2,W/2,g,dtype=np.float32); return np.meshgrid(x,-x)
def rs(a,g):  # box/linear resample of -1..1 art into the W frame
    N=a.shape[0]; X,Y=coords(g); u=(X+1)/2*N-.5; v=(1-Y)/2*N-.5; i=np.clip(np.floor(v).astype(int),0,N-2); j=np.clip(np.floor(u).astype(int),0,N-2); fy=np.clip(v-i,0,1); fx=np.clip(u-j,0,1); b=a.astype(np.float32); return b[i,j]*(1-fy)*(1-fx)+b[i+1,j]*fy*(1-fx)+b[i,j+1]*(1-fy)*fx+b[i+1,j+1]*fy*fx
if 'paper' in WHICH:
    reset(RES,40,W); g=max(G,int(os.environ.get('WP','2200'))); X,Y=coords(g); q=np.load(A+'/guil.npz'); a,b,c,m=[rs(q[k],g)/255 for k in 'ABCM']
    w=.006*gn_noise((g,g),3,3,1); body=np.maximum(np.abs(X+w)-1.,np.abs(Y)-1.); ins=ss(.004,-.004,body); fib=gn_noise((g,g),90,4,2); mot=gn_noise((g,g),12,4,3); ink=np.clip(a*.55+b+c,0,1)
    z=.050+.0045*gn_noise((g,g),2.2,2,4)+.00035*fib+.0008*mot+.0050*ink+.018*ss(0,1,m)+.004*ss(.1,.9,b); z=np.where(ins>.5,z,-.02)
    base=np.array([.86,.875,.87])*(1+.018*fib+.02*mot)[...,None]; navy=np.array([.012,.045,.20]); blue=np.array([.020,.105,.60]); teal=np.array([.20,.42,.66]); C=base; C=C*(1-a[...,None]*.55)+teal*a[...,None]*.55; C=C*(1-b[...,None]*.92)+blue*b[...,None]*.92; C=C*(1-c[...,None]*.96)+navy*c[...,None]*.96
    fx=np.random.default_rng(5)
    for _ in range(90):
        x0,y0,an,L=fx.uniform(-1,1),fx.uniform(-1,1),fx.uniform(0,6.28),fx.uniform(.02,.05); u=(X-x0)*np.cos(an)+(Y-y0)*np.sin(an); v=-(X-x0)*np.sin(an)+(Y-y0)*np.cos(an)-6*(u**2); k=(np.abs(u)<L)*np.clip(1-np.abs(v)/.0022,0,1); C=C*(1-k[...,None]*.7)+np.array([.55,.12,.12] if fx.random()<.4 else [.10,.22,.70])*k[...,None]*.7
    run('paper',[grid(z,C)],att,cut=.01)
if 'card' in WHICH:
    reset(RES,40,W); g=G; X,Y=coords(g); P=.118; n1=gn_noise((g,g),2.4,5,11); n2=gn_noise((g,g),16,5,12); edge=X*.86-Y*.52-.08+.085*n1+.030*n2; torn=ss(-.006,.006,edge)   # right/bottom side torn open
    fl=.5+.5*np.sin((X+.004*n2)*2*np.pi/P); fl=fl**.82; fib=gn_noise((g,g),110,4,13); st=np.repeat(gn_noise((g,64),70,3,14).mean(1,keepdims=True),g,1); mot=gn_noise((g,g),20,5,15)
    liner=.170+.0050*(fl-.5)+.0008*n2+.00022*fib+.0004*mot; med=.030+.115*fl+.00030*fib+.0010*mot; lip=np.exp(-((edge+.012)/.016)**2)*.018*(1+.6*n2)+np.exp(-((edge-.012)/.012)**2)*.010; z=liner*(1-torn)+med*torn+lip
    pn=gn_noise((g,g),7,5,16); patch=ss(1.05,1.35,pn)*torn*(edge<.55); z=np.where(patch>.5,np.maximum(z,.142+.0005*fib+.002*n2),z)
    outer=np.maximum(np.abs(X)-1.,np.abs(Y)-1.)+.004*n2; inside=outer<0; z=np.where(inside,z,-.03)
    kr=np.array([.50,.345,.205]); C=kr*(1+.085*fib+.06*mot+.045*n2-.05*(1-fl))[...,None]; spk=(gn_noise((g,g),150,2,17)>2.5); C=np.where(spk[...,None],C*.55,C); mc=np.array([.435,.295,.175])*(1+.07*fib+.06*mot)[...,None]*(.72+.38*fl)[...,None]; C=C*(1-torn[...,None])+mc*torn[...,None]
    rim=np.exp(-((edge+.004)/.022)**2)*(.6+.4*ss(-1,1,n2)); C=C*(1-rim[...,None]*.75)+np.array([.72,.60,.45])*rim[...,None]*.75; C=np.where(patch[...,None]>.5,np.array([.60,.46,.31])*(1+.08*fib)[...,None],C)
    # printed handling arrows, tape
    def arrow(cx): sh=(np.abs(X-cx)<.034)*(Y>.18)*(Y<.44); hd=(Y>=.42)*(Y<.62)*(np.abs(X-cx)<(.62-Y)*.50); return np.maximum(sh,hd).astype(np.float32)
    ink=np.maximum(np.maximum(arrow(-.66),arrow(-.40)),((np.abs(Y-.10)<.017)*(X>-.80)*(X<-.26)).astype(np.float32))*(1-torn)*(.86+.10*np.clip(fib,-1,1)); C=C*(1-ink[...,None]*.9)+np.array([.030,.075,.36])*ink[...,None]*.9
    v_=Y*.985+X*.17+.60; tp=np.clip((.135-np.abs(v_))/.003,0,1)*(edge<-.03)*inside; wr=gn_noise((g,g),7,2,18); w3=gn_noise((g,g),34,3,19)
    z=np.where(tp>.5,.178+.0040*(fl-.5)+.0007*wr+.00025*w3,z); tc=np.array([.030,.095,.62])*(1+.05*wr+.03*w3)[...,None]; stripe=(np.abs(np.abs(v_)-.082)<.012); tc=np.where(stripe[...,None],np.array([.80,.85,.93]),tc); C=np.where(tp[...,None]>.5,tc,C)
    run('card',[grid(z,C)],att,cut=.0)
if 'bis' in WHICH:
    reset(RES,40,W); g=G; X,Y=coords(g); s=.90; ax,ay=np.abs(X),np.abs(Y); r=.10; d=np.hypot(np.maximum(ax-(s-r),0),np.maximum(ay-(s-r),0))-r+np.minimum(np.maximum(ax-(s-r),ay-(s-r)),0)
    per=np.where(ax>ay,Y,X); d=d-.030*np.abs(np.sin(per*np.pi*9.5/s*.5))**.8-.050*np.exp(-((ax-s)**2+(ay-s)**2)/.012); n1=gn_noise((g,g),4,4,21); n2=gn_noise((g,g),22,4,22,.5); n3=gn_noise((g,g),120,3,23,.6); d=d+.004*n1
    t=np.clip(-d/.10,0,1); z=.165*np.sqrt(np.clip(1-(1-t)**2,0,1))*(.96+.010*n1)+.0016*n2+.00055*n3
    for i in range(-3,4):
        for j in range(-3,4):
            if abs(i)<2 and abs(j)<2: continue
            hx,hy=i*.245+.004*np.sin(i*7+j),j*.245+.004*np.cos(i+5*j); rr=np.hypot(X-hx,Y-hy); z=z-.085*np.exp(-(rr/.021)**4)+.006*np.exp(-((rr-.036)/.014)**2)
    q=np.load(A+'/guil.npz'); e=.62; N=q['M'].shape[0]; u=(X/e+1)/2*N-.5; v=(1-Y/e)/2*N-.5; ok=(u>0)*(v>0)*(u<N-1)*(v<N-1); mm=np.where(ok,q['M'][np.clip(v,0,N-1).astype(int),np.clip(u,0,N-1).astype(int)]/255.,0).astype(np.float32); k=np.fft.rfft2(mm); fy=np.fft.fftfreq(g)[:,None]; fx=np.fft.rfftfreq(g)[None]; px=g/1400.; bl=lambda s_:np.fft.irfft2(k*np.exp(-2*(np.pi*s_*px)**2*(fy**2+fx**2)),s=(g,g))
    b1=np.clip(bl(4.5),0,1); b2=np.clip(bl(12.),0,1); gr=4*b1*(1-b1); z=z-.040*gr**1.3+.026*ss(.55,1.,b2)*b1
    pores=gn_noise((g,g),70,4,24,.8); z=z-.010*ss(1.9,2.9,pores)-.004*ss(1.5,2.6,gn_noise((g,g),130,3,25,.8)); z=np.where(d<0,z,-.03)
    Kf=lambda a_,s_:np.fft.irfft2(np.fft.rfft2(a_)*np.exp(-2*(np.pi*s_*px)**2*(fy**2+fx**2)),s=(g,g)).astype(np.float32); zc=np.where(d<0,z,0.); cav=Kf(zc,14.)-zc; fine=Kf(zc,4.)-zc
    L3=lambda c0,c1,c2,t_:np.where((t_<.5)[...,None],np.array(c0)*(1-2*t_)[...,None]+np.array(c1)*(2*t_)[...,None],np.array(c1)*(2-2*t_)[...,None]+np.array(c2)*(2*t_-1)[...,None])
    m1=np.clip(.5+.20*gn_noise((g,g),3.4,5,61),0,1); m2=gn_noise((g,g),30,5,62,.7); m3=gn_noise((g,g),80,3,63,.7); C=L3((.55,.305,.112),(.68,.425,.185),(.77,.530,.268),m1); lay=lambda C,f,c:C*(1-f[...,None])+np.array(c)*f[...,None]
    C=lay(C,.80*(1-ss(.03,.150,z)),(.27,.108,.032)); C=lay(C,.26*ss(.3,1.8,m2),(.84,.65,.39)); C=lay(C,.42*ss(1.5,2.6,m3),(.36,.165,.055)); C=lay(C,.62*ss(.004,.030,cav),(.225,.092,.030)); C=lay(C,.34*ss(.001,.007,fine),(.30,.13,.042)); C=lay(C,.40*ss(.002,.010,-cav)*ss(.10,.15,z),(.46,.215,.072))
    run('bis',[grid(z,np.clip(C,0,1))],att,cut=.0)
if 'wool' in WHICH:
    reset(RES,40,W); rng=np.random.default_rng(3); T=int(os.environ.get('WT','58')); pit=2.0/T; R=pit*.60; ns,nt=int(os.environ.get('WS','620')),18; objs=[]
    def over(i,j):  # warp i over weft j : 2/2 twill turned into a herringbone
        k=i%16; kk=k if k<8 else 15-k; return ((kk+j)%4)<2
    for kind in(0,1):
        V=[];F=[];Cc=[];off=0
        for i in range(T):
            e0,e1=-1-.035-rng.random()*.055,1+.035+rng.random()*.055; s=np.linspace(e0,e1,ns); c=(i+.5)*pit-1; js=(s+1)/pit-.5; j0=np.floor(js).astype(int); f=js-j0
            up=lambda j:np.array([1. if (over(i,int(q)) if kind==0 else not over(int(q),i)) else -1. for q in j]); h=up(j0)*(1-ss(0,1,f))+up(j0+1)*ss(0,1,f); zz=h*R*.60; wob=.10*pit*np.interp(s,np.linspace(-1.2,1.2,30),rng.normal(size=30)); fr=ss(.98,1.09,np.abs(s)); wob=wob+fr*rng.normal()*pit*.8; zz=zz-fr*R*.6
            th=np.linspace(0,2*np.pi,nt,endpoint=False); tw=s/pit*1.55; ph=rng.random()*6; prof=1+.085*np.cos(3*(th[None]+tw[:,None]*2.1+ph))+.050*np.cos(8*(th[None]+tw[:,None]*2.4)+rng.random()*6)+.05*rng.normal(size=(ns,nt)); rad=R*.98*prof*(1-.5*fr)[:,None]
            across=c+wob[:,None]+rad*np.cos(th)*.98; up_=zz[:,None]+rad*np.sin(th)*.80+.10; along=np.repeat(s[:,None],nt,1); v=np.stack([across,along,up_] if kind==0 else [along,across,up_],-1).reshape(-1,3); idx=np.arange(ns*nt).reshape(ns,nt); a=idx[:-1];b=idx[1:]; F.append(np.stack([a,np.roll(a,-1,1),np.roll(b,-1,1),b],-1).reshape(-1,4)+off); off+=len(v); V.append(v)
            hue=np.array([.030,.085,.36]) if kind==0 else np.array([.70,.72,.74]); hue=hue*(1+.16*rng.normal()); mel=1+.20*np.cos(8*(th[None]+tw[:,None]*2.4))+.16*rng.normal(size=(ns,nt)); Cc.append(np.clip(hue*mel[...,None],0.004,1).reshape(-1,3))
        objs.append(mk(np.concatenate(V).astype(np.float32),np.concatenate(F).astype(np.int32),np.concatenate(Cc)))
    # loose fuzz
    V=[];F=[];Cc=[];off=0
    for i in range(int(os.environ.get('WF','5200'))):
        x,y,an,L=rng.uniform(-1.02,1.02),rng.uniform(-1.02,1.02),rng.uniform(0,6.28),rng.uniform(.03,.11); s=np.linspace(-1,1,10); cv=rng.normal()*.5; px=x+L*(s*np.cos(an)-cv*s*s*np.sin(an)); py=y+L*(s*np.sin(an)+cv*s*s*np.cos(an)); pz=.10+R*.72+.012*(1-s*s)*rng.random()+.004; r_=.0011; nx,ny=-np.sin(an),np.cos(an); a=np.stack([px+nx*r_,py+ny*r_,pz],1); b=np.stack([px-nx*r_,py-ny*r_,pz],1); v=np.concatenate([a,b]); i0=np.arange(9); F.append(np.stack([i0,i0+1,i0+11,i0+10],1)+off); off+=20; V.append(v); Cc.append(np.repeat((np.array([[.05,.12,.45]]) if rng.random()<.5 else np.array([[.78,.80,.83]])),20,0))
    objs.append(mk(np.concatenate(V).astype(np.float32),np.concatenate(F).astype(np.int32),np.concatenate(Cc)))
    run('wool',objs,att,aod=(.035,.16))
