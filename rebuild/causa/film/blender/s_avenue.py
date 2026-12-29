# shot 2. Behind the wheel, through the avenue, up to the screen
exec(compile(open(os.path.expanduser('~/claude-blend/assets/re_causa/film/lib.py')).read(),'lib','exec')) if 'Mt' not in globals() else None
exec(compile(open(AS+'world.py').read().replace('from lib import *',''),'world','exec')); exec(compile(open(AS+'splash.py').read(),'splash','exec')); exec(compile(open(AS+'journey.py').read(),'journey','exec'))
W,H,SPP,GPU,FR=CFG.get('w',2112),CFG.get('h',1152),CFG.get('spp',72),CFG.get('gpu',True),CFG.get('frames',list(range(38)))
sc=reset(GPU,SPP,CFG.get('thr',.025)); sc.cycles.transparent_max_bounces=20; sky(SUN['el'],SUN['az'])
def way(s): # the wheel: straight on, then round the slab on its right
    if s<66: return 29.5+s,24.,0.
    q=s-66; t=min(q/30.,1.); a=-.55*math.sin(t*math.pi); return 95.5+q*.965,24.-9.4*float(ss(0,1,t)),a
def rut(X,Y,Z):
    s=np.linspace(-2,110,900); P=np.array([way(max(v,0)) if v>0 else (29.5+v,24.,0.) for v in s]); yc=np.interp(X,P[:,0],P[:,1]); e=np.abs(Y-yc)-.46; m=(e<.7)&(X>26); Z[m]+=-.11*ss(.05,-.04,e[m])+.055*np.exp(-((e[m]-.12)/.10)**2)*(1+.6*noise(X[m]*3,Y[m]*3,5)); return Z
c_=CFG.get('coarse'); corridor(26.,122.,17.,31.,.07 if c_ else .026,extra=rut,mid=((-40,90),(-30,120))); water(); surf(); dunes(); headland(-1); headland(1,1500.,9); far_figures(); log('place')
ink=concrete('ink','#2a2825','#57534c','#141312',5.,k=.5,wear=.35,pores=.5,rough=.7); avenue(ink); sign(ink); wall_auto(ink); SL=slabs(ink); [lean(p,i,0.) for i,p in enumerate(SL)]; [setattr(o,'hide_render',True) for o,_ in SL[1][1:]] # from here its number would stand behind the words on the first one
V,F=load('disc',2.); disc=obj('disc',mesh('disc',V,F),concrete('blue','#8fb4e4','#c8daf0','#5a80b6',3.,k=1.,wear=.95,board=.24,cloud=.40)); disc.pass_index=11
S=Splash((0,0,0.),v=3.2,seed=6); M1,M2=m_sheet(),m_drop(); wake=[]
_l=Splash.launch
def soft(s,sd,q,t): p,v=_l(s,sd,q,t*0+.02); return p+np.array([[0,0,0]])+np.stack([s.v*(t-.02),0*t,0*t],-1),v*np.array([[.42,.36,.40]])
S.launch=soft.__get__(S); DN=.42;  X,r_,air=S.drops(.40,int(260000*DN*CFG.get('dens',1.))); wake.append(cloud('drops',X-np.array([[S.v*.40,0,0]]),r_,M2,{'air':air})); X,r_,air=S.mist(.40,int(240000*DN*CFG.get('dens',1.))); wake.append(cloud('mist',X-np.array([[S.v*.40,0,0]]),r_,M2,{'air':air}))
for i,(X,hole,g) in enumerate(S.sheets(.40)): wake.append(obj('wk%d'%i,mesh('wk%d'%i,X-np.array([[S.v*.40,0,0]]),grid=g,attrs={'hole':hole}),M1))
for o in wake: o.pass_index=11
cam=camera((30,24,.62),lens=36*.97/(2*.60),focus=10,fstop=2.8,horizon=.655,W=W,H=H,yaw=90); log('scene')
def cr(P,k):
    P=np.array(P,float); x=P[:,0]; m=np.gradient(P[:,1:],x,axis=0); i=int(np.clip(np.searchsorted(x,k)-1,0,len(x)-2)); h=x[i+1]-x[i]; t=(k-x[i])/h; t2,t3=t*t,t*t*t; return (2*t3-3*t2+1)*P[i,1:]+(t3-2*t2+t)*h*m[i]+(-2*t3+3*t2)*P[i+1,1:]+(t3-t2)*h*m[i+1]
# frame, wheel way, camera x y z, look x y z
KEY=[(0,2.55,29.5,24.,.62,60,24.,.62),(3,6.4,29.6,24.,.63,60,24.,.70),(7,16.,33.2,24.3,.72,66,24.,.95),(12,30.,41.5,24.9,.90,76,24.,1.2),(18,48.,54.,23.6,1.10,90,24.,1.5),(24,66.,69.,24.6,1.35,104,24.,1.8),(30,83.,84.5,23.9,1.65,113,24.,1.9),(35,95.,97.2,24.0,1.88,113,24.,1.9),(37,99.,100.0,24.0,1.9,113,24.,1.9)]
def pose(k):
    v=cr(KEY,k); s=v[0]; x,y,a=way(s); B=Matrix.Translation((x,y,2.6-.10))@Matrix.Rotation(a,4,'Z'); disc.matrix_world=B@Matrix.Rotation(-.10*math.sin(-a*2.),4,'X')@Matrix.Rotation(s/2.6+.6,4,'Y')
    for o in wake: o.matrix_world=Matrix.Translation((x,y,0))@Matrix.Rotation(a,4,'Z'); 
    lo=Vector(v[1:4]); lk=Vector(v[4:7]); d=lk-lo; cam.location=lo; cam.rotation_euler=(math.pi/2+math.atan2(d.z,math.hypot(d.x,d.y))*float(ss(37,30,k)),0,-math.atan2(d.x,d.y)); cam.data.dof.focus_distance=max(.55,(Vector((x,y,2.))-lo).length-2.4) if k<26 else float(np.interp(k,[26,34],[(Vector((x,y,2.))-lo).length,(SX0-lo.x)])); cam.data.dof.aperture_fstop=float(np.interp(k,[0,6,30,37],[4.,2.8,2.8,4.5])); return dict(way=s,ui=mat4(SL[0][1][0]))
film(CFG.get('name','avenue'),FR,pose,W,H,CFG.get('budget',520.))
