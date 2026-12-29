# the shots of the film. every frame is a pure function of its number, so any machine can take any frame
from stage import *
import step as ST
try: import cv2; from scipy.ndimage import gaussian_filter1d
except ImportError: from plain import cv2,gaussian_filter1d
KIT=('lower','upper','insole','trim','rubber','plate','shell','tongue','cagel','cagem','lace','tab','sock')
class Set:
    def __init__(s): s.live=[]
    def clear(s):
        for o in s.live:
            d=o.data; bpy.data.objects.remove(o,do_unlink=True)
            if d is not None and d.users==0: (bpy.data.meshes if isinstance(d,bpy.types.Mesh) else bpy.data.cameras).remove(d)
        s.live=[]
        for g in list(bpy.data.node_groups):
            if g.users==0: bpy.data.node_groups.remove(g)
    def add(s,*o): s.live+=[q for q in o if q is not None]; return o[0]
def rot(pitch,roll,yaw=0.): # toe up, outer edge down, heading
    a,b,c=-pitch,roll,yaw; Y=np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]]); X=np.array([[1,0,0],[0,np.cos(b),-np.sin(b)],[0,np.sin(b),np.cos(b)]]); Z=np.array([[np.cos(c),-np.sin(c),0],[np.sin(c),np.cos(c),0],[0,0,1]]); return Z@Y@X
class Runner:
    """the shoe, the leg and the drops on them, for any moment of the step"""
    def __init__(s): 
        for k in KIT: RAWS[k]=raw(k)
        b=json.load(open(ROOT+'out/bow.json')); s.bow=np.array(b['pos']).reshape(-1,3); s.bi=np.array(b['ix']).reshape(-1,3); s.bu=np.array(b['uv']).reshape(-1,2); s.tips=b['tips']; k=np.array([129.6,0,139.2]); d=np.linalg.norm(s.bow-k,axis=1); s.bw=ss(12,48,d); shoemats()
    def place(s,p,extra=None):
        """p: pose from step.py -> function that takes shoe millimetres to street millimetres; the ground flattens whatever would go through it"""
        D=dict(give=p['give'],x0=p['cop'],w=74,flat=0.,toe=p['toe']); R=rot(p['pitch'],p['roll'],p.get('yaw',0.)); piv=np.array([120.,0,0]); low=deform(RAWS['rubber']['v'],**D); q=(low-piv)@R.T+piv; off=np.array([p['x'],0,p['z']-p['sink']-q[:,2].min()]); s.D=D; s.R=R
        def f(v,bend=True):
            w=((deform(v,**D) if bend else v)-piv)@R.T+piv+off
            if p['z']<=.01 and bend:
                x=v[:,0]; b=soleB(x); top=41+(34-41)*ss(40,190,x)+np.maximum(0,x-200)*.19; u=v.copy(); u[:,2]=b; g=((deform(u,**D)-piv)@R.T+piv+off)[:,2]; h=np.clip((v[:,2]-b)/(top-b),0,1); w[:,2]+=np.maximum(0,-g)*(1-h)**1.35; w[:,2]=np.maximum(w[:,2],np.where(h<.03,0.,-9))
            return w
        return f
    def build(s,st,p,parts=KIT,leg_=True,bead=460,name='shoe',swing=0.,clean=0.):
        f=s.place(p); now={}
        for k in parts:
            d=RAWS[k]; v=f(d['v']); now[k]=v; st.add(mesh(name+'_'+k,v*.01,d['f'],d['uv'],d['uv2'],None,{'rz':d['v'][:,2]*.01+clean,**({'misc':d['a'][:,3]/255.} if k=='shell' else {})},MAT[k]))
        v=s.bow.copy(); v[:,2]+=s.bw*swing; st.add(mesh(name+'_bow',f(v)*.01,s.bi,s.bu,None,None,{'rz':v[:,2]*0+3.},MAT['lace']))
        for t in s.tips:
            q=t['q']; Q=Quaternion((q[3],q[0],q[1],q[2]))@Quaternion((1,0,0),math.pi/2); bpy.ops.mesh.primitive_cylinder_add(vertices=20,radius=.0165,depth=.13); o=bpy.context.object; c=np.array([t['p']])+[[0,0,swing]]; o.location=Vector(f(c)[0]*.01); o.rotation_mode='QUATERNION'; o.rotation_quaternion=Matrix(s.R).to_quaternion()@Q; o.data.materials.append(MAT['tip']); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); st.add(o)
        if leg_:
            o=leg(p['shin']+p['pitch'],(0,0,-p['give']*math.exp(-((80-p['cop'])/74)**2))); n=len(o.data.vertices); a=np.empty(n*3,np.float32); o.data.vertices.foreach_get('co',a); a=f(a.reshape(-1,3)*100,False)*.01; o.data.vertices.foreach_set('co',a.astype(np.float32).ravel()); o.data.update(); st.add(o)
        if bead: ks=[k for k in ('lower','upper','shell','cagel') if k in now]; vv,ff=beads([(RAWS[k]['v'],RAWS[k]['f'].astype(int)) for k in ks],[(now[k],RAWS[k]['f'].astype(int)) for k in ks],bead); st.add(mesh('beads',vv*.01,ff,mat=MAT.setdefault('bead',beadmat())))
        return now
RINGS=[(420,-170,50,.9),(60,-240,110,.8),(330,90,30,.8),(-150,-60,160,.6),(250,-300,20,1.),(-40,-330,70,.7),(520,-60,130,.5),(180,-420,5,.8),(-260,-260,45,.7),(610,-260,90,.6),(-60,160,60,.7),(700,60,15,.8)]
class A(Set):
    """the touch: low on a wet street at night, the foot comes down into a puddle"""
    size=(1920,1050); n=96; vox=.66; car=5.
    def __init__(s):
        super().__init__(); s.r=Runner(); MAT['liquid']=liquid(.012,.0); s.t=ST.frames_a(s.n); s.c,s.N,s.T,_=SP.outline(np.concatenate([deform(RAWS[k]['v'],give=6,x0=110,w=80,flat=.6) for k in ('lower','rubber')]),9); s.late=7*ST.ss(-25,45,s.c[:,1])+3*ST.ss(170,290,s.c[:,0])
        road(1); s.sheet=[o for o in bpy.data.objects if o.name.startswith('water') and not o.name.startswith('water2')][0]; s.wm=s.sheet.data.materials[0]
        quiet((10.4,-5.3,1.02),(1.27,-.84,1.10),70,(-.2,-.2,.40,.62)); s.calm=QUIET[0]; world((.0010,.0018,.0040),(.0040,.0066,.0125),(0,0,0),1.); s.lights(); QUIET[0]=None
        r=np.random.default_rng(9); n=420; s.P=np.stack([r.uniform(-700,1150,n),r.uniform(-720,950,n),r.uniform(-250,980,n)],1); s.Rr=np.clip(r.lognormal(-.12,.38,n),.35,2.0); s.V=np.tile(np.array([.5,0,-7.5]),(n,1))*(.75+.5*(s.Rr/2))[:,None]+r.normal(0,.25,(n,3))
    def lights(s): # a car waits behind on the left, a street lamp behind on the right, one hard lamp from the side for the shoe
        D,R,O=Vector((-.90,.436,0.)),Vector((.436,.90,0.)),Vector((1.25,-.1,.6)); at=lambda d,r,z: (O.x+D.x*d+R.x*r,O.y+D.y*d+R.y*r,z)
        for e in (-6.5,6.5): ball(at(95,s.car+e,6.5),1.10,(.93,.96,1.),230,20); spot(at(93.5,s.car+e,6.5),(O.x,O.y,.9),(.93,.96,1.),190000,26,.9,.5)
        spot(at(24,22,34),tuple(O),(1.,.52,.18),120000,22,.7,.5); glow(at(16,-3,7),tuple(O),6.,(.86,.93,1.),40); glow(at(14,14,7),tuple(O),5.,(1.,.50,.18),34)
        spot(at(3,-30,9),(1.75,-.3,.30),(.90,.95,1.),40000,12.5,.6,.20); area(at(-9,3,3),(1.9,-.2,.7),1.2,4,(1.,.80,.58),60)
        area(at(-3,-9,6),(1.6,-.2,.8),2.2,5,(.72,.84,1.),170); area(at(2,0,16),(1.4,0,.8),7,5,(.70,.83,1.),420); nights(math.radians(150))
    def water(s,t):
        n=2.; ax=np.arange(-620,900,n); ay=np.arange(-620,700,n); X,Y=np.meshgrid(ax,ay); w=ripples(X,Y,[(x,y,(a+t)/1000.,k) for x,y,a,k in RINGS])+.05*np.sin(X/61+1.3*np.sin(Y/83))*np.cos(Y/47)
        if t>0: # the push that runs out under the splash
            m=np.zeros(X.shape,np.uint8); cv2.fillPoly(m,[np.stack([(s.c[:,0]-ax[0])/n,(s.c[:,1]-ay[0])/n],1).astype(np.int32)],255); d=cv2.distanceTransform(255-m,cv2.DIST_L2,5)*n; w=w+4.2*(1-math.exp(-t/5))*np.exp(-t/70)*np.exp(-((d-3-1.15*t)/(5+.30*t))**2)-1.6*(1-math.exp(-t/9))*np.exp(-(d/(12+.8*t))**2)
        e=np.minimum.reduce([X-ax[0],ax[-1]-X,Y-ay[0],ay[-1]-Y]); w=w*np.clip(e/60,0,1); v=np.empty(X.size*3,np.float32); v[0::3]=X.ravel()*.01; v[1::3]=Y.ravel()*.01; v[2::3]=(w.ravel()+getattr(s,'level',LEVEL))*.01; s.sheet.data.vertices.foreach_set('co',v); s.sheet.data.update()
    def frame(s,i):
        s.clear(); t=float(s.t[i]); u=i/(s.n-1); p=ST.pose(t); s.now=s.r.build(s,p,swing=5*math.exp(-max(0,t)/9)-9*(1-math.exp(-max(0,t)/11))*math.exp(-max(0,t)/38)); s.water(t)
        if t>.4: (b,br),(d,r,v)=SP.splash(s.c,s.N,s.T,t,7,late=s.late); s.add(melt(b,br,s.vox,smooth=5)) if len(b)>50 else None; [s.add(mesh('drops',vv*.01,ff,mat=MAT['liquid'])) for vv,ff in (SP.drops_mesh(d[k],r[k],v[k],e,g) for k,e,g in ((r>=.30,.16,(12,8)),(r<.30,.22,(6,4)))) if len(vv)]
        P=s.P+s.V*t; ok=(P[:,2]>1.5)&np.array([s.calm(q*.01)>.35 for q in P]); vv,ff=SP.drops_mesh(P[ok],s.Rr[ok],s.V[ok],.30); s.add(mesh('rain',vv*.01,ff,mat=MAT['liquid'])); s.cam(u,t); return t
    def cam(s,u,t):
        h=lambda a,b: math.sin(t*a+b)*.010+math.sin(t*a*2.3+b*3)*.005; p=np.array([10.6,-5.4,1.02])+np.array([-.45,.24,-.02])*u+[h(.05,0),h(.041,1),h(.047,2)]; at=np.array([1.22,-.86,1.12])+np.array([.10,.05,-.05])*u+[h(.05,3),h(.043,4),h(.045,5)*.7]; s.add(camera(tuple(p),tuple(at),lens=70,f=3.2,focus=(2.62,-.25,.55+.25*max(0,-t)/26),blades=9,ratio=1.45))
class Z(A):
    """the same place a moment later: nobody there, the puddle closes"""
    n=1
    def frame(s,i):
        s.clear(); r=np.random.default_rng(21); keep=list(RINGS); RINGS[:]=keep+[(r.uniform(-260,560),r.uniform(-420,220),r.uniform(20,165),r.uniform(.5,1.1)) for _ in range(26)]+[(145,-10,30,2.4),(150,-8,5,1.6)]; s.water(178.); RINGS[:]=keep
        P=s.P+s.V*60.; ok=P[:,2]>1.5; vv,ff=SP.drops_mesh(P[ok],s.Rr[ok],s.V[ok],.30); s.add(mesh('rain',vv*.01,ff,mat=MAT['liquid'])); s.cam(1.,66.); return 0
class B(Set):
    """the same step from below: the road is a sheet of glass with rain on it, and the rubber lights up where it touches"""
    size=(1920,1050); n=64
    def __init__(s):
        super().__init__(); s.r=Runner(); u=np.linspace(0,1,s.n); s.t=np.interp(u,[0,.30,.62,1],[2,16,40,104])
        # rubber that glows where it presses on the lit glass
        m=N('press'); X,_,z=m.sep(m.n('NewGeometry').outputs['Position']); a=m.box('rubber',9); nz=m.noise(30,3,.6); k=m.step(m.math('ADD',z,m.math('MULTIPLY',m.math('SUBTRACT',nz,.5),.012)),.020,.002); s.cop=m.n('Value'); w=m.math('DIVIDE',m.math('SUBTRACT',X,s.cop.outputs[0]),.60); pr=m.math('EXPONENT',m.math('MULTIPLY',m.math('MULTIPLY',w,w),-1.)); fi=m.noise(150,3,.7); hot=m.math('MULTIPLY',k,m.math('MULTIPLY_ADD',m.math('MULTIPLY',pr,m.math('MULTIPLY_ADD',a,.9,.35)),m.math('MULTIPLY_ADD',nz,5.6,.6),m.math('MULTIPLY',fi,.07))); m.set(Base_Color=(.021,.0215,.023),Roughness=.40,Coat_Weight=.8,Coat_Roughness=.07,Normal=m.bumps((a,.07)),Emission_Color=m.mix(m.math('MINIMUM',m.math('MULTIPLY',hot,.30),1.),(1.,.055,.007),(1.,.40,.085)),Emission_Strength=hot); MAT['rubber']=m.m
        # glass and the skin of water on it, seen from inside
        g=N('pane',False); b=g.n('BsdfGlass'); b.inputs['IOR'].default_value=1.33; b.inputs['Roughness'].default_value=0.; g.t.links.new(b.outputs[0],g.out.inputs[0]); s.pane=g.m
        n=2.; s.ax=np.arange(-560,900,n); s.ay=np.arange(-520,560,n); H,W=len(s.ay),len(s.ax); q=np.arange((H-1)*W).reshape(H-1,W)[:,:-1].ravel(); X,Y=np.meshgrid(s.ax,s.ay); s.X,s.Y=X,Y; s.sheet=mesh('skin',np.stack([X,Y,X*0],-1).reshape(-1,3)*.01,np.stack([q,q+1,q+W+1,q+W],1),mat=s.pane)
        world((.0014,.0024,.0052),(.0050,.0080,.0150),(.0002,.0003,.0004),1.); s.lights(); s.rg=np.random.default_rng(17); s.rings=[(s.rg.uniform(-420,760),s.rg.uniform(-380,420),s.rg.uniform(-190,240),s.rg.uniform(.6,1.5)) for _ in range(90)]
    def lights(s):
        r=np.random.default_rng(8); C=[(1.,.42,.10),(1.,.60,.28),(.86,.92,1.),(.42,.72,1.),(1.,.07,.03)]
        quiet((.78,.78,-4.35),(.84,.10,0.),34,(-.2,-.2,.35,1.2),water=True)
        for i in range(120): a=r.uniform(0,2*np.pi); el=r.uniform(.12,1.15); d=420.; q=(math.cos(a)*math.cos(el)*d,math.sin(a)*math.cos(el)*d,math.sin(el)*d); ball(q,r.uniform(3,8),C[r.choice(5,p=[.34,.24,.2,.12,.10])],float(np.clip(r.lognormal(1.9,1.0),2,60))*QUIET[0](q),12)
        QUIET[0]=None
        glow((-30,26,30),(1.5,0,0),26,(.62,.82,1.),5.2); glow((26,34,26),(1.5,0,0),17,(1.,.50,.18),4.2); glow((4,-40,34),(1.5,0,0),22,(.30,.55,1.),2.0); glow((-6,30,16),(1.5,0,0),7,(.85,.93,1.),44)
        for a in (area((2,-4,16),(1.5,0,0),6,6,(.72,.84,1.),900),area((-9,9,9),(1.5,0,0),4,4,(.85,.92,1.),700)): a.visible_transmission=False; a.visible_glossy=False
        l=area((6.5,-6,-3.2),(1.6,0,0),2.4,2.4,(.50,.74,1.),2600); l.visible_transmission=False; l.visible_glossy=False
        spot((-14,-22,26),(1.5,0,.3),(.85,.92,1.),40000,26,.8,.8); bm=N('bubble',False); b=bm.n('BsdfGlass'); b.inputs['IOR'].default_value=.75; b.inputs['Roughness'].default_value=0; bm.t.links.new(b.outputs[0],bm.out.inputs[0]); s.bub=bm.m; r=np.random.default_rng(31); n=110; s.bi=r.integers(0,720,n); s.bv=r.uniform(.4,3.4,n); s.bz=r.uniform(.3,1.9,n); s.bt=r.uniform(0,26,n); s.br=np.clip(r.lognormal(.25,.5,n),.7,3.4); s.bj=r.normal(0,9,(n,2)); s.c,s.N,s.T,_=SP.outline(np.concatenate([deform(RAWS[k]['v'],give=6,x0=110,w=80,flat=.6) for k in ('lower','rubber')]),9)
    def frame(s,i):
        s.clear(); t=float(s.t[i]); p=ST.pose(t); p['give']*=.92; s.cop.outputs[0].default_value=(p['cop']+p['x'])*.01; now=s.r.build(s,p,bead=220,leg_=False); X,Y=s.X,s.Y; age=[(x,y,(t-a)/1000.,k) for x,y,a,k in s.rings if 0<t-a<260]; w=ripples(X,Y,age)*.9+.10*np.sin(X/61+1.3*np.sin(Y/83))*np.cos(Y/47)
        # where the sole is down the water is squeezed out, and heaps up round it
        V=np.concatenate([now['rubber'],now['lower']]); q=V[V[:,2]<3.2]; m=np.zeros(X.shape,np.uint8)
        if len(q)>30: c=((q[:,:2]-[s.ax[0],s.ay[0]])/2.).astype(int); m[np.clip(c[:,1],0,m.shape[0]-1),np.clip(c[:,0],0,m.shape[1]-1)]=255; m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); d=cv2.distanceTransform(255-m,cv2.DIST_L2,5)*2.; T=max(0,t); w=w+3.4*np.exp(-T/90)*np.exp(-((d-4-1.0*T)/(5+.28*T))**2); w=np.where(m>0,-.15,w)
        w=w+1.2; w=np.where(m>0,-.05,w); v=np.empty(X.size*3,np.float32); v[0::3]=X.ravel()*.01; v[1::3]=Y.ravel()*.01; v[2::3]=w.ravel()*.01; s.sheet.data.vertices.foreach_set('co',v); s.sheet.data.update(); s.cam(i/(s.n-1),t)
        g=np.maximum(0,t-s.bt); ok=(t>s.bt)&(g<190); d=s.bv*42*(1-np.exp(-g/42)); P=np.c_[s.c[s.bi]+s.N[s.bi]*(d-6)[:,None]+s.bj,-2-s.bz*26*(np.exp(-g/60)-np.exp(-g/12))-s.br]; vv,ff=SP.drops_mesh(P[ok],s.br[ok]*np.exp(-g[ok]/150)) if ok.any() else (None,None); s.add(mesh('bubbles',vv*.01,ff,mat=s.bub)) if vv is not None else None; return t
    def cam(s,u,t):
        p=(.72+.12*u,.95-.35*u,-4.45+.20*u); at=(.78+.12*u,.10,0.); c=camera(p,at,lens=34,f=5.6,focus=(1.6,0,.02),blades=9,ratio=1.3,); Z=Vector(p)-Vector(at); Z.normalize(); X=Vector((math.cos(.16),math.sin(.16),0)); Y=Z.cross(X); Y.normalize(); X=Y.cross(Z); c.rotation_mode='QUATERNION'; c.rotation_quaternion=Matrix((X,Y,Z)).transposed().to_quaternion(); s.add(c)
class C(Set):
    """close on the foam while the whole runner stands on it; frame = how many millimetres it gives"""
    size=(1920,1050); n=36
    def __init__(s):
        super().__init__(); s.r=Runner(); MAT['liquid']=liquid(.03,.03); MAT['bead']=liquid(0.,.0,.80); s.g=11.5*np.linspace(0,1,s.n)**1.12; road(1,rings=[(20,-160,.06,.5),(210,-190,.12,.5),(-120,-120,.09,.5)]); world((.0008,.0014,.0031),(.0024,.0040,.0076),(0,0,0),1.); quiet((.55,-6.1,.62),(.47,-.2,.45),94,(-.2,-.2,.31,1.2),soft=.05); nights(math.radians(96),seed=12); QUIET[0]=None
        spot((-7.5,-4.4,3.6),(.62,-.5,.30),(.90,.95,1.),9000,15,.8,.16); spot((15,7,5.),(1.1,-.3,.6),(1.,.50,.19),52000,17,.6,.3); spot((-14,13,9),(.7,0,.8),(.86,.93,1.),52000,18,.6,.4)
        glow((-10,16,6),(.9,0,.5),5,(.82,.91,1.),44); glow((14,12,5),(.9,0,.5),4,(1.,.47,.16),40); area((.8,3,8),(.9,-.4,.6),5,3,(.74,.85,1.),150); area((1.,-9,2.2),(.9,-.5,.4),3.2,1.2,(.74,.85,1.),46)
    def frame(s,i):
        s.clear(); g=float(s.g[i]); p=dict(ST.pose(60)); p.update(give=g,sink=1.5+4.2*(g/11.5)**.6,cop=88.,shin=.06+.10*g/11.5,z=0,roll=0,pitch=0,toe=0,x=0); now=s.r.build(s,p,bead=650)
        c=camera((.55,-6.1,.62),(.47,-.2,.45-.02*g/11.5),lens=94,f=7.1,focus=(.70,-.47,.4),blades=9,ratio=1.35); s.add(c); return g
class D(Set):
    """close on the plate, wet from the rain: a long lamp passes over it from left to right and the weave answers; frame = where the lamp is"""
    size=(1920,1050); n=47; GLOW=.12
    def __init__(s):
        super().__init__(); p=raw('plate')['v']; X=np.linspace(15.7,276.4,1500); e=np.linspace(p[:,0].min(),p[:,0].max(),88); lo=[];hi=[];zz=[]
        for a in e: k=p[np.abs(p[:,0]-a)<2.6]; lo.append(k[:,1].min()); hi.append(k[:,1].max()); zz.append(np.median(k[:,2]))
        lo,hi,zz=(gaussian_filter1d(np.array(k),q,mode='nearest') for k,q in ((lo[::-1],1.6),(hi[::-1],1.6),(zz[::-1],3.))); cap=lambda x: np.sqrt(np.clip(1-np.clip((26-(x-15.7))/26,0,1)**2.4,0,1))*np.sqrt(np.clip(1-np.clip((30-(276.4-x))/30,0,1)**2.4,0,1)); L=np.interp(X,e,lo); H=np.interp(X,e,hi); c=cap(X); mid=(L+H)/2; L=mid+(L-mid)*np.maximum(c,.02); H=mid+(H-mid)*np.maximum(c,.02); Z=np.interp(X,e,zz); s.zx=lambda x: np.interp(x,X,Z)
        S=np.r_[0,np.cumsum(np.hypot(np.diff(X),np.diff(Z)))]; T=.9; b=.26; prof=[(1.,-T/2+b)]+[(1-0*b,-T/2+b)]; ny=260; q=np.linspace(-1,1,ny); ring=[(a,1) for a in q]+[(1.,0)]+[(a,-1) for a in q[::-1]]+[(-1.,0)]; V=[];UV=[]
        for a,k in ring:
            half=(H-L)/2; y=mid+a*np.maximum(half-(b if k else 0),0)*1.; z=Z+k*T/2+.0011*(y-mid)**2; V.append(np.stack([X,y,z],1)); UV.append(np.stack([S/8.,(y+(0 if k>=0 else 3))/8.],1))
        m=len(ring); nx=len(X); V=np.stack(V,1); UV=np.stack(UV,1); A=np.arange(nx-1)[:,None]*m+np.arange(m)[None]; B=np.arange(nx-1)[:,None]*m+(np.arange(m)[None]+1)%m; f=np.stack([A,A+m,B+m,B],-1).reshape(-1,4)
        w=N('weave'); u=w.n('UVMap',uv_map='uv').outputs[0]
        def tex(n): t=w.n('TexImage',interpolation='Cubic'); t.image=img(ROOT+'out/'+n); w.t.links.new(u,t.inputs[0]); return t.outputs[0]
        h,d,fb,sl=tex('weave_h.png'),tex('weave_d.png'),tex('weave_f.png'),tex('weave_s.png'); tg=w.n('Tangent',direction_type='UV_MAP',uv_map='uv'); v=w.obj(); sm=w.noise(5,4,.6,v); geo=w.n('NewGeometry'); s.lx=w.n('Value')
        # a carbon fibre is a black mirror drawn out into a thread: it throws light only across itself. worked out here for the one long lamp there is, so that not a grain of noise is in it
        def vec(op,a,b=None,k=None):
            q=w.n('VectorMath',operation=op); w.t.links.new(a,q.inputs[0]); (w.t.links.new(b,q.inputs[1]) if b is not None else None); (w.put(q.inputs['Scale'],k) if k is not None else None); return q.outputs['Value' if op in('DOT_PRODUCT','LENGTH') else 'Vector']
        P_,V_,N_=geo.outputs['Position'],geo.outputs['Incoming'],geo.outputs['Normal']; across=vec('CROSS_PRODUCT',N_,tg.outputs[0]); fine=w.math('SUBTRACT',w.noise(420,2,.6,v),.5); T_=vec('NORMALIZE',vec('ADD',w.mix(d,across,tg.outputs[0],'VECTOR'),vec('SCALE',N_,k=w.math('MULTIPLY_ADD',w.math('SUBTRACT',sl,.5),.50,w.math('MULTIPLY',w.math('SUBTRACT',fb,.5),.07))))); tot=0.
        ys=np.linspace(-.75,2.6,9)
        for y0 in ys:
            c3=w.n('CombineXYZ'); w.t.links.new(s.lx.outputs[0],c3.inputs[0]); c3.inputs[1].default_value=float(y0); c3.inputs[2].default_value=s.LAMP['z']; l=vec('SUBTRACT',c3.outputs[0],P_); r=vec('LENGTH',l); L_=vec('NORMALIZE',l); H_=vec('NORMALIZE',vec('ADD',L_,V_)); q=vec('DOT_PRODUCT',T_,H_); q=w.math('MULTIPLY',q,q); g=w.math('ADD',w.math('EXPONENT',w.math('MULTIPLY',q,-1/(2*.085**2))),w.math('MULTIPLY',w.math('EXPONENT',w.math('MULTIPLY',q,-1/(2*.26**2))),.10)); tot=w.math('ADD',tot,w.math('MULTIPLY',g,w.math('DIVIDE',w.math('MAXIMUM',vec('DOT_PRODUCT',N_,L_),0.),w.math('POWER',r,3.2))))
        glow_=w.math('MULTIPLY',tot,w.math('MULTIPLY',w.math('MULTIPLY_ADD',fb,1.5,.25),w.step(h,.06,.42))); e=w.n('Emission'); e.inputs[0].default_value=(1.,.955,.90,1); w.put(e.inputs[1],w.math('MULTIPLY',glow_,s.GLOW)); w.set(Base_Color=(.0045,.0046,.005),Roughness=w.mix(w.step(sm,.50,.72),.020,.070,'FLOAT'),IOR=1.5,Specular_IOR_Level=.5,Normal=w.bumps((h,.010),(w.noise(2.2,2,.5,v),.10))); ad=w.n('AddShader'); w.t.links.new(w.b.outputs[0],ad.inputs[0]); w.t.links.new(e.outputs[0],ad.inputs[1]); w.t.links.new(ad.outputs[0],w.out.inputs[0]); w.m.cycles.emission_sampling='NONE'
        mesh('plate',V.reshape(-1,3)*.01,f,UV.reshape(-1,2),mat=w.m)
        # rain on the lacquer: it stands up in beads, a few have run together
        r=np.random.default_rng(8); n=620; x=r.uniform(20,272,n); a=r.uniform(-.93,.93,n); y=np.interp(x,X,mid)+a*np.interp(x,X,(H-L)/2); R=np.clip(r.lognormal(-.35,.75,n),.12,3.3); keep=np.ones(n,bool); o=np.argsort(-R)
        for k in range(n):
            q_=o[k]
            if keep[q_]: g=np.hypot(x-x[q_],y-y[q_]); near=(g<(R+R[q_])*1.12); near[q_]=False; keep[near&(R<=R[q_])]=False
        x,y,R=x[keep],y[keep],R[keep]; vv,ff=SP.drops_mesh(np.zeros((len(x),3)),np.ones(len(x)),seg=(40,28)); k=len(vv)//len(x); vv=vv.reshape(len(x),k,3); an=np.arctan2(vv[...,1],vv[...,0]); wob=1+.10*np.sin(2*an+r.uniform(0,6.3,(len(x),1)))+.05*np.sin(3*an+r.uniform(0,6.3,(len(x),1))); fl=np.clip(.80-.11*R,.42,.80); vv=np.stack([vv[...,0]*wob,vv[...,1]*wob,vv[...,2]],-1)*R[:,None,None]; vv[...,2]*=fl[:,None]; P=np.stack([x,y,np.interp(x,X,Z)+T/2+.0011*(y-np.interp(x,X,mid))**2+R*fl*.34],1); mesh('beads',(vv+P[:,None]).reshape(-1,3)*.01,ff,mat=liquid(0.,0.,.80))
        world((0,0,0),(0,0,0),(0,0,0),0.); s.tube=emit('tube',(1.,.93,.84),130.)
    LAMP=dict(x0=.30,x1=2.9,z=1.06,w=.078,L=3.4,y=.9); CAM=dict(p=(.19,-1.04,.80),at=(.245,.02,.235),lens=52,f=6.3,focus=(.40,-.06,.22))
    def frame(s,i):
        s.clear(); u=i/(s.n-1); q=s.LAMP; x=q['x0']+(q['x1']-q['x0'])*u; bpy.ops.mesh.primitive_cube_add(size=1,location=(x,q['y'],q['z'])); o=bpy.context.object; o.scale=(q['w'],q['L'],.02); o.data.materials.append(s.tube); s.live.append(o); s.lx.outputs[0].default_value=x; s.add(camera(s.CAM['p'],s.CAM['at'],lens=s.CAM['lens'],f=s.CAM['f'],focus=s.CAM['focus'],blades=9,ratio=1.35)); return x
class E(Set):
    """150 ms in the air: the water it tore off the road hangs under it, the camera goes round by hand; frame = angle"""
    size=(1600,1050); n=90; SX=.12
    def __init__(s):
        super().__init__(); s.r=Runner(); MAT['liquid']=liquid(.012,.0); p=dict(ST.pose(214)); p['z']=236.; p['x']=0; p['pitch']=-.50; p['shin']=.62; p['toe']=0.; s.now=s.r.build(s,p,bead=700); s.live=[]; s.o=np.array([1.32,0,3.05]); world((.0008,.0014,.0031),(.0022,.0036,.0070),(0,0,0),1.)
        for k in range(4): nights(k*math.pi/2,seed=30+k,n=30)
        c,N_,T_,_=SP.outline(np.concatenate([deform(RAWS[k]['v'],give=6,x0=110,w=80,flat=.6) for k in ('lower','rubber')]),9); m=c[:,0]>118; lt=np.where(m,0,18.); late=np.convolve(np.r_[lt[-40:],lt,lt[:40]],np.ones(81)/81,'valid'); (b,br),(d,r,v)=SP.splash(c,N_,T_,41.,11,V0=8.6,rise=52.,forward=-.10,late=late,breakup=84.,few=.13,least=.85,lace=.16)
        melt(b,br,.75,smooth=6); [mesh('drops',vv*.01,ff,mat=MAT['liquid']) for vv,ff in (SP.drops_mesh(d[k],r[k],v[k],e,g) for k,e,g in ((r>=.30,.12,(12,8)),(r<.30,.18,(6,4)))) if len(vv)]
        g=np.random.default_rng(5); road(1,rings=[(420,-170,.05,.9),(60,-240,.11,.8),(-180,120,.08,.8),(300,220,.13,.7)],tiles=((-3,3),(-3,3))); n=900; P=np.stack([g.uniform(-1100,1300,n),g.uniform(-1150,1150,n),g.uniform(5,1000,n)],1); R=np.clip(g.lognormal(-.75,.45,n),.18,1.5); V=np.tile(np.array([.5,0,-7.5]),(n,1))*(.75+.5*(R/2))[:,None]; q=np.linalg.norm((P-s.o*100)[:,:2],axis=1); ok=q<1150; vv,ff=SP.drops_mesh(P[ok],R[ok],V[ok],.32); mesh('rain',vv*.01,ff,mat=MAT['liquid'])
        # threads that still hold on to the sole
        t=s.now['rubber']; hang=np.concatenate([t,s.now['lower'][::3]]); hang=hang[np.argsort(hang[:,2])[:len(hang)//3]]; B=[];BR=[];D=[];DR=[]
        for k in g.integers(0,len(hang),70):
            a=hang[k]; L=g.uniform(8,34)*g.uniform(.4,1.6); w=g.normal(0,1.0,2); z=np.arange(0,L,.32); x=np.stack([a[0]-(z/60)**2*18+w[0]*z*.06,a[1]+w[1]*z*.06,a[2]-z+.4],1); rr=(.95*np.exp(-z/5)+.40+.16*np.sin(z*g.uniform(.5,1.1)+g.uniform(0,6)))*(1-.5*z/L); B.append(x[rr>.34]); BR.append(np.maximum(rr[rr>.34],.42))
            e=a+[-(L/60)**2*18+w[0]*L*.06,w[1]*L*.06,-L]; m=g.integers(1,4); u=np.cumsum(5+g.exponential(11,m)); D.append(np.stack([e[0]-u*.35+g.normal(0,1.5,m),e[1]+g.normal(0,1.5,m),e[2]-u],1)); DR.append(np.clip(g.lognormal(.10,.42,m),.7,2.1))
        melt(np.concatenate(B),np.concatenate(BR),.42,name='threads'); D=np.concatenate(D); DR=np.concatenate(DR); ok=D[:,2]>3; vv,ff=SP.drops_mesh(D[ok],DR[ok],np.tile(np.array([0,0,-1.5]),(ok.sum(),1)),.4); mesh('trail',vv*.01,ff,mat=MAT['liquid'])
        at=tuple(s.o); spot((-26,20,9),at,(.88,.94,1.),62000,16,.6,.35); spot((25,17,12),at,(1.,.50,.18),50000,16,.6,.35); spot((6,-31,10),(1.32,0,2.7),(.90,.95,1.),21000,11,.7,.30); area((2,1,14),at,3.5,3.5,(.76,.87,1.),260); glow((-13,10,7),at,4,(.82,.91,1.),60); glow((13,9,6),at,4,(1.,.47,.16),50); glow((3,-16,6),at,3.5,(.85,.93,1.),36)
    def frame(s,i):
        s.clear(); a=2*math.pi*i/s.n-math.radians(62); d=12.7; z=1.9; p=(s.o[0]+math.cos(a)*d,s.o[1]+math.sin(a)*d,z); c=camera(p,(s.o[0],s.o[1],2.44),lens=66,f=4.5,focus=tuple(s.o),blades=9,ratio=1.35); c.data.shift_x=-s.SX; s.add(c); return a
class F(Set):
    """one flash after another on the same piece of film: a whole stride, side on, nothing else lit"""
    size=(3360,1050); n=26
    def __init__(s):
        super().__init__(); s.r=Runner(); FADE[0]=235; world((0,0,0),(0,0,0),(0,0,0),0.)
        for a in (area((-8,-24,12),(0,0,3),6,6,(1.,.97,.93),11000),area((10,17,9),(0,0,3),3,7,(.62,.78,1.),9000),area((-12,14,5),(0,0,3),2,6,(1.,.42,.12),6500)): a.visible_glossy=False; a.visible_transmission=False
        m=N('wet'); v=m.obj(); n1=m.noise(3.2,5,.62,v); n2=m.noise(22,3,.6,v); m.set(Base_Color=(.006,.006,.007),Roughness=.22,Normal=m.bumps((n1,.8),(n2,.25))); mesh('floor',np.array([[-60,-30,0],[60,-30,0],[60,30,0],[-60,30,0]],float),np.array([[0,1,2,3]]),mat=m.m,smooth=False)
        # the way of one foot over a stride of 3.7 m, ms from its own touch: x, height of the sole, pitch, shin
        T=[0,60,120,183,225,270,320,370,420,470,520,570,610,640,667]; s.T=np.linspace(0,667,s.n); s.k=dict(x=ST.P(T,[0,0,6,40,190,470,900,1400,1930,2440,2890,3270,3500,3620,3700]),z=ST.P(T,[0,0,0,24,110,235,330,325,255,165,95,62,48,24,0]),pitch=ST.P(T,[.03,0,-.06,-.62,-1.05,-1.45,-1.62,-1.40,-.95,-.42,-.02,.20,.22,.12,.03]),shin=ST.P(T,[.02,.20,.42,.68,.95,1.28,1.50,1.42,1.05,.55,.05,-.22,-.22,-.10,.02]),give=ST.P(T,[1,9,8,1,0,0,0,0,0,0,0,0,0,0,1]))
    def frame(s,i):
        s.clear(); t=float(s.T[i]); g=lambda k: float(s.k[k](t)); p=dict(z=g('z'),x=0,pitch=g('pitch'),roll=0,give=g('give'),cop=140,sink=4 if g('z')<.5 else 0,shin=g('shin'),toe=0); s.r.build(s,p,bead=0); X=g('x')*.01-18.5
        for o in s.live: o.location=o.location+Vector((X-1.2,0,0))
        # only the part of the film this flash falls on
        r=lib.sc.render; c=(X+18.5+1.2+3.9)/46.; r.use_border=True; r.use_crop_to_border=False; r.border_min_x=max(0,c-.150); r.border_max_x=min(1,c+.150); r.border_min_y=0; r.border_max_y=1; s.add(camera((.9,-74,6.0),(.9,0,6.0),lens=36*74/46.,f=None)); return t
class H(Set):
    """the upper from inside, a car goes by and its lamps come through the holes; frame = where the car is"""
    size=(1920,1050); n=48
    def __init__(s):
        super().__init__(); D=np.load(ROOT+'out/net_tile.npz'); w,h=float(D['w']),float(D['h']); m=N('nylon',False); t=m.n('BsdfTranslucent'); t.inputs[0].default_value=(.80,.80,.82,1); d=m.n('BsdfDiffuse'); d.inputs[0].default_value=(.62,.62,.64,1); g=m.n('BsdfGlossy'); g.inputs[0].default_value=(.9,.9,.9,1); g.inputs['Roughness'].default_value=.38; a=m.n('MixShader',{0:.42}); L=m.t.links.new; L(t.outputs[0],a.inputs[1]); L(d.outputs[0],a.inputs[2]); fr=m.n('Fresnel'); fr.inputs[0].default_value=1.5; b=m.n('MixShader'); L(fr.outputs[0],b.inputs[0]); L(a.outputs[0],b.inputs[1]); L(g.outputs[0],b.inputs[2]); L(b.outputs[0],m.out.inputs[0])
        K=.2; o=mesh('tile',D['v']*K,D['f'],mat=m.m); me=o.data; bpy.data.objects.remove(o); nx,ny=9,6; r=np.random.default_rng(4); s.sag=lambda x,y: -.9*math.exp(-((x/9)**2+(y/6)**2))
        for i in range(-nx,nx+1):
            for j in range(-ny,ny+1): x,y=(i-.5)*w*K,(j-.5)*h*K; q=link(bpy.data.objects.new('t',me)); q.location=(x,y,s.sag(x,y)); e=.4; q.rotation_euler=((s.sag(x,y+e)-s.sag(x,y-e))/(2*e),-(s.sag(x+e,y)-s.sag(x-e,y))/(2*e),0)
        # rain caught in some of the holes
        P=[];R=[]
        for i in range(-nx,nx+1):
            for j in range(-ny,ny+1):
                for a in range(2):
                    for b in range(3):
                        if r.random()<.10: x=((i-.5)*w+w*(.25+.5*a))*K; y=((j-.5)*h+h*(1/6+1/3*b+(1/6 if a%2 else 0)))*K; P.append((x,y,s.sag(x,y)-.01)); R.append(r.uniform(.60,.74)*K)
        P=np.array(P); R=np.array(R); vv,ff=SP.drops_mesh(P*0,np.ones(len(P)),seg=(28,18)); k=len(vv)//len(P); vv=vv.reshape(len(P),k,3)*R[:,None,None]; vv[...,2]*=.62; mesh('drops',(vv+P[:,None]).reshape(-1,3),ff,mat=liquid(0.,0.)); world((.0010,.0018,.0040),(.0030,.0050,.0095),(.0010,.0018,.0040),1.); area((5,-4,6),(1.,0,-.8),4,3,(.55,.74,1.),13,spread=70)
        rg=np.random.default_rng(6)
        for i in range(46): a=rg.uniform(0,6.28); d=rg.uniform(10,90); ball((math.cos(a)*d,math.sin(a)*d*.7,-150),rg.uniform(1.2,3.6),[(1.,.42,.10),(.86,.92,1.),(1.,.07,.03),(.42,.72,1.)][rg.choice(4,p=[.5,.25,.15,.1])],float(np.clip(rg.lognormal(1.2,.9),.6,16)),12)
    def frame(s,i):
        s.clear(); u=i/(s.n-1); x=float(np.interp(u,[0,.55,1],[11.4,5.0,4.2])); z=float(np.interp(u,[0,.45,1],[-5.2,-6.0,-17.])); y=float(np.interp(u,[0,.5,1],[2.7,1.5,.9])); dx=float(np.interp(u,[0,.45,1],[1.15,1.05,.95])); hot=float(np.interp(u,[0,.12,.6,.9,1],[.5,1.,1.,.35,.0]))
        for k in (-1,1): c=(1.,.90,.74); s.live.append(spot((x+k*dx,y,z+.85),(1.25+.05*x+k*.22,.05,-.85),c,6500*hot,float(np.degrees(2*np.arctan(1.02/np.hypot(np.hypot(x+k*dx-1.4,y),z+.85)))),1.,.55)); s.live.append(ball((x+k*dx,y,z-.1),.62,c,60*max(.05,hot),20))
        s.add(camera((-2.05+.45*u,-.95,1.75),(.12+.10*u,.02,-.80),lens=56,f=2.0,focus=(.98+.10*u,.05,-.86),blades=9,ratio=1.3)); return x
    def clear(s):
        for o in s.live:
            d=o.data; bpy.data.objects.remove(o,do_unlink=True)
            if d is not None and d.users==0: (bpy.data.lights if isinstance(d,bpy.types.Light) else bpy.data.meshes if isinstance(d,bpy.types.Mesh) else bpy.data.cameras).remove(d)
        s.live=[]
class G(Set):
    """the back room of a shop at night: a wall of boxes, one lamp for each size, and the pair on top; frame 0 the pair's own light, 1 to 10 the lamps"""
    size=(1920,1050); n=11
    def __init__(s):
        super().__init__(); s.r=Runner(); rg=np.random.default_rng(12); W,H,D=2.28,1.26,3.4
        def board(col,rough,name):
            m=N(name); v=m.obj(); f=m.noise(60,4,.7,m.n('Mapping',{0:v,'Scale':(1.,1.,7.)}).outputs[0]); e=m.noise(5,3,.6,v); m.set(Base_Color=m.mix(m.math('MULTIPLY',m.step(e,.55,.85),.22),col,tuple(c*.62 for c in col)),Roughness=m.mix(e,rough-.08,rough+.10,'FLOAT'),Specular_IOR_Level=.35,Normal=m.bumps((f,.05),(e,.5),(m.noise(260,2,.6),.02))); return m.m
        box=board((.42,.058,.0125),.52,'board'); lid=board((.46,.066,.0145),.50,'lid'); steel=N('steel'); steel.set(Base_Color=(.012,.0125,.014),Metallic=.4,Roughness=.45,Normal=steel.bumps((steel.noise(90,3,.6),.05))); wall=N('wall'); wv=wall.obj(); wall.set(Base_Color=wall.ramp(wall.noise(1.6,5,.6,wv),.3,.7,(.008,.009,.011),(.018,.019,.022)),Roughness=.85,Normal=wall.bumps((wall.noise(3,5,.65,wv),1.6),(wall.noise(40,3,.6,wv),.3)))
        def cube(c,d,mat,bev=.012,rz=0.): bpy.ops.mesh.primitive_cube_add(size=1,location=c); o=bpy.context.object; o.scale=d; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.rotation_euler=(0,0,rz); b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=3; o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); o.data.materials.append(mat); return o
        s.at=[]; k=0
        for row in range(2):
            z0=.10+row*1.50; cube((0,.0,z0-.06),(12.6,3.9,.06),steel.m,.01)
            for c in range(5):
                eu=38+(1-row)*5+c if False else 38+row*5+c; x=(c-2)*2.42+rg.normal(0,.025); y=rg.normal(0,.05); rz=rg.normal(0,.012); cube((x,y,z0+.5*(H-.30)),(W,D,H-.30),box,.014,rz); cube((x,y,z0+H-.16),(W+.035,D+.035,.30),lid,.016,rz)
                m=N('label'); u=m.n('UVMap',uv_map='uv'); t=m.n('TexImage'); t.image=img(ROOT+'out/label%d.png'%eu); m.t.links.new(u.outputs[0],t.inputs[0]); m.set(Base_Color=m.mix(1.,t.outputs[0],(.84,.80,.72),blend='MULTIPLY'),Roughness=.48,Normal=m.bumps((m.noise(3.,3,.6),.35),(m.noise(180,2,.6),.012))); a=(W-.40)/2; h=a*2*560/1040/2; zc=z0+.5*(H-.30)+.0; v=np.array([[-a,0,-h],[a,0,-h],[a,0,h],[-a,0,h]]); ca,sa=math.cos(rz),math.sin(rz); v=np.stack([v[:,0]*ca,v[:,0]*sa,v[:,2]],1)+[x+math.sin(rz)*D/2,y-math.cos(rz)*(D/2+.004),zc]; mesh('label',v,np.array([[0,1,2,3]]),np.array([[0,0],[1,0],[1,1],[0,1]],float),mat=m.m,smooth=False); s.at.append((x,y-D/2,zc))
        cube((0,.0,3.05),(12.6,3.9,.06),steel.m,.01); [cube((x,1.8,2.6),(.10,.10,6.),steel.m,.01) for x in (-6.25,6.25)]; mesh('wall',np.array([[-40,2.6,-2],[40,2.6,-2],[40,2.6,30],[-40,2.6,30]],float),np.array([[0,1,2,3]]),mat=wall.m,smooth=False); mesh('floor',np.array([[-40,-30,-.02],[40,-30,-.02],[40,3,-.02],[-40,3,-.02]],float),np.array([[0,1,2,3]]),mat=wall.m,smooth=False)
        # the pair, wet from the road, on the top shelf
        for sd,(px,py,yaw) in ((1,(-1.55,-1.05,-.10)),(-1,(-.95,.35,.16))):
            st=Set(); p=dict(ST.pose(-60)); p.update(z=0.,x=0.,pitch=0.,roll=0.,give=0.,sink=.8,shin=0.,toe=0.,yaw=0.); s.r.build(st,p,leg_=False,bead=0,clean=3.); c,q=math.cos(yaw),math.sin(yaw)
            for o in st.live: M=Matrix.Translation((px,py,3.085))@Matrix.Rotation(yaw,4,'Z')@Matrix.Diagonal((1,sd,1,1)); o.matrix_world=M@o.matrix_basis
        s.lamps=[]; world((0,0,0),(0,0,0),(0,0,0),0.)
    def frame(s,i):
        for o in s.live: bpy.data.objects.remove(o,do_unlink=True)
        s.live=[]
        if i==0: s.live+=[area((-3.6,-2.7,8.4),(-1.1,-.45,3.5),1.5,1.5,(1.,.88,.74),560,spread=58),area((6.5,-1.2,7.2),(-.4,0,3.5),1.0,3.2,(.55,.74,1.),330,spread=90),area((0,-15,6),(0,0,1.6),9,3,(.60,.76,1.),34),area((-6.4,1.9,5.8),(-1.2,-.2,3.6),.7,1.8,(1.,.60,.30),190,spread=100)]
        else: x,y,z=s.at[i-1]; s.live.append(spot((x+.05,y-2.3,z+3.0),(x,y+.05,z-.06),(1.,.78,.54),1650,40,.8,.13))
        c=camera((2.2,-17.2,3.5),(-.05,0.,2.94),lens=43,f=5.6,focus=(0,-1.7,2.2),blades=9,ratio=1.2); s.live.append(c); return i
class P(E):
    """the flight with nobody in it: the street on its own, so that what was behind the shoe is known"""
    def __init__(s):
        Set.__init__(s); s.o=np.array([1.32,0,3.05]); world((.0008,.0014,.0031),(.0022,.0036,.0070),(0,0,0),1.)
        for k in range(4): nights(k*math.pi/2,seed=30+k,n=30)
        road(1,rings=[(420,-170,.05,.9),(60,-240,.11,.8),(-180,120,.08,.8),(300,220,.13,.7)],tiles=((-3,3),(-3,3))); at=tuple(s.o); spot((-26,20,9),at,(.88,.94,1.),62000,16,.6,.35); spot((25,17,12),at,(1.,.50,.18),50000,16,.6,.35); spot((6,-31,10),(1.32,0,2.7),(.90,.95,1.),21000,11,.7,.30); area((2,1,14),at,3.5,3.5,(.76,.87,1.),260); glow((-13,10,7),at,4,(.82,.91,1.),60); glow((13,9,6),at,4,(1.,.47,.16),50); glow((3,-16,6),at,3.5,(.85,.93,1.),36)
class K(E):
    """the flight as a stencil: where the runner is, and how far"""
    def __init__(s):
        Set.__init__(s); s.r=Runner(); p=dict(ST.pose(214)); p['z']=236.; p['x']=0; p['pitch']=-.50; p['shin']=.62; p['toe']=0.; s.now=s.r.build(s,p,bead=700); s.live=[]; s.o=np.array([1.32,0,3.05]); world((0,0,0),(0,0,0),(0,0,0),0.)
        lib.sc.render.film_transparent=True; c=lib.sc.cycles; c.use_denoising=False; c.use_adaptive_sampling=False; c.max_bounces=0; lib.sc.view_layers[0].material_override=emit('one',(1.,1.,1.),1.)
class X(E):
    """the last picture of the flight again, three, nine and twenty times closer: the lens goes for the knit over the toes"""
    AT=(.628,.371)
    def frame(s,i):
        s.clear(); k=(1,3,9,20)[i]; a=-math.radians(62); d=12.7; p=(s.o[0]+math.cos(a)*d,s.o[1]+math.sin(a)*d,1.9); c=camera(p,(s.o[0],s.o[1],2.44),lens=66*k,f=4.5*k*(1.,1.,1.25,1.6)[i],focus=tuple(s.o) if i==0 else (2.498,-.466,2.943),blades=9,ratio=1.35); c.data.shift_x=(s.AT[0]-.5)*k; c.data.shift_y=-(s.AT[1]-.5)*k*1050/1600; s.add(c); return k
class Run(Set):
    """the flash: he comes at the lens out of the dark, a fifth closer with every one of them, and lands right in front of it"""
    size=(1920,1050); n=16; level=2.7; CAM=(6.15,-.20,.50); VP=(.625,.545); LENS=50; water=A.water; clear=H.clear
    T=[0,60,120,183,225,270,320,370,420,470,520,570,610,640,667]; WAY=dict(x=[0,0,6,40,190,470,900,1400,1930,2440,2890,3270,3500,3620,3700],z=[0,0,0,24,96,170,212,205,166,118,78,58,46,24,0],pitch=[.03,0,-.06,-.62,-1.05,-1.45,-1.62,-1.40,-.95,-.42,-.02,.20,.22,.12,.03],shin=[.02,.20,.42,.68,.95,1.28,1.50,1.42,1.05,.55,.05,-.22,-.22,-.10,.02])
    def __init__(s):
        super().__init__(); s.r=Runner(); FADE[0]=300; MAT['liquid']=liquid(.012,.0); s.k={k:ST.P(s.T,v) for k,v in s.WAY.items()}; s.c,s.N,s.T_,_=SP.outline(np.concatenate([deform(RAWS[k]['v'],give=6,x0=110,w=80,flat=.6) for k in ('lower','rubber')]),9); s.late=7*ST.ss(-25,45,s.c[:,1])+3*ST.ss(170,290,s.c[:,0])
        road(1,tiles=((-8,1),(-2,2)),level=s.level,rings=[(-900,-60,.09,1.),(-1500,90,.07,1.2),(420,90,.12,.6)]); s.sheet=[o for o in bpy.data.objects if o.name.startswith('water') and not o.name.startswith('water2')][0]
        # the moments: every flash finds him 1.22 times closer than the one before
        t=np.linspace(225,667,4000); d=s.CAM[0]*100-270-(s.k['x'](t)-3700); D=np.geomspace(float(d[0]),float(d[-1]),s.n-3); s.t=[float(np.interp(-q,-d,t)) for q in D]+[667+9.,667+22.,667+38.]; s.d=D
        world((.0006,.0010,.0022),(.0016,.0026,.0052),(0,0,0),1.); at=(s.CAM[0]-10,s.CAM[1],s.CAM[2]); quiet(s.CAM,at,s.LENS,(-.3,-.2,.36-.125,1.2)); f1=QUIET[0]; quiet(s.CAM,at,s.LENS,(.555-.125,-.2,.705-.125,.62),soft=.03); f2=QUIET[0]; QUIET[0]=lambda q: (lambda v: v if v>.03 else 0.)(f1(q)*f2(q)); nights(math.pi,seed=41,n=34); QUIET[0]=None
        r=np.random.default_rng(12); n=260; s.P=np.stack([r.uniform(-1500,330,n),r.uniform(-260,420,n),r.uniform(20,560,n)],1); s.Rr=np.clip(r.lognormal(.05,.35,n),.6,2.0)
    def frame(s,i):
        s.clear(); t=s.t[i]; q=t-667.
        if q<=0: g=lambda k: float(s.k[k](t)); p=dict(z=g('z'),x=g('x')-3700.,pitch=g('pitch'),roll=0,give=0. if g('z')>0 else 1.,cop=110,sink=0,shin=g('shin'),toe=0)
        else: p=ST.pose(q)
        now=s.r.build(s,p,bead=420); s.water(max(q,-60.))
        if q>.4: (b,br),(d,r,v)=SP.splash(s.c,s.N,s.T_,q,7,late=s.late); s.add(melt(b,br,.66,smooth=5)) if len(b)>50 else None; [s.add(mesh('drops',vv*.01,ff,mat=MAT['liquid'])) for vv,ff in (SP.drops_mesh(d[k],r[k],v[k],e,g_) for k,e,g_ in ((r>=.30,.06,(16,10)),(r<.30,.10,(6,4)))) if len(vv)]
        x=p['x']*.01+1.35; z=p['z']*.01+.6; at=(x,0.,z); L=s.add
        L(spot((x+4.2,-9.5,z+6.2),(x+.1,0,z+.1),(1.,.975,.94),15500,17,.8,.55)); L(spot((x-11,-8.5,z+4.5),at,(.80,.90,1.),30000,22,.7,.35)); L(spot((x-10,9.5,z+4.0),at,(1.,.56,.24),30000,22,.7,.35)); L(spot((x+.6,.8,z+10),at,(.80,.90,1.),4200,22,.8,.9)); L(spot((x+10,3.4,1.1),(x+.7,0,z-.15),(.86,.93,1.),9500,13,.8,.5))
        P=s.P+[0,0,0]; dd=np.abs(P[:,0]*.01-x)+.0; ok=dd<5.5; vv,ff=SP.drops_mesh(P[ok],s.Rr[ok],np.tile(np.array([.5,0,-7.5]),(int(ok.sum()),1)),.05,(16,10)); s.add(mesh('rain',vv*.01,ff,mat=MAT['liquid']))
        c=camera(s.CAM,(s.CAM[0]-10,s.CAM[1],s.CAM[2]),lens=s.LENS,f=6.3,focus=(x+.9,0,z),blades=9,ratio=1.3); c.data.shift_x=-(s.VP[0]-.5); c.data.shift_y=(s.VP[1]-.5)*1050/1920; s.add(c); return t
class CF(C):
    """the foam again, closer and closer: at rest, on the plain wall under the ribs (1 to 3), and pressed flat, into the slit where the plate is (4 to 6)"""
    AT=((.560,.800),(.615,.6355)); KS=(3,9,27)
    def frame(s,i):
        press=i>3; s.clear(); g=float(s.g[35 if press else 0]); p=dict(ST.pose(60)); p.update(give=g,sink=1.5+4.2*(g/11.5)**.6,cop=88.,shin=.06+.10*g/11.5,z=0,roll=0,pitch=0,toe=0,x=0); s.r.build(s,p,bead=650); k=s.KS[(i-1)%3]; a=s.AT[1 if press else 0]
        c=camera((.55,-6.1,.62),(.47,-.2,.45-.02*g/11.5),lens=94*k,f=7.1*k*((1.,.8,.5) if press else (1.,1.4,1.9))[(i-1)%3],focus=(.70,-.47,.2) if not press else (.70,-.50,.4),blades=9,ratio=1.35); c.data.shift_x=(a[0]-.5)*k; c.data.shift_y=-(a[1]-.5)*k*1050/1920; s.add(c); return k
class Q(Set):
    """inside the foam: a cut through cells a tenth of a millimetre wide. 0 the glow of the rubber comes up through them, 1 the street lamp from the side"""
    size=(1920,1050); n=2; clear=H.clear; FIELD='cells.npz'; K=1.
    def __init__(s):
        super().__init__(); F=np.load(ROOT+'out/'+s.FIELD); h=F['h'].astype(np.float32); dx=float(F['dx']); H,W=h.shape; X,Y=np.meshgrid((np.arange(W)-W/2+.5)*dx,(np.arange(H)-H/2+.5)*dx); v=np.stack([X,-Y,h],-1).reshape(-1,3); a=np.arange((H-1)*W).reshape(H-1,W)[:,:-1].ravel(); m=N('cell'); fi=m.noise(9,3,.6); m.set(Base_Color=(.86,.83,.78),Roughness=m.mix(fi,.30,.44,'FLOAT'),Subsurface_Weight=1.,Subsurface_Scale=.15,IOR=1.45,Specular_IOR_Level=.5,Coat_Weight=.25,Coat_Roughness=.08,Normal=m.bumps((fi,.12))); m.b.inputs['Subsurface Radius'].default_value=(1.,.80,.62)
        # closed below, so that light has to go through it
        rim=np.r_[np.arange(W),np.arange(1,H)*W+W-1,(H-1)*W+np.arange(W-2,-1,-1),np.arange(H-2,0,-1)*W]; b=v[rim].copy(); b[:,2]=-float(F['deep']); n0=len(v); V=np.concatenate([v,b]); k=len(rim); q=np.arange(k); side=np.stack([rim[q],rim[(q+1)%k],n0+(q+1)%k,n0+q],1); c_=np.arange(W-1); e_=n0+W+H-2; under=np.stack([n0+c_,n0+c_+1,e_+W-2-c_,e_+W-1-c_],1); mesh('cells',V,np.concatenate([np.stack([a,a+W,a+W+1,a+1],1),side,under]),mat=m.m); z=-float(F['deep']); world((.004,.005,.007),(.004,.005,.007),(0,0,0),1.); s.deep=z
    def frame(s,i):
        s.clear(); z=s.deep
        if i==0: s.add(area((2.1,0,z-.9),(2.1,0,0),6.0,4.6,(1.,.17,.022),720)); s.add(area((9,3.,3.),(0,0,0),2,2,(1.,.36,.10),14))
        else: s.add(area((41.,21.,15.0),(1.,0,0),8.5,8.5,(.95,.97,1.),27500)); s.add(area((12.,-42,20.),(2,0,0),18,8.4,(1.,.74,.50),4600)) # far enough for the light to be the same over three times the width
        s.add(camera((0,-1.7,16.),(0,0,-.15),lens=57*s.K,f=6.5*s.K,focus=(0,0,-.12),blades=9,ratio=1.2)); return i
class QW(Q):
    """the same cut three times wider, for the way back out"""
    FIELD='cells2.npz'; K=1/3.
class S(Set):
    """the last picture: an empty wet street, one window with a light in it. 0 the whole street, 1 closer. what is in the window is the shop itself"""
    size=(1920,1050); n=2; clear=H.clear; W_=(36.6,20.0); AT=(.700,.420); Z0=9.5
    def __init__(s):
        super().__init__(); w,h=s.W_; z0=s.Z0
        g=N('window',False); u=g.n('UVMap',uv_map='uv'); t=g.n('TexImage'); t.image=bpy.data.images.load(ROOT+'out/window.exr'); e=g.n('Emission'); g.t.links.new(u.outputs[0],t.inputs[0]); g.t.links.new(t.outputs[0],e.inputs[0]); e.inputs[1].default_value=1.; g.t.links.new(e.outputs[0],g.out.inputs[0]); quad=lambda a,b,c,d,mat,name,uv=None: mesh(name,np.array([a,b,c,d],float),np.array([[0,1,2,3]]),uv,mat=mat,smooth=False); quad((-w/2,1.2,z0),(w/2,1.2,z0),(w/2,1.2,z0+h),(-w/2,1.2,z0+h),g.m,'shop',np.array([[0,0],[1,0],[1,1],[0,1]],float))
        wall=N('stone'); v=wall.obj(); n1=wall.noise(.35,6,.62,v); n2=wall.noise(6,4,.6,v); rnd=wall.n('ObjectInfo').outputs['Random']; wall.set(Base_Color=wall.mix(1.,wall.ramp(n1,.3,.72,(.034,.035,.038),(.070,.069,.068)),wall.ramp(rnd,0.,1.,(.62,.62,.64),(1.15,1.13,1.10)),blend='MULTIPLY'),Roughness=wall.mix(n1,.42,.75,'FLOAT'),Normal=wall.bumps((n1,14.),(n2,2.6),(wall.noise(40,3,.6,v),.5))); steel=N('frame'); steel.set(Base_Color=(.010,.0105,.012),Metallic=.7,Roughness=.38)
        def box(c,d,mat,bev=.12): bpy.ops.mesh.primitive_cube_add(size=1,location=c); o=bpy.context.object; o.scale=d; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=2; o.data.materials.append(mat); return o
        # the front of the house in big blocks, with a hole for the window
        r=np.random.default_rng(5); top=z0+h+3.2; xs=[-w/2-1.2,w/2+1.2]
        for row in range(9):
            z=row*7.2; 
            for c in range(-12,13):
                x=c*17.5+(8.75 if row%2 else 0); a,b=x-8.7,x+8.7
                if z<top and z+7.2>z0-1.5:
                    if a<xs[1] and b>xs[0]:
                        if a<xs[0]<b: b=xs[0]
                        elif a<xs[1]<b: a=xs[1]
                        else: continue
                if b-a<.6: continue
                box(((a+b)/2,3.+r.normal(0,.05),z+3.6),(b-a-.10,3.6,7.08),wall.m,.16)
        box((0,2.6,top+4),(w+2.4,3.4,2*(top+4-z0-h-1.0)-2*(top+4-z0-h)+6.4),wall.m,.1); box((0,2.6,(z0-1.2)/2),(w+2.4,3.2,z0-1.2),wall.m,.1)
        for a,b in (((-w/2-.6,1.1,z0+h/2),(1.2,1.6,h+2.4)),((w/2+.6,1.1,z0+h/2),(1.2,1.6,h+2.4)),((0,1.1,z0+h+.6),(w,1.6,1.2)),((0,1.1,z0-.6),(w,1.9,1.2))): box(a,b,steel.m,.08)
        # pavement, kerb, road
        slab=N('slab'); q=slab.obj(); a1=slab.noise(1.1,5,.6,q); slab.set(Base_Color=slab.ramp(a1,.3,.7,(.030,.030,.032),(.060,.059,.058)),Roughness=slab.mix(slab.step(slab.noise(.11,3,.5,q),.40,.60),.05,.34,'FLOAT'),Normal=slab.bumps((a1,.9),(slab.noise(18,3,.6,q),.35)))
        for j in range(3):
            for i in range(-11,12): box((i*10.2+(5.1 if j%2 else 0),-4.6-j*6.6,-.4+r.normal(0,.012)),(10.12,6.52,1.6),slab.m,.10)
        for i in range(-8,9): box((i*14.6,-22.5,-.45),(14.5,2.6,1.5),slab.m,.35)
        D=np.load(ROOT+'out/road.npz'); 
        road(1,rings=[(120,-60,.05,.9),(-260,40,.10,1.),(330,-160,.12,.8),(20,170,.07,.7)],tiles=((-5,5),(-1,3)))
        for o in list(bpy.data.objects):
            if o.name.startswith(('road','street','water')): o.location=o.location+Vector((0,-78.,-1.25))
        world((.0008,.0013,.0026),(.0016,.0026,.0050),(0,0,0),1.)
        spot((-3,-17,s.Z0+h+25),(0,-2.,s.Z0+3),(1.,.56,.24),330000,74,1.,1.2); spot((88,-24,60),(84,-2,6),(1.,.52,.20),260000,70,1.,1.6)
        area((0,-60,95),(0,0,10),60,40,(.40,.58,1.),30000); l=area((0,.4,s.Z0+h*.62),(0,-60,-6),w*.9,h*.6,(1.,.86,.70),42000); l.visible_camera=False; l.visible_glossy=False
    def frame(s,i):
        s.clear(); k=(1.,2.35)[i]; w,h=s.W_; d=165.; f=36*d/(w/.262); cx,cz=0.,s.Z0+h/2; a=s.AT; c=camera((0,1.2-d,cz),(0,1.2,cz),lens=f*k,f=None); c.data.shift_x=-(a[0]-.5) if k==1 else 0.; c.data.shift_y=(a[1]-.5)*1050/1920 if k==1 else 0.; s.add(c); return i
SHOTS={'R':Run,'CF':CF,'Q':Q,'QW':QW,'S':S,'X':X,'P':P,'K':K,'Z':Z,'A':A,'B':B,'C':C,'D':D,'E':E,'F':F,'G':G,'H':H}
def run(shot,frames,out,scale=1.,spp=64,until=None):
    todo=[i for i in frames if not os.path.exists('%s/%s_%03d.exr'%(out,shot,i))]
    if not todo: return
    S=SHOTS[shot]; init(spp,*S.size,scale); q=S(); r=lib.sc.render; lib.sc.view_layers[0].use_pass_z=True
    try: r.image_settings.media_type='MULTI_LAYER_IMAGE'
    except Exception as e: print(e)
    r.image_settings.file_format='OPEN_EXR_MULTILAYER'; r.image_settings.color_depth='16'; r.image_settings.exr_codec='DWAA'; os.makedirs(out,exist_ok=True); log('set ready')
    for i in todo:
        if until and time.time()>until: return
        q.frame(i); t=out+'/tmp_%s_%d_%d'%(shot,i,os.getpid()); render(t+'.exr'); os.replace(t+'.exr','%s/%s_%03d.exr'%(out,shot,i))
if __name__=='__main__':
    a=sys.argv; f=[]
    for x in a[2].split(','): f+=list(range(*[int(k) for k in x.split(':')])) if ':' in x else [int(x)]
    run(a[1],f,a[3],float(a[4]),int(a[5]))
