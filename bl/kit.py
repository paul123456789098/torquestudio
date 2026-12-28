# Obra Gris Blender kit. Site coordinates: x right, y up, z toward the viewer of shaft A. Blender: X=x, Y=-z, Z=y.
import bpy, bmesh, math, os, sys, json, time
import numpy as np
from mathutils import Vector, Matrix
ROOT=os.environ.get('OG_ROOT') or os.path.expanduser('~/claude-blend/assets/re_obragris')
OUT=os.environ.get('OG_OUT') or os.path.expanduser('~/claude-blend/out/re_obragris')
os.makedirs(OUT,exist_ok=True)
def P(x,y,z): return Vector((x,-z,y))
def unP(v): return (v[0],v[2],-v[1])
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); MATS.clear()
def gpu(spp=128):
    sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=spp
    try:
        p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices()
        for d in p.devices: d.use=(d.type=='METAL')
        sc.cycles.device='GPU'
    except Exception as e: sc.cycles.device='CPU'; print('cpu',e)
def link(o,col=None): (col or bpy.context.scene.collection).objects.link(o); return o
MATS={}
MATDEF={'board':dict(base='board'),'panel':dict(base='panel'),'panelR':dict(base='panel'),'cast':dict(base='panel'),'floor':dict(base='floor'),'cut':dict(base='cut'),'terrazzo':dict(base='cut',rough=.14,bump=0),
 'gravel':dict(base='gravel'),'earth':dict(base='earth'),'lime':dict(base='lime'),'plaster':dict(base='plaster'),'ply':dict(base='ply'),'oak':dict(base='oak'),'oakY':dict(color=(.40,.245,.125),rough=.5),'oakX':dict(color=(.40,.245,.125),rough=.5),'oakZ':dict(color=(.40,.245,.125),rough=.5),
 'pine':dict(color=(.47,.31,.16),rough=.75),'pineX':dict(color=(.47,.31,.16),rough=.75),'pineZ':dict(color=(.47,.31,.16),rough=.75),'blind':dict(base='floor',tint=(1.05,1.04,1.02),rough=.9),
 'steel':dict(color=(.30,.305,.31),rough=.42,metal=1),'zinc':dict(color=(.55,.56,.57),rough=.42,metal=1),'brass':dict(color=(.72,.50,.22),rough=.28,metal=1),'rust':dict(color=(.17,.075,.036),rough=.8),'redpaint':dict(color=(.42,.055,.025),rough=.45),'black':dict(color=(.02,.02,.021),rough=.5),
 'rope':dict(color=(.75,.60,.10),rough=.8),'paint':dict(color=(.70,.69,.66),rough=.5),'white':dict(color=(.72,.71,.69),rough=.6),'glass':dict(color=(.02,.024,.026),rough=.06),'linen':dict(color=(.55,.42,.28),rough=.9),'brick':dict(color=(.43,.23,.115),rough=.85),'rubble':dict(color=(.40,.35,.27),rough=.95),'tile':dict(color=(.40,.165,.075),rough=.8),'green':dict(color=(.085,.13,.095),rough=.55),'sand':dict(color=(.42,.35,.24),rough=.95),'pool':dict(color=(.05,.17,.19),rough=.08),'boardS':dict(color=(.40,.385,.36),rough=.8),'ochre':dict(color=(.58,.36,.10),rough=.9),'clay':dict(color=(.42,.17,.10),rough=.9),'larch':dict(color=(.36,.21,.11),rough=.7),
 'bark':dict(color=(.20,.17,.14),rough=.9),'leaf':dict(color=(.085,.11,.055),rough=.45),'grass':dict(color=(.30,.25,.11),rough=.7),
 'soil':dict(color=(.13,.10,.075),rough=1),'sea':dict(color=(.010,.045,.09),rough=.15),'hill':dict(color=(.16,.15,.11),rough=1),'block':dict(color=(.40,.39,.37),rough=.9)}
def M(name): return mat(name,**MATDEF[name])
TILE={'board':2.048,'panel':2.4,'floor':3.2,'cut':.8,'gravel':1.2,'earth':2.4,'lime':1.6,'plaster':.4,'ply':1.2,'oak':1.2}
def tex(name,cs):
    p=f'{ROOT}/tex/{name}'; p=p+('.png' if os.path.exists(p+'.png') else '.jpg'); im=bpy.data.images.load(p,check_existing=True); im.colorspace_settings.name=cs; return im
def mat(name,base=None,tint=(1,1,1),rough=None,metal=0,bump=1.0,color=None):
    """name = id used in the browser too; base = texture set, or plain colour"""
    if name in MATS: return MATS[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; N,L=nt.nodes,nt.links; b=N['Principled BSDF']; b.inputs['Metallic'].default_value=metal
    if base:
        g=N.new('ShaderNodeNewGeometry'); mp=N.new('ShaderNodeVectorMath'); mp.operation='SCALE'; mp.inputs['Scale'].default_value=1/TILE[base]; L.new(g.outputs['Position'],mp.inputs[0])
        def im(k,cs):
            t=N.new('ShaderNodeTexImage'); t.image=tex(base+k,cs); t.projection='BOX'; t.projection_blend=0; L.new(mp.outputs[0],t.inputs[0]); return t
        a=im('_a','sRGB'); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; L.new(a.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(*tint,1); L.new(mx.outputs[2],b.inputs['Base Color'])
        nr=im('_n','Non-Color'); s=N.new('ShaderNodeSeparateColor'); L.new(nr.outputs[0],s.inputs[0])
        if rough is None: L.new(s.outputs[2],b.inputs['Roughness'])
        else: b.inputs['Roughness'].default_value=rough
        if bump:
            h=im('_h','Non-Color'); bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=1; bp.inputs['Distance'].default_value=.011*bump; L.new(h.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal'])
    else:
        b.inputs['Base Color'].default_value=(*(color or tint),1); b.inputs['Roughness'].default_value=.6 if rough is None else rough
    MATS[name]=m; return m
def mesh(name,verts,faces,m=None,smooth=False):
    me=bpy.data.meshes.new(name); me.from_pydata([P(*v) for v in verts],[],faces); me.validate(); o=link(bpy.data.objects.new(name,me))
    if m: me.materials.append(m)
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    if smooth:
        for p in me.polygons: p.use_smooth=True
    return o
def box(name,x0,x1,y0,y1,z0,z1,m=None,ch=0.0):
    v=[(x,y,z) for x in (x0,x1) for y in (y0,y1) for z in (z0,z1)]
    f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    o=mesh(name,v,f,m)
    if ch: chamfer(o,ch)
    return o
def sel(o):
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
def apply(o):
    sel(o)
    for md in list(o.modifiers): bpy.ops.object.modifier_apply(modifier=md.name)
    return o
def paint(o,pred,name):
    """give the faces chosen by pred(center,normal) another material"""
    me=o.data; names=[m.name.split('.')[0] for m in me.materials]
    if name not in names: me.materials.append(M(name)); names.append(name)
    k=names.index(name)
    for p in me.polygons:
        if pred(unP(p.center),unP(p.normal)): p.material_index=k
    return o
def cut(o,cutters):
    if not isinstance(cutters,(list,tuple)): cutters=[cutters]
    for c in cutters:
        c.data.materials.clear(); c.data.materials.append(o.data.materials[0])
        md=o.modifiers.new('b','BOOLEAN'); md.operation='DIFFERENCE'; md.object=c; md.solver='EXACT'; apply(o); bpy.data.objects.remove(c,do_unlink=True)
    return o
def union(o,others):
    for c in others:
        md=o.modifiers.new('b','BOOLEAN'); md.operation='UNION'; md.object=c; md.solver='EXACT'; apply(o); bpy.data.objects.remove(c,do_unlink=True)
    return o
def chamfer(o,w=.012,seg=1,ang=35):
    md=o.modifiers.new('ch','BEVEL'); md.width=w; md.segments=seg; md.limit_method='ANGLE'; md.angle_limit=math.radians(ang); md.miter_outer='MITER_SHARP'; md.use_clamp_overlap=True; return apply(o)
def slab_poly(name,geom,y0,y1,xf,m=None):
    """extrude a shapely geometry (plan or elevation). xf(u,v,t)->site xyz with t in 0..1 through the thickness"""
    from shapely.geometry.polygon import orient
    vs=[];fs=[]; bm=bmesh.new()
    gs=list(geom.geoms) if hasattr(geom,'geoms') else [geom]
    import mapbox_earcut as ec
    for g in gs:
        g=orient(g); rings=[list(g.exterior.coords)[:-1]]+[list(r.coords)[:-1] for r in g.interiors]; pts=[p for r in rings for p in r]; ends=np.cumsum([len(r) for r in rings]).astype(np.uint32)
        tri=ec.triangulate_float64(np.array(pts,np.float64)[:,:2],ends).reshape(-1,3); base=len(vs); n=len(pts)
        for t in (0,1): vs+= [xf(p[0],p[1],t) for p in pts]
        for a,b,c in tri: fs.append((base+a,base+b,base+c)); fs.append((base+n+c,base+n+b,base+n+a))
        i0=0
        for r in rings:
            k=len(r)
            for i in range(k): a=base+i0+i; b=base+i0+(i+1)%k; fs.append((a,b,b+n,a+n))
            i0+=k
    return mesh(name,vs,fs,m)
def camera(eye,look,fov_v=53.13,shift_y=0.0,rx=1512,ry=827,roll=0):
    c=bpy.data.cameras.new('cam'); o=link(bpy.data.objects.new('cam',c)); o.location=P(*eye); d=P(*look)-P(*eye); o.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
    c.sensor_fit='VERTICAL'; c.sensor_height=24; c.lens=12/math.tan(math.radians(fov_v)/2); c.shift_y=shift_y; c.clip_end=5000; c.clip_start=.02
    sc=bpy.context.scene; sc.camera=o; sc.render.resolution_x=rx; sc.render.resolution_y=ry; return o
def sun_dir(az,el):
    """direction TO the sun in site coords. az 0 = from the viewer of shaft A (+z), 90 = from the left (-x), 180 = from behind the building (-z)"""
    a,e=math.radians(az),math.radians(el); return (-math.sin(a)*math.cos(e),math.sin(e),math.cos(a)*math.cos(e))
SUN=None
def sun(az,el,power=5.0,color=(1,.90,.76)):
    global SUN
    l=bpy.data.lights.new('sun','SUN'); l.angle=math.radians(.53); l.energy=power; l.color=color; o=link(bpy.data.objects.new('sun',l)); d=P(*sun_dir(az,el)); o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); SUN=o; return o
def sky(az,el,strength=.085,dust=.6,ozone=2.2):
    sc=bpy.context.scene; w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']; s=nt.nodes.new('ShaderNodeTexSky')
    for t in ('MULTIPLE_SCATTERING','NISHITA'):
        try: s.sky_type=t; break
        except Exception: pass
    s.sun_disc=False; s.sun_elevation=math.radians(el); d=P(*sun_dir(az,el)); s.sun_rotation=math.atan2(d.x,d.y)
    for k,v in (('altitude',50),('air_density',1.0),('dust_density',dust),('aerosol_density',dust),('ozone_density',ozone)):
        try: setattr(s,k,v)
        except Exception: pass
    nt.links.new(s.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=strength; return s
def render(name,scale=100,spp=None,exposure=0.0,look='None',view='AgX',fmt='JPEG'):
    sc=bpy.context.scene; sc.render.resolution_percentage=scale; sc.cycles.use_denoising=True; sc.view_settings.view_transform=view
    try: sc.view_settings.look=look
    except Exception: pass
    sc.view_settings.exposure=exposure; sc.cycles.max_bounces=10; sc.cycles.diffuse_bounces=6
    if spp: sc.cycles.samples=spp
    sc.render.image_settings.file_format=fmt; sc.render.image_settings.quality=93
    sc.render.filepath=f'{OUT}/{name}'+('.jpg' if fmt=='JPEG' else '.png'); t=time.time(); bpy.ops.render.render(write_still=True); print('RENDER',name,round(time.time()-t,1),'s')
