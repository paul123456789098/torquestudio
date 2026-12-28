# shared helpers for re_spille (units: cm; x right, z up, -y toward the viewer; the wall is the plane y=0)
import bpy, bmesh, math, os, sys, random
from mathutils import Vector, Matrix
BASE=os.path.expanduser('~/claude-blend'); AS=BASE+'/assets/re_spille'; OUT=BASE+'/out/re_spille'
os.makedirs(OUT,exist_ok=True)
D=bpy.data; C=bpy.context
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def gpu(spp=128,denoise=True):
    sc=bpy.context.scene; sc.render.engine='CYCLES'; global LOCAL; LOCAL=False
    try:
        p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices()
        for d in p.devices: d.use=(d.type=='METAL')
        sc.cycles.device='GPU'
    except Exception as e: sc.cycles.device='CPU'; LOCAL=True; print('CPU run')
    sc.cycles.samples=spp; sc.cycles.use_denoising=denoise
    sc.cycles.max_bounces=10; sc.cycles.transmission_bounces=10; sc.cycles.glossy_bounces=6; sc.cycles.diffuse_bounces=5
    sc.view_settings.view_transform='AgX'
    try: sc.view_settings.look='None'
    except Exception: pass
    return sc
def link(o,col=None):
    (col or bpy.context.scene.collection).objects.link(o); return o
def sel(*os_):
    bpy.ops.object.select_all(action='DESELECT')
    for o in os_: o.select_set(True)
    bpy.context.view_layer.objects.active=os_[0]
def apply(o):
    sel(o)
    for m in list(o.modifiers): bpy.ops.object.modifier_apply(modifier=m.name)
    return o
def smooth(o,ang=35):
    sel(o)
    try: bpy.ops.object.shade_smooth_by_angle(angle=math.radians(ang))
    except Exception: bpy.ops.object.shade_smooth()
    return o
_mats={}
def M(name,col=(.8,.8,.8),metal=0,rough=.4,emit=None,es=0,trans=0,ior=1.5,coat=0):
    if name in _mats:
        try: _mats[name].name; return _mats[name]
        except ReferenceError: pass
    m=D.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Metallic'].default_value=metal; b.inputs['Roughness'].default_value=rough
    b.inputs['IOR'].default_value=ior; b.inputs['Transmission Weight'].default_value=trans; b.inputs['Coat Weight'].default_value=coat
    if emit: b.inputs['Emission Color'].default_value=(*emit,1); b.inputs['Emission Strength'].default_value=es
    _mats[name]=m; return m
def newmats(): _mats.clear()
def box(name,size,loc=(0,0,0),bev=0,seg=3,mat=None,ang=35):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object; o.name=name; o.scale=size; bpy.ops.object.transform_apply(location=False,scale=True)
    if bev:
        md=o.modifiers.new('b','BEVEL'); md.width=bev; md.segments=seg; md.limit_method='ANGLE'; apply(o)
    if mat: o.data.materials.append(mat)
    return smooth(o,ang)
def cyl(name,r,h,loc=(0,0,0),rot=(0,0,0),bev=0,v=64,seg=3,mat=None,ang=35):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,vertices=v,location=loc,rotation=rot); o=bpy.context.object; o.name=name
    if bev:
        md=o.modifiers.new('b','BEVEL'); md.width=bev; md.segments=seg; md.limit_method='ANGLE'; md.angle_limit=math.radians(50); apply(o)
    if mat: o.data.materials.append(mat)
    return smooth(o,ang)
def sphere(name,r,loc=(0,0,0),mat=None,seg=48,rings=24):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=loc,segments=seg,ring_count=rings); o=bpy.context.object; o.name=name
    if mat: o.data.materials.append(mat)
    bpy.ops.object.shade_smooth(); return o
def lathe(name,prof,seg=96,loc=(0,0,0),axis='Y',mat=None,ang=30,close=False):
    """prof: list of (r, t); axis 'Y': t grows toward the viewer (-y). r=0 points are merged"""
    bm=bmesh.new(); rings=[]
    for r,t in prof:
        if r<=1e-6: rings.append([bm.verts.new((0,-t,0))]); continue
        rings.append([bm.verts.new((r*math.cos(2*math.pi*i/seg),-t,r*math.sin(2*math.pi*i/seg))) for i in range(seg)])
    pairs=list(zip(rings[:-1],rings[1:]))
    if close: pairs.append((rings[-1],rings[0]))
    for a,b in pairs:
        if len(a)==1 and len(b)==1: continue
        for i in range(seg):
            j=(i+1)%seg
            if len(a)==1: f=(a[0],b[j],b[i])
            elif len(b)==1: f=(a[i],a[j],b[0])
            else: f=(a[i],a[j],b[j],b[i])
            try: bm.faces.new(f)
            except ValueError: pass
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    me=D.meshes.new(name); bm.to_mesh(me); bm.free(); o=link(D.objects.new(name,me)); o.location=loc
    if axis=='X': o.rotation_euler=(0,0,math.radians(90))
    if axis=='Z': o.rotation_euler=(math.radians(-90),0,0)
    if mat: me.materials.append(mat)
    return smooth(o,ang)
def rr(w,h,r,n=12,cx=0,cy=0):
    if not isinstance(r,(tuple,list)): r=(r,r,r,r)   # tr, tl, bl, br
    pts=[]
    for k,(sx,sy) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
        rk=min(r[k],w/2-1e-4,h/2-1e-4)
        if rk<=1e-5: pts.append((cx+sx*w/2,cy+sy*h/2)); continue
        ox,oy=cx+sx*(w/2-rk),cy+sy*(h/2-rk); a0=[0,90,180,270][k]
        for i in range(n+1): a=math.radians(a0+90*i/n); pts.append((ox+math.cos(a)*rk,oy+math.sin(a)*rk))
    return pts
def circ(r,n=64,cx=0,cy=0): return [(cx+math.cos(2*math.pi*i/n)*r,cy+math.sin(2*math.pi*i/n)*r) for i in range(n)]
def slab(name,pts,depth,bev=0,holes=(),y=0,mat=None,seg=3,ang=30):
    """outline in the wall plane (x,z), extruded toward the viewer: back face at y, front at y-depth"""
    cu=D.curves.new(name,'CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=max(depth/2-bev,1e-4); cu.bevel_depth=bev; cu.bevel_resolution=seg
    if bev: cu.offset=-bev
    for P in [pts,*holes]:
        s=cu.splines.new('POLY'); s.points.add(len(P)-1)
        for p,(x,z) in zip(s.points,P): p.co=(x,z,0,1)
        s.use_cyclic_u=True
    o=link(D.objects.new(name,cu)); sel(o); bpy.ops.object.convert(target='MESH'); o=bpy.context.object
    o.rotation_euler=(math.radians(90),0,0); o.location=(0,y-depth/2,0); bpy.ops.object.transform_apply(location=True,rotation=True)
    if mat: o.data.materials.append(mat)
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-4); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free()
    return smooth(o,ang)
def tube(name,pts,r,mat=None,res=6,smoothcurve=False,cyclic=False):
    cu=D.curves.new(name,'CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=res; cu.use_fill_caps=True
    s=cu.splines.new('NURBS' if smoothcurve else 'POLY'); s.points.add(len(pts)-1)
    for p,c in zip(s.points,pts): p.co=(*c,1)
    if smoothcurve: s.order_u=4; s.use_endpoint_u=True; cu.resolution_u=8
    s.use_cyclic_u=cyclic
    o=link(D.objects.new(name,cu)); sel(o); bpy.ops.object.convert(target='MESH'); o=bpy.context.object
    if mat: o.data.materials.append(mat)
    return smooth(o,60)
def text(name,s,size,depth=0,font=None,align='CENTER',mat=None,bev=0,y=0):
    cu=D.curves.new(name,'FONT'); cu.body=s; cu.size=size; cu.extrude=depth/2; cu.bevel_depth=bev; cu.align_x=align; cu.align_y='CENTER'
    if font: cu.font=D.fonts.load(AS+'/'+font)
    o=link(D.objects.new(name,cu)); sel(o); bpy.ops.object.convert(target='MESH'); o=bpy.context.object
    o.rotation_euler=(math.radians(90),0,0); bpy.ops.object.transform_apply(rotation=True); o.location=(0,y,0)
    if mat: o.data.materials.append(mat)
    return smooth(o,25)
def boolean(o,cutters,op='DIFFERENCE'):
    if not isinstance(cutters,(list,tuple)): cutters=[cutters]
    for c in cutters:
        if len(o.data.materials) and not len(c.data.materials): c.data.materials.append(o.data.materials[0])
        md=o.modifiers.new('bo','BOOLEAN'); md.object=c; md.operation=op; md.solver='EXACT'
    apply(o)
    for c in cutters: D.objects.remove(c)
    md=o.modifiers.new('wn','WEIGHTED_NORMAL'); md.name='wn'; md.keep_sharp=True; md.weight=100; apply(o)
    return o
def dup(o,loc=None,rot=None,scale=None,linked=True,name=None):
    n=o.copy()
    if not linked: n.data=o.data.copy()
    link(n)
    if name: n.name=name
    if loc is not None: n.location=loc
    if rot is not None: n.rotation_euler=rot
    if scale is not None: n.scale=scale
    return n
def join(objs,name=None):
    objs=[o for o in objs if o]
    for o in objs:
        if o.data.users>1: o.data=o.data.copy()
    sel(*objs); 
    for o in objs:
        pass
    if len(objs)>1: bpy.ops.object.join()
    o=bpy.context.object; bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    if name: o.name=name; o.data.name=name
    return o
def area(name,loc,target,size,energy,col=(1,1,1),spread=None):
    l=D.lights.new(name,'AREA'); l.shape='RECTANGLE'; l.size=size[0]; l.size_y=size[1]; l.energy=energy; l.color=col
    if spread: l.spread=math.radians(spread)
    o=link(D.objects.new(name,l)); o.location=loc; o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def cam(loc,target,lens=50,clip=100000):
    c=D.cameras.new('cam'); c.lens=lens; c.clip_end=clip; c.clip_start=.1
    o=link(D.objects.new('cam',c)); o.location=loc; o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=o; return o
def render(path,w,h,fmt='PNG',transparent=False):
    sc=bpy.context.scene; sc.render.resolution_x=w; sc.render.resolution_y=h; sc.render.resolution_percentage=100; sc.render.film_transparent=transparent
    sc.render.image_settings.file_format=fmt
    if fmt=='OPEN_EXR': sc.render.image_settings.color_depth='16'; sc.render.image_settings.exr_codec='DWAA'
    if fmt=='JPEG': sc.render.image_settings.quality=90
    sc.render.filepath=path; bpy.ops.render.render(write_still=True); print('RENDERED',path,flush=True)

# ---------- export: parts -> one atlas (occlusion, edges, dirt) + raw buffers ----------
import numpy as np, json
def boxuv(o,name='UVMap'):
    me=o.data; uv=me.uv_layers.get(name) or me.uv_layers.new(name=name); mw=o.matrix_world
    n=len(me.loops); co=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); vi=np.empty(n,np.int32); me.loops.foreach_get('vertex_index',vi)
    fn=np.empty(len(me.polygons)*3,np.float32); me.polygons.foreach_get('normal',fn); fn=np.abs(fn.reshape(-1,3)); ls=np.empty(len(me.polygons),np.int32); lt=np.empty(len(me.polygons),np.int32); me.polygons.foreach_get('loop_start',ls); me.polygons.foreach_get('loop_total',lt)
    fi=np.repeat(np.arange(len(me.polygons)),lt); ax=np.argmax(fn,1)[fi]; p=co[vi]; u=np.where(ax==0,p[:,1],p[:,0]); v=np.where(ax==1,p[:,2],np.where(ax==2,p[:,1],p[:,2])); uv.data.foreach_set('uv',np.stack([u,v],1).astype(np.float32).ravel())
def sweep(name,path,prof,mat=None,ang=40,closed=True):
    """path: [(x,z,nx,nz)] closed outline with outward normals, prof: closed polygon [(n,y)] ; uv in cm, u along the path"""
    bm=bmesh.new(); uvl=bm.loops.layers.uv.new('UVMap'); rings=[[bm.verts.new((x-nx*n,y,z-nz*n)) for n,y in prof] for x,z,nx,nz in path]
    S=[0]; 
    for a,b in zip(path,path[1:]+path[:1]): S.append(S[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
    T=[0]
    for a,b in zip(prof,prof[1:]+prof[:1]): T.append(T[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
    m=len(path); k=len(prof)
    for i in range(m if closed else m-1):
        j=(i+1)%m
        for q in range(k):
            r=(q+1)%k; f=bm.faces.new((rings[i][q],rings[i][r],rings[j][r],rings[j][q]))
            for l,uvv in zip(f.loops,((S[i],T[q]),(S[i],T[q+1]),(S[i+1],T[q+1]),(S[i+1],T[q]))): l[uvl].uv=uvv
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=D.meshes.new(name); bm.to_mesh(me); bm.free(); o=link(D.objects.new(name,me)); o['uvok']=1
    if mat: me.materials.append(mat)
    return smooth(o,ang)
def rrpath(w,h,r,n=16):
    out=[]; 
    if not isinstance(r,(tuple,list)): r=(r,r,r,r)
    for k,(sx,sz) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
        rk=r[k]; ox,oz=sx*(w/2-rk),sz*(h/2-rk); a0=[0,90,180,270][k]
        for i in range(n+1): a=math.radians(a0+90*i/n); out.append((ox+math.cos(a)*rk,oz+math.sin(a)*rk,math.cos(a),math.sin(a)))
    # split the straight runs so the grain texture stays even
    res=[]
    for a,b in zip(out,out[1:]+out[:1]):
        res.append(a); L=math.hypot(b[0]-a[0],b[1]-a[1]); m=int(L//8)
        for i in range(1,m+1): t=i/(m+1); res.append((a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2],a[3]))
    return res
def wallbake(asset,o,M=34,res=256,dist=42,spp=96):
    """soft contact shade that the object leaves on the wall behind it: a plane on y=0, M cm wider than the object"""
    bb=[o.matrix_world@Vector(c) for c in o.bound_box]; x0=min(p.x for p in bb)-M; x1=max(p.x for p in bb)+M; z0=min(p.z for p in bb)-M; z1=max(p.z for p in bb)+M
    me=D.meshes.new('wp'); me.from_pydata([(x0,0,z0),(x1,0,z0),(x1,0,z1),(x0,0,z1)],[],[(0,1,2,3)]); uv=me.uv_layers.new(name='UVMap'); 
    for l,q in zip(uv.data,((0,0),(1,0),(1,1),(0,1))): l.uv=q
    p=link(D.objects.new('wp',me)); m=D.materials.new('wb'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; N.clear(); out=N.new('ShaderNodeOutputMaterial'); em=N.new('ShaderNodeEmission'); ao=N.new('ShaderNodeAmbientOcclusion'); ao.samples=16; ao.inputs['Distance'].default_value=dist; L.new(ao.outputs['AO'],em.inputs[0]); L.new(em.outputs[0],out.inputs[0]); me.materials.append(m)
    w=x1-x0; h=z1-z0; W,H=(res,max(8,round(res*h/w))) if w>h else (max(8,round(res*w/h)),res); img=D.images.new(asset+'_w',W,H); img.colorspace_settings.name='Non-Color'; tn=N.new('ShaderNodeTexImage'); tn.image=img; N.active=tn; sel(p); sc=bpy.context.scene; k=sc.cycles.samples; sc.cycles.samples=spp; bpy.ops.object.bake(type='EMIT',margin=0,use_clear=True); img.filepath_raw=OUT+f'/{asset}_wall.png'; img.file_format='PNG'; img.save(); sc.cycles.samples=k; D.objects.remove(p); return [x0,z0,x1,z1]
def finish(asset,parts,res=2048,spp=24,ao_dist=30,extra=None,save_blend=False,wall=None,flat=60.):
    """parts: {part name: [objects]}. Joins everything, unwraps an atlas, bakes occlusion / edge / dirt, writes buffers"""
    names=list(parts); objs=[]; matn=[]
    for pi,nm in enumerate(names):
        for o in parts[nm]:
            if o.data.users>1: o.data=o.data.copy()
            sel(o); bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
            if not o.get('uvok'): boxuv(o)
            a=o.data.attributes.new('part','INT','FACE'); a.data.foreach_set('value',[pi]*len(o.data.polygons)); objs.append(o)
    sel(*objs); 
    if len(objs)>1: bpy.ops.object.join()
    o=bpy.context.object; me=o.data; print('TRIS',asset,sum(len(p.vertices)-2 for p in me.polygons),'verts',len(me.vertices),flush=True)
    uv2=me.uv_layers.new(name='AT'); me.uv_layers.active=uv2
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(60),island_margin=0.0006,area_weight=0.0,correct_aspect=True,scale_to_bounds=False)
    try: bpy.ops.uv.pack_islands(margin_method='FRACTION',margin=0.0008,rotate=True,shape_method='AABB')
    except Exception as e: print('pack',e)
    bpy.ops.object.mode_set(mode='OBJECT')
    slots=[m.name.split('.')[0] if m else 'none' for m in me.materials]; print('MATS',slots)
    bk=D.materials.new('bake'); bk.use_nodes=True; N=bk.node_tree.nodes; L=bk.node_tree.links; N.clear(); out=N.new('ShaderNodeOutputMaterial'); em=N.new('ShaderNodeEmission'); cb=N.new('ShaderNodeCombineColor'); L.new(cb.outputs[0],em.inputs[0]); L.new(em.outputs[0],out.inputs[0])
    for i,(d,ins,loc) in enumerate(((ao_dist,False,False),(.35,True,True),(1.6,False,False))):
        ao=N.new('ShaderNodeAmbientOcclusion'); ao.samples=8; ao.inside=ins; ao.only_local=loc; ao.inputs['Distance'].default_value=d; L.new(ao.outputs['AO'],cb.inputs[i])
    img=D.images.new(asset,res,res,float_buffer=False); img.colorspace_settings.name='Non-Color'; tn=N.new('ShaderNodeTexImage'); tn.image=img; N.active=tn
    keep=[m for m in me.materials]
    for i in range(len(me.materials)): me.materials[i]=bk
    sc=bpy.context.scene; sc.cycles.samples=spp; sc.cycles.use_denoising=False; sel(o); sc.render.bake.margin=6
    if not bpy.context.scene.world: bpy.context.scene.world=D.worlds.new('w')
    bpy.ops.object.bake(type='EMIT',margin=6,use_clear=True); img.filepath_raw=OUT+f'/{asset}_ao.png'; img.file_format='PNG'; img.save()
    for i,m in enumerate(keep): me.materials[i]=m
    wr=None
    if wall: wr=wallbake(asset,o,*wall)
    me.calc_loop_triangles(); nt=len(me.loop_triangles); tl=np.empty(nt*3,np.int32); me.loop_triangles.foreach_get('loops',tl); tp=np.empty(nt,np.int32); me.loop_triangles.foreach_get('polygon_index',tp); tm=np.empty(nt,np.int32); me.loop_triangles.foreach_get('material_index',tm)
    nl=len(me.loops); vi=np.empty(nl,np.int32); me.loops.foreach_get('vertex_index',vi); co=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)
    nr=np.empty(nl*3,np.float32); me.corner_normals.foreach_get('vector',nr); nr=nr.reshape(-1,3); u1=np.empty(nl*2,np.float32); me.uv_layers['UVMap'].data.foreach_get('uv',u1); u2=np.empty(nl*2,np.float32); me.uv_layers['AT'].data.foreach_get('uv',u2)
    # flat big faces keep their own normal: no soft gradients from the bevels
    ar=np.empty(len(me.polygons),np.float32); me.polygons.foreach_get('area',ar); fn=np.empty(len(me.polygons)*3,np.float32); me.polygons.foreach_get('normal',fn); fn=fn.reshape(-1,3); lt=np.empty(len(me.polygons),np.int32); me.polygons.foreach_get('loop_total',lt); fi=np.repeat(np.arange(len(me.polygons)),lt); nr=nr.copy(); mk=(ar[fi]>flat); nr[mk]=fn[fi[mk]]
    pa=np.empty(len(me.polygons),np.int32); me.attributes['part'].data.foreach_get('value',pa)
    np.savez_compressed(OUT+f'/{asset}.npz',tl=tl.reshape(-1,3),part=pa[tp],mat=tm,pos=co[vi][:,[0,2,1]]*np.array([1,1,-1],np.float32),nrm=nr[:,[0,2,1]]*np.array([1,1,-1],np.float32),uv=u1.reshape(-1,2),uv2=u2.reshape(-1,2))
    json.dump(dict(parts=names,mats=slots,extra=extra or {},wall=wr),open(OUT+f'/{asset}.json','w')); print('EXPORT',asset,nt,os.path.getsize(OUT+f'/{asset}.npz'),flush=True)
    return o
