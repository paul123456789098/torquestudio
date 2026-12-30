# cloth that has really fallen: the duvet, the tablecloths, the washing on the line. simulated here, then put in place of the drawn ones in props.npz
import bpy,sys,math,time,numpy as np
from mathutils import Vector
P='/home/claude/og/film/geo/props.npz'; d=dict(np.load(P)); nm=[str(q) for q in d['names']]; idx=lambda k: nm.index(k)
def clear():
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.gravity=(0,0,-9.81); s.render.fps=24; return s
def mesh(n,V,F): me=bpy.data.meshes.new(n); me.from_pydata([tuple(map(float,v)) for v in V],[],[tuple(int(i) for i in f if i>=0) for f in F]); me.update(); o=bpy.data.objects.new(n,me); bpy.context.scene.collection.objects.link(o); return o
def hard(n,V,F,t=.008): o=mesh(n,V,F); o.modifiers.new('c','COLLISION'); c=o.collision; c.thickness_outer=t; c.thickness_inner=.05; c.cloth_friction=18.; return o
def box(a,b,n=6):
    # a closed box with enough faces for the cloth to feel
    V=[];F=[]
    for ax in range(3):
        for sg in (0,1):
            u,v=[i for i in range(3) if i!=ax]; U,W=np.meshgrid(np.linspace(a[u],b[u],n+1),np.linspace(a[v],b[v],n+1),indexing='ij'); q=np.zeros((*U.shape,3)); q[...,u]=U; q[...,v]=W; q[...,ax]=(a,b)[sg][ax]; i=len(V)+np.arange((n+1)**2).reshape(n+1,n+1); f=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4); s=(ax==1)^(sg==0); F+=(f[:,::-1] if s else f).tolist(); V+=q.reshape(-1,3).tolist()
    return V,F
def part(k): i=idx(k); return d['V%d'%i],d['F%d'%i]
def sheet(nx,ny,pos,uv): i=np.arange(nx*ny).reshape(nx,ny); F=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4); return pos.reshape(-1,3),F,uv.reshape(-1,2)
def fall(V,F,frames,mass=.25,bend=.4,stiff=18.,air=1.,pins=None,wind=None,self_=True,q=9,shrink=0.):
    o=mesh('cloth',V,F); m=o.modifiers.new('cl','CLOTH'); s=m.settings; s.quality=q; s.mass=mass; s.tension_stiffness=s.compression_stiffness=stiff; s.shear_stiffness=stiff*.4; s.bending_stiffness=bend; s.air_damping=air; s.bending_damping=.6; s.tension_damping=s.compression_damping=6.; s.shrink_min=shrink
    c=m.collision_settings; c.use_collision=True; c.distance_min=.008; c.collision_quality=4; c.use_self_collision=self_; c.self_distance_min=.008; c.self_friction=6.
    if pins is not None: g=o.vertex_groups.new(name='p'); g.add([int(i) for i in pins],1.,'REPLACE'); s.vertex_group_mass='p'
    if wind: bpy.ops.object.effector_add(type='WIND',location=(0,-2,-1),rotation=(math.radians(-90),0,0)); w=bpy.context.object; w.field.strength=wind; w.field.noise=1.2; bpy.context.view_layer.objects.active=o
    m.point_cache.frame_start=1; m.point_cache.frame_end=frames+2; sc=bpy.context.scene; sc.frame_start=1; sc.frame_end=frames+2; t=time.time()
    for f in range(1,frames+1): sc.frame_set(f)
    print('sim %.1f s'%(time.time()-t),flush=True); return o,m
def take(o,th=0.,sub=1,uv=None):
    dg=bpy.context.evaluated_depsgraph_get(); e=o.evaluated_get(dg).to_mesh(); V=np.empty(len(e.vertices)*3,np.float32); e.vertices.foreach_get('co',V); V=V.reshape(-1,3); F=[tuple(p.vertices) for p in o.data.polygons]; n=mesh('out',V,F)
    if uv is not None: l=n.data.uv_layers.new(name='UV'); li=np.empty(len(n.data.loops),np.int32); n.data.loops.foreach_get('vertex_index',li); l.data.foreach_set('uv',uv[li].astype(np.float32).ravel())
    if th: s=n.modifiers.new('s','SOLIDIFY'); s.thickness=th; s.offset=1.
    if sub: b=n.modifiers.new('b','SUBSURF'); b.levels=sub; b.render_levels=sub
    dg=bpy.context.evaluated_depsgraph_get(); e=n.evaluated_get(dg).to_mesh(); V=np.empty(len(e.vertices)*3,np.float32); e.vertices.foreach_get('co',V); V=V.reshape(-1,3); e.calc_loop_triangles(); T=np.empty(len(e.loop_triangles)*3,np.int32); e.loop_triangles.foreach_get('vertices',T); U=np.zeros((len(V),2),np.float32)
    if uv is not None: L=np.empty(len(e.loops),np.int32); e.loops.foreach_get('vertex_index',L); u=np.empty(len(e.loops)*2,np.float32); e.uv_layers[0].data.foreach_get('uv',u); U[L]=u.reshape(-1,2)
    return V,T.reshape(-1,3),U
def put(k,V,F,U): i=idx(k); print(k,'was',len(d['V%d'%i]),'now',len(V),V.min(0).round(2),V.max(0).round(2),flush=True); d['V%d'%i],d['F%d'%i],d['U%d'%i]=V.astype(np.float32),F.astype(np.int32),U.astype(np.float32); nm[i]='|'.join(nm[i].split('|')[:2]+['1'])
which=sys.argv[sys.argv.index('--')+1].split(',')
if 'bed' in which:
    clear(); W,L=1.62,2.04; hard('frame',*box((-W/2-.05,-L/2-.05,.10),(W/2+.05,L/2+.05,.24))); hard('mat',*box((-W/2,-L/2,.20),(W/2,L/2,.46),10)); V,F=part('bed|cotton|1'); z=V[:,2]>.465
    for k in ('bed|cotton|1','bed|sky|1'):
        V,F=part(k); f=F[(V[F][:,:,2].min(1)>.40)&(V[F][:,:,1].min(1)>.15)] if 'cotton' in k else F; hard('pil',V,f,.006)
    nx,ny=96,96; u=np.linspace(-1.20,1.20,nx); v=np.linspace(0,2.32,ny); U_,V_=np.meshgrid(u,v,indexing='ij'); r=np.random.default_rng(8)
    # thrown back: the upper edge is turned over, the whole of it a little pushed together
    y=-L/2-.30+V_*.93; z=.62+.09*np.sin(U_*3.1+V_*2.)*np.sin(V_*4.+1.)+.05*np.sin(U_*7.+V_*5.); k=V_>1.84; y=np.where(k,-L/2-.30+1.84*.93-(V_-1.84)*.90,y); z=np.where(k,z+.07+.05*np.sin((V_-1.84)*9),z); x=U_*.90+.05*np.sin(V_*5.)
    P0,F0,uv=sheet(nx,ny,np.stack([x,y,z],-1),np.stack([U_,V_],-1)); o,m=fall(P0,F0,46,.55,3.2,14.,1.6,q=6); put('bed|sage|1',*take(o,.030,1,uv))
def table(k,L,W,z0,drop,n,seed,mass=.22):
    clear(); hard('top',*box((-L/2,-W/2,z0-.05),(L/2,W/2,z0-.001),max(8,int(L*5))),.004); nx=int((L+2*drop)*n)+1; ny=int((W+2*drop)*n)+1; U_,V_=np.meshgrid(np.linspace(-L/2-drop,L/2+drop,nx),np.linspace(-W/2-drop,W/2+drop,ny),indexing='ij'); r=np.random.default_rng(seed); z=z0+.012+.010*np.sin(U_*5+seed)*np.sin(V_*6.); P0,F0,uv=sheet(nx,ny,np.stack([U_,V_,z],-1),np.stack([U_,V_],-1)); o,m=fall(P0,F0,70,mass,.25,20.,1.2,q=8); V,F,U=take(o,0.,1,uv); put(k,V,F,U)
if 'cloth' in which: table('cloth|cotton|1',4.75,1.05,.746,.30,26,3)
if 'cloth1' in which:
    V,_=part('cloth1|cotton|1'); table('cloth1|cotton|1',2.05,.90,.746,.30,34,5)
def line(k,w,h,seed,pegs,wind):
    clear(); nx,ny=int(w*44)+1,int(h*40)+1; U_,V_=np.meshgrid(np.linspace(0,1,nx),np.linspace(0,1,ny),indexing='ij'); r=np.random.default_rng(seed); p=np.linspace(0,nx-1,pegs).round().astype(int); s=np.linspace(-w/2,w/2,pegs)*.955; xs=np.interp(np.arange(nx),p,s); x=np.repeat(xs[:,None],ny,1); y=.012*np.sin(U_*31+seed)*V_+.004*np.sin(U_*77); z=-V_*h; P0,F0,uv=sheet(nx,ny,np.stack([x,y,z],-1),np.stack([U_*w,V_*h],-1)); pins=[q*ny+j for i in p for q in range(max(0,i-1),min(nx,i+2)) for j in range(2)]; o,m=fall(P0,F0,95,.18,.12,22.,.8,pins,wind,False,7); put(k,*take(o,0.,1,uv))
if 'line' in which: line('sheetA|linen|1',2.3,1.8,1,5,26.); line('sheetB|linen|1',1.9,1.7,5,4,-20.); line('sheetC|linen|1',1.5,1.1,9,4,34.)
d['names']=np.array(nm); np.savez('/tmp/cl/%s.npz'%'_'.join(which),**{a:d[a] for a in d if a!='names' and 0}|{'%s|%s'%(nm[i],q):d['%s%d'%(q,i)] for i in range(len(nm)) for q in 'VFU' if nm[i].split('|')[0] in ({'bed','sheetA','sheetB','sheetC','cloth','cloth1'})}); print('done')
