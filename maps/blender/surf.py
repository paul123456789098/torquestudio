# playing surfaces seen straight from above, same sun as the page. Axes: x right, y up, z to the viewer. 1 unit = 1 page px
import bpy,os,sys,math,numpy as np
from mathutils import Vector
sys.path.append(os.path.expanduser('~/claude-blend/assets')); import cgpu
OUT=os.path.expanduser('~/claude-blend/out/re_tx/'); SUN=Vector((-.50,.52,.69))
def reset(w,h,ppu,spp):
    bpy.ops.wm.read_factory_settings(use_empty=True); cgpu.enable(spp); sc=bpy.context.scene; sc.cycles.use_denoising=True; sc.cycles.max_bounces=8
    sc.render.resolution_x=int(w*ppu); sc.render.resolution_y=int(h*ppu); sc.view_settings.view_transform='Raw'; sc.view_settings.look='None'
    c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=max(w,h); c.clip_end=5000; o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); o.location=(0,0,1500); sc.camera=o
    W=bpy.data.worlds.new('w'); sc.world=W; W.use_nodes=True; b=W.node_tree.nodes['Background']; b.inputs[0].default_value=(.86,.93,1,1); b.inputs[1].default_value=1
    return sc
def sun(sc,e=math.pi,ang=1.6):
    l=bpy.data.lights.new('s','SUN'); l.energy=e; l.angle=math.radians(ang); l.color=(1,1,1); o=bpy.data.objects.new('s',l); sc.collection.objects.link(o); o.rotation_euler=SUN.to_track_quat('Z','Y').to_euler(); return o
def shoot(sc,name,exr=False):
    im=sc.render.image_settings
    if exr: im.file_format='OPEN_EXR'; im.color_mode='RGB'; im.color_depth='16'; im.exr_codec='DWAA'; sc.render.filepath=OUT+name+'.exr'
    else: im.file_format='PNG'; im.color_mode='RGB'; im.color_depth='16'; sc.render.filepath=OUT+name+'.png'
    bpy.ops.render.render(write_still=True); print('SHOT',name)
def mesh(name,V,F,mat,col=None,smooth=True):
    m=bpy.data.meshes.new(name); m.vertices.add(len(V)); m.vertices.foreach_set('co',np.asarray(V,np.float32).ravel()); n=F.shape[1]; m.loops.add(F.size); m.loops.foreach_set('vertex_index',F.astype(np.int32).ravel()); m.polygons.add(len(F)); m.polygons.foreach_set('loop_start',np.arange(0,F.size,n,dtype=np.int32)); m.polygons.foreach_set('loop_total',np.full(len(F),n,np.int32))
    if col is not None:
        a=m.color_attributes.new('Col','FLOAT_COLOR','POINT'); c=np.ones((len(V),4),np.float32); c[:,:3]=col; a.data.foreach_set('color',c.ravel())
    m.update(); m.validate(); 
    if smooth: m.polygons.foreach_set('use_smooth',np.ones(len(F),bool))
    o=bpy.data.objects.new(name,m); bpy.context.scene.collection.objects.link(o); m.materials.append(mat); return o
def grass(w=1720,h=1000,ppu=1.6,spp=160):
    sc=reset(w,h,ppu,spp); rng=np.random.default_rng(5); m=bpy.data.materials.new('blade'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; b=N['Principled BSDF']; at=N.new('ShaderNodeVertexColor'); at.layer_name='Col'; L.new(at.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.42; b.inputs['Subsurface Weight'].default_value=0
    tr=N.new('ShaderNodeBsdfTranslucent'); L.new(at.outputs[0],tr.inputs[0]); mx=N.new('ShaderNodeMixShader'); mx.inputs[0].default_value=.28; L.new(b.outputs[0],mx.inputs[1]); L.new(tr.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],N['Material Output'].inputs['Surface'])
    n=150000; S=6; P=np.stack([rng.uniform(-w/2-60,w/2+60,n),rng.uniform(-h/2-60,h/2+60,n)],1)
    stripe=(np.floor((P[:,0]+430)/430).astype(int)%2)*2-1.   # mowing stripes lean the blades
    ang=rng.normal(np.where(stripe>0,.5*np.pi,-.5*np.pi),.75); L_=rng.gamma(9,4.6,n)*1.0; wd=rng.normal(3.1,.5,n).clip(1.7,5); lean=rng.normal(.62,.25,n).clip(.05,1.35); curl=rng.normal(.55,.35,n); tw=rng.normal(0,.5,n)
    d=np.stack([np.cos(ang),np.sin(ang)],1); V=np.zeros((n,2*(S+1),3),np.float32); pos=np.zeros((n,3)); pos[:,:2]=P; a=lean*.35
    for k in range(S+1):
        t=k/S; ww=wd*(1-t**2.2)*.5+.12; side=ang+np.pi/2+tw*t; sx=np.stack([np.cos(side),np.sin(side),np.zeros(n)],1); V[:,2*k]=pos-sx*ww[:,None]; V[:,2*k+1]=pos+sx*ww[:,None]; V[:,2*k:2*k+2,2]+=0
        a=a+curl/S+lean*.65/S; st=L_/S; pos=pos+np.concatenate([d*(np.sin(a)*st)[:,None],(np.cos(a)*st)[:,None]],1)
    base=np.arange(n)[:,None]*2*(S+1); F=np.concatenate([base+np.array([[2*k,2*k+1,2*k+3,2*k+2]]) for k in range(S)],0)
    hue=rng.random(n); c0=np.array([.030,.105,.012]); c1=np.array([.085,.205,.022]); c2=np.array([.24,.25,.075]); col=c0+(c1-c0)*hue[:,None]; dry=rng.random(n)<.05; col[dry]=c2*(.6+.5*rng.random((dry.sum(),1))); col=np.repeat(col[:,None],2*(S+1),1); tt=np.repeat(np.arange(S+1)/S,2)[None,:,None]; col=col*(.45+.75*tt)
    # chalk: a line and a corner arc painted on the tips
    X=V[...,0]; Y=V[...,1]; line=np.abs(X+392)<34; ch=line&(V[...,2]>6+6*rng.random((n,1))); wh=np.array([.80,.80,.77]); col=np.where(ch[...,None],wh*(.82+.3*rng.random((n,1,1))),col)
    mesh('g',V.reshape(-1,3),F,m,col.reshape(-1,3)); s=bpy.data.materials.new('soil'); s.use_nodes=True; s.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.018,.022,.008,1); s.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=1
    bpy.ops.mesh.primitive_plane_add(size=6000); bpy.context.object.data.materials.append(s)
    shoot(sc,'grass_amb',True); sc.world.node_tree.nodes['Background'].inputs[1].default_value=0; sun(sc,math.pi/.69,1.6); shoot(sc,'grass_sun',True)
def sand(w=3100,h=860,ppu=1.45,spp=110):
    sc=reset(w,h,ppu,spp); rng=np.random.default_rng(9); q=1.5; nx,ny=int(w/q)+60,int(h/q)+60; x=(np.arange(nx)-nx/2)*q; y=(np.arange(ny)-ny/2)*q; Z=np.zeros((ny,nx),np.float32)
    def noise(sc_,sd):
        r=np.random.default_rng(sd); per=max(1,round(w/sc_)); gy=int(ny*q/sc_)+3; g=r.random((gy,per)).astype(np.float32); u=((np.arange(nx)-nx/2)*q/w*per)%per; v=(np.arange(ny)*q/sc_); i=u.astype(int)%per; j=v.astype(int); a=u-np.floor(u); b=v-j; i1=(i+1)%per; a=a*a*(3-2*a); b=b*b*(3-2*b); return (g[j][:,i]*(1-a)+g[j][:,i1]*a)*(1-b)[:,None]+(g[j+1][:,i]*(1-a)+g[j+1][:,i1]*a)*b[:,None]
    wob=(noise(260,1)-.5)*16+(noise(60,2)-.5)*5; yy=y[:,None]+wob; ph=(yy/13.)%1; ridge=np.where(ph<.62,np.sin(ph/.62*np.pi),0)*4.4*(.55+.9*noise(34,3)); Z+=ridge+(noise(420,4)-.5)*10+(noise(9,5)-.5)*2.6+(noise(4,6)-.5)*2.4+(noise(2,7)-.5)*1.5
    V=np.stack([np.broadcast_to(x,Z.shape),np.broadcast_to(y[:,None],Z.shape),Z],-1).reshape(-1,3); i=(np.arange(ny-1)[:,None]*nx+np.arange(nx-1)[None]).ravel(); F=np.stack([i,i+1,i+nx+1,i+nx],1)
    base=np.array([.43,.27,.155]); v=(.72+.42*noise(140,8)+.22*(noise(2,9)-.5)+.10*(Z/8))[...,None]; col=(base*v).reshape(-1,3).clip(0,1); m=bpy.data.materials.new('sand'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; at=N.new('ShaderNodeVertexColor'); at.layer_name='Col'; L.new(at.outputs[0],N['Principled BSDF'].inputs['Base Color']); N['Principled BSDF'].inputs['Roughness'].default_value=.95; mesh('s',V,F,m,col)
    # loose clods
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1); ic=bpy.context.object; iv=np.array([v.co for v in ic.data.vertices]); f=np.array([p.vertices[:] for p in ic.data.polygons]); bpy.data.objects.remove(ic); n=9000; R=rng.gamma(2.2,1.05,n).clip(.8,8); PX=rng.uniform(-w/2,w/2,n); PY=rng.uniform(-h/2,h/2,n); e=np.abs(PX)>w/2-30; PX=np.concatenate([PX,PX[e]-np.sign(PX[e])*w]); PY=np.concatenate([PY,PY[e]]); R=np.concatenate([R,R[e]]); n=len(PX); J=iv[None]*(1+rng.normal(0,.22,(n,len(iv),1)))*R[:,None,None]*np.stack([rng.uniform(.7,1.2,n),rng.uniform(.7,1.2,n),rng.uniform(.5,.8,n)],1)[:,None]; zi=Z[((PY/q+ny/2).astype(int)).clip(0,ny-1),((PX/q+nx/2).astype(int)).clip(0,nx-1)]; J+=np.stack([PX,PY,zi+R*.2],1)[:,None]; c=np.repeat((base*rng.uniform(.55,1.1,(n,1)))[:,None],len(iv),1); mesh('c',J.reshape(-1,3),(f[None]+np.arange(n)[:,None,None]*len(iv)).reshape(-1,3),m,c.reshape(-1,3))
    shoot(sc,'sand_amb',True); sc.world.node_tree.nodes['Background'].inputs[1].default_value=0; sun(sc,math.pi/.69,1.6); shoot(sc,'sand_sun',True)
def court(w=1760,h=1000,ppu=2.0,spp=48):
    # maple strips: albedo, and a height/roughness pass for the varnish
    sc=reset(w,h,ppu,spp); rng=np.random.default_rng(21); pw=25.; V=[];F=[];C=[];U=[];k=0; rows=int(h/pw)+3
    m=bpy.data.materials.new('maple'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; out=N['Material Output']; N.remove(N['Principled BSDF']); em=N.new('ShaderNodeEmission'); at=N.new('ShaderNodeVertexColor'); at.layer_name='Col'; sp=N.new('ShaderNodeSeparateColor'); L.new(at.outputs[0],sp.inputs[0])
    tc=N.new('ShaderNodeNewGeometry'); cb=N.new('ShaderNodeCombineXYZ'); L.new(sp.outputs[1],cb.inputs[2]); mul=N.new('ShaderNodeVectorMath'); mul.operation='MULTIPLY'; mul.inputs[1].default_value=(.0036,.105,1); L.new(tc.outputs['Position'],mul.inputs[0]); sc2=N.new('ShaderNodeVectorMath'); sc2.operation='SCALE'; sc2.inputs[3].default_value=40; L.new(cb.outputs[0],sc2.inputs[0]); ad=N.new('ShaderNodeVectorMath'); L.new(mul.outputs[0],ad.inputs[0]); L.new(sc2.outputs[0],ad.inputs[1])
    n1=N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=1.0; n1.inputs['Detail'].default_value=9; n1.inputs['Roughness'].default_value=.62; n1.inputs['Distortion'].default_value=1.1; L.new(ad.outputs[0],n1.inputs['Vector']); wv=N.new('ShaderNodeTexWave'); wv.bands_direction='Y'; wv.inputs['Scale'].default_value=.55; wv.inputs['Distortion'].default_value=11; wv.inputs['Detail'].default_value=4; wv.inputs['Detail Scale'].default_value=1.4; L.new(ad.outputs[0],wv.inputs['Vector'])
    f2=N.new('ShaderNodeVectorMath'); f2.operation='MULTIPLY'; f2.inputs[1].default_value=(.03,1.1,1); L.new(tc.outputs['Position'],f2.inputs[0]); n2=N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=1; n2.inputs['Detail'].default_value=5; L.new(f2.outputs[0],n2.inputs['Vector'])
    r=N.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.24; e[0].color=(.47,.27,.125,1); e[1].position=.80; e[1].color=(.68,.455,.25,1); x=e.new(.5); x.color=(.60,.38,.195,1); mxf=N.new('ShaderNodeMix'); mxf.inputs[0].default_value=.15; L.new(n1.outputs['Fac'],mxf.inputs[2]); L.new(wv.outputs['Fac'],mxf.inputs[3]); L.new(mxf.outputs[0],r.inputs[0])
    hs=N.new('ShaderNodeHueSaturation'); L.new(r.outputs[0],hs.inputs['Color']); mr=N.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value=.78; mr.inputs['To Max'].default_value=1.10; L.new(sp.outputs[0],mr.inputs[0]); L.new(mr.outputs[0],hs.inputs['Value']); por=N.new('ShaderNodeMapRange'); por.inputs['From Min'].default_value=.30; por.inputs['From Max'].default_value=.47; por.inputs['To Min'].default_value=.80; L.new(n2.outputs['Fac'],por.inputs[0]); mm=N.new('ShaderNodeMix'); mm.data_type='RGBA'; mm.blend_type='MULTIPLY'; mm.inputs[0].default_value=1; L.new(hs.outputs[0],mm.inputs[6]); L.new(por.outputs[0],mm.inputs[7]); gap=N.new('ShaderNodeMix'); gap.data_type='RGBA'; L.new(sp.outputs[2],gap.inputs[0]); gap.inputs[7].default_value=(.055,.028,.012,1); L.new(mm.outputs[2],gap.inputs[6]); L.new(gap.outputs[2],em.inputs[0]); L.new(em.outputs[0],out.inputs['Surface'])
    g=.55
    for j in range(rows):
        y=-h/2-pw+j*pw; x_=-w/2-rng.uniform(0,300)
        while x_<w/2+20:
            l=rng.uniform(230,620); a,b=rng.random(),rng.random()
            for (x0,x1,y0,y1,z,c) in [(x_+g,x_+l-g,y+g,y+pw-g,1,0),(x_,x_+l,y,y+pw,0,1)]:
                V+= [(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)]; F.append((k,k+1,k+2,k+3)); C+=[(a,b,c)]*4; k+=4
            x_+=l
    mesh('m',np.array(V),np.array(F),m,np.array(C),False); shoot(sc,'court_alb',True)
T=os.environ.get('T') or globals().get('TASK','')
{'grass':grass,'sand':sand,'court':court}[T]()
