# reel E: six runners on the wet track, the camera runs with them
from night import *
HERE=os.path.dirname(os.path.abspath(__file__))
P=args(dict(W=2048,H=1120,spp=40,pct=100,out='/home/claude/work/film/out/e',f='0:1:1',exr=True,thr=.03))
s=reset(); K=kit.build(s); B=Bowl(s,K,south=False); ground(s,K); masts(s,K,(0,1,2,3),(.03,.02,1.5,.55)); night(s,k=.8)
for o in s.objects:
    if o.name.startswith('track'): o.data.materials[0]=track_near()
R=.24
def ballmesh(k):
    nu,nv=128,64; V=[];UV=[];F=[]
    for j in range(nv+1):
        th=math.pi*j/nv
        for i in range(nu+1): ph=2*math.pi*i/nu; V.append((R*math.sin(th)*math.cos(ph),-R*math.cos(th),R*math.sin(th)*math.sin(ph))); UV.append((i/nu*1.0,1-(k+(j/nv)*.98+.01)/6))
    for j in range(nv):
        for i in range(nu): a=j*(nu+1)+i; F.append((a,a+1,a+nu+2,a+nu+1))
    m=M('race%d'%k); x=m.t.nodes.new('ShaderNodeTexImage'); x.image=bpy.data.images.load(os.path.join(HERE,'race_c.webp'),check_existing=True); x.interpolation='Cubic'; m.put(x.inputs[0],m.co('UV')); o=m.co(); d=m.noise(o,7,7,.7); sc=m.rng(m.voro(m.scl(o,(1,1,1)),26,'DISTANCE_TO_EDGE'),0,.010,1,0); c=m.mix(m.mul(sc,.35),x.outputs[0],(.12,.11,.10)); c=m.mix(m.rng(d,.58,.80,0,.55),c,(.10,.035,.022)); m.pbr(Base_Color=c,Roughness=m.rng(d,.35,.7,.10,.34),Coat_Weight=.8,Coat_Roughness=.03,Specular_IOR_Level=.5,Normal=m.bump(m.sub(m.mul(d,.6),sc),.0006,.5)); return mesh_obj('runner%d'%k,V,F,m.m,True,uv=UV)
RUN=[ballmesh(k) for k in range(6)]; V_=.075; X0=20.
r=np.random.default_rng(8); A_=r.uniform(.45,1.0,(6,3)); W_=np.array([.045,.083,.131]); PH=r.uniform(0,6.28,(6,3)); BASE=np.array([.9,-.8,.45,-.35,1.15,-1.5])
def rx(k,f): return X0+V_*f+BASE[k]+(A_[k]*np.sin(W_*f+PH[k])*np.array([.62,.16,.05])).sum()
def place(f):
    for q in(f,f+1):
        for k,o in enumerate(RUN): x=rx(k,q); o.location=(x,36.5+1.22*(k+.5),R+.004); o.rotation_euler=(0,x/R+k,0); [o.keyframe_insert(z,frame=q) for z in('location','rotation_euler')]
def keys(f):
    c=X0+V_*f; r=lambda q:q*1.
    return [(0,(c+8.6,40.30,.34),(c-6,41.6,1.75),34,8.2,2.2),(36,(c+5.4,40.20,.30),(c-8,41.3,1.55),32,5.0,2.0),(72,(c+1.55,40.16,.27),(c-10,41.0,1.30),30,2.9,2.0)]
cam=camera((0,0,10),(0,50,10),30,36,20,2.8); setup(P['W'],P['H'],P['spp'],P['out'],P['pct'],P['exr'],bounces=6,mblur=None,thr=P['thr'],clamp=6); mist(.3,183)
reel(s,P,cam,lambda f:aim(cam,path(keys(f),f),shake=hand(f,.35,7)),place)
