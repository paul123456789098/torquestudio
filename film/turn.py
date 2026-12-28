# the product table: a steel plate that turns under the hand, the terminal at night behind it
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); sys.path.insert(0,os.path.join(H,'..','geo'))
import bpy,numpy as np,math
from look import *; import look, exit as X
from geo import bevel_prof
CAM=dict(at=(-70.,186.,905.),look=(13.,25.,40.),lens=96.,f=4.,focus=(0,36,122))
def disc(r=112.,h=7.):
    pr=bevel_prof([(1e-3,0.),(r,0.),(r,-h),(1e-3,-h)],1.1,5); m=len(pr); n=240; a=np.linspace(0,2*np.pi,n,endpoint=False); V=np.array([[q*math.cos(t),y,-q*math.sin(t)] for t in a for q,y in pr]); L=np.r_[0,np.cumsum(np.hypot(*np.diff(pr,axis=0).T))]; F=[];UV=[]
    for i in range(n):
        for j in range(m-1): i2=(i+1)%n; F.append([i*m+j,i*m+j+1,i2*m+j+1,i2*m+j])
    UV=np.array([[t*60.,l] for t in a for l in L]); F=np.array(F); A,B_,C=V[F[:,0]],V[F[:,1]],V[F[:,2]]
    if (np.cross(B_-A,C-A)*(A+B_+C-[0,-h*1.5,0])).sum()<0: F=F[:,::-1]
    return V,F,UV
ZT=64.
class Shot:
    def __init__(self,sh,gpu):
        self.sh=sh; X.NAMES=False; X.build([]); X.NAMES=True; q=np.load(os.path.join(H,'q_exit.npy')); X.curtain_mesh(q[0],strip_rubber()); nm=sh['id']; i=X.ORDER.index(nm); V,F,UV=disc(); g=G('plate'); u=g.uv(); b=g.img('brushed.jpg',g.map(u,(1/240,1/34,1))); p=g.map(g.co(),(MM,MM,MM)); sc=g.img('scratch.jpg',g.map(p,(1/150,1/150,1/150))); sm=g.img('smudge.jpg',g.map(p,(1/170,1/170,1/170),(.3,.1,0))); ro=g.add(g.mad(g.op('SUBTRACT',b,.5),.30,.20),g.mad(sm,.14,g.mul(sc,.2))); c=g.mix(g.mul(sc,.35),(.42,.415,.405),(.70,.69,.67)); t=g.n('Tangent',direction_type='UV_MAP',uv_map='mm'); q=g.pbr(c,ro,1.,g.bump(g.mad(b,1.,g.mul(sc,-1.)),.0006,.5),Anisotropic=.7); g.t.links.new(t.outputs[0],q.node.inputs['Tangent']); pm=g.out(q)
        self.tb=bpy.data.objects.new('table',None); bpy.context.scene.collection.objects.link(self.tb); o=raw('plate',V,F,pm,UV)
        try: o.data.set_sharp_from_angle(angle=math.radians(50))
        except Exception: pass
        o.parent=self.tb; P=np.load(os.path.join(H,'pose.npz')); fr=frame(nm,frame_mats(.75,i*1.7+.4)); put(fr,P[nm+'_R'],P[nm+'_t']-[0,2.4,0]+[0,.02,-6.]); m=fr.matrix_world.copy(); fr.parent=self.tb; fr.matrix_parent_inverse=Matrix.Identity(4); fr.matrix_world=m; self.tb.location=Vector(B(np.array([0,7.1,ZT]))*S)
        bl=quad('w-shade',(-130,120,-226),(232,420),paint((.004,.004,.0045),.7),look=(-130,120,900)); slab('w-fr',(1100.,5.,520.),(0,-2.2,470.),strip_rubber(),2.); self.cam=camera(**CAM); self.sc=cycles(sh['spp'],sh['w'],sh['h'],gpu)
    def set(self,f): a=self.sh['a'][int(f)] if 'a' in self.sh else f; self.tb.rotation_euler=(0,0,math.radians(a))
    def frame(self,f,path): self.set(f); exr(self.sc,path); bpy.ops.render.render(write_still=True)
