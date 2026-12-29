from lib import *
import lib
try: from scipy.interpolate import PchipInterpolator
except ImportError: from plain import Pchip as PchipInterpolator
def asphalt(far=False):
    m=N('asphalt'+('_far' if far else ''))
    if far:
        v=m.obj(); n1=m.noise(3.2,5,.62,v); n2=m.noise(14,4,.6,v); pud=m.noise(.16,3,.5,v); w=m.step(pud,.47,.53); m.set(Base_Color=(.016,.0165,.018),Roughness=.5,Coat_Weight=1.,Coat_IOR=1.33,Coat_Roughness=m.mix(w,.30,.03,'FLOAT'),Normal=m.bumps((n1,3.0),(n2,1.2))); m.set(Coat_Normal=m.bumps((n1,m.mix(w,2.4,.05,'FLOAT') if False else 1.2),(n2,.4))); return m.m
    a=m.attr('alb'); r=m.attr('rock'); s=m.noise(70,4,.65); col=m.mix(1.,m.n('CombineColor',{0:a,1:a,2:m.math('MULTIPLY',a,1.04)}).outputs[0],m.ramp(s,.25,.75,(.62,.62,.62),(1.25,1.24,1.22)),blend='MULTIPLY'); col=m.mix(1.,col,(.46,.465,.48),blend='MULTIPLY')
    m.set(Base_Color=col,Roughness=.55,Coat_Weight=1.,Coat_IOR=1.33,Coat_Roughness=m.ramp_f(m.noise(26,3,.6),.35,.7,.05,.16) if hasattr(m,'ramp_f') else .08,Normal=m.bumps((s,.10),(m.noise(300,2,.6),.03)),Coat_Normal=m.bumps((m.noise(60,3,.6),.05))); return m.m
def water():
    m=N('water',False); f=m.n('Fresnel'); f.inputs[0].default_value=1.33; t=m.n('BsdfTransparent'); t.inputs[0].default_value=(.80,.84,.86,1); g=m.n('BsdfGlossy'); g.inputs['Roughness'].default_value=.0; x=m.n('MixShader'); m.t.links.new(f.outputs[0],x.inputs[0]); m.t.links.new(t.outputs[0],x.inputs[1]); m.t.links.new(g.outputs[0],x.inputs[2]); m.t.links.new(x.outputs[0],m.out.inputs[0]); return m.m
def grid(z,mm,x0,y0,step=1):
    z=z[::step,::step]; H,W=z.shape; X,Y=np.meshgrid(x0+(np.arange(W)*step+.5)*mm,y0+(np.arange(H)*step+.5)*mm); v=np.stack([X,Y,z],-1).reshape(-1,3); a=np.arange((H-1)*W).reshape(H-1,W)[:,:-1].ravel(); return v,np.stack([a,a+1,a+W+1,a+W],1)
def ripples(X,Y,rings,t=0.):
    """rings: x, y, age in seconds, strength; capillary waves of a drop that has just hit"""
    h=np.zeros_like(X)
    for x,y,a,k in rings:
        r=np.hypot(X-x,Y-y); R=a*260; w=6+a*50; h+=k*np.exp(-((r-R)/w)**2)*np.cos((r-R)/(2.2+a*9))*np.exp(-a*5)
    return h
LEVEL=1.7 # mm of water over the lowest stones: enough for the street to be a black mirror with a few stones standing out of it
def road(step=1,rings=(),tiles=((-3,3),(-1,7)),bump=None,level=None):
    """the patch in the middle is repeated, mirrored, so the street is made of the same stone everywhere the lens can still tell"""
    lv=LEVEL if level is None else level; D=np.load(ROOT+'out/road.npz'); z,alb,mm,x0,y0=D['z'],D['alb'],float(D['mm']),float(D['x0']),float(D['y0']); v,f=grid(z,mm,x0,y0,step); H,W=z.shape; w,h=W*mm,H*mm; cx,cy=x0+w/2,y0+h/2; v=v-np.array([cx,cy,0]); a=mesh('road',v*.01,f,attr={'alb':alb[::step,::step].ravel(),'rock':alb[::step,::step].ravel()*0},mat=asphalt()); me=a.data; bpy.data.objects.remove(a)
    for i in range(tiles[0][0],tiles[0][1]+1):
        for j in range(tiles[1][0],tiles[1][1]+1): o=link(bpy.data.objects.new('road',me)); o.location=((cx+i*w)*.01,(cy+j*h)*.01,0); o.scale=(-1 if i%2 else 1,-1 if j%2 else 1,1)
    X0,X1=cx+(tiles[0][0]-.5)*w,cx+(tiles[0][1]+.5)*w; Y0,Y1=cy+(tiles[1][0]-.5)*h,cy+(tiles[1][1]+.5)*h; B=90000.; xs=[-B,X0,X1,B]; ys=[-B,Y0,Y1,B]; vv=[(x,y,-.2) for y in ys for x in xs]; ff=[(q*4+p,q*4+p+1,q*4+p+5,q*4+p+4) for q in range(3) for p in range(3) if not (p==1 and q==1)]; mesh('street',np.array(vv)*.01,np.array(ff),mat=asphalt(True),smooth=False)
    n=2.; ax=np.arange(-620,900,n); ay=np.arange(-620,700,n); X,Y=np.meshgrid(ax,ay); wz=ripples(X,Y,rings)+.05*np.sin(X/61+1.3*np.sin(Y/83))*np.cos(Y/47)
    if bump is not None: wz=wz+bump(X,Y)
    e=np.minimum.reduce([X-ax[0],ax[-1]-X,Y-ay[0],ay[-1]-Y]); wz*=np.clip(e/60,0,1); H2,W2=X.shape; q=np.arange((H2-1)*W2).reshape(H2-1,W2)[:,:-1].ravel(); wm=water(); mesh('water',np.stack([X,Y,wz+lv],-1).reshape(-1,3)*.01,np.stack([q,q+1,q+W2+1,q+W2],1),mat=wm)
    xs=[X0,ax[0],ax[-1],X1]; ys=[Y0,ay[0],ay[-1],Y1]; vv=[(x,y,lv) for y in ys for x in xs]; mesh('water2',np.array(vv)*.01,np.array(ff),mat=wm,smooth=False)
# ---------------------------------------------------------------- the leg in the shoe
LEG=dict(z=[60,90,110,130,150,175,200,235,270,310,350,395,440,480],w=[50,55,60,62,62,65,70,80,92,103,110,113,111,106],fr=[34,38,42,42,40,40,42,46,50,54,57,58,57,55],bk=[36,36,37,37,37,39,43,52,62,71,76,76,71,64])
FADE=[0]
def leg(ang=.10,off=(0,0,0),bend=0.):
    """shin and ankle in tights over a sock; ang: how far the shin leans forward, radians"""
    Z=np.array(LEG['z'],float); P=lambda k: PchipInterpolator(Z,LEG[k]); W,F,B=P('w'),P('fr'),P('bk'); zz=np.linspace(60,480,520); th=np.linspace(0,2*np.pi,160,endpoint=False); c,s=np.cos(th),np.sin(th); rows=[]
    for z in zz:
        w=W(z)/2; d=np.where(c>0,F(z),B(z)); ex=2.25; k=(np.abs(c)**ex+np.abs(s)**ex)**(-1/ex); x=c*k*d; y=s*k*w; shin=6*np.exp(-((th-np.pi*2*(th>np.pi))/.33)**2)*ss(120,200,z); x=x+shin
        ach=9*np.exp(-((np.abs(th-np.pi))/.42)**2)*np.exp(-((z-130)/46)**2); side=5.0*np.exp(-((np.abs(th-np.pi)-.62)/.30)**2)*np.exp(-((z-128)/40)**2); x=x-ach*1.0; y=y*(1-side/40)
        for a,h,dz in ((1.62,5.0,130),(-1.55,6.0,120)): dd=(np.angle(np.exp(1j*(th-a)))/.36)**2+((z-dz)/15)**2; y=y+np.sign(s)*h*np.exp(-dd)
        rows.append(np.stack([x+78,y,np.full_like(x,z)],1))
    V=np.stack(rows); ph=(V[...,2]-105)/100; piv=np.array([80,0,105.]); q=V-piv; k=ss(95,150,V[...,2]); a=ang*k; X=q[...,0]*np.cos(a)+q[...,2]*np.sin(a); Zz=-q[...,0]*np.sin(a)+q[...,2]*np.cos(a); V=np.stack([X,q[...,1],Zz],-1)+piv+np.array(off); n=len(zz); m=len(th); i=np.arange(n-1)[:,None]*m+np.arange(m)[None]; j=np.arange(n-1)[:,None]*m+(np.arange(m)[None]+1)%m; f=np.stack([i,j,j+m,i+m],-1).reshape(-1,4)
    uv=np.stack(np.meshgrid(th/(2*np.pi)*240,zz),-1).reshape(-1,2)
    m_=N('tights'); U=m_.n('UVMap',uv_map='uv').outputs[0]; u=m_.sep(U); rib=m_.math('SINE',m_.math('MULTIPLY',u[0],2*math.pi/2.6)); row=m_.math('SINE',m_.math('MULTIPLY',u[1],2*math.pi/1.5)); sock=m_.step(u[1],181.4,180.6); hem=m_.math('MULTIPLY',m_.step(u[1],180.8,181.6),m_.step(u[1],190.5,189.7)); fz=m_.noise(260,2,.7); wr=m_.noise(3.2,4,.55,m_.n('Mapping',{0:m_.obj(),'Scale':(1.,1.,3.4)}).outputs[0])
    kn=m_.uvt('knit','uv',5,5); col=m_.mix(sock,(.0075,.008,.0095),m_.ramp(rib,-1,1,(.004,.0043,.005),(.017,.0175,.019))); col=m_.mix(hem,col,(.012,.0125,.014)); dk=m_.step(u[1],400,FADE[0]) if FADE[0] else None; col=m_.mix(dk,(0,0,0),col) if dk is not None else col; m_.set(Base_Color=col,Roughness=m_.mix(sock,.62,.88,'FLOAT'),Sheen_Weight=.05 if dk is None else m_.math('MULTIPLY',dk,.05),Sheen_Roughness=.5,Specular_IOR_Level=.22 if dk is None else m_.math('MULTIPLY',dk,.22),Normal=m_.bumps((m_.math('MULTIPLY',m_.math('MULTIPLY_ADD',rib,.5,.5),sock),.55),(m_.math('MULTIPLY_ADD',row,.5,.5),.06),(kn,.05),(wr,1.6),(fz,.03)))
    return mesh('leg',V.reshape(-1,3)*.01,f,uv,mat=m_.m)
# ---------------------------------------------------------------- the night
QUIET=[None]
def quiet(p,at,lens,box,soft=.09,least=.004,water=False):
    """lamps that would stand behind the words are far weaker ones: box is the part of the frame the words need (left, top, right, bottom); water: seen from under the surface"""
    p,at=np.array(p,float),np.array(at,float); z=p-at; z/=np.linalg.norm(z)
    def basis(up): x=np.cross(up,z); x/=np.linalg.norm(x); return x,np.cross(z,x)
    X,Y=basis([0,0,1.]) if not water else (np.array([math.cos(.16),math.sin(.16),0.]),np.cross(z,[math.cos(.16),math.sin(.16),0.])); S=lambda a,b,v: float(ss(a,b,v))
    def f(q):
        d=np.array(q,float)-p; d/=np.linalg.norm(d)
        if water: t=math.hypot(d[0],d[1]); k=t/1.33; d=np.array([d[0]/max(t,1e-6)*k,d[1]/max(t,1e-6)*k,math.sqrt(max(0,1-k*k))])
        c=-(d@z)
        if c<=.02: return 1.
        u=.5+(d@X)/c*lens/36; v=.5-(d@Y)/c*lens/36*1920/1050; k=S(box[0]-soft,box[0],u)*(1-S(box[2],box[2]+soft,u))*S(box[1]-soft,box[1],v)*(1-S(box[3],box[3]+soft,v)); return 1-(1-least)*k
    QUIET[0]=f
def nights(base,seed=5,k=1.,n=150):
    """a street far out of focus: rows of lamps, windows, signals, tail lights, and the dark shapes that hide them"""
    r=np.random.default_rng(seed); C=dict(na=(1.,.42,.10),wa=(1.,.60,.28),ne=(.86,.92,1.),cy=(.42,.72,1.),re=(1.,.07,.03),gr=(.20,1.,.55))
    def put(a,d,z,R,c,e): q=(math.cos(base+a)*d,math.sin(base+a)*d,z); ball(q,R,C[c],e*(QUIET[0](q) if QUIET[0] else 1.),12)
    for side in (-1,1): # two rows of street lamps running away
        for i in range(12): d=170+i*58; a=side*(.60-.036*i)+r.normal(0,.006); put(a,d,34+r.normal(0,1.2),1.15*(1+.10*i),r.choice(['na','wa','ne'],p=[.55,.25,.2]),r.uniform(60,120))
    for i in range(n): # windows, shop fronts, cars
        d=r.uniform(260,900); a=r.uniform(-.95,.95); low=r.random()<.45; z=(r.uniform(5,11) if low else r.uniform(14,95))*d/420; c=r.choice(['wa','na','ne','cy','re'],p=[.36,.20,.20,.14,.10] if not low else [.24,.16,.30,.05,.25]); put(a,d,z,r.uniform(.35,1.5)*d/300,c,float(np.clip(r.lognormal(2.2,1.0),2,85)))
    for i in range(4): put(r.uniform(-.5,.5),r.uniform(170,330),r.uniform(17,24),1.9,r.choice(['re','gr']),r.uniform(45,80))
    b=N('dark'); b.set(Base_Color=(.004,.0045,.006),Roughness=.6)
    for i in range(16): # roofs against the sky
        a=r.uniform(-1.05,1.05); d=r.uniform(950,1100); w,h=r.uniform(60,190),r.uniform(60,260); bpy.ops.mesh.primitive_cube_add(size=1,location=(math.cos(base+a)*d,math.sin(base+a)*d,h/2)); o=bpy.context.object; o.scale=(w,w,h); o.rotation_euler=(0,0,r.uniform(0,1.5)); o.data.materials.append(b.m)
import splash as SP
def liquid(milk=.16,rough=.045,shade=.94):
    """clear water with a little air in it, so that it catches the lamps behind it"""
    m=N('liquid',False); g=m.n('BsdfGlass'); g.inputs['Roughness'].default_value=rough; g.inputs['IOR'].default_value=1.33; t=m.n('BsdfTranslucent'); t.inputs[0].default_value=(.92,.95,1.,1); d=m.n('BsdfDiffuse'); d.inputs[0].default_value=(.80,.84,.88,1); x=m.n('MixShader'); x.inputs[0].default_value=.35; y=m.n('MixShader'); y.inputs[0].default_value=milk; L=m.t.links.new; L(t.outputs[0],x.inputs[1]); L(d.outputs[0],x.inputs[2]); L(g.outputs[0],y.inputs[1]); L(x.outputs[0],y.inputs[2]); lp=m.n('LightPath'); sh=m.n('BsdfTransparent'); sh.inputs[0].default_value=(shade*.985,shade,shade*1.01,1); z=m.n('MixShader'); L(lp.outputs['Is Shadow Ray'],z.inputs[0]); L(y.outputs[0],z.inputs[1]); L(sh.outputs[0],z.inputs[2]); L(z.outputs[0],m.out.inputs[0]); return m.m
def beadmat():
    """a clean drop on a surface"""
    return liquid(0.,.012,.66)
def melt(P,R,voxel=.8,thr=.18,smooth=2,name='body'):
    """points with radii -> one skin of water (geometry nodes: points, fog volume, mesh)"""
    me=bpy.data.meshes.new(name); me.vertices.add(len(P)); me.vertices.foreach_set('co',(P*.01).astype(np.float32).ravel()); a=me.attributes.new('r','FLOAT','POINT'); a.data.foreach_set('value',(R*.01).astype(np.float32)); o=link(bpy.data.objects.new(name,me)); g=bpy.data.node_groups.new('melt','GeometryNodeTree'); g.interface.new_socket('Geometry',in_out='INPUT',socket_type='NodeSocketGeometry'); g.interface.new_socket('Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry'); n=g.nodes.new; L=g.links.new
    i=n('NodeGroupInput'); q=n('NodeGroupOutput'); at=n('GeometryNodeInputNamedAttribute'); at.data_type='FLOAT'; at.inputs[0].default_value='r'; mp=n('GeometryNodeMeshToPoints'); pv=n('GeometryNodePointsToVolume'); vm=n('GeometryNodeVolumeToMesh'); sm=n('GeometryNodeSetShadeSmooth'); mt=n('GeometryNodeSetMaterial'); mt.inputs['Material'].default_value=MAT.setdefault('liquid',liquid())
    def mode(nd,v):
        for k in ('resolution_mode',):
            if hasattr(nd,k): setattr(nd,k,v); return
        for s in nd.inputs:
            if 'Resolution' in s.name: s.default_value={'VOXEL_SIZE':'Size'}.get(v,v)
    mode(pv,'VOXEL_SIZE'); mode(vm,'VOXEL_SIZE')
    for nd in (pv,vm):
        for s in nd.inputs:
            if s.name=='Voxel Size': s.default_value=voxel*.01
            if s.name=='Threshold': s.default_value=thr
            if s.name=='Density': s.default_value=1.
            if s.name=='Adaptivity': s.default_value=.15
    def out(nd,t): return [s for s in nd.outputs if s.name==t or s.type==t][0]
    def inp(nd,t): return [s for s in nd.inputs if s.name==t or s.type==t][0]
    L(i.outputs[0],mp.inputs[0]); L([s for s in at.outputs if s.enabled and s.name=='Attribute'][0],inp(mp,'Radius')); L(mp.outputs[0],pv.inputs[0]); L([s for s in at.outputs if s.enabled and s.name=='Attribute'][0],inp(pv,'Radius')); L(pv.outputs[0],vm.inputs[0]); last=vm.outputs[0]
    if smooth: # a little surface tension
        sp=n('GeometryNodeSetPosition'); pos=n('GeometryNodeInputPosition'); bl=n('GeometryNodeBlurAttribute'); bl.data_type='FLOAT_VECTOR'; inp(bl,'Iterations').default_value=smooth; vi=[s for s in bl.inputs if s.name=='Value' and s.enabled][0]; L(pos.outputs[0],vi); L(last,sp.inputs[0]); L([s for s in bl.outputs if s.enabled][0],inp(sp,'Position')); last=sp.outputs[0]
    L(last,sm.inputs[0]); L(sm.outputs[0],mt.inputs[0]); L(mt.outputs[0],q.inputs[0]); md=o.modifiers.new('m','NODES'); md.node_group=g; me.materials.append(MAT['liquid']); return o
def wet_splash_old(t,parts,seed=1,off=(0,0),**k):
    """throw the water of a step that touched t ms ago"""
    c,N_,T_,_=SP.outline(parts,9); (b,br),(d,r,v)=SP.splash(c,N_,T_,t,seed,**k); b[:,:2]+=off; d[:,:2]+=off; o=[melt(b,br,.6)]; vv,ff=SP.drops_mesh(d,r,v,.25); o.append(mesh('drops',vv*.01,ff,mat=MAT.setdefault('liquid',liquid()))); log('splash',len(b),len(d)); return o
def rain(n,box,speed=(0.5,0,-7.5),seed=9,smear=.30):
    r=np.random.default_rng(seed); P=np.stack([r.uniform(a,b,n) for a,b in box],1); R=np.clip(r.lognormal(-.12,.38,n),.35,2.0); V=np.tile(np.array(speed,float),(n,1))*(.75+.5*(R/2))[:,None]+r.normal(0,.25,(n,3)); vv,ff=SP.drops_mesh(P,R,V,smear); return mesh('rain',vv*.01,ff,mat=MAT.setdefault('liquid',liquid()))
BEAD={}
def beads(rest,now,n=1500,seed=4,rmax=1.9):
    """drops that sit on the shoe and move with it: rest, now: [(vertices mm, faces)] before and after it is bent; same faces in both"""
    if (seed,n) not in BEAD:
        r=np.random.default_rng(seed); a=np.concatenate([p[0][p[1][:,0]] for p in rest]); b=np.concatenate([p[0][p[1][:,1]] for p in rest]); c=np.concatenate([p[0][p[1][:,2]] for p in rest]); V=(a+b+c)/3; q=np.cross(b-a,c-a); A=np.linalg.norm(q,axis=1); q/=A[:,None]+1e-9; w=A*np.exp(-V[:,2]/62)*(V[:,2]>6)*(q[:,2]>-.55); w/=w.sum(); i=r.choice(len(V),n,p=w); BEAD[(seed,n)]=(i,np.clip(r.lognormal(-.12,.48,n),.36,rmax),r.uniform(.8,1.25,n),r.uniform(.42,.62,n))
    i,R,e1,e2=BEAD[(seed,n)]; a,b,c=(np.concatenate([p[0][p[1][:,k]] for p in now])[i] for k in range(3)); m=np.cross(b-a,c-a); m/=np.linalg.norm(m,axis=1,keepdims=True)+1e-9; P=(a+b+c)/3+m*(R*.18)[:,None]; t=np.cross(m,np.array([.31,.2,.93])); t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9; b=np.cross(m,t); vv,ff=SP.drops_mesh(np.zeros((n,3)),np.ones(n)); k=len(vv)//n; u=vv.reshape(n,k,3)*R[:,None,None]; u=u[...,0:1]*t[:,None]+u[...,1:2]*b[:,None]*e1[:,None,None]+u[...,2:3]*m[:,None]*e2[:,None,None]; return (u+P[:,None]).reshape(-1,3),ff
