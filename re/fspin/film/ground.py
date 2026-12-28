"""a real piece of lane for the camera that looks straight down: stones that stand up, water that lies flat between them, rubber crumbs. Everything is built from numbers, one array is one patch of ground"""
def nfield(nx,ny,dx,seed,l0,l1,H=.8):
    """soft random relief with details from l0 to l1 metres, spread 1"""
    rg=np.random.default_rng(seed); fy=np.fft.fftfreq(ny,dx)[:,None]; fx=np.fft.rfftfreq(nx,dx)[None]; f=np.hypot(fx,fy); a=np.where(f>0,np.maximum(f,1e-6)**(-(H+1.)),0.)*np.exp(-(f*l0)**2)*(1-np.exp(-(f*l1)**4)); s=(rg.normal(size=f.shape)+1j*rg.normal(size=f.shape))*a; r=np.fft.irfft2(s,s=(ny,nx)); r-=r.mean(); return (r/r.std()).astype(np.float32)
def nss(v,a,b): t=np.clip((v-a)/(b-a),0,1); return t*t*(3-2*t)
def pix(n):
    im=bpy.data.images.load(os.path.join(HERE,n)); im.colorspace_settings.name='Non-Color'; w,h=im.size; a=np.empty(w*h*4,np.float32); im.pixels.foreach_get(a); bpy.data.images.remove(im); return a.reshape(h,w,4)[:,:,:3]
def toimg(name,a,srgb=False):
    h,w=a.shape[:2]; im=bpy.data.images.new(name,w,h,alpha=True,float_buffer=True); im.colorspace_settings.name='Non-Color'; im.pixels.foreach_set(np.ascontiguousarray(a,np.float32).ravel()); im.update(); im.pack(); return im
def lay(X0,X1,Y0,Y1,R,lift,streaks,seam,seed=3,LV=0.,hs=1.55,uv=2.9,st=2):
    """lift(x,y): millimetres the ground is raised by; streaks: tyre marks; seam: joint filled with tar"""
    nx=int(round((X1-X0)*R)); ny=int(round((Y1-Y0)*R)); dx=1./R; x=X0+(np.arange(nx)+.5)*dx; y=Y0+(np.arange(ny)+.5)*dx; X,Y=np.meshgrid(x.astype(np.float32),y.astype(np.float32))
    C=pix('asphalt_c.png'); C=np.where(C<=.04045,C/12.92,((C+.055)/1.055)**2.4); Q=pix('asphalt_orh.png'); Nn=pix('asphalt_n.png'); n=C.shape[0]
    def smp(a,u,v):
        u=(u%1.)*n-.5; v=(v%1.)*n-.5; i=np.floor(u).astype(np.int32); j=np.floor(v).astype(np.int32); fu=(u-i)[...,None]; fv=(v-j)[...,None]; i0=i%n; i1=(i+1)%n; j0=j%n; j1=(j+1)%n; return (a[j0,i0]*(1-fu)+a[j0,i1]*fu)*(1-fv)+(a[j1,i0]*(1-fu)+a[j1,i1]*fu)*fv
    m1=nfield(nx,ny,dx,seed+50,.05,.35); out=None                       # three differently laid copies, joined along the stones, so that nothing repeats
    for k,(a,ou,ov) in enumerate([(0,.13,.41),(1,.57,.09),(3,.81,.73)]):
        c,s=[(1,0),(0,1),(-1,0),(0,-1)][a]; u=(c*X+s*Y)*uv+ou; v=(-s*X+c*Y)*uv+ov; al=smp(C,u,v); q=smp(Q,u,v); nn=smp(Nn,u,v)*2-1; nxw=c*nn[...,0]-s*nn[...,1]; nyw=s*nn[...,0]+c*nn[...,1]
        b=q[...,2]+(0. if k==0 else (np.roll(m1,k*317,0) if k==2 else m1)*.55-.25); pack=np.concatenate([al,q[...,:2],np.stack([nxw,nyw,q[...,2]],-1)],-1).astype(np.float32)
        if out is None: out=pack; best=b
        else: t=nss(b-best,-.06,.06)[...,None]; out=out*(1-t)+pack*t; best=np.maximum(b,best)
    al=out[...,:3]; ao=out[...,3]; ro=out[...,4]; nxy=out[...,5:7]; h0=out[...,7]; h=1.-np.exp(-(np.clip(h0,0,1)/.30)**1.35);     # worn flat on top, pits between the stones
    g1=al.mean(-1,keepdims=True); al=g1+(al-g1)*.30
    n1=nfield(nx,ny,dx,seed,.10,.85,1.); n2=nfield(nx,ny,dx,seed+1,.02,.22,.8); n3=nfield(nx,ny,dx,seed+2,.003,.03,.6); nd=nfield(nx,ny,dx,seed+3,.05,.6,.7)
    U=lift(X,Y,n1,n2); g=U+hs*h+.12*n3; d=LV-g; s_=.16; z=LV+s_*np.logaddexp(0.,(g-LV)/s_); water=nss(d,-.05,.42)
    fy=np.fft.fftfreq(ny,dx)[:,None]; fx=np.fft.rfftfreq(nx,dx)[None]; bl=lambda a,r:np.fft.irfft2(np.fft.rfft2(a)*np.exp(-2*(math.pi*r)**2*(fx*fx+fy*fy)),s=(ny,nx)).astype(np.float32)
    damp=nss(LV-bl(g,.007),-3.4,-.1)
    al=al*(1.+.16*nd)[...,None]; dirt=nss(nd,.4,1.5)[...,None]*.40; al=al*(1-dirt)+np.array([.040,.035,.031],np.float32)*dirt
    rub=np.zeros_like(h)
    for(yc,sl,cv,wd,k,sd)in streaks:
        c=Y-(yc+sl*X+cv*X*X); a=nss(np.abs(c)+.012*n2,wd/2,wd/2-.035); q=nfield(ny,1,dx,sd,.004,.05,.4)[0]; sn=np.interp(c.ravel(),(np.arange(ny)-ny/2)*dx,q).reshape(c.shape); edge=np.exp(-((np.abs(c)-wd*.36)/(wd*.12))**2); rub=np.maximum(rub,a*k*np.clip(.55+.28*sn+.35*edge+.16*n2+.10*n1,0,1))
    rub=rub*nss(h,.10,.42); al=al*(1-.80*rub)[...,None]+.0052*rub[...,None]; ro=np.clip(ro*.80,.2,.95); ro=ro*(1-rub)+rub*(.40+.10*(1-h))
    if seam is not None:
        c=Y-seam[0]-seam[1]*X-.020*np.interp(X.ravel(),x,nfield(nx,1,dx,seed+9,.05,.4,.9)[0]).reshape(X.shape); sm=nss(np.abs(c)+.0035*n2+.0015*n3,seam[2]*.5+.004,seam[2]*.5-.002); al=al*(1-sm)[...,None]+(.0065+.002*n2)[...,None]*sm[...,None]; ro=ro*(1-sm)+(.27+.05*np.clip(n3,-1,1))*sm; nxy=nxy*(1-.86*sm)[...,None]; z=z*(1-sm)+np.maximum(U+hs*.62,LV+.1)*sm; water=water*(1-sm*(U+hs*.62>LV))
    # deep in the water the stones are still there, only darker
    use=h0*.60+.5*(.5+.17*n1)+.5*(.5+.17*n2); I1=np.concatenate([np.clip(al,.002,1),water[...,None]],-1); I2=np.stack([nxy[...,0]*.5+.5,nxy[...,1]*.5+.5,ro,damp],-1); I3=np.stack([use,ao,rub,h],-1)
    Z=z[::st,::st]*.001; vx,vy=X[::st,::st],Y[::st,::st]; a,b=Z.shape; v=np.stack([vx,vy,Z],-1).reshape(-1,3); i,j=np.meshgrid(np.arange(a-1),np.arange(b-1),indexing='ij'); q=i*b+j; f=np.stack([q,q+1,q+b+1,q+b],-1).reshape(-1,4)
    wf=water[::st,::st].ravel(); pw=nss(wf[f].mean(1),.01,.30); wet=np.random.default_rng(seed+7).random(len(f))<pw
    print('lane',nx,ny,'verts',len(v),'water',round(float(water.mean()),3),flush=True); return dict(v=v,f=f,wet=wet,z=z*.001,x=x,y=y,I1=I1,I2=I2,I3=I3,ext=(X0,X1,Y0,Y1),R=R)
def lanemat(G,rip=.012,pv=0.):
    m=M('asphalt'); X0,X1,Y0,Y1=G['ext']; g=m.n('ShaderNodeTexCoord').outputs['Object']; uv=m.n('ShaderNodeMapping',i={0:g,1:(-X0/(X1-X0),-Y0/(Y1-Y0),0),3:(1/(X1-X0),1/(Y1-Y0),1.)}).outputs[0]
    t1=m.tex(toimg('I1',G['I1']),uv,'EXTEND'); t2=m.tex(toimg('I2',G['I2']),uv,'EXTEND'); t3=m.tex(toimg('I3',G['I3']),uv,'EXTEND'); water=t1.outputs[1]; s2=m.n('ShaderNodeSeparateColor',i={0:t2.outputs[0]}); damp=t2.outputs[1]; s3=m.n('ShaderNodeSeparateColor',i={0:t3.outputs[0]}); ro=s2.outputs[2]
    m.pv=m.n('ShaderNodeValue'); m.pv.outputs[0].default_value=pv; w=m.pv.outputs[0]; pn=m.noise(g,5.,4,.6)
    col=m.mix(w,t1.outputs[0],m.mix(m.math('MULTIPLY',pn,.45),(.76,.75,.72),(.52,.51,.49))); wet=m.math('ADD',m.math('MULTIPLY',damp,m.mixf(w,.52,.24)),m.math('MULTIPLY',water,m.mixf(w,.26,.30))); col=m.mix(wet,col,(.0030,.0030,.0033))
    r=m.mixf(w,ro,.42); r=m.mixf(damp,r,m.math('MULTIPLY',r,.50)); r=m.mixf(water,r,.55)
    nc=m.n('ShaderNodeCombineColor',i={0:s2.outputs[0],1:s2.outputs[1],2:1.}).outputs[0]; tn=m.n('ShaderNodeTangent',direction_type='UV_MAP') if False else None
    nx=m.math('MULTIPLY',m.math('SUBTRACT',s2.outputs[0],.5),m.mixf(w,.80,.55)); ny=m.math('MULTIPLY',m.math('SUBTRACT',s2.outputs[1],.5),m.mixf(w,.80,.55)); ge=m.n('ShaderNodeNewGeometry').outputs['Normal']; N=m.n('ShaderNodeVectorMath',operation='NORMALIZE',i={0:m.n('ShaderNodeVectorMath',operation='ADD',i={0:ge,1:m.n('ShaderNodeCombineXYZ',i={0:nx,1:ny}).outputs[0]}).outputs[0]}).outputs[0]
    rp=m.n('ShaderNodeBump',i={'Strength':1.,'Distance':rip*.01,'Height':m.math('ADD',m.noise(g,9,2,.45),m.math('MULTIPLY',m.noise(g,34,2,.5),.18))}).outputs[0]
    m.set(Base_Color=col,Roughness=r,Normal=N,Specular_IOR_Level=m.mixf(water,.5,.12),Coat_Weight=water,Coat_Roughness=.012,Coat_IOR=1.33,Coat_Normal=rp); m.use=s3.outputs[0]; m.water=water; return m
def crumbs(G,n,seed,w,mat,s0=.0021,s1=.0075):
    """bits of rubber the tyres throw off, twisted and lying anywhere"""
    rg=np.random.default_rng(seed); X0,X1,Y0,Y1=G['ext']; bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1.); s=bpy.context.object; sv=np.array([q.co for q in s.data.vertices],np.float32); sf=np.array([q.vertices for q in s.data.polygons],np.int32); bpy.data.objects.remove(s); V=[];F=[]; k=0
    while k<n:
        x,y=rg.uniform(X0,X1),rg.uniform(Y0,Y1)
        if rg.random()>w(x,y): continue
        r=min(s1,s0*math.exp(abs(rg.normal(0,.62)))); f1=rg.uniform(1.5,3.2,3); p1=rg.uniform(0,6.28,3); q=sv.copy(); d=1+.22*np.sin(q[:,0]*f1[0]*2+p1[0])*np.cos(q[:,1]*f1[1]*2+p1[1])+.12*np.sin(q[:,2]*7+q[:,0]*5+p1[2]); el=rg.uniform(1.1,2.6); q=q*d[:,None]*np.array([el,rg.uniform(.5,.8),rg.uniform(.35,.6)]); q[:,1]+=.35*rg.uniform(-1,1)*(q[:,0]**2)/el; a=rg.uniform(0,6.28); c,s_=math.cos(a),math.sin(a); q=np.stack([q[:,0]*c-q[:,1]*s_,q[:,0]*s_+q[:,1]*c,q[:,2]],1)*r/1.5
        i=min(G['z'].shape[1]-1,int((x-X0)*G['R'])); j=min(G['z'].shape[0]-1,int((y-Y0)*G['R'])); z=G['z'][max(0,j-2):j+3,max(0,i-2):i+3].max(); V.append(q+np.array([x,y,z+r*.22])); F.append(sf+k*len(sv)); k+=1
    return mesh('crumbs',np.concatenate(V),np.concatenate(F),None,mat)
def tubeimg(n=1536,k=192):
    """open fitting with two tubes under a grid of thin blades"""
    v,u=np.mgrid[0:k,0:n]; u=(u+.5)/n; v=(v+.5)/k*2-1; t=np.exp(-((np.abs(v)-.46)/.105)**4); rf=.012+.055*np.exp(-((np.abs(v)-.46)/.30)**2)+.02*(np.abs(v)<.05); b=((u*22)%1.); bl=1-.72*np.exp(-((b-.5)/.050)**2); a=(t*1.+rf)*bl*(np.abs(v)<.93)*(u>.012)*(u<.988); cap=(u<.045)|(u>.955); a=np.where(cap,a*.12+.004,a); return np.stack([a,a,a,np.ones_like(a)],-1).astype(np.float32)
def ledimg(n=640,dots=21):
    """face of a start lamp: a round field of small lights"""
    y,x=np.mgrid[0:n,0:n]; x=(x+.5)/n*2-1; y=(y+.5)/n*2-1; r=np.hypot(x,y); p=2./dots; ry=p*.866; j=np.round(y/ry); xx=x-(j%2)*p/2; i=np.round(xx/p); d=np.hypot(xx-i*p,y-j*ry)/p; c=np.hypot(i*p+(j%2)*p/2,j*ry); a=(np.exp(-(d/.23)**2)*1.9+.20)*(c<.90)*(r<.955); return np.stack([a,a,a,np.ones_like(a)],-1).astype(np.float32)

def lanemesh(G,mat):
    """two objects, one ground: the lamps over the lane are only seen by what is wet"""
    o=[]
    nv=None
    for nm,k in(('floor',~G['wet']),('floorwet',G['wet'])):
        f=G['f'][k]; u,inv=np.unique(f.ravel(),return_inverse=True); o.append(mesh(nm,G['v'][u],inv.reshape(-1,4),G['n'][u],None if mat is None else mat))
    return o
def gnormals(G,st):
    """normals from the relief itself, the same on both sides of the cut"""
    Z=G['z'][::st,::st]; dx=st/G['R']; gy,gx=np.gradient(Z,dx); n=np.stack([-gx,-gy,np.ones_like(Z)],-1).reshape(-1,3); G['n']=(n/np.linalg.norm(n,axis=1,keepdims=True)).astype(np.float32)
