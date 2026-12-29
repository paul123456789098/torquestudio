# the place: sand, water, sky, distance. Everything is built around the camera path of a shot
from lib import *
SUN={'el':15.,'az':-122.} # degrees; azimuth from +y (away from the camera) towards +x
def sundir(el,az): e,a=math.radians(el),math.radians(az); return Vector((math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),math.sin(e)))
def sky(el,az,strength=.32,sun=11.,col=(1.,.76,.50),angle=.8,aer=1.5,alt=30.,cloud=.9,cseed=0.,ccol=(1.25,1.08,.96),turn=25.):
    wd=bpy.data.worlds.new('sky'); bpy.context.scene.world=wd; wd.use_nodes=True; nt=wd.node_tree; nt.nodes.clear(); t=nt.nodes.new('ShaderNodeTexSky'); t.sky_type='MULTIPLE_SCATTERING'; t.sun_disc=False; t.sun_elevation=math.radians(el); t.sun_rotation=math.radians(az); t.altitude=alt; t.air_density=1.; t.aerosol_density=aer; t.ozone_density=1.4
    b=nt.nodes.new('ShaderNodeBackground'); b.inputs[1].default_value=strength; o=nt.nodes.new('ShaderNodeOutputWorld'); N=nt.nodes.new; K=nt.links.new
    def nd(t,**k):
        x=N(t)
        for a,c in k.items(): setattr(x,a,c)
        return x
    tc=N('ShaderNodeTexCoord'); sp=N('ShaderNodeSeparateXYZ'); K(tc.outputs['Generated'],sp.inputs[0])
    def ma(op,a,c=None,cl=False):
        x=nd('ShaderNodeMath',operation=op,use_clamp=cl)
        for i,v in enumerate((a,c)):
            if v is None: continue
            if isinstance(v,(int,float)): x.inputs[i].default_value=v
            else: K(v,x.inputs[i])
        return x.outputs[0]
    up=ma('ADD',ma('MAXIMUM',sp.outputs[2],0.),.075); px,py=ma('DIVIDE',sp.outputs[0],up),ma('DIVIDE',sp.outputs[1],up); cv=N('ShaderNodeCombineXYZ'); K(px,cv.inputs[0]); K(py,cv.inputs[1]); cv.inputs[2].default_value=cseed
    def ns(sc_,rot,scale,det,rough,dist):
        m=N('ShaderNodeMapping'); K(cv.outputs[0],m.inputs[0]); m.inputs[2].default_value=(0,0,math.radians(rot)); m.inputs[3].default_value=scale; q=N('ShaderNodeTexNoise'); K(m.outputs[0],q.inputs['Vector']); q.inputs['Scale'].default_value=sc_; q.inputs['Detail'].default_value=det; q.inputs['Roughness'].default_value=rough; q.inputs['Distortion'].default_value=dist; return q.outputs[0]
    def mr(v,a,c,d=0.,e=1.):
        x=nd('ShaderNodeMapRange',interpolation_type='SMOOTHSTEP'); K(v,x.inputs[0]); x.inputs[1].default_value=a; x.inputs[2].default_value=c; x.inputs[3].default_value=d; x.inputs[4].default_value=e; return x.outputs[0]
    fib=ns(.62,turn,(.30,1.7,1),9,.62,.9); field=ns(.17,turn+12,(.7,1.2,1),4,.5,.5); rip=ns(2.6,turn-52,(.55,1.5,1),4,.55,.4)
    cl=ma('MULTIPLY',ma('MULTIPLY',mr(ma('ADD',ma('MULTIPLY',fib,.8),ma('MULTIPLY',rip,.24)),.40,.64),mr(field,.34,.56)),cloud,True); cl=ma('MULTIPLY',cl,mr(sp.outputs[2],.015,.16))
    hz=mr(sp.outputs[2],.30,.0); cc=N('ShaderNodeMix'); cc.data_type='RGBA'; K(cl,cc.inputs[0]); K(t.outputs[0],cc.inputs[6]); sc3=N('ShaderNodeMix'); sc3.data_type='RGBA'; sc3.inputs[0].default_value=1.; sc3.inputs[6].default_value=[v*2.6 for v in ccol]+[1]; sc3.inputs[7].default_value=[v*2.6 for v in ccol]+[1]; K(sc3.outputs[2],cc.inputs[7]); K(cc.outputs[2],b.inputs[0]); nt.links.new(b.outputs[0],o.inputs[0]); wd.cycles.sampling_method='AUTOMATIC'
    L=bpy.data.lights.new('sun','SUN'); L.angle=math.radians(angle); L.energy=sun; L.color=col; lo=bpy.data.objects.new('sun',L); bpy.context.scene.collection.objects.link(lo); lo.rotation_euler=sundir(el,az).to_track_quat('Z','Y').to_euler(); return lo
def dusk_sky(az=12.,cseed=7.3,k=1.,low=(1.15,.50,.21),mid=(.74,.375,.30),up=(.265,.285,.41),high=(.068,.130,.275),top=(.022,.042,.115),glow=26.,into=None): # the sun has gone, the sky still remembers
    wd=into or bpy.data.worlds.new('dusk'); nt=None
    if into is None: bpy.context.scene.world=wd; wd.use_nodes=True; wd.node_tree.nodes.clear()
    nt=wd.node_tree; N=nt.nodes.new; K=nt.links.new
    def nd(t,**q):
        x=N(t)
        for a,c in q.items(): setattr(x,a,c)
        return x
    def ma(op,*v,cl=False):
        x=nd('ShaderNodeMath',operation=op,use_clamp=cl)
        for i,q in enumerate(v):
            if isinstance(q,(int,float)): x.inputs[i].default_value=q
            else: K(q,x.inputs[i])
        return x.outputs[0]
    def mr(v,a,c,d=0.,e=1.):
        x=nd('ShaderNodeMapRange',interpolation_type='SMOOTHSTEP'); K(v,x.inputs[0]); x.inputs[1].default_value=a; x.inputs[2].default_value=c; x.inputs[3].default_value=d; x.inputs[4].default_value=e; return x.outputs[0]
    def mx(f,a,b):
        x=nd('ShaderNodeMix',data_type='RGBA'); K(f,x.inputs[0]) if not isinstance(f,float) else setattr(x.inputs[0],'default_value',f)
        for i,q in ((6,a),(7,b)):
            if isinstance(q,tuple): x.inputs[i].default_value=q+(1.,)
            else: K(q,x.inputs[i])
        return x.outputs[2]
    tc=N('ShaderNodeTexCoord'); sp=N('ShaderNodeSeparateXYZ'); K(tc.outputs['Generated'],sp.inputs[0]); z=ma('MAXIMUM',sp.outputs[2],0.); a=math.radians(az); face=ma('ADD',ma('MULTIPLY',sp.outputs[0],math.sin(a)),ma('MULTIPLY',sp.outputs[1],math.cos(a))); near=mr(face,-.2,1.)
    c=mx(mr(z,.0,.085),mx(near,(.34,.22,.25),low),mx(near,(.27,.21,.30),mid)); c=mx(mr(z,.05,.20),c,up); c=mx(mr(z,.14,.46),c,high); c=mx(mr(z,.40,1.),c,top)
    up_=ma('ADD',z,.07); cv=N('ShaderNodeCombineXYZ'); K(ma('DIVIDE',sp.outputs[0],up_),cv.inputs[0]); K(ma('DIVIDE',sp.outputs[1],up_),cv.inputs[1]); cv.inputs[2].default_value=cseed
    def ns(s_,r_,sc_,d_,g_):
        m=N('ShaderNodeMapping'); K(cv.outputs[0],m.inputs[0]); m.inputs[2].default_value=(0,0,math.radians(r_)); m.inputs[3].default_value=sc_; q=N('ShaderNodeTexNoise'); K(m.outputs[0],q.inputs['Vector']); q.inputs['Scale'].default_value=s_; q.inputs['Detail'].default_value=d_; q.inputs['Roughness'].default_value=g_; q.inputs['Distortion'].default_value=.6; return q.outputs[0]
    cl=ma('MULTIPLY',mr(ns(.55,8.,(.26,1.5,1),8,.6),.44,.68),mr(ns(.16,18.,(.7,1.2,1),4,.5),.36,.58)); cl=ma('MULTIPLY',cl,mr(sp.outputs[2],.012,.10)); lit=mx(mr(z,.03,.42),(1.5,.62,.34),(.34,.19,.27)); c=mx(ma('MULTIPLY',cl,ma('MULTIPLY_ADD',near,.55,.35)),c,lit)
    b=N('ShaderNodeBackground'); K(c,b.inputs[0]); b.inputs[1].default_value=k
    if into is not None: return b
    o=N('ShaderNodeOutputWorld'); K(b.outputs[0],o.inputs[0]); wd.cycles.sampling_method='AUTOMATIC'; return wd
def land(x,y): # height of the sand; the water stands at 0
    big=fbm(x/19.+3.1,y/7.5+1.7,11,4)*.105+fbm(x/5.2,y/2.6,23,3)*.030; med=fbm(x/1.1,y/.8,31,3)*.010
    h=big+med+.004+.050*ss(13.5,7.,y+2.2*noise(x/6.,y/9.,77))-.030*ss(9.,16.,y)*ss(60,30,y); far=ss(70,120,y+10*noise(x/60,y/60,5)); h=h-far*.45+ss(-14.,-46.,y)*.9
    amp=ss(-.75,.05,fbm(x/4.3,y/3.1,41,3))*ss(-.034,.006,h)
    r=ripple(x+.35*noise(x/2.2,y/2.2,7),y+.22*noise(x/1.7,y/1.7,9)); r2=ripple(x*1.0+3.3,y,3.1,58,8); h=h+((r-.45)*.0195+(r2-.45)*.0042*ss(-.2,.5,fbm(x/2.3,y/1.9,77,2)))*amp+noise(x*9.,y*9.,91)*.0011+noise(x*31.,y*31.,92)*.0006
    return h
def ground(rows=1100,cols=1500,y0=1.3,y1=300.,spread=.80,eye=1.15,cx=0.,fn=land,mat=None,extra=None):
    t=np.linspace(0,1,rows,dtype=np.float64); a=eye/(eye/y0+(eye/y1-eye/y0)*t); g=y0*(y1/y0)**t; y=(a**.55*g**.45); u=np.linspace(-1,1,cols); X=(u[None]*spread*(y[:,None]+1.2)+cx).astype(np.float64); Y=np.repeat(y[:,None],cols,1); Z=fn(X,Y)
    if extra is not None: Z=extra(X,Y,Z)
    co=np.stack([X,Y,Z],-1).reshape(-1,3); return obj('sand',mesh('sand',co,grid=(rows,cols)),mat or sand())
def corridor(x0,x1,y0,y1,step=.025,fn=land,extra=None,mat=None,mid=((-60,60),(-50,130)),name='sand'):
    m=mat or sand(); out=[]
    def patch(a,b,c,d,s,cut=None):
        xs=np.linspace(a,b,int((b-a)/s)+1); ys=np.linspace(c,d,int((d-c)/s)+1); X,Y=np.meshgrid(xs,ys); Z=fn(X,Y); Z=extra(X,Y,Z) if extra else Z; co=np.stack([X,Y,Z],-1).reshape(-1,3)
        if cut is None: return obj(name,mesh(name,co,grid=X.shape),m)
        i=np.arange(X.size,dtype=np.int32).reshape(X.shape); q=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1); cx=(X[:-1,:-1]+X[1:,1:])/2; cy=(Y[:-1,:-1]+Y[1:,1:])/2; keep=~((cx>cut[0]+s)&(cx<cut[1]-s)&(cy>cut[2]+s)&(cy<cut[3]-s)); return obj(name,mesh(name,co,q[keep]),m)
    out.append(patch(x0,x1,y0,y1,step)); A=(x0+mid[0][0],x1+mid[0][1],mid[1][0],mid[1][1]); out.append(patch(*A,.16,(x0,x1,y0,y1))); B=(x0-1500,x1+2500,-900,400); out.append(patch(*B,4.,A)); 
    for o in out: o.pass_index=1
    return out
def dunes(x0=-400,x1=1400,seed=12): # the land side: sand hills with grass on them, far enough to be a shape
    M=Mt('dune'); P=M.pos(); d=M.n('ShaderNodeBsdfDiffuse'); z=M.sep(P)[2]; g=M.ramp(M.add(M.mul(M.noise(P,.35,6,.65),1.),M.mul(M.noise(P,3.1,4,.6),.35)),.62,.78); M.put(d.inputs[0],M.mix(g,lin('#cdb188'),M.mix(M.ramp(M.noise(M.scale(P,(6,6,1.2)),1.,4),.4,.62),lin('#5f5c38'),lin('#a39a62')))); n=M.bump(M.noise(M.scale(P,(5,5,1.)),1.,5,.7),.35,1.); M.l(n,d.inputs['Normal']); M.l(d.outputs[0],M.o.inputs[0])
    xs=np.linspace(x0,x1,1500); ys=np.linspace(-260,-52,190); X,Y=np.meshgrid(xs,ys); e=ss(-52,-100,Y+9*noise(X/31,Y/31,seed)); Z=e*(6.5+7.*fbm(X/70,Y/46,seed,5)+2.2*np.abs(fbm(X/17,Y/13,seed+4,4)))+.5*ss(-52,-60,Y); obj('dunes',mesh('dunes',np.stack([X,Y,Z],-1).reshape(-1,3),grid=X.shape),M.m)
def sand():
    M=Mt('sand'); P=M.pos(); z=M.sep(P)[2]; w0=M.noise(P,1.9,4); wet=M.ramp(M.add(z,M.mul(M.math('SUBTRACT',w0,.5),.05)),.085,.012)
    g1=M.noise(P,520.,3,.75); g2=M.noise(P,120.,4,.6); big=M.noise(P,.55,5,.6)
    dry=M.mix(M.ramp(g1,.30,.72),lin('#a98c66'),lin('#dcc5a0')); dry=M.mix(M.ramp(big,.35,.7),dry,M.mix(.5,dry,lin('#bda07a'))); damp=M.mix(M.ramp(g1,.30,.72),lin('#5d4a36'),lin('#8d7355')); damp=M.mix(M.mul(M.ramp(g2,.45,.75),.35),damp,lin('#4b3c2d'))
    c=M.mix(wet,dry,damp); vo=M.vor(P,150.); sh=M.mul(M.ramp(vo,.10,.05),M.ramp(M.noise(P,60.,2),.60,.66)); c=M.mix(M.mul(sh,.8),c,lin('#e9e0d2')); dk=M.mul(M.ramp(M.vor(M.scale(P,(1,1,1),(3,7,1)),210.),.09,.05),M.ramp(M.noise(P,33.,2),.56,.63)); c=M.mix(M.mul(dk,.7),c,lin('#2f2820'))
    b=M.n('ShaderNodeBsdfPrincipled'); M.put(b.inputs['Base Color'],c); M.put(b.inputs['Roughness'],M.math('SUBTRACT',.92,M.mul(wet,.50))); b.inputs['Specular IOR Level'].default_value=.45
    film=M.ramp(M.add(z,M.mul(M.math('SUBTRACT',g2,.5),.006)),.018,.0015); M.put(b.inputs['Coat Weight'],film); b.inputs['Coat Roughness'].default_value=.035; b.inputs['Coat IOR'].default_value=1.33
    n=M.bump(g1,.0016,1.); n=M.bump(g2,.0036,.6,n); M.l(n,b.inputs['Normal']); M.l(b.outputs[0],M.o.inputs[0]); return M.m
def water(far=9000.,mat=None,back=-9000.):
    me=mesh('water',[(-far,back,0),(far,back,0),(far,far,0),(-far,far,0)],[(0,1,2,3)],smooth=False); o=obj('water',me,mat or sea()); o.pass_index=2; return o
def sea():
    M=Mt('sea'); P=M.pos(); cd=M.n('ShaderNodeCameraData').outputs['View Distance']
    y=cd; calm=M.ramp(M.noise(M.scale(P,(.05,.16,1)),1.,3),.42,.66); near=M.ramp(cd,60.,8.)
    w1=M.noise(M.scale(P,(1,1.5,1)),6.,3,.5); w2=M.noise(M.scale(P,(.55,1.4,1),(5,2,0)),1.7,4,.55); w3=M.noise(M.scale(P,(.25,1.,1),(9,4,0)),.42,5,.6)
    n=M.bump(w1,.010,1.); n.node.inputs['Strength'].default_value=1.; M.put(n.node.inputs['Strength'],M.mul(M.add(M.mul(calm,.34),.03),1.)); n2=M.bump(w2,.05,1.,n); M.put(n2.node.inputs['Strength'],M.mul(M.add(M.mul(calm,.30),.02),1.)); n3=M.bump(w3,.55,1.,n2); M.put(n3.node.inputs['Strength'],M.ramp(y,75.,170.,0.,.55))
    fr=M.n('ShaderNodeFresnel'); fr.inputs[0].default_value=1.333; M.l(n3,fr.inputs['Normal']); tr=M.n('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(.90,.94,.93,1); g=M.n('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.02; M.put(g.inputs['Roughness'],M.ramp(cd,30.,400.,.012,.16)); M.l(n3,g.inputs['Normal'])
    deep=M.n('ShaderNodeBsdfDiffuse'); deep.inputs[0].default_value=lin('#3f6470')+[1]; body=M.n('ShaderNodeMixShader'); M.put(body.inputs[0],M.ramp(y,85.,150.)); M.l(tr.outputs[0],body.inputs[1]); M.l(deep.outputs[0],body.inputs[2])
    mx=M.n('ShaderNodeMixShader'); M.l(fr.outputs[0],mx.inputs[0]); M.l(body.outputs[0],mx.inputs[1]); M.l(g.outputs[0],mx.inputs[2]); M.l(mx.outputs[0],M.o.inputs[0]); return M.m
def prints(path,step=.74,seed=3,size=1.): # somebody has walked here: x,y points of the way -> a change of the ground
    r=np.random.default_rng(seed); P=np.asarray(path,float); L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; n=int(L[-1]/step); S=[]
    for i in range(n):
        t=(i+.5)*step; x,y=np.interp(t,L,P[:,0]),np.interp(t,L,P[:,1]); x2,y2=np.interp(t+.1,L,P[:,0]),np.interp(t+.1,L,P[:,1]); a=math.atan2(x2-x,y2-y); sd=1 if i%2 else -1; S.append((x+math.cos(a)*sd*.105+r.normal()*.015,y-math.sin(a)*sd*.105+r.normal()*.03,a+sd*.11+r.normal()*.05,.85+.3*r.random()))
    def f(X,Y,Z):
        for x,y,a,d in S:
            m=(np.abs(X-x)<.34)&(np.abs(Y-y)<.34)
            if not m.any(): continue
            dx,dy=X[m]-x,Y[m]-y; u=(dx*math.cos(a)-dy*math.sin(a))/size; v=(dx*math.sin(a)+dy*math.cos(a))/size
            w=.048*(1-.24*ss(.02,-.06,v)+.02*np.sin(v*9)); q=np.maximum(np.abs(u)-w*np.sqrt(np.clip(1-(np.abs(v)/.152)**5,0,1))+.0,np.abs(v)-.150); e=q+.006*noise(X[m]*30,Y[m]*30,5)
            sole=.0024*np.sign(np.sin(v*160))*(np.abs(v-.045)<.09); Z[m]=Z[m]*(1-ss(.03,-.012,e)*.75)+(-.021*d*ss(.012,-.010,e)*(1+.35*ss(.05,.14,np.abs(v)))+sole*ss(-.004,-.016,e)+.0085*np.exp(-((e-.020)/.014)**2)*(.6+.6*noise(X[m]*14,Y[m]*14,8)))
        return Z
    return f
def gull(at,seed=5): # birds far off, wings at different moments of the beat
    M=Mt('gull'); d=M.n('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value=(.16,.16,.17,1); M.l(d.outputs[0],M.o.inputs[0]); r=np.random.default_rng(seed)
    for x,y,z,k in at:
        f=r.uniform(-.35,.75); s_=np.linspace(-1,1,17); w=.62*k; X=s_*w; Z=np.abs(s_)*f*.42*k-np.maximum(np.abs(s_)-.45,0)**1.5*f*.95*k; c=.115*k*(1-np.abs(s_)**2.2)+.012; co=np.concatenate([np.stack([X,-c+.10*np.abs(s_)*k,Z],1),np.stack([X,c*.35+.13*np.abs(s_)*k,Z+.004],1)]); o=obj('gull',mesh('gull',co,grid=(2,17)),M.m,(x,y,z),(0,r.uniform(-.3,.3),r.uniform(-1.2,1.2)))
        t=np.linspace(0,1,12); a=np.linspace(0,2*np.pi,8); rr=.055*np.sin(np.pi*np.clip(t*1.02,0,1))**.7*k+.004; B=np.stack([np.cos(a)[None]*rr[:,None],(t[:,None]-.5)*.46*k+a[None]*0,np.sin(a)[None]*rr[:,None]],-1).reshape(-1,3); q=obj('gullb',mesh('gullb',B,grid=(12,8)),M.m,(x,y,z),o.rotation_euler)
def debris(n=2600,seed=6,y0=1.6,y1=17.,spread=.75,fn=land): # what the last tide left: shells, grit, weed
    r=np.random.default_rng(seed); y=y0*(y1/y0)**(r.random(n)**.8); x=(r.random(n)*2-1)*spread*(y+1.2); z=fn(x.copy(),y.copy()); keep=(z>-.004)&(r.random(n)<np.clip(.25+1.1*ss(.05,.004,z)+.9*ss(.1,.6,fbm(x/1.6,y/.9,123,3)),0,1)); x,y,z=x[keep],y[keep],z[keep]; n=len(x)
    v=np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],float); f=np.array([(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)])
    for _ in range(2): # finer ball
        e={}; nf=[]; v=list(map(tuple,v))
        def mid(a,b):
            k=(min(a,b),max(a,b))
            if k not in e: m=(np.array(v[a])+v[b]); m/=np.linalg.norm(m); e[k]=len(v); v.append(tuple(m))
            return e[k]
        for a,b,c in f: p,q,s_=mid(a,b),mid(b,c),mid(c,a); nf+=[(a,p,s_),(p,b,q),(s_,q,c),(p,q,s_)]
        f=np.array(nf); v=np.array(v)
    kind=r.random(n); sz=.0035+.012*r.random(n)**3; co=[];fa=[];tn=[]
    for i in range(n):
        flat=.28 if kind[i]>.72 else .62; w=v*(1+.22*noise(v[:,0]*1.4+i*3.1,v[:,1]*1.4+v[:,2],i%97))[:,None]*np.array([1.,.55+.5*r.random(),flat])*sz[i]*(1.7 if kind[i]>.72 else 1.); a=r.random()*6.28; c_,s_=math.cos(a),math.sin(a); w=np.stack([w[:,0]*c_-w[:,1]*s_,w[:,0]*s_+w[:,1]*c_,w[:,2]],1)+[x[i],y[i],z[i]+sz[i]*flat*.35]; fa.append(f+len(v)*i); co.append(w); tn.append(np.full(len(v),kind[i]))
    M=Mt('debris'); k=M.attr('kind'); rp=M.n('ShaderNodeValToRGB'); M.l(k,rp.inputs[0]); e=rp.color_ramp.elements; e[0].position=0; e[0].color=lin('#3b342b')+[1]; e[1].position=1; e[1].color=lin('#efe6d8')+[1]
    for p,q in ((.25,'#6e5b45'),(.45,'#8c8273'),(.70,'#b69a78'),(.74,'#e6d8c6'),(.88,'#cfa88c')): m=e.new(p); m.color=lin(q)+[1]
    b=M.n('ShaderNodeBsdfPrincipled'); M.l(rp.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.42; M.l(b.outputs[0],M.o.inputs[0]); obj('debris',mesh('debris',np.concatenate(co),np.concatenate(fa),attrs={'kind':np.concatenate(tn)}),M.m); return n
def surf(ys=(112.,139.,171.),seed=2): # small breakers far out, only their white tops
    M=Mt('surf'); d=M.n('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value=(.80,.82,.83,1); M.l(d.outputs[0],M.o.inputs[0])
    for i,y in enumerate(ys):
        n=1600; x=np.linspace(-240,240,n); yy=y+fbm(x/45,x*0+i,seed+i,4)*9; a=ss(-.15,.45,fbm(x/26,x*0+3*i,seed+9+i,4)+.1)*(.75+.5*noise(x/2.1,x*0,seed+20)); h=.30*a*(1+.15*i); dep=np.clip(a,0,1)*(2.2+1.5*noise(x/9,x*0,33))
        co=np.concatenate([np.stack([x,yy-dep*.55+noise(x*1.7,x*0,5)*.35,x*0+.005],1),np.stack([x,yy,h],1),np.stack([x,yy+dep*.8,x*0+.005],1)]); obj('surf%d'%i,mesh('surf%d'%i,co,grid=(3,n)),M.m)
def headland(side=-1,y=950.,seed=4):
    M=Mt('head'); P=M.pos(); d=M.n('ShaderNodeBsdfDiffuse'); M.put(d.inputs[0],M.mix(M.ramp(M.noise(P,.02,6,.65),.4,.62),lin('#4a4a38'),lin('#8c7f66'))); M.l(d.outputs[0],M.o.inputs[0])
    n,m=420,40; u=np.linspace(0,1,n); x=side*(130+u*1500); prof=ss(0,.10,u)*(26+34*ss(.05,.5,u))*(1+.30*fbm(u*9,u*0,seed,5)); v=np.linspace(0,1,m); X=np.repeat(x[None],m,0); Y=y+v[:,None]*260+30*fbm(u*14,u*0+2,seed+3,4)[None]; Z=prof[None]*np.sqrt(ss(0,.55,v))[:,None]*(1+.18*fbm(X/40,Y/40,seed+7,4))-1; obj('head',mesh('head',np.stack([X,Y,Z],-1).reshape(-1,3),grid=(m,n)),M.m)
# ---------------------------------------------------------------- cast concrete with a pigment in it, left outdoors for years
def concrete(name,base,pale=None,dark=None,seed=0.,k=1.,tide=None,board=None,pores=1.,wear=.5,rough=.86,cloud=.34,bk=1.):
    M=Mt(name); O=M.scale(M.obj(),(1,1,1),(seed*7.3,seed*3.1,seed*5.7)); base=lin(base) if isinstance(base,str) else base; pale=lin(pale) if pale else [min(1,c*1.32+.05) for c in base]; dark=lin(dark) if dark else [c*.62 for c in base]
    clo=M.noise(O,.42/k,6,.62,.4); mid=M.noise(O,2.3/k,6,.62); fine=M.noise(O,17/k,5,.68); run=M.noise(M.scale(O,(1.9/k,1.9/k,.16/k)),1.,7,.62,.25)
    c=M.mix(M.add(.35,M.mul(M.ramp(clo,.30,.72),.65)),dark,base); c=M.mix(M.mul(M.ramp(mid,.46,.74),cloud),c,pale); c=M.mix(M.mul(M.ramp(run,.53,.72),.34),c,dark); c=M.mix(M.mul(M.ramp(run,.44,.28),.26),c,pale); c=M.mix(M.mul(M.ramp(fine,.40,.72),.20),c,dark)
    p1=M.vor(O,30./k,rnd=1.); p2=M.vor(M.scale(O,(1,1,1),(4,9,2)),74./k); pk=M.ramp(M.noise(O,1.3/k,3),.38,.62); hole=M.math('MAXIMUM',M.mul(M.ramp(p1,.20,.13),M.ramp(M.noise(O,9./k,2),.55,.60)),M.mul(M.ramp(p2,.20,.12),M.ramp(M.noise(O,21./k,2),.55,.60))); hole=M.mul(hole,M.mul(pk,pores)); c=M.mix(M.mul(hole,.80),c,[v*.30 for v in base])
    bh=None
    if board:
        xs=M.sep(M.obj()); v=M.math('DIVIDE',xs[2],board); n0=M.math('FLOOR',v); fr_=M.math('FRACT',v); wn=M.n('ShaderNodeTexWhiteNoise',noise_dimensions='1D'); M.l(M.add(n0,seed*13.1),wn.inputs['W']); rb=wn.outputs[0]
        gr=M.noise(M.scale(M.obj(),(1.1/k,1.1/k,34./k),(seed,0,seed*2)),1.,6,.62,.35); c=M.mix(M.mul(M.math('ABSOLUTE',M.math('SUBTRACT',rb,.5)),.62*bk),c,M.mix(M.ramp(rb,.49,.51),dark,pale)); c=M.mix(M.mul(M.ramp(gr,.50,.70),.20),c,dark)
        ln=M.math('MINIMUM',fr_,M.math('SUBTRACT',1.,fr_)); gap=M.mul(M.ramp(ln,.050,.012),M.ramp(M.noise(M.scale(M.obj(),(.7,.7,3.)),1.,3),.34,.52)); c=M.mix(M.mul(gap,.42),c,[q*.42 for q in base]); bh=(rb,gr,gap)
    # arrises: the bevelled normal differs from the true one only near an edge
    bv=M.n('ShaderNodeBevel',samples=6); bv.inputs[0].default_value=.055*k; gm=M.n('ShaderNodeNewGeometry'); vm=M.n('ShaderNodeVectorMath',operation='DOT_PRODUCT'); M.l(bv.outputs[0],vm.inputs[0]); M.l(gm.outputs['True Normal'],vm.inputs[1]); ed=M.ramp(vm.outputs['Value'],.985,.80); ed=M.mul(ed,M.ramp(M.add(M.mul(mid,.6),M.mul(fine,.5)),.52,.66)); c=M.mix(M.mul(ed,wear),c,[min(1,.55*v+.30) for v in base])
    n=M.bump(fine,.010*k,.38); n=M.bump(mid,.045*k,.32,n); n=M.bump(M.math('SUBTRACT',1.,hole),.012*k,.9,n)
    if bh: n=M.bump(M.add(M.mul(bh[0],.6),M.math('SUBTRACT',M.mul(bh[1],.45),M.mul(bh[2],-.55))),.010*k,.8,n)
    r=M.math('SUBTRACT',rough,M.mul(M.ramp(run,.5,.75),.10))
    if tide is not None: # the sea has stood here: dark, a little green, wet at the foot
        z=M.sep(M.pos())[2]; h=M.add(z,M.mul(M.math('SUBTRACT',M.noise(M.pos(),1.3,5,.6),.5),.9)); t=M.ramp(h,tide,tide*.55); c=M.mix(M.mul(t,.72),c,M.mix(M.ramp(fine,.4,.6),lin('#3d3b2c'),lin('#5a5641'))); wt=M.ramp(h,tide*.42,tide*.18); c=M.mix(M.mul(wt,.6),c,[v*.4 for v in lin('#3d3b2c')]); r=M.math('SUBTRACT',r,M.mul(wt,.5))
    b=M.n('ShaderNodeBsdfPrincipled'); M.put(b.inputs['Base Color'],c); M.put(b.inputs['Roughness'],r); b.inputs['Specular IOR Level'].default_value=.38; b.inputs['Diffuse Roughness'].default_value=.6; M.l(n,b.inputs['Normal']); M.l(b.outputs[0],M.o.inputs[0]); return M.m
def paint(name,base,seed=0.): # painted steel plates: faded by the sun, dirt washed down from every joint, rust coming through, gulls sit on it
    M=Mt(name); O=M.scale(M.obj(),(1,1,1),(seed*7.3,seed*3.1,seed*5.7)); base=lin(base); mid=M.noise(O,1.1,6,.62); big=M.noise(O,.33,4,.6); fine=M.noise(O,14.,5,.7); run=M.noise(M.scale(O,(3.2,3.2,.35)),1.,6,.6); streak=M.noise(M.scale(O,(7.5,7.5,.16)),1.,6,.68)
    chalk=[min(1,v*.80+.115) for v in base]; deep=[v*.66 for v in base]; xs=M.sep(M.obj()); dn=M.mul(xs[2],-1/.88)
    c=M.mix(M.mul(M.ramp(M.add(M.mul(mid,.55),M.mul(big,.5)),.44,.66),.62),base,chalk); c=M.mix(M.mul(M.ramp(run,.52,.74),.42),c,deep)
    u=M.math('DIVIDE',xs[0],3.35); fu=M.math('FRACT',M.add(u,.5)); lu=M.math('MULTIPLY',M.math('MINIMUM',fu,M.math('SUBTRACT',1.,fu)),3.35); seam=M.ramp(lu,.020,.006); wn=M.n('ShaderNodeTexWhiteNoise',noise_dimensions='1D'); M.l(M.math('FLOOR',M.add(u,.5)),wn.inputs['W']); c=M.mix(M.mul(M.math('ABSOLUTE',M.math('SUBTRACT',wn.outputs[0],.5)),.85),c,M.mix(M.ramp(wn.outputs[0],.49,.51),deep,chalk))
    fz=M.math('FRACT',M.math('DIVIDE',xs[2],.147)); dz=M.mul(M.math('SUBTRACT',fz,.5),.147); du=M.math('SUBTRACT',lu,.11); rv=M.math('SQRT',M.add(M.mul(dz,dz),M.mul(du,du))); riv=M.ramp(rv,.030,.016); drip=M.mul(M.mul(M.ramp(M.math('ABSOLUTE',M.math('SUBTRACT',lu,.07)),.17,.0),M.ramp(run,.40,.62)),.85); c=M.mix(drip,c,lin('#6b2f14')); c=M.mix(M.mul(seam,.85),c,lin('#2a130a')); c=M.mix(M.mul(M.ramp(rv,.044,.030),.35),c,lin('#5a2712'))
    dirt=M.mul(M.mul(M.ramp(streak,.50,.72),M.ramp(M.add(dn,M.mul(M.math('SUBTRACT',mid,.5),1.3)),1.15,.0)),.62); c=M.mix(dirt,c,lin('#4d2a1a')); low=M.mul(M.ramp(M.add(dn,M.mul(M.math('SUBTRACT',mid,.5),.7)),.72,1.08),.45); c=M.mix(low,c,lin('#3d2115'))
    ce=M.math('FLOOR',M.math('DIVIDE',xs[0],1.15)); w1=M.n('ShaderNodeTexWhiteNoise',noise_dimensions='1D'); M.l(M.add(ce,seed*3.7+.5),w1.inputs['W']); w2=M.n('ShaderNodeTexWhiteNoise',noise_dimensions='1D'); M.l(M.add(ce,seed*9.1+70.5),w2.inputs['W']); dx=M.math('SUBTRACT',M.math('SUBTRACT',M.math('DIVIDE',xs[0],1.15),ce),M.add(.2,M.mul(w2.outputs[0],.6))); dx=M.math('ABSOLUTE',M.add(M.mul(dx,1.15),M.mul(M.math('SUBTRACT',M.noise(O,5.,3),.5),.10))); wd=M.add(.012,M.mul(w2.outputs[0],.030)); lg=M.mul(M.math('SUBTRACT',w1.outputs[0],.58),1.9); poo=M.mul(M.mul(M.ramp(M.math('DIVIDE',dx,wd),1.,.55),M.ramp(M.math('SUBTRACT',dn,lg),.02,-.16)),M.ramp(M.noise(O,31.,3),.36,.52)); c=M.mix(M.mul(poo,.80),c,(.74,.72,.67))
    bv=M.n('ShaderNodeBevel',samples=6); bv.inputs[0].default_value=.05; gm=M.n('ShaderNodeNewGeometry'); vm=M.n('ShaderNodeVectorMath',operation='DOT_PRODUCT'); M.l(bv.outputs[0],vm.inputs[0]); M.l(gm.outputs['True Normal'],vm.inputs[1]); ed=M.ramp(vm.outputs['Value'],.985,.80)
    rust=M.math('MAXIMUM',M.mul(ed,M.ramp(M.add(M.mul(mid,.55),M.mul(fine,.55)),.50,.60)),M.ramp(M.add(M.mul(mid,.62),M.mul(fine,.42)),.625,.675)); c=M.mix(M.mul(rust,.92),c,M.mix(M.ramp(fine,.35,.65),lin('#3a1d10'),lin('#7d4420')))
    b=M.n('ShaderNodeBsdfPrincipled'); M.put(b.inputs['Base Color'],c); M.put(b.inputs['Roughness'],M.add(M.add(.38,M.mul(M.ramp(mid,.35,.65),.22)),M.mul(M.math('MAXIMUM',rust,M.math('MAXIMUM',dirt,poo)),.40))); b.inputs['Specular IOR Level'].default_value=.5; pil=M.math('POWER',M.ramp(lu,.0,1.675),.6); n=M.bump(M.add(M.mul(big,1.4),M.mul(pil,.55)),.11,.55); n=M.bump(mid,.05,.30,n); n=M.bump(M.math('SUBTRACT',riv,M.mul(seam,1.4)),.014,.9,n); n=M.bump(rust,.004,.6,n); n=M.bump(fine,.003,.3,n); M.l(n,b.inputs['Normal']); M.l(b.outputs[0],M.o.inputs[0]); return M.m
def rods(lines,mat=None,r=.019,y=.13,z0=0.): # what a real sign stands on: rails behind the letters, posts down to the beam. lines: x0,x1,[rail heights],top
    co=[];fa=[]
    def rod(a,b,k=r):
        a,b=np.array(a,float),np.array(b,float); d=b-a; d/=np.linalg.norm(d); u=np.cross(d,[0,1,0] if abs(d[1])<.9 else [1,0,0]); u/=np.linalg.norm(u); v=np.cross(d,u); n=len(co)*16; t=np.linspace(0,2*np.pi,8,endpoint=False); q=(np.cos(t)[:,None]*u+np.sin(t)[:,None]*v)*k; co.append(np.concatenate([a+q,b+q])); fa.append(np.array([[n+i,n+(i+1)%8,n+8+(i+1)%8,n+8+i] for i in range(8)]))
    for x0,x1,hs,top in lines:
        for h in hs: rod((x0,y,h),(x1,y,h))
        m=max(2,int(round((x1-x0-.5)/1.75))+1)
        for x in np.linspace(x0+.25,x1-.25,m): rod((x,y+.03,z0),(x,y+.03,top),r*1.25); rod((x,y+.85,z0),(x,y+.05,z0+(top-z0)*.72),r*.9)
    M=mat or Mt('steel')
    if mat is None: b=M.n('ShaderNodeBsdfPrincipled'); P=M.obj(); M.put(b.inputs['Base Color'],M.mix(M.ramp(M.noise(P,9.,5,.7),.45,.62),lin('#4b4a48'),lin('#6e4a30'))); b.inputs['Metallic'].default_value=.55; b.inputs['Roughness'].default_value=.52; M.l(b.outputs[0],M.o.inputs[0]); M=M.m
    o=obj('rods',mesh('rods',np.concatenate(co),np.concatenate(fa)),M); o.pass_index=50; return o
class Balance: # the set of the first and of the last scene: pyramid, beam, disc, a sign on the beam
    def __init__(s,D=24.,rows=2,text=(('Stop managing',-12.75,1),('your invoices,',-12.75,0),('start controlling',3.05,1),('your cash.',3.05,0)),E=1.34,rails=((-12.7,-6.35),(3.1,9.72))):
        s.D=D; V,F=load('ful',2.); o=obj('ful',mesh('ful',V,F),concrete('ochre','#b9892c','#d8b468','#80591c',1.,tide=.55,board=.21,cloud=.40,bk=.8),(0,D,3.35)); o.pass_index=3
        V,F=load('beam',2.); s.beam=obj('beam',mesh('beam',V,F),paint('orange','#d9561a',2.)); s.beam.pass_index=10
        V,F=load('disc',2.); s.disc=obj('disc',mesh('disc',V,F),concrete('blue','#8fb4e4','#c8daf0','#5a80b6',3.,k=1.,wear=.95,board=.24,cloud=.40,bk=.7)); s.disc.pass_index=11
        ink=concrete('ink','#2a2825','#57534c','#141312',5.,k=.5,wear=.35,pores=.5,rough=.7); s.LT=[]
        for i,(t,x,l) in enumerate(text): q=letters(t,AS+'culture-500.otf',E,.10,ink,bevel=.006,res=10); q.pass_index=12+i; s.LT.append((q,x,E*.98*l+.33))
        s.rods=rods([(a,b,[.33+E*q for q in ((.10,.42,1.08,1.40) if rows==2 else (.10,.42))],.33+E*(1.62 if rows==2 else .60)) for a,b in rails])
    def tip(s,th): # the beam and all that stands on it
        a=-th; c,k=math.cos(a),math.sin(a); s.beam.location=(-math.sin(th)*.88,s.D,3.35+math.cos(th)*.88); s.beam.rotation_euler=(0,a,0)
        for q,x,z in s.LT: q.rotation_euler=(math.pi/2,a,0); q.location=(x*c+(.88+z)*k,s.D-.98,3.35-x*k+(.88+z)*c)
        s.rods.rotation_euler=(0,a,0); s.rods.location=(.88*k,s.D-.98,3.35+.88*c)
    def roll(s,u,th): c,k=math.cos(-th),math.sin(-th); s.disc.location=(u*c+3.48*k,s.D,3.35-u*k+3.48*c); s.disc.rotation_euler=(0,u/2.6,0)
def camera(loc,look=None,lens=30.,horizon=.66,W=1512,H=827,focus=24.,fstop=4.,pitch=0.,yaw=0.):
    cd=bpy.data.cameras.new('cam'); o=bpy.data.objects.new('cam',cd); bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera=o; o.location=loc; o.rotation_euler=(math.pi/2+math.radians(pitch),0,-math.radians(yaw)); cd.sensor_width=36; cd.sensor_fit='HORIZONTAL'; cd.lens=lens; cd.clip_end=20000; cd.shift_y=(horizon-.5)*H/W; cd.dof.use_dof=True; cd.dof.focus_distance=focus; cd.dof.aperture_fstop=fstop; cd.dof.aperture_blades=0; cd.dof.aperture_ratio=1.; return o
import zlib
_ST={}
def load(name,k=1.): # meshes cut by the stone generator: cm, y up -> metres, z up
    if not _ST: _ST['m']=json.load(open(AS+'stones.json')); _ST['b']=open(AS+'stones.bin','rb').read()
    m=_ST['m'][name]; b=_ST['b']; q=np.cumsum(np.frombuffer(zlib.decompress(b[m['v'][0]:m['v'][0]+m['v'][1]]),np.uint16).reshape(3,-1).T,axis=0,dtype=np.uint16); V=(q/65535.*np.array(m['sz'])+np.array(m['lo'])).astype(f32)*.01*k; F=np.cumsum(np.frombuffer(zlib.decompress(b[m['i'][0]:m['i'][0]+m['i'][1]]),np.int32).reshape(3,-1).T,axis=0,dtype=np.int32); return np.stack([V[:,0],-V[:,2],V[:,1]],1),F
_FG={}
def fig(k,x,y,z,sc_,mat,rz=0.):
    A=ROOT+'/assets/re_causa/'
    if not _FG: _FG['m']=json.load(open(A+'figs.json')); _FG['b']=open(A+'figs.bin','rb').read()
    m=_FG['m'][k]; v=np.frombuffer(_FG['b'],np.float32,m['v'][1]//4,m['v'][0]).reshape(-1,3)*.01; i=np.frombuffer(_FG['b'],np.uint32,m['i'][1]//4,m['i'][0]).astype(np.int32).reshape(-1,3); return obj(k,mesh(k,np.stack([v[:,0],-v[:,2],v[:,1]],1),i),mat,(x,y,z),(0,0,rz),sc_)
def far_figures(): # what else stands on this shore
    pale=concrete('pale','#c9b79a','#e6dac3','#8d7a5e',7.,k=3.,tide=.9,pores=.3)
    for k,x,y,z,s_ in (('f_horse',86,190,12.6,3.2),('f_ball',86,190,3.7,2.6),('f_bow',-88,176,12.6,3.2),('f_neck',-88,176,14.3,3.2),('f_bowl',-88,176,18.6,3.2),('f_post',128,236,10.2,3.1),('f_ball',128,236,13.1,3.1),('f_dskA',-150,300,3.2,3.2),('f_dskB',-150,300,5.2,3.2),('f_dskA',-150,300,6.6,3.2)): fig(k,x,y,z,s_,pale,.3)
_CL={'manA':('#2c3038','#3b3a3b','#b98a6c','#2a201a'),'manB':('#8c2f1e','#39465a','#c79a7c','#5a4632'),'manC':('#b59a6d','#2f3338','#a87a5c','#1d1815'),'dog':('#6d4a2e','#6d4a2e','#6d4a2e','#6d4a2e')}
def people(at): # somebody stands there and looks: the only measure of how big it all is. kind,x,y,z,turn (0 looks at -y)
    q=np.load(AS+'people.npz')
    for i,(k,x,y,z,a) in enumerate(at):
        M=Mt('cloth%d'%i); t=M.attr('part'); rp=M.n('ShaderNodeValToRGB'); rp.color_ramp.interpolation='CONSTANT'; M.l(M.math('DIVIDE',M.add(t,.5),4.),rp.inputs[0]); e=rp.color_ramp.elements; e[0].position=0; e[0].color=lin(_CL[k][0])+[1]; e[1].position=.75; e[1].color=lin(_CL[k][3])+[1]
        for p,c in ((.25,1),(.5,2)): m=e.new(p); m.color=lin(_CL[k][c])+[1]
        b=M.n('ShaderNodeBsdfPrincipled'); P=M.obj(); M.put(b.inputs['Base Color'],M.mix(M.mul(M.ramp(M.noise(P,9.,4),.4,.65),.5),rp.outputs[0],(.02,.02,.022),'MIX')); b.inputs['Roughness'].default_value=.85; M.l(M.bump(M.noise(M.scale(P,(1.,1.,.45)),11.,3,.6),.03,.8),b.inputs['Normal']); M.l(b.outputs[0],M.o.inputs[0]); o=obj('p%d'%i,mesh('p%d'%i,q[k+'_v'],q[k+'_f'].astype(np.int32),attrs={'part':q[k+'_t'].astype(f32)}),M.m,(x,y,z),(0,0,math.radians(a))); o.pass_index=3
PEOPLE=[('manA',17.2,50.,-.035,-14.),('manB',18.3,50.6,-.035,8.),('dog',16.3,49.4,-.02,70.),('manC',-25.5,88.,-.04,20.)]
def letters(txt,font,size,depth=.22,mat=None,align='LEFT',ls=.97,bevel=.012,res=6,on=None): # on: how far from the face of the wall its middle was meant to be. On a wall the letters are cut from sheet, their shadow stays thin
    if on is not None: depth=.045; bevel=min(bevel,.004)
    k='F'+font
    if k not in bpy.data.fonts: bpy.data.fonts.load(font).name=k
    c=bpy.data.curves.new('t','FONT'); c.body=txt; c.font=bpy.data.fonts[k]; c.size=size; c.extrude=depth/2; c.bevel_depth=bevel; c.bevel_resolution=1; c.resolution_u=res; c.align_x=align; c.space_character=ls; o=bpy.data.objects.new('t',c); bpy.context.scene.collection.objects.link(o); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o); (me.transform(Matrix.Translation((0,0,-(on-.0245)))) if on is not None else None); q=obj('letters',me,mat); q.rotation_euler=(math.pi/2,0,0); q['on']=float(on is not None); return q
def mark(poly,width,depth,mat): # an outlined sign, solid; origin: middle of its foot
    c=bpy.data.curves.new('mark','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=depth/2; c.bevel_depth=.006
    for p in poly: s=c.splines.new('POLY'); s.points.add(len(p)-1); s.points.foreach_set('co',np.array([[(x-.5)*width,y*width,0,1] for x,y in p],f32).ravel()); s.use_cyclic_u=True
    o=bpy.data.objects.new('mark',c); bpy.context.scene.collection.objects.link(o); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); return obj('mark',me,mat)
def hang(o,base,x,z,out): o.matrix_world=base@Matrix.Translation((x,-out,z))@Matrix.Rotation(math.pi/2,4,'X') # fix a sign to the front of a standing body
def base(x,y,z,face): return Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(face),4,'Z') # face 0 looks at -y, -90 at -x
def mat4(o): return [list(r) for r in o.matrix_world]
def aux(name,frames,pose): # not a picture but what the player needs to move between two pictures: how far everything is and what it is, straight and in the mirror of the water
    sc=bpy.context.scene; vl=bpy.context.view_layer; vl.use_pass_z=True; vl.use_pass_object_index=True; r=sc.render; r.resolution_x=528; r.resolution_y=288; r.resolution_percentage=100; c=sc.cycles; c.samples=1; c.use_adaptive_sampling=False; c.use_denoising=False; c.max_bounces=0; c.pixel_filter_type='BOX'; c.filter_width=.01; c.transparent_max_bounces=2; s=r.image_settings; s.media_type='MULTI_LAYER_IMAGE'; s.file_format='OPEN_EXR_MULTILAYER'; s.color_depth='32'; s.exr_codec='ZIP'; d=OUT+name+'_aux/'; os.makedirs(d,exist_ok=True); cam=sc.camera
    for k in frames:
        p=d+'%04d'%k
        if os.path.exists(p+'.json'): continue
        info=pose(k) or {}; bpy.context.view_layer.update(); info.update(cam=mat4(cam),lens=cam.data.lens,shift=[cam.data.shift_x,cam.data.shift_y],focus=cam.data.dof.focus_distance,fstop=cam.data.dof.aperture_fstop,obj={str(o.pass_index):mat4(o) for o in bpy.data.objects if o.pass_index>=10 and o.type=='MESH'}); cam.data.dof.use_dof=False; keep=cam.matrix_world.copy(); sx=cam.data.shift_x; thin=[o for o in bpy.data.objects if o.name.startswith(('rods','debris','gull'))]
        for o in thin: o.visible_camera=False
        r.filepath=p+'_a.exr'; bpy.ops.render.render(write_still=True)
        low=[o for o in bpy.data.objects if o.type=='MESH' and (o.pass_index in (1,2) or o.name.startswith(('debris','surf')))]
        for o in low: o.visible_camera=False
        S=Matrix.Diagonal((1,1,-1,1)); cam.matrix_world=S@keep@Matrix.Diagonal((-1,1,1,1)); cam.data.shift_x=-sx; r.filepath=os.path.dirname(p)+'/_tmp_b.exr'; bpy.ops.render.render(write_still=True); slim(r.filepath,p+'_b.exr')
        for o in low: o.visible_camera=True
        cam.matrix_world=keep; cam.data.shift_x=sx; cam.data.dof.use_dof=True
        for o in thin: o.visible_camera=True
        if CFG.get('draft'): # a rough picture as well, to try the page on
            c.samples=8; c.use_denoising=True; c.max_bounces=4; c.pixel_filter_type='BLACKMAN_HARRIS'; c.filter_width=1.5; c.transparent_max_bounces=10; s.color_depth='16'; s.exr_codec='DWAA'; r.filepath=p+'_d.exr'; bpy.ops.render.render(write_still=True); c.samples=1; c.use_denoising=False; c.max_bounces=0; c.pixel_filter_type='BOX'; c.filter_width=.01; c.transparent_max_bounces=2; s.color_depth='32'; s.exr_codec='ZIP'
        json.dump(info,open(p+'.json','w'))
    log(name,'aux done')
def mirror(p): # what the water sees: distance and number of everything, small and quick
    sc=bpy.context.scene; r=sc.render; c=sc.cycles; s=r.image_settings; cam=sc.camera; W,H=r.resolution_x,r.resolution_y; old=(c.samples,c.use_adaptive_sampling,c.use_denoising,c.max_bounces,c.pixel_filter_type,c.filter_width,c.transparent_max_bounces)
    r.resolution_x,r.resolution_y=W//4,H//4; c.samples=1; c.use_adaptive_sampling=False; c.use_denoising=False; c.max_bounces=0; c.pixel_filter_type='BOX'; c.filter_width=.01; c.transparent_max_bounces=2; s.color_depth='32'; s.exr_codec='ZIP'; cam.data.dof.use_dof=False; keep=cam.matrix_world.copy(); sx=cam.data.shift_x; low=[o for o in bpy.data.objects if o.type=='MESH' and o.visible_camera and (o.pass_index in (1,2) or o.name.startswith(('debris','surf','rods','gull')))]
    for o in low: o.visible_camera=False
    cam.matrix_world=Matrix.Diagonal((1,1,-1,1))@keep@Matrix.Diagonal((-1,1,1,1)); cam.data.shift_x=-sx; r.filepath=os.path.dirname(p)+'/_tmp_b.exr'; bpy.ops.render.render(write_still=True); slim(r.filepath,p+'_b.exr')
    for o in low: o.visible_camera=True
    cam.matrix_world=keep; cam.data.shift_x=sx; cam.data.dof.use_dof=True; r.resolution_x,r.resolution_y=W,H; c.samples,c.use_adaptive_sampling,c.use_denoising,c.max_bounces,c.pixel_filter_type,c.filter_width,c.transparent_max_bounces=old; s.color_depth='16'; s.exr_codec='DWAA'
def slim(src,dst): # only what is needed from the renderer's file: colour, distance, number
    try:
        import OpenImageIO as oi
        I=oi.ImageInput.open(src); pl,nm,k=[],[],0; want=('Combined.R','Combined.G','Combined.B','Depth.Z','Index.X')
        while I.seek_subimage(k,0):
            sp=I.spec(); ch=list(sp.channelnames); ix=[i for i,c in enumerate(ch) if c.endswith(want)]
            if ix: a=np.asarray(I.read_image(k,0,0,sp.nchannels,'float'))[...,ix]; pl.append(a); nm+=[ch[i] for i in ix]; h,w=a.shape[:2]
            k+=1
        I.close(); a=np.ascontiguousarray(np.minimum(np.concatenate(pl,-1),60000.).astype(np.float16)); sp=oi.ImageSpec(w,h,a.shape[-1],'half'); sp.channelnames=tuple(nm); sp.attribute('compression','dwaa' if 'Combined' in nm[0] else 'zip'); O=oi.ImageOutput.create(dst); ok=O.open(dst,sp) and O.write_image(a); O.close()
        if not ok or len(nm)<2: raise RuntimeError('not written')
        return True
    except Exception as e: log('slim:',repr(e)[:160]); os.rename(src,dst); return False
def nosign(name,frames,pose,W,H): # the sign on the beam is a layer of its own: what stands behind it, picture by picture, and its own outline once
    sc=bpy.context.scene; vl=bpy.context.view_layer; vl.use_pass_z=True; vl.use_pass_object_index=True; r=sc.render; r.resolution_x=W; r.resolution_y=H; r.resolution_percentage=100; c=sc.cycles; c.use_adaptive_sampling=False; c.use_denoising=False; c.max_bounces=0; s=r.image_settings; s.media_type='MULTI_LAYER_IMAGE'; s.file_format='OPEN_EXR_MULTILAYER'; s.color_depth='16'; s.exr_codec='ZIP'; d=OUT+name+'_c/'; os.makedirs(d,exist_ok=True); cam=sc.camera
    sign=[o for o in bpy.data.objects if 12<=o.pass_index<=15 or o.name.startswith('rods')]; rest=[o for o in bpy.data.objects if o not in sign and o.type not in ('CAMERA','LIGHT')]
    k=CFG['sign']; pose(k); r.film_transparent=True; c.samples=48; [setattr(o,'visible_camera',False) for o in rest]; r.filepath=d+'_tmp.exr'; bpy.ops.render.render(write_still=True); I=None
    try: import OpenImageIO as oi; I=oi.ImageInput.open(d+'_tmp.exr'); a=np.asarray(I.read_image(0,0,0,4,'float')); np.save(d+'sign.npy',a.astype(np.float16)); I.close()
    except Exception as e: log(repr(e))
    log('sign'); [setattr(o,'visible_camera',True) for o in rest]; [setattr(o,'visible_camera',False) for o in sign]; r.film_transparent=False; c.samples=1; c.pixel_filter_type='BOX'; c.filter_width=.01; cam.data.dof.use_dof=False
    for k in frames: pose(k); r.filepath=d+'_tmp.exr'; bpy.ops.render.render(write_still=True); slim(r.filepath,d+'%04d_c.exr'%k); log(name,k,'behind')
def again(name,frames,pose,W,H): # only the words on the walls once more; the rest of the picture stays as it was taken
    from bpy_extras.object_utils import world_to_camera_view as wc
    sc=bpy.context.scene; vl=bpy.context.view_layer; vl.use_pass_z=True; vl.use_pass_object_index=True; r=sc.render; r.resolution_x=W; r.resolution_y=H; r.resolution_percentage=100; s=r.image_settings; s.media_type='MULTI_LAYER_IMAGE'; s.file_format='OPEN_EXR_MULTILAYER'; s.color_depth='16'; s.exr_codec='DWAA'; d=OUT+name+'_p/'; os.makedirs(d,exist_ok=True); r.use_border=True; r.use_crop_to_border=False; r.use_persistent_data=True
    def hull(P):
        P=sorted(set(map(tuple,P))); cr=lambda o,a,b:(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
        def half(Q):
            h=[]
            for q in Q:
                while len(h)>1 and cr(h[-2],h[-1],q)<=0: h.pop()
                h.append(q)
            return h[:-1]
        return half(P)+half(P[::-1])
    for k in frames:
        p=d+'%04d'%k
        if os.path.exists(p+'.json'): continue
        pose(k); vl.update(); L=[]
        for o in bpy.data.objects:
            if o.type!='MESH' or not o.get('on') or o.hide_render: continue
            B=np.array(o.bound_box); x0,x1,y0,y1,z=B[:,0].min()-CFG.get('marg',.34),B[:,0].max()+CFG.get('marg',.34),B[:,1].min()-.26,B[:,1].max()+.26,B[:,2].min(); P=[]
            for x in np.linspace(x0,x1,33):
                for y in np.linspace(y0,y1,13):
                    q=wc(sc,sc.camera,o.matrix_world@Vector((x,y,z)))
                    if q.z>.05: P.append((float(q.x)*W,(1-float(q.y))*H))
            if len(P)<3: continue
            h=hull(P); a=np.array(h)
            if len(h)<3 or a[:,0].max()<0 or a[:,0].min()>W or a[:,1].max()<0 or a[:,1].min()>H or (min(W,a[:,0].max())-max(0,a[:,0].min()))*(min(H,a[:,1].max())-max(0,a[:,1].min()))<60: continue
            u,v=[wc(sc,sc.camera,o.matrix_world@Vector((float(np.clip(B[:,0].mean(),-1e9,1e9)),yy,z))) for yy in (B[:,1].min(),B[:,1].max())]
            if u.z>.05 and v.z>.05 and math.hypot((u.x-v.x)*W,(u.y-v.y)*H)<CFG.get('least',20): continue # too small to be read
            L.append([[round(max(-W,min(2*W,x)),1),round(max(-H,min(2*H,y)),1)] for x,y in h])
        if not L: json.dump(dict(poly=[]),open(p+'.json','w')); log(name,k,'no words'); continue
        box=lambda q:(max(0,min(p_[0] for h in q for p_ in h)-6),max(0,min(p_[1] for h in q for p_ in h)-6),min(W,max(p_[0] for h in q for p_ in h)+6),min(H,max(p_[1] for h in q for p_ in h)+6)); ar=lambda q:(lambda b:max(0,b[2]-b[0])*max(0,b[3]-b[1])/W/H)(box(q)); G=[[h] for h in L]
        while len(G)>1: # words that are near are taken in one go
            c,x,y=min((ar(G[x]+G[y])-ar(G[x])-ar(G[y]),x,y) for x in range(len(G)) for y in range(x))
            if c>.012: break
            G[y]=G[y]+G[x]; G.pop(x)
        t=time.time()
        for n,q in enumerate(G): b=box(q); r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=b[0]/W,b[2]/W,1-b[3]/H,1-b[1]/H; tmp=d+'_tmp.exr'; r.filepath=tmp; bpy.ops.render.render(write_still=True); slim(tmp,p+'_%d.exr'%n)
        json.dump(dict(poly=G),open(p+'.json','w')); log(name,k,len(G),'%.1f s'%(time.time()-t),'%.2f of the picture'%sum(ar(q) for q in G))
def film(name,frames,pose,W,H,budget=520.,track=None,every=None):
    """renders what is still missing and stops in time: the queue belongs to everybody"""
    if CFG.get('aux'): return aux(name,frames,pose)
    if CFG.get('again'): return again(name,frames,pose,W,H)
    if CFG.get('sign'): return nosign(name,frames,pose,W,H)
    if CFG.get('meta'): # only where the camera and the things are
        d=OUT+name+'/'; os.makedirs(d,exist_ok=True)
        for k in frames: info=pose(k) or {}; bpy.context.view_layer.update(); cam=bpy.context.scene.camera; info.update(cam=mat4(cam),lens=cam.data.lens,shift=[cam.data.shift_x,cam.data.shift_y],W=W,H=H,obj={str(o.pass_index):mat4(o) for o in bpy.data.objects if o.pass_index>=10 and o.type=='MESH'}); json.dump(info,open(d+'%04d.json'%k,'w'))
        log(name,'meta done'); return
    sc=bpy.context.scene; vl=bpy.context.view_layer; vl.use_pass_z=True; vl.use_pass_object_index=True; r=sc.render; r.resolution_x=W; r.resolution_y=H; r.resolution_percentage=100; s=r.image_settings; s.media_type='MULTI_LAYER_IMAGE'; s.file_format='OPEN_EXR_MULTILAYER'; s.color_depth='16'; s.exr_codec='DWAA'; d=OUT+name+'/'; os.makedirs(d,exist_ok=True); n=0
    if CFG.get('onlymirror'): # where memory is short the mirror of the water is taken by a process of its own
        for k in frames:
            p=d+'%04d'%k
            if os.path.exists(p+'.exr') and not os.path.exists(p+'_b.exr'): pose(k); bpy.context.view_layer.update(); mirror(p); log(name,k,'mirror')
        return
    if CFG.get('border'): b=CFG['border']; r.use_border=True; r.use_crop_to_border=False; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=b # only a part of the picture, in its place
    for k in frames:
        p=d+'%04d'%k
        if os.path.exists(p+'.exr'): continue
        if n and time.time()-T0+(time.time()-T0-t0)/n>budget: log('enough for one job'); break
        if not n: t0=time.time()-T0
        info=pose(k) or {}; bpy.context.view_layer.update(); cam=sc.camera; info.update(cam=mat4(cam),lens=cam.data.lens,shift=[cam.data.shift_x,cam.data.shift_y],W=W,H=H,obj={str(o.pass_index):mat4(o) for o in bpy.data.objects if o.pass_index>=10 and o.type=='MESH'})
        tmp=d+'_tmp.exr'; r.filepath=tmp; t=time.time(); bpy.ops.render.render(write_still=True); t1=time.time(); (None if CFG.get('nomirror') else mirror(p)); json.dump(info,open(p+'.json','w')); slim(tmp,p+'.exr'); n+=1; log(name,k,'%.1f + %.1f s'%(t1-t,time.time()-t1))
    left=[k for k in frames if not os.path.exists(d+'%04d.exr'%k)]; log(name,'left',len(left))
# ---------------------------------------------------------------- water in the air
def cloud(name,co,rad,mat,vals=None):
    pc=bpy.data.pointclouds.new(name); pc.resize(len(co)); a=pc.attributes.get('position') or pc.attributes.new('position','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',np.asarray(co,f32).ravel()); r=pc.attributes.get('radius') or pc.attributes.new('radius','FLOAT','POINT'); r.data.foreach_set('value',np.asarray(rad,f32))
    for k,v in (vals or {}).items(): t=pc.attributes.new(k,'FLOAT','POINT'); t.data.foreach_set('value',np.asarray(v,f32))
    pc.materials.append(mat); o=bpy.data.objects.new(name,pc); bpy.context.scene.collection.objects.link(o); return o
def m_drop(): # a drop at this distance is a bright rim and the light behind it
    M=Mt('drop'); fr=M.n('ShaderNodeFresnel'); fr.inputs[0].default_value=1.33; g=M.n('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.05; rf=M.n('ShaderNodeBsdfRefraction'); rf.inputs['IOR'].default_value=1.33; rf.inputs['Roughness'].default_value=.0; m=M.n('ShaderNodeMixShader'); M.l(fr.outputs[0],m.inputs[0]); M.l(rf.outputs[0],m.inputs[1]); M.l(g.outputs[0],m.inputs[2])
    tl=M.n('ShaderNodeBsdfTranslucent'); tl.inputs[0].default_value=(.93,.95,.97,1); d=M.n('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value=(.90,.92,.94,1); w=M.n('ShaderNodeMixShader'); w.inputs[0].default_value=.45; M.l(tl.outputs[0],w.inputs[1]); M.l(d.outputs[0],w.inputs[2]); q=M.n('ShaderNodeMixShader'); M.l(M.attr('air'),q.inputs[0]); M.l(m.outputs[0],q.inputs[1]); M.l(w.outputs[0],q.inputs[2]); M.l(q.outputs[0],M.o.inputs[0]); return M.m
def m_sheet(): # torn film of water with air beaten into it
    M=Mt('sheet'); P=M.pos(); hole=M.attr('hole'); n1=M.noise(P,5.5,7,.62,.6); n2=M.noise(P,24.,5,.6); a=M.ramp(M.add(M.add(M.mul(n1,.72),M.mul(n2,.30)),M.mul(hole,.62)),.70,.63)
    fr=M.n('ShaderNodeFresnel'); fr.inputs[0].default_value=1.33; nb=M.bump(n2,.03,.8); nb=M.bump(n1,.10,.7,nb); M.l(nb,fr.inputs['Normal']); g=M.n('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.06; M.l(nb,g.inputs['Normal']); t=M.n('ShaderNodeBsdfTransparent'); t.inputs[0].default_value=(.90,.94,.95,1); m=M.n('ShaderNodeMixShader'); M.l(M.math('MULTIPLY',fr.outputs[0],1.5,clamp=True),m.inputs[0]); M.l(t.outputs[0],m.inputs[1]); M.l(g.outputs[0],m.inputs[2])
    tl=M.n('ShaderNodeBsdfTranslucent'); tl.inputs[0].default_value=(.92,.94,.96,1); d=M.n('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value=(.88,.90,.92,1); w=M.n('ShaderNodeMixShader'); w.inputs[0].default_value=.40; M.l(tl.outputs[0],w.inputs[1]); M.l(d.outputs[0],w.inputs[2]); q=M.n('ShaderNodeMixShader'); M.l(M.math('MULTIPLY',M.ramp(M.add(M.mul(n1,.6),M.add(M.mul(n2,.35),M.mul(hole,.25))),.44,.66),.80),q.inputs[0]); M.l(m.outputs[0],q.inputs[1]); M.l(w.outputs[0],q.inputs[2])
    tr=M.n('ShaderNodeBsdfTransparent'); z=M.n('ShaderNodeMixShader'); M.l(a,z.inputs[0]); M.l(tr.outputs[0],z.inputs[1]); M.l(q.outputs[0],z.inputs[2]); M.l(z.outputs[0],M.o.inputs[0]); return M.m
