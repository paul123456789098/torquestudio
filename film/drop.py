# shot 2: all metal objects rain onto the belt and come to lie as the sentence; then the lens goes in, through the glass
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
import bpy,numpy as np,math
from look import *; import look
from mathutils import Quaternion
HER=(1750.,900.,12.)
NR=96       # frames of rain; the picture is still from here on
def metal(k,col,r,grain=.7,an=.55,seed=0.,sc_=1.,tile=70.,wear=1.,dirt=None):
    g=G('m_'+k); u=g.uv(); p=g.map(g.co(),(MM,MM,MM)); rnd=g.n('ObjectInfo').outputs['Random']; cb=g.n('CombineXYZ'); 
    for i,q in enumerate((3.7,5.1,7.9)): g.put(cb.inputs[i],g.mul(rnd,q))
    q=g.n('VectorMath',operation='ADD'); g.put(q.inputs[0],g.map(p,(1/(105/sc_),)*3)); g.put(q.inputs[1],cb.outputs[0]); v=q.outputs[0]
    sc=g.img('scratch.jpg',v,box=.25); s2=g.img('scratch.jpg',g.map(v,(2.3,2.3,2.3),(.31,.17,.5),(0,0,.7)),box=.25); sm=g.img('smudge.jpg',g.map(v,(.9,.9,.9)),box=.3); du=g.img('dust.jpg',g.map(v,(1.1,1.1,1.1)),box=.3); b=g.img('brushed.jpg',g.map(u,(1/tile,1/(tile*.42),1)))
    w=g.op('MAXIMUM',sc,g.mul(s2,.7)); n=g.noise(p,.05,4.); ro=g.add(g.mad(sm,.20,r),g.mad(w,.20*wear,g.mul(g.op('SUBTRACT',b,.5),.26*grain))); c=g.mix(g.mul(w,.45*wear),col,tuple(min(1,x*1.25+.05) for x in col))
    if dirt: c=g.mix(g.ramp(n,.45,.7,0.,.55),c,dirt); ro=g.add(ro,g.ramp(n,.45,.7,0.,.16))
    h=g.mad(w,-1.*wear,g.mul(b,.5*grain)); s=g.pbr(c,g.op('MAXIMUM',ro,.03),1.,g.bump(h,.0006,.55),Anisotropic=an if grain else 0.)
    if grain: t=g.n('Tangent',direction_type='UV_MAP',uv_map='mm'); g.t.links.new(t.outputs[0],s.node.inputs['Tangent'])
    return g.out(g.shmix(g.mul(du,.35),s,g.pbr((.50,.48,.45),.9)))
def mats():
    return dict(letter=metal('letter',(.66,.655,.645),.13,1.3,.55,tile=52.,wear=1.9),steel=metal('steel',(.58,.575,.565),.24,0.,wear=1.),steelp=metal('steelp',(.76,.755,.745),.10,0.,wear=1.25),nickel=metal('nickel',(.66,.63,.585),.17,0.,wear=1.2,sc_=2.2,dirt=(.30,.27,.23)),brass=metal('brass',(.80,.59,.28),.17,0.,wear=1.2,sc_=2.,dirt=(.33,.20,.08)),copper=metal('copper',(.78,.40,.26),.19,0.,wear=1.2,sc_=2.2,dirt=(.26,.12,.07)),gold=metal('gold',(.95,.72,.36),.08,0.,wear=.8))
CW=dict(at=(-20.,712.,905.),look=(-6.,-4.,-6.),lens=66.)
KEYS=[    # t, camera, target, lens, focus point, f
 (0.,(-34.,560.,985.),(-11.,-2.,5.),70.5,(0,4,8),2.6),
 (1.,(-150.,46.,262.),(96.,24.,70.),72.,(86.,30.,112.),4.5),
 (2.,(18.,40.,262.),(92.,30.,104.),78.,(96.,32.,112.),4.5),
 (3.,(30.,37.,206.),(75.,32.5,97.),80.,(112.,28.,8.),10.)]
def times():
    """the way in: where every frame after the rain stands on the path"""
    a=np.linspace(0,1,27)[1:]; a=a*a*(3-2*a)*.45+a*.55; return np.r_[a,1+np.arange(1,15)/14.,2+np.arange(1,19)/18.]
class Shot:
    def __init__(self,sh,gpu,preview=False):
        self.sh=sh; self.T=times(); bpy.ops.wm.read_factory_settings(use_empty=True); look._c.clear(); d=np.load(os.path.join(H,'drop.npz')); self.tr=d['traj']; M=mats(); self.ob=[]; n=len(d['names']); me={}
        for i in range(n):
            e=bpy.data.objects.new(str(d['names'][i]),None); bpy.context.scene.collection.objects.link(e); e.rotation_mode='QUATERNION'; self.ob.append(e); k=str(d['kinds'][i])
            if k=='nulla':
                g=frame('nulla',frame_mats(.8,2.3)); g.matrix_world=Matrix.Translation(Vector(B(-d['ncom'])*S)); m=g.matrix_world.copy(); g.parent=e; g.matrix_parent_inverse=Matrix.Identity(4); g.matrix_world=m; self.g=g; continue
            src=int(d[f'same{i}']) if f'same{i}' in d else i; j=0
            while f'v{src}_{j}' in d:
                if (src,j) in me: o=bpy.data.objects.new(f'o{i}_{j}',me[src,j]); bpy.context.scene.collection.objects.link(o)
                else: o=raw(f'o{i}_{j}',d[f'v{src}_{j}'],d[f'f{src}_{j}'],M[str(d[f'm{src}_{j}'])],d[f'uv{src}_{j}'],n=d[f'n{src}_{j}']); me[src,j]=o.data
                o.parent=e; j+=1
        R=np.random.default_rng(12); self.tilt={i:Quaternion((0,0,1),math.radians(R.normal()*.55))@Quaternion((1,0,0),math.radians(R.normal()*1.0))@Quaternion((0,1,0),math.radians(R.normal()*1.0)) for i in range(n) if str(d['kinds'][i])=='letter'}; self.room(); self.cam=camera((0,900,900),(0,0,0),66.,5.6); self.mirror(); self.her.hide_render=not sh.get('her',False); self.sc=cycles(sh['spp'],sh['w'],sh['h'],gpu)
    def room(self):
        W=2600.; k=40; xs=np.linspace(-W/2,W/2,k); V=np.array([[x,0,z] for z in xs for x in xs]); UV=np.array([[x+W/2,z+W/2] for z in xs for x in xs]); F=np.array([[i*k+j,(i+1)*k+j,(i+1)*k+j+1,i*k+j+1] for i in range(k-1) for j in range(k-1)]); raw('mat',V,F,belt(),UV)
        g=G('grit'); d=g.out(g.pbr((.30,.285,.26),.9)); g=G('lint'); f=g.out(g.pbr((.50,.49,.47),.8)); R=np.random.default_rng(3); N=2600; p=np.stack([(R.random(N)-.5)*860,np.full(N,.1),(R.random(N)-.5)*620],1); specks('gr',p,d,(.05,.40),3); fibres('li',p[:150],f,(2,13.),.02,4)
        w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.68,.85,1); w.node_tree.nodes['Background'].inputs[1].default_value=.006
        # tubes where the flat faces look, so that every letter carries its own band of light
        for i,(y,k,w) in enumerate(((330,1.5,34),(610,2.1,40),(930,1.1,46),(1300,.6,60))): quad(f'tb{i}',(-190+i*130,y,-1010-i*20),(760+i*90,w),emis(k,(.93,.975,1.) if i!=1 else (1.,.95,.86),f'tb{i}'),look=(0,0,0)).visible_diffuse=False
        l=area('softd',(-60,860,-1010),(1500,820),330.,(0,0,0),(.86,.945,1.)); l.visible_glossy=False
        area('sun',(690,470,-640),(46,46),175.,(-20,0,30),(1.,.93,.82)); area('rim',(-820,200,-420),(60,300),42.,(0,10,0),(.70,.85,1.))
        # she stands behind the camera, so she is in the glass before she is on the page
        g=G('her'); im=g.img('c_her.jpg',g.uv('UVMap')); e=g.n('Emission'); g.put(e.inputs[0],im); e.inputs[1].default_value=HER[2]; self.her=quad('her',(0,2000.,0),(HER[0],HER[1]),g.out(e.outputs[0]),look=(92,32,100)); self.her.visible_diffuse=False
        for i,(x,k) in enumerate(((-420,7.),(-300,4.),(330,6.),(430,3.))): o=quad(f'bar{i}',(x,330,1500),(52,900),emis(k,(1.,.97,.93),f'bar{i}'),look=(0,60,0)); o.visible_diffuse=False
    def mirror(self,t=3.):
        """hang her picture exactly where the glass looks at the end of the way"""
        self.set(NR); bpy.context.view_layer.update(); at,lk,*_=self.camat(t); a,b=Vector(B(at)*S),Vector(B(lk)*S); d=(b-a).normalized(); ok,p,n,_,o,_=bpy.context.scene.ray_cast(bpy.context.view_layer.depsgraph,a,d); n=n if n.dot(d)<0 else -n; r=(d-2*d.dot(n)*n).normalized(); q=p+r*820*S; self.her.location=q; self.her.rotation_euler=(p-q).to_track_quat('Z','Y').to_euler(); print('glass',o.name if ok else None,[round(v/S,1) for v in p],[round(v,2) for v in n])
    def camat(self,t):
        """t: 0 the wide view, then along the way in: one smooth path through all keys"""
        K=KEYS; n=len(K); i=max(0,min(n-2,int(t))); u=min(1.,max(0.,t-i)); fl=lambda k:np.r_[k[1],k[2],k[3],k[4],k[5]].astype(float); P=[fl(k) for k in K]; m=[np.zeros_like(P[0]) if j in(0,n-1) else (P[j+1]-P[j-1])*.5 for j in range(n)]
        for j in range(1,n-1): d0,d1=P[j]-P[j-1],P[j+1]-P[j]; m[j]=np.where(d0*d1<=0,0,np.sign(d0)*np.minimum(np.abs(m[j]),2.6*np.minimum(np.abs(d0),np.abs(d1))))
        h=((2*u-3)*u*u+1,((u-2)*u+1)*u,(3-2*u)*u*u,(u-1)*u*u); p=h[0]*P[i]+h[1]*m[i]+h[2]*P[i+1]+h[3]*m[i+1]; return p[0:3],p[3:6],p[6],p[7:10],p[10]
    def set(self,f):
        q=self.tr[int(np.clip(round(NR-f),0,NR))]; C=Quaternion((math.sqrt(.5),math.sqrt(.5),0,0))
        for i,(e,r) in enumerate(zip(self.ob,q)):
            e.location=Vector(B(r[:3].astype(float))*S); w,x,y,z=[float(v) for v in r[3:]]; e.rotation_quaternion=Quaternion((w,x,-z,y))
            if i in self.tilt: e.location.z+=.30*S; e.rotation_quaternion=self.tilt[i]@e.rotation_quaternion      # nothing thrown down lies perfectly flat
        T=self.T; at,lk,ln,fo,fs=self.camat(0. if f<=NR else float(np.interp(f-NR-1,np.arange(len(T)),T))); a,b=Vector(B(at)*S),Vector(B(lk)*S); c=self.cam; c.location=a; c.rotation_euler=(b-a).to_track_quat('-Z','Y').to_euler(); c.data.lens=ln; dd=c.data.dof; dd.aperture_fstop=fs*.1; dd.focus_distance=(Vector(B(fo)*S)-a).dot((b-a).normalized())
    def frame(self,f,path): self.set(f); exr(self.sc,path); bpy.ops.render.render(write_still=True)
