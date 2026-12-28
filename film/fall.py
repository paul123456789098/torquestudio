# shot 3: six hundred and forty trays stand on edge; as they go over they write their own number
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); sys.path.insert(0,os.path.join(H,'..','geo'))
import bpy,numpy as np,math
from look import *; import look
import exit as X
N=640; HT,TT=256.,27.          # a tray on its long edge: height, thickness
COLS,ROWS,GX,GZ=64,10,112.,345.
def number():
    """which of the 64 x 10 trays carry the colour: 640 in ten rows"""
    import json; return np.array(json.load(open(os.path.join(H,'n640.json'))))
def layout(seed=2):
    R=np.random.default_rng(seed); out=[]; pic=number()
    for r in range(ROWS):
        x=(np.arange(COLS)-(COLS-1)/2)*GX+R.normal(size=COLS)*1.6-90.; z=(r-(ROWS-1)/2)*GZ+R.normal(size=COLS)*3.; out.append(dict(p=np.stack([x,z],1),h=np.full(COLS,math.pi/2)+R.normal(size=COLS)*.010,gap=GX,lag=abs(r-4.6)*1.25+R.random()*1.6,on=pic[r]))
    return out
def angles(c,gap,P):
    """lean of every tray of one row, 0 upright; the front has reached P trays"""
    a=np.zeros(c); s,t,h=gap,TT,HT; pc=math.asin(min(.95,(s-t)/h)); k=int(math.floor(P)); 
    if P<=0: return a
    if k<c-1: a[k]=pc*(P-k)**1.25; j=k-1
    else:       # the last one goes all the way down
        over=min(1.,(P-(c-1))/9.); last=min(math.pi/2,over**1.6*math.pi/2); a[c-1]=last; j=c-2
    while j>=0: q=a[j+1]; a[j]=max(a[j],q+math.asin(max(-.9,min(.95,(s*math.cos(q)-t)/h)))); j-=1
    return a
def state(u,L):
    """matrices (R rows, t) of all trays for the progress u 0..1"""
    Rm=[];T=[]
    for r in L:
        c=len(r['p']); an=angles(c,r['gap'],u*(c+18.)-r['lag']-.6)
        for i in range(c):
            f=an[i]; ch,sh=math.cos(r['h'][i]),math.sin(r['h'][i]); Ry=np.array([[ch,0,sh],[0,1,0],[-sh,0,ch]])
            # tray space: x width, y thickness (0 bottom .. TT rim), z depth. upright: depth goes up, bottom looks ahead (+z)
            A=np.array([[1,0,0],[0,0,1.],[0,-1.,0]]); cf,sf=math.cos(f),math.sin(f); F=np.array([[1,0,0],[0,cf,-sf],[0,sf,cf]]); M=Ry@F@A      # leaning ahead about the lower front edge
            piv=np.array([0,0.,-128.]); t=np.array([r['p'][i][0],.4,r['p'][i][1]])-M@piv; Rm.append(M);T.append(t)
    return np.array(Rm),np.array(T)
@once
def plastic(on=1):
    g=G('orange' if on else 'grey'); p=g.map(g.co(),(MM,MM,MM)); rnd=g.n('ObjectInfo').outputs['Random']; cb=g.n('CombineXYZ'); g.put(cb.inputs[0],g.mul(rnd,7.7)); g.put(cb.inputs[1],g.mul(rnd,3.3)); g.put(cb.inputs[2],g.mul(rnd,5.9)); q=g.n('VectorMath',operation='ADD'); g.put(q.inputs[0],g.map(p,(1/300,)*3)); g.put(q.inputs[1],cb.outputs[0]); v=q.outputs[0]
    sc=g.img('scratch.jpg',v,box=.25); s2=g.img('travel.jpg',g.map(v,(.8,.6,.8)),box=.25); sm=g.img('smudge.jpg',v,box=.25); n=g.noise(v,3.,5.); w=g.op('MAXIMUM',g.mul(sc,.75),g.mul(s2,.55)); 
    c=g.mix(rnd,(.80,.150,.012),(.70,.115,.010)) if on else g.mix(rnd,(.36,.37,.38),(.27,.28,.29)); c=g.mix(g.ramp(n,.42,.75,0.,.40),c,(.30,.060,.012) if on else (.13,.13,.125)); c=g.mix(g.mul(sm,.22),c,(.30,.09,.03) if on else (.16,.155,.15)); c=g.mix(w,c,(.95,.52,.30) if on else (.62,.62,.61)); return g.out(g.pbr(c,g.add(g.mad(n,.16,.32),g.mul(w,.14)),0.,g.bump(g.mul(w,-1.),.002,.5),Specular_IOR_Level=.5,Subsurface_Weight=.10,Subsurface_Radius=(.09,.03,.012) if on else (.04,.04,.04),Subsurface_Scale=.8))
@once
def concrete():
    g=G('concrete'); p=g.map(g.co(),(MM/1000,)*3); sx=g.n('SeparateXYZ'); g.put(sx.inputs[0],p); x,y=sx.outputs[0],sx.outputs[1]
    def joint(a,o,per=3.1,w=.0055): f=g.op('FRACT',g.add(g.mul(a,1/per),o)); d=g.op('ABSOLUTE',g.op('SUBTRACT',f,.5)); return g.ramp(d,.5-w,.5-w*.35),d
    j1,d1=joint(x,.30); j2,d2=joint(y,.62); j=g.op('MAXIMUM',j1,j2); n1=g.noise(p,.55,6.,.62,.4); n2=g.noise(p,3.1,6.,.65); n3=g.noise(p,42.,4.,.6); sc=g.img('travel.jpg',g.map(p,(1/5.2,1/7.5,1),(.2,.1,0),(0,0,.5))); s2=g.img('scratch.jpg',g.map(p,(1/3.7,1/3.7,1))); s3=g.img('travel.jpg',g.map(p,(1/9.,1/11.,1),(.6,.3,0),(0,0,-1.1))); sm=g.img('smudge.jpg',g.map(p,(1/9.5,1/9.5,1),(.4,.2,0))); du=g.img('dust.jpg',g.map(p,(1/2.4,1/2.4,1)))
    c=g.mix(g.ramp(n1,.34,.68),(.205,.200,.190),(.315,.308,.292)); c=g.mix(g.ramp(n2,.45,.80,0.,.34),c,(.13,.126,.12)); c=g.mix(g.mad(n3,.30,-.05),c,(.42,.41,.39)); c=g.mix(g.mul(sm,.35),c,(.12,.115,.11)); c=g.mix(g.mul(sc,.55),c,(.055,.055,.055)); c=g.mix(g.mul(s3,.4),c,(.07,.07,.07)); c=g.mix(g.mul(s2,.45),c,(.50,.49,.47)); c=g.mix(g.mul(du,.5),c,(.55,.53,.50)); c=g.mix(j,c,(.035,.034,.033))
    ro=g.add(g.mad(n2,.22,.30),g.mad(n1,.18,g.mul(sm,-.12))); h=g.add(g.mad(j,-3.,g.mul(n3,.35)),g.mul(n2,.5)); return g.out(g.pbr(c,ro,0.,g.bump(h,.02,.35),Specular_IOR_Level=.42))
def one_tray(on):
    """the tray of the first shot as a single light mesh"""
    r=X.tray(plastic(on),'dom'); obs=[o for o in bpy.data.objects if o.parent==r]; V=[];F=[];b=0
    for o in obs:
        v=np.empty(len(o.data.vertices)*3,'f4'); o.data.vertices.foreach_get('co',v); v=v.reshape(-1,3)/S; v=np.stack([v[:,0],v[:,2],-v[:,1]],1); o.data.calc_loop_triangles(); t=np.empty(len(o.data.loop_triangles)*3,'i4'); o.data.loop_triangles.foreach_get('vertices',t); V.append(v);F.append(t.reshape(-1,3)+b);b+=len(v)
    for o in obs+[r]: bpy.data.objects.remove(o)
    V=np.vstack(V)-[0,0,0]; V[:,1]*=1.; me=raw('dom',V,np.vstack(F),plastic(on)); me.data.set_sharp_from_angle(angle=math.radians(35)); m=me.data; bpy.data.objects.remove(me); return m
class Shot:
    def __init__(self,sh,gpu):
        self.sh=sh; bpy.ops.wm.read_factory_settings(use_empty=True); look._c.clear(); m=[one_tray(0),one_tray(1)]; self.L=layout(); self.ob=[]; on=np.concatenate([r['on'] for r in self.L])
        for i in range(N): o=bpy.data.objects.new(f'd{i}',m[int(on[i])]); bpy.context.scene.collection.objects.link(o); self.ob.append(o)
        W=60000.; me=raw('floor',np.array([[-W,0,-W],[W,0,-W],[W,0,W],[-W,0,W]]),np.array([[0,2,1],[0,3,2]]),concrete(),smooth=False)
        w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.52,.68,1.,1); w.node_tree.nodes['Background'].inputs[1].default_value=.085
        l=bpy.data.lights.new('sun','SUN'); l.energy=3.4; l.angle=math.radians(.55); l.color=(1.,.86,.66); o=bpy.data.objects.new('sun',l); bpy.context.scene.collection.objects.link(o); d=Vector(B(np.array([.80,-.44,.42]))); o.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); self.windows(np.array([.80,-.44,.42]))
        c=sh.get('cam') or {}; self.cam=camera(**{**dict(at=(-700.,6900.,8900.),look=(0.,0.,60.),lens=50.),**c}); self.sc=cycles(sh['spp'],sh['w'],sh['h'],gpu,bounces=5)
    def windows(self,d):
        """a wall with tall windows far to the left, for the sun to come through: only its shadow is seen"""
        d=d/np.linalg.norm(d); wall=G('wall'); wall=wall.out(wall.pbr((.02,.02,.02),1.)); up=np.array([0,1.,0]); s=np.cross(up,d); s/=np.linalg.norm(s); c0=np.array([0,0,0.])-d*21000.; 
        def bar(u0,u1,y0,y1,k): 
            P=[c0+s*u0+up*(y0-c0[1]),c0+s*u1+up*(y0-c0[1]),c0+s*u1+up*(y1-c0[1]),c0+s*u0+up*(y1-c0[1])]; o=raw(f'wb{k}',np.array(P),np.array([[0,1,2],[0,2,3]]),wall,smooth=False); o.visible_camera=False; o.visible_glossy=False; o.visible_diffuse=False
        yb=c0[1]; k=0
        for i in range(-3,5): bar(i*7400.-520-2750,i*7400.+520-2750,yb-9000,yb+9000,k); k+=1         # piers between the windows
        for y in(-3300.,2500.): bar(-14000,16000,yb+y-65,yb+y+65,k); k+=1
        for i in range(-3,5): bar(i*7400.+950-50,i*7400.+950+50,yb-9000,yb+9000,k); k+=1
        bar(-14000,16000,yb+4300,yb+12000,k)
    def set(self,u):
        Rm,T=state(u,self.L); C=np.array([[1,0,0],[0,0,-1],[0,1,0.]])
        for o,M,t in zip(self.ob,Rm,T): m=Matrix((C@M@C.T).tolist()).to_4x4(); m.translation=Vector(B(t)*S); o.matrix_world=m
    def frame(self,f,path): self.set(self.sh['u'][int(f)] if 'u' in self.sh else f); exr(self.sc,path); bpy.ops.render.render(write_still=True)
