# shot 1. the mouth of the scanner: trays come through the rubber curtain towards the lens
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); sys.path.insert(0,os.path.join(H,'..','geo'))
import bpy,numpy as np,math,subprocess,json
from look import *; import look
from geo import *
PITCH=470.; ZC=-205.; OW,OH=196.,142.      # curtain plane, half width and height of the opening
TA,TB,TR,TH=166.,128.,36.,27.
ORDER=['nulla','kastel','vitrine','grava','parapet','subject']; YAW=[-9,7,-4,11,-13,5]; DZ=[-16,-20,-16,-18,-18,-14]; DX=[6,-9,4,10,-6,8]; TC=[(.225,.232,.24),(.235,.24,.245),(.20,.21,.22),(.23,.235,.235),(.215,.222,.235),(.22,.225,.23)]
# ---------- tray ----------
def loop(d,y,per=16,mid=(34,26)): hw,hh,q=TA-d,TB-d,max(TR-d,4.); o=rrect(hw,hh,q,per,mid); return np.stack([o[:,0],np.full(len(o),y),-o[:,1]],1)
def lofted(prof,want,name):
    P=np.stack([loop(d,y) for d,y in prof],1); a,b=P.shape[:2]; V=P.reshape(-1,3); I=np.arange(a*b).reshape(a,b); J=np.roll(I,-1,0); F=np.stack([I[:,:-1],J[:,:-1],J[:,1:],I[:,1:]],-1).reshape(-1,4); 
    A,Bv,C=V[F[:,0]],V[F[:,1]],V[F[:,2]]; n=np.cross(Bv-A,C-A); m=V[F].mean(1); w=want(m); 
    if (n*w).sum()<0: F=F[:,::-1]
    return V,F
def tray(mat,name='tray'):
    H=TH; f=lambda p,r,k=6: bevel_prof(p,r,k); root=bpy.data.objects.new(name,None); bpy.context.scene.collection.objects.link(root)
    parts=[lofted(np.vstack([f([(0.,H-9),(0.,H),(7.2,H)],2.0,6),f([(7.2,H),(11.,H),(15.6,2.6),(25.,2.6)],4.2,8)[1:]]),lambda m:np.stack([m[:,0]*0,np.ones(len(m)),m[:,2]*0],1),'top'),
           lofted(f([(0.,H-9),(2.6,H-9),(2.6,H-2.7),(8.4,H-2.7),(13.2,0.),(27.,0.)],1.6,4),lambda m:np.stack([m[:,0]*0,-np.ones(len(m)),m[:,2]*0],1),'under')]
    for i,(V,F) in enumerate(parts): o=raw(f'{name}{i}',V,F,mat); o.parent=root
    for y,d,s in((2.6,25.,1),(0.,27.,-1)):
        L=loop(d,y); k=len(L); V=np.vstack([L,L*[.66,1,.66],L*[.33,1,.33],[[0,y,0]]]); F=[]
        for r in(0,1):
            for j in range(k): a,b=j,(j+1)%k; F+=[[r*k+a,r*k+b,(r+1)*k+b],[r*k+a,(r+1)*k+b,(r+1)*k+a]]
        for j in range(k): F.append([2*k+j,2*k+(j+1)%k,3*k])
        F=np.array(F); n=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])[:,1].sum(); F=F if n*s>0 else F[:,::-1]; o=raw(f'{name}f{s}',V,F,mat); o.parent=root
    return root
# ---------- curtain ----------
SW,SL,ST=46.5,OH+7.,2.4; ROW=[(ZC,[-172+49.2*i for i in range(8)]),(ZC-10.,[-147.4+49.2*i for i in (0,2,3,5)])]
ST_X=[x for z,xs in ROW for x in xs]; ST_Z=[z for z,xs in ROW for x in xs]; NN=30
def profiles(trays,res=.75):
    """what a strip edge meets, for each tray and each of the two edges of every strip: signed distance over (z,y)"""
    z0,z1,y0,y1=-190.,190.,-6.,90.; GZ,GY=int((z1-z0)/res),int((y1-y0)/res); pose=np.load(os.path.join(H,'pose.npz')); import cv2; from pose import parts; S2=len(ST_X)*2; out=np.zeros((len(trays),S2,GY,GZ),np.float32); gz=np.arange(GZ)*res+z0
    hw=TB; tr=np.full(GZ,-1e3); 
    for k,nm in enumerate(trays):
        hm=None
        if nm:
            V=np.vstack(parts(nm,0.)[0])@pose[nm+'_R'].T+pose[nm+'_t']; a=math.radians(YAW[k%6]); c,s=math.cos(a),math.sin(a); V=V@np.array([[c,0,s],[0,1,0],[-s,0,c]]).T+[DX[k%6],0,DZ[k%6]]; hm=np.full((400,GZ),-1e3); np.maximum.at(hm,(np.clip((V[:,0]+200).astype(int),0,399),np.clip(((V[:,2]-z0)/res).astype(int),0,GZ-1)),V[:,1]); hm=cv2.dilate(hm.astype(np.float32),np.ones((3,5)))
        for i,x in enumerate(ST_X):
            for e in(0,1):
                xa=x+(-SW/2 if e==0 else 0); h=np.full(GZ,-50.); 
                for xx in np.linspace(xa,xa+SW/2,6):
                    if abs(xx)>TA: continue
                    cor=max(0,abs(xx)-(TA-TR)); zb=TB-TR+math.sqrt(max(0,TR*TR-cor*cor)) if cor else TB; zb=max(zb-(TB-TB),0); inn=TB-13.; r=np.where(np.abs(gz)<=zb,np.where((np.abs(gz)>zb-9)|(abs(xx)>TA-9),TH,2.6),-50.); h=np.maximum(h,r)
                    if hm is not None: h=np.maximum(h,hm[int(np.clip(xx+200,0,399))])
                yy=(np.arange(GY)*res+y0)[:,None]; ins=(yy<h[None]).astype(np.uint8); d=cv2.distanceTransform(1-ins,cv2.DIST_L2,5)-cv2.distanceTransform(ins,cv2.DIST_L2,5); out[k,i*2+e]=cv2.GaussianBlur(d*res,(0,0),1.2)
    return out,res,z0,y0,GZ,GY
def simulate(trays,s,dt,sub=26,mu=.55,seed=3,path='/tmp/str'):
    """s: travel in mm at each film frame (len T+1)"""
    sd,res,z0,y0,GZ,GY=profiles(trays); T=len(s)-1; R=np.random.default_rng(seed); n=len(ST_X)
    with open(path+'.in','wb') as f:
        np.array([n,NN,T,sub,GZ,GY,len(trays),0],'i4').tofile(f); np.array([SL,OH+6,dt,ST*.5,res,z0,y0,PITCH,mu,.55,.9992,.25,0,0,0,0],'f4').tofile(f); np.array(ST_Z,'f4').tofile(f); (R.normal(size=n*2)*2.2+np.repeat(R.normal(size=n)*4,2)).astype('f4').tofile(f); np.array(s,'f4').tofile(f); sd.astype('f4').tofile(f)
    subprocess.check_call([os.path.join(H,'strips'),path+'.in',path+'.out']); q=np.fromfile(path+'.out','f4').reshape(T,2,n*2,NN); return q      # [t][y,z][edge][node]
def curtain_mesh(q,mat,seed=3):
    """q: [2][edges][nodes] for one moment. returns a function that moves it"""
    R=np.random.default_rng(seed); n=len(ST_X); W=SW-1.2; e=ST*.42; cols=np.linspace(-W/2+e,W/2-e,9); sec=[(c,ST/2) for c in cols]+[(W/2-e*(1-math.sin(a)),ST/2*math.cos(a)) for a in np.linspace(.4,math.pi-.4,4)]+[(c,-ST/2) for c in cols[::-1]]+[(-W/2+e*(1-math.sin(a)),-ST/2*math.cos(a)) for a in np.linspace(.4,math.pi-.4,4)]; sec=np.array(sec); m=len(sec); cup=R.normal(size=n)*.8
    M=(NN-1)*3+1; tt=np.linspace(0,NN-1,M); i0=np.minimum(tt.astype(int),NN-2); fr=tt-i0
    F=[];UV=[]
    for k in range(n):
        b=k*(M*m+2)
        for j in range(M-1):
            for a in range(m): a2=(a+1)%m; F.append([b+j*m+a,b+j*m+a2,b+(j+1)*m+a2,b+(j+1)*m+a])
        for a in range(m): a2=(a+1)%m; F.append([b+a2,b+a,b+M*m,b+M*m]); F.append([b+(M-1)*m+a,b+(M-1)*m+a2,b+M*m+1,b+M*m+1])
        for j in range(M):
            for a in range(m): UV.append((sec[a,0]+30+k*71,tt[j]*SL/(NN-1)+k*13))
        UV+=[(30+k*71,0),(30+k*71,SL)]
    F=np.array(F); UV=np.array(UV)
    def verts(q):
        Y,Z=q; V=np.zeros((n,M*m+2,3))
        for k in range(n):
            def cr(P): 
                P=np.vstack([2*P[:1]-P[1:2],P,2*P[-1:]-P[-2:-1]]); a,b,c,d=P[i0],P[i0+1],P[i0+2],P[i0+3]; f=fr[:,None]; return .5*((2*b)+(-a+c)*f+(2*a-5*b+4*c-d)*f*f+(-a+3*b-3*c+d)*f**3)
            A=cr(np.stack([Y[2*k],Z[2*k]],1)); C=cr(np.stack([Y[2*k+1],Z[2*k+1]],1)); T=np.gradient((A+C)/2,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); nor=np.stack([-T[:,1],T[:,0]],1)*-1   # towards the viewer
            u=sec[:,0]/W; mid=(A[:,None]*(.5-u)[None,:,None]+C[:,None]*(.5+u)[None,:,None]); w=(sec[:,1][None]+cup[k]*(4*u*u-.5)[None]*np.linspace(0,1,M)[:,None])[:,:,None]*nor[:,None]; P=mid+w
            V[k,:M*m,0]=(ST_X[k]+sec[:,0])[None].repeat(M,0).ravel(); V[k,:M*m,1]=P[:,:,0].ravel(); V[k,:M*m,2]=P[:,:,1].ravel(); V[k,M*m]=V[k,:m].mean(0); V[k,M*m+1]=V[k,(M-1)*m:M*m].mean(0)
        return V.reshape(-1,3)
    F3=np.array([t for f in F for t in(([f[0],f[1],f[2]],[f[0],f[2],f[3]]) if f[2]!=f[3] else ([f[0],f[1],f[2]],))]); V=verts(q); a,b,c=V[F3[:,0]],V[F3[:,1]],V[F3[:,2]]
    vol=np.einsum('ij,ij->i',a,np.cross(b,c)).sum(); F3=F3 if vol>0 else F3[:,::-1]
    o=raw('curtain',V,F3,mat,UV); 
    def move(q): me=o.data; me.vertices.foreach_set('co',(B(verts(q))*S).astype('f4').ravel()); me.update()
    return o,move,verts,F3,UV
# ---------- the machine and the room ----------
def shell(): return paint((.030,.032,.035),.36)
def machine():
    st=steel(); sv=steel(150.,seed=1.); dk=paint(); P=52.
    for s in(1,-1):
        slab(f'post{s}',(P,OH+78,58),(s*(OW+P/2+3),(OH+78)/2-30,ZC+16),shell(),2.2,'y',4); slab(f'cheek{s}',(8,OH+20,260),(s*(OW+7),OH/2,ZC-150),dk,1.,'z')
        slab(f'side{s}',(70,6,640),(s*(OW+30),-1.5,ZC+340),steel(210.,seed=4.+s),1.6,'z',3); slab(f'lip{s}',(6,16,640),(s*(OW+64),3.,ZC+340),steel(210.,seed=6.+s),1.4,'z',3)
        for yy in(24.,OH+22.):
            bpy.ops.mesh.primitive_cylinder_add(radius=4.2*S,depth=2.6*S,vertices=40,location=B(np.array([s*(OW+P/2+3),yy,ZC+46.2]))*S,rotation=(math.pi/2,0,0)); o=bpy.context.object; o.data.materials.append(sv); b=o.modifiers.new('b','BEVEL'); b.width=.6*S; b.segments=3; o.data.shade_smooth(); uv=o.data.uv_layers.new(name='mm')
            bpy.ops.mesh.primitive_cylinder_add(radius=2.1*S,depth=3.2*S,vertices=6,location=B(np.array([s*(OW+P/2+3),yy,ZC+46.9]))*S,rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(emis(0.,(0,0,0),'hole'))
    slab('head',(OW*2+8,46,58),(0,OH+24,ZC+14),shell(),2.4,'x',4); slab('hood',(OW*2+130,130,420),(0,OH+100,ZC-226),dk,6.,'x',4)
    slab('rod',(OW*2,7,7),(0,OH+4,ZC-4),sv,3.,'x'); 
    # inside of the tunnel
    slab('roof',(OW*2+10,4,420),(0,OH+12,ZC-220),paint((.02,.021,.022),.6),.5,'z')
NAMES=True
def belt_obj():
    """the belt with its end drum; returns the object. uv v is travel"""
    zd=182.; r=30.; W=OW*2-10; pr=[(z,0.) for z in np.linspace(-900,zd,90)]+[(zd+r*math.sin(a),-r+r*math.cos(a)) for a in np.linspace(0,math.pi,40)[1:]]+[(zd-60,-2*r)]; pr=np.array(pr); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pr,axis=0),axis=1))]; xs=np.linspace(-W/2,W/2,40); V=np.array([[x,y,z] for z,y in pr for x in xs]); UV=np.array([[x+W/2,l] for l in L for x in xs]); m=len(xs); F=np.array([[i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1] for i in range(len(pr)-1) for j in range(m-1)]); names=tuple((f'n_{n}.jpg',900+134-PITCH*k,112.,2*OW-10) for k,n in enumerate(ORDER))+(('n_open.jpg',900+134+112+22,262.,2*OW-10),); names=names if NAMES else (); o=raw('belt',V,F,belt(names),UV); o['uv0']=0; global BUV,BF; BUV=UV[F.ravel()].astype('f4'); return o
def table():
    """steel run-out after the belt"""
    slab('table',(OW*2+130,8,900),(0,-8.,222+452),steel(260.,(.56,.553,.54),.24,1.2,seed=11.),2.,'z',3); slab('gap',(OW*2-8,60,20),(0,-46,216),paint((.01,.01,.01),.6),.5)
def dirt(seed=1):
    R=np.random.default_rng(seed); d=G('grit'); d=d.out(d.pbr((.30,.285,.26),.9)); f=G('lint'); f=f.out(f.pbr((.50,.49,.47),.8)); f2=G('lintd'); f2=f2.out(f2.pbr((.05,.06,.10),.8)); return d,f,f2
def room(k=1.):
    """the terminal at night, far out of focus"""
    floor=G('floor'); n=floor.noise(floor.map(floor.co(),(MM/900,)*3),1.,5.); quad('floor',(0,-930,-6000),(30000,26000),floor.out(floor.pbr((.10,.105,.11),floor.mad(n,.10,.03))),rot=(0,0,0)); 
    for i in range(7):       # rows of ceiling tubes going away
        for j in(-3,-2,-1,0,1,2,3): quad(f'c{i}{j}',(j*1900+(i%2)*500,2100,-1900-i*1700),(1300,46),emis(34.*k,(.93,.985,1.) if (i+j)%3 else (1.,.93,.80),f'ct{i}{j}'),rot=(math.pi,0,0))
    quad('gate',(2500,520,-7600),(1500,420),emis(5.5*k,(1.,.78,.12),'gate'),look=(0,200,900)); quad('board',(-2300,700,-8600),(2300,900),emis(1.7*k,(.35,.55,1.),'board'),look=(0,200,900)); quad('ad',(-3600,150,-5200),(900,1500),emis(4.2*k,(1.,.97,.92),'ad'),look=(0,200,900)); quad('ex',(1200,330,-9500),(420,160),emis(9*k,(.18,1.,.45),'ex'),look=(0,200,900)); 
    quad('win',(0,300,-13500),(26000,4200),emis(.10*k,(.35,.5,.85),'win'),look=(0,300,0))
L=dict(tun=46.,top=8.,win=3.4,key=15,back=9,fill=0.)
def lights(k=1.):
    bpy.context.scene.world=w=bpy.data.worlds.new('w'); w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.68,.85,1); w.node_tree.nodes['Background'].inputs[1].default_value=.010
    # inside the machine: a lit wall, everything that comes out is cut from it
    quad('tun',(0,78,ZC-430),(OW*2-20,OH+2),emis(L['tun'],(.86,.97,1.),'tun'),look=(0,78,0))
    # over the belt end: two tubes in a trough
    for i,x in enumerate((0,)): quad(f'l{i}',(x+20,760,-40),(52,1300),emis(L['top'],(.95,.99,1.),f'lum{i}'),rot=(math.pi,0,0))
    # behind the lens: the bright glass wall of the next gate. it is what the lenses see
    for i in range(-9,10): quad(f'w{i}',(i*430+90,-60+(i%3)*30,3300-abs(i)*150),(330,1500),emis(L['win']*(1.,.55,.8)[i%3],(1.,.975,.93) if i%4 else (.75,.88,1.),f'win{i}'),look=(i*200,40,0)).visible_diffuse=False
    area('key',(-620,560,-90),(300,160),L['key'],(0,20,0),(1.,.95,.86)); area('back',(520,600,-150),(560,120),L['back'],(0,30,-30),(.80,.91,1.))
def beacon(k=1.):
    """the orange lamp that says the rays are on"""
    at=np.array([OW+29.,104.,ZC+46.]); r=9.
    bpy.ops.mesh.primitive_torus_add(major_radius=(r+1.6)*S,minor_radius=1.7*S,major_segments=64,minor_segments=16,location=B(at)*S,rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(steel(150.,seed=1.)); bpy.context.object.data.uv_layers.new(name='mm')
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r*S,segments=48,ring_count=24,location=B(at-[0,0,3.])*S); bpy.context.object.data.materials.append(emis(26*k,(1.,.20,.025),'bcn'))
    l=bpy.data.lights.new('b','POINT'); l.energy=.55*k; l.color=(1.,.22,.04); l.shadow_soft_size=.09; o=bpy.data.objects.new('b',l); bpy.context.scene.collection.objects.link(o); o.location=B(at+[0,0,16.])*S
def label(par,k):
    o=quad(f'lab{k}',(112,2.72,-46),(66,25.2),sticker('c_label.jpg'),rot=(0,0,math.radians(-84.+k*2.3))); o.parent=par; return o
def build(show=range(6),seed=0,room_k=1.):
    bpy.ops.wm.read_factory_settings(use_empty=True); look._c.clear(); machine(); b=belt_obj(); table(); room(room_k); lights(); beacon(); pose=np.load(os.path.join(H,'pose.npz')); d,f,f2=dirt(); T={}
    for k in show:
        nm=ORDER[k]; r=tray(tray_pp(TC[k],float(k)),f'tray{k}_'); g=frame(nm,frame_mats(1.,k*1.7)); a=math.radians(YAW[k]); c,s=math.cos(a),math.sin(a); Ry=np.array([[c,0,s],[0,1,0],[-s,0,c]]); put(g,Ry@pose[nm+'_R'],Ry@pose[nm+'_t']+[DX[k],.05,DZ[k]]); m=g.matrix_world.copy(); g.parent=r; g.matrix_parent_inverse=Matrix.Identity(4); g.matrix_world=m
        R=np.random.default_rng(100+k); p=np.stack([(R.random(420)-.5)*2*(TA-24),np.full(420,2.7),(R.random(420)-.5)*2*(TB-24)],1); o=specks(f'grit{k}',p,d,(.05,.34),k); o.parent=r; o=fibres(f'lint{k}',p[:26],f,(1.5,8.),.017,k); o.parent=r; o=fibres(f'lintd{k}',p[40:48],f2,(3,12.),.02,k+50); o.parent=r; label(r,k); T[k]=r
    R=np.random.default_rng(7); N=9000; p=np.stack([(R.random(N)-.5)*2*(OW-8),np.full(N,.1),R.random(N)*3400-3000],1); g1=specks('bgrit',p,d,(.05,.42),9); g2=fibres('blint',p[:430],f,(2,12.),.02,10); return b,T,[(g1,verts_of(g1)),(g2,verts_of(g2))],None
def place(s,T,b=None,bg=None):
    for k,r in T.items():
        r.location=Vector(B(np.array([0,.25,s-PITCH*k]))*S); on=-560<s-PITCH*k<330
        for o in r.children_recursive: o.hide_render=not on
    if b is not None: uv=BUV.copy(); uv[:,1]-=s; b.data.uv_layers['mm'].data.foreach_set('uv',uv.ravel()); b.data.update()
    if bg is not None:
        for o,P in bg:       # the grit rides with the belt and goes over its end
            V=P.copy(); V[:,2]+=s; out=(V[:,2]>181)|(V[:,2]<-420); V[out]=[0,-80,-300]; o.data.vertices.foreach_set('co',(B(V)*S).astype('f4').ravel()); o.data.update()
def verts_of(o): v=np.empty(len(o.data.vertices)*3,'f4'); o.data.vertices.foreach_get('co',v); v=v.reshape(-1,3)/S; return np.stack([v[:,0],v[:,2],-v[:,1]],1)
CAM=dict(at=(-275,352,925),look=(2,44,-56),lens=77.,f=3.5,focus=(0,30,58))
SIM=np.r_[np.full(26,-404.),np.arange(-404.,PITCH*5+170,11.75)]
def focus_z(s):
    """the focus puller: stays on the glasses as they come, then goes back for the next pair"""
    k=max(0,min(5,int(math.floor((s+240)/PITCH)))); t=s-PITCH*k; z=min(max(t+66.,-150.),168.)
    if t>118 and k<5: u=min(1,(t-118)/112.); u=u*u*(3-2*u); z=168.+(-120.-168.)*u
    return z
class Shot:
    """one take for the worker: sh has s (travel for each frame), show, w, h, spp, cam"""
    def __init__(self,sh,gpu):
        self.sh=sh; self.b,self.T,self.bg,_=build(sh.get('show',range(6))); q=np.load(os.path.join(H,sh.get('q','q_exit.npy'))); self.q=q; self.qs=SIM[:len(q)]; self.o,self.move,self.verts,self.F3,self.UV=curtain_mesh(q[0],strip_rubber()); c=dict(CAM); c.update(sh.get('cam',{})); self.c=c; self.cam=camera(**c); self.sc=cycles(sh['spp'],sh['w'],sh['h'],gpu)
    def at(self,s):
        n0=25; x=float(np.clip((s+404.)/11.75+n0+1,0,len(self.q)-1.001)); i=int(x); return self.q[i]*(1-x+i)+self.q[i+1]*(x-i)
    def set(self,s):
        self.move(self.at(s)); place(s,self.T,self.b,self.bg); c=self.c; a=Vector(B(np.array(c['at'],float))*S); fw=(Vector(B(np.array(c['look'],float))*S)-a).normalized(); self.cam.data.dof.focus_distance=(Vector(B(np.array([0,30.,focus_z(s)]))*S)-a).dot(fw)
    def frame(self,f,path): self.set(self.sh['s'][f]); exr(self.sc,path); bpy.ops.render.render(write_still=True)
def _belt_pos(l,flat=None):
    """a point of the belt by its length, mm: (y,z)"""
    l0=900.+182.; r=30.; a=np.clip((l-l0)/r,0,math.pi); k=(l>=l0)*1. if flat is None else flat; return k*(-r+r*np.cos(a)),(1-k)*(l-900.)+k*np.where(l<l0,l-900.,182.+r*np.sin(a))
def _belt_flow(self,fl,a,b,f,S):
    """the rubber moves though its shape does not"""
    if not hasattr(self,'_bi'):
        self._bi=[i for i,o in enumerate(fl.ob) if o.name in('belt','bgrit','blint')]
    A=fl.state(a); I=A['I']; m=(I>=0); m[m]=np.isin(fl.to[I[m]],self._bi)
    if not m.any(): return f
    t=fl.T[I[m]]; B_=A['B'][m]; w=np.stack([1-B_[:,0]-B_[:,1],B_[:,0],B_[:,1]],1); P=(A['V'][t]*w[...,None]).sum(1); x,y,z=P[:,0]/S_,P[:,2]/S_,-P[:,1]/S_    # back to mm, y up
    r=30.; l=np.where(z<=182.,900.+z,900.+182.+r*np.arctan2(z-182.,y+r)); y2,z2=_belt_pos(l+((S(b)-S(a)) if callable(S) else (S[b]-S[a])),np.clip((z-120.)/62.,0,1)**2)      # what lies flat goes on flat: over the drum it leaves the picture anyway
    Q=np.stack([x,-z2,y2],1)*S_; C=A['C']; W,Hh=fl.W,fl.H; d=Q-C[9:12]; u=d@C[0:3]; v=d@C[3:6]; w_=-(d@C[6:9]); px=W/2+u*A['fx']/w_; py=Hh/2-v*A['fx']/w_; yy,xx=np.nonzero(m); g=f.copy(); g[yy,xx,0]=(px-xx-.5)*1920./W; g[yy,xx,1]=(py-yy-.5)*1920./W; return g
S_=S
Shot.belt_flow=_belt_flow
