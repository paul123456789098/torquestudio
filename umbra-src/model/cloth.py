# macro cloth tiles from real yarn geometry: python cloth.py mesh|knit|lace [px] [spp]
import bpy, numpy as np, sys, math, time
kind=sys.argv[1]; PX=int(sys.argv[2]) if len(sys.argv)>2 else 1024; SPP=int(sys.argv[3]) if len(sys.argv)>3 else 24
rng=np.random.default_rng(3); OUT='/home/claude/umbra/tex/'
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
def fibres(paths,nf,rb,rf,twist,wob=.012,squash=1.0,sides=6,seed=0):
    """paths: list of (n,3) centre lines; every yarn is a twisted bundle of nf fibres"""
    r=np.random.default_rng(seed); V=[];F=[];M=[];o=0
    for pi,P in enumerate(paths):
        n=len(P); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); up=np.tile([0,0,1.],(n,1)); B=np.cross(T,up); B/=np.linalg.norm(B,axis=1,keepdims=True)+1e-9; N=np.cross(B,T); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
        ph0=r.uniform(0,6.28)
        for k in range(nf):
            if k==0 and nf>6: rad=0; a0=0
            elif nf>6 and k<=(nf-1)*.36: rad=.48; a0=k*2.399
            else: rad=.92; a0=k*2.399
            rad*=rb*r.uniform(.86,1.06); w=r.uniform(-1,1,(4,)); a=a0+ph0+s*twist+.25*np.sin(s*w[0]*3+w[1]*6); rr=rad*(1+.12*np.sin(s*(2+w[2])+w[3]*6))
            C=P+B*(np.cos(a)*rr)[:,None]+N*(np.sin(a)*rr*squash)[:,None]+wob*np.stack([np.sin(s*7.3*(1+.2*w[0])+k),np.cos(s*6.1*(1+.2*w[1])+2*k),np.sin(s*8.2+3*k)],-1)
            t=np.gradient(C,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True); b=np.cross(t,up); b/=np.linalg.norm(b,axis=1,keepdims=True)+1e-9; nn=np.cross(b,t); an=np.linspace(0,2*np.pi,sides,endpoint=False)
            v=(C[:,None]+rf*(b[:,None]*np.cos(an)[None,:,None]+nn[:,None]*np.sin(an)[None,:,None])).reshape(-1,3); i=np.arange(n-1);j=np.arange(sides);I,J=np.meshgrid(i,j,indexing='ij')
            f=np.stack([I*sides+J,I*sides+(J+1)%sides,(I+1)*sides+(J+1)%sides,(I+1)*sides+J],-1).reshape(-1,4)+o; V.append(v);F.append(f);o+=len(v)
    return np.concatenate(V),np.concatenate(F)
def add(name,V,F):
    me=bpy.data.meshes.new(name); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.astype(np.float32).ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel().astype(np.int32)); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype=np.int32)); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); me.update(); o=bpy.data.objects.new(name,me); sc.collection.objects.link(o); m=bpy.data.materials.new(name); m.use_nodes=True; me.materials.append(m); return o
def jersey(nw,nc,pw,ph,d=.13,a=.42,hh=.86,pad=2,res=60):
    """rows of interlocked loops, one yarn per course, tile = nw x nc stitches"""
    out=[]
    for c in range(-pad,nc+pad):
        t=np.arange(-pad*2*np.pi,(nw+pad)*2*np.pi,2*np.pi/res); x=pw*(t+a*2*np.sin(2*t))/(2*np.pi); y=ph*(c+.5)+hh*ph*np.cos(t)*1.0; z=d*np.cos(2*t); out.append(np.stack([x,y,z],-1))
    return out
if kind in('mesh','knit'):
    if kind=='mesh':
        nw,nc,pw,ph=8,12,.62,.42; W,Hh=nw*pw,nc*ph; P=jersey(nw,nc,pw,ph,d=.125,pad=4)
        holes=[(W*(.25+.5*i),Hh*(1/6+1/3*j+(1/6 if i%2 else 0))) for i in range(-2,5) for j in range(-3,7)]
        R=.62; n=2.5
        for q in P:
            dx=np.zeros(len(q));dy=np.zeros(len(q))
            for hx,hy in holes:
                ex=(q[:,0]-hx)/1.0; ey=(q[:,1]-hy)/1.02; r=np.hypot(ex,ey)+1e-6; m=r<1.7; r2=(r**n+R**n)**(1/n); fall=np.clip((1.7-r)/1.1,0,1); fall=fall*fall*(3-2*fall); k=(r2/r-1)*fall; dx+=ex*k*m; dy+=ey*k*m
            q[:,0]+=dx; q[:,1]+=dy
        V,F=fibres(P,19,.140,.031,3.0,wob=.009,seed=1)
    else:
        nw,nc,pw,ph=10,14,.50,.357; W,Hh=nw*pw,nc*ph; P=jersey(nw,nc,pw,ph,d=.13,a=.36,hh=1.18,pad=3); V,F=fibres(P,19,.132,.029,3.2,wob=.008,seed=2)
elif kind=='lace':
    W,Hh=5.2,5.2; pit=5.2/8; P=[]                                                  # flat braid: bundles at +-45 deg, two over two
    s=np.arange(-9,9,.045)
    for sg in (1,-1):
        for k in range(-24,25):
            off=k*pit*math.sqrt(2)/2*1.0; u=s; x=(u-off*sg)/math.sqrt(2) ; y=(u+off*sg)/math.sqrt(2)*sg
            c=(u/(pit*math.sqrt(2)/2)); ph=(c+k*1.0)*np.pi/2+(0 if sg>0 else np.pi)
            z=.105*np.clip(1.5*np.sin(ph+np.pi/4),-1,1); P.append(np.stack([x,y,z],-1))
    P=[p[(abs(p[:,0]-W/2)<W/2+1.2)&(abs(p[:,1]-Hh/2)<Hh/2+1.2)] for p in P]; P=[p for p in P if len(p)>8]
    V,F=fibres(P,24,.225,.041,1.4,squash=.5,seed=4)
print(kind,'verts',len(V),'tile',W,Hh); add(kind,V,F)
if kind!='mesh': 
    bpy.ops.mesh.primitive_plane_add(size=40,location=(W/2,Hh/2,-.30)); 
cam=bpy.data.cameras.new('c'); cam.type='ORTHO'; cam.ortho_scale=max(W,Hh); co=bpy.data.objects.new('c',cam); co.location=(W/2,Hh/2,5); sc.collection.objects.link(co); sc.camera=co; cam.clip_end=20
sc.render.resolution_x=PX; sc.render.resolution_y=int(round(PX*Hh/W)) if W>=Hh else PX; sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=SPP; sc.cycles.use_denoising=False; sc.cycles.max_bounces=3; sc.render.film_transparent=True; sc.cycles.pixel_filter_type='BLACKMAN_HARRIS'
vl=sc.view_layers[0]; vl.use_pass_normal=True; vl.use_pass_z=True; vl.use_pass_ambient_occlusion=True; vl.use_pass_position=True
w=bpy.data.worlds.new('w'); sc.world=w; w.light_settings.distance=1.2; w.use_nodes=True
sc.render.image_settings.media_type='MULTI_LAYER_IMAGE'; sc.render.image_settings.file_format='OPEN_EXR_MULTILAYER'; sc.render.image_settings.color_depth='32'; sc.render.filepath=OUT+kind+'.exr'; t0=time.time(); bpy.ops.render.render(write_still=True); print('render %.1fs'%(time.time()-t0))
