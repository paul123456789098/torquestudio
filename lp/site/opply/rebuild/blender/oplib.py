# Opply rebuild: shared modelling helpers. Units: 1 = 10 cm. Z up, products face -Y.
import bpy, bmesh, math, os, sys, random
from mathutils import Vector, Matrix, noise
import numpy as np

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def col(h,a=1):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)+(a,)
def link(o,coll=None):
    (coll or bpy.context.scene.collection).objects.link(o); return o
def sel(o):
    for x in bpy.context.selected_objects: x.select_set(False)
    o.select_set(True); bpy.context.view_layer.objects.active=o
def mesh_obj(name,verts,faces,uvs=None,smooth=True,mat=None):
    me=bpy.data.meshes.new(name); me.from_pydata(verts,[],faces); me.update()
    if uvs is not None:
        l=me.uv_layers.new(name='UVMap'); flat=[c for uv in uvs for c in uv]; l.data.foreach_set('uv',flat)
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    o=bpy.data.objects.new(name,me); link(o)
    if mat: me.materials.append(mat)
    return o
def fillet(pts,seg=8):
    """pts: (r,z,radius). returns polyline with rounded corners"""
    out=[]; n=len(pts)
    for i,p in enumerate(pts):
        x,z=p[0],p[1]; R=p[2] if len(p)>2 else 0
        if R<=0 or i in(0,n-1): out.append((x,z)); continue
        a=Vector((pts[i-1][0]-x,pts[i-1][1]-z)); b=Vector((pts[i+1][0]-x,pts[i+1][1]-z)); la,lb=a.length,b.length
        if la<1e-9 or lb<1e-9: out.append((x,z)); continue
        a/=la; b/=lb; ang=math.acos(max(-1,min(1,a.dot(b))))
        if abs(math.pi-ang)<1e-3: out.append((x,z)); continue
        d=min(R/math.tan(ang/2),la*.49,lb*.49); r=d*math.tan(ang/2)
        p0=Vector((x,z))+a*d; p1=Vector((x,z))+b*d; bis=(a+b).normalized(); c=Vector((x,z))+bis*(r/math.sin(ang/2))
        a0=math.atan2(p0.y-c.y,p0.x-c.x); a1=math.atan2(p1.y-c.y,p1.x-c.x); da=a1-a0
        while da>math.pi: da-=2*math.pi
        while da<-math.pi: da+=2*math.pi
        for k in range(seg+1):
            t=a0+da*k/seg; out.append((c.x+math.cos(t)*r,c.y+math.sin(t)*r))
    return out
def lathe(name,prof,seg=192,mat=None,a0=0,a1=2*math.pi,uv=None,flip=False):
    """prof polyline (r,z). uv: 'cyl' u=angle v=arc length 0..1"""
    full=abs(a1-a0-2*math.pi)<1e-6; n=len(prof); verts=[]; faces=[]; uvs=[]
    L=[0]
    for i in range(1,n): L.append(L[-1]+math.hypot(prof[i][0]-prof[i-1][0],prof[i][1]-prof[i-1][1]))
    tot=L[-1] or 1; idx=[]; cols=seg if full else seg+1
    for i,(r,z) in enumerate(prof):
        if r<1e-7: idx.append([len(verts)]*cols); verts.append((0,0,z)); continue
        row=[]
        for j in range(cols):
            t=a0+(a1-a0)*j/seg; row.append(len(verts)); verts.append((math.sin(t)*r,-math.cos(t)*r,z))
        idx.append(row)
    for i in range(n-1):
        for j in range(seg):
            j2=(j+1)%cols if full else j+1
            q=[idx[i][j],idx[i][j2],idx[i+1][j2],idx[i+1][j]]; u=[(j/seg,L[i]/tot),((j+1)/seg,L[i]/tot),((j+1)/seg,L[i+1]/tot),(j/seg,L[i+1]/tot)]
            f=[];fu=[]
            for a,b in zip(q,u):
                if a not in f: f.append(a); fu.append(b)
            if len(f)<3: continue
            if flip: f=f[::-1]; fu=fu[::-1]
            faces.append(f); uvs+=fu
    return wnormals(mesh_obj(name,verts,faces,uvs,True,mat))
def rbox(name,size,bev,mat=None,loc=(0,0,0),seg=4):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object; o.name=name; o.scale=size; bpy.ops.object.transform_apply(location=False,scale=True)
    if bev: md=o.modifiers.new('b','BEVEL'); md.width=bev; md.segments=seg; md.limit_method='ANGLE'; md.harden_normals=False
    for p in o.data.polygons: p.use_smooth=True
    if mat: o.data.materials.append(mat)
    return o
def wnormals(o):
    """area weighted normals: long flat walls stay flat next to tight fillets"""
    sel(o); m=o.modifiers.new('wn','WEIGHTED_NORMAL'); m.mode='FACE_AREA'; m.weight=100; m.keep_sharp=False; bpy.ops.object.modifier_apply(modifier='wn'); return o
def join(objs,name):
    sel(objs[0])
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active=objs[0]; bpy.ops.object.join(); objs[0].name=name; return objs[0]
# ---------- node helpers
class NT:
    def __init__(s,mat): s.m=mat; mat.use_nodes=True; s.t=mat.node_tree; s.N=s.t.nodes; s.L=s.t.links; s.b=s.N.get('Principled BSDF'); s.out=s.N.get('Material Output')
    def n(s,t,**k):
        x=s.N.new(t)
        for a,b in k.items():
            if hasattr(x,a): setattr(x,a,b)
        return x
    def l(s,a,b): s.L.new(a,b)
    def set(s,**k):
        for a,v in k.items(): s.b.inputs[a.replace('_',' ')].default_value=v
def mat(name,base=(.8,.8,.8,1),rough=.5,metal=0,**k):
    m=bpy.data.materials.new(name); t=NT(m); t.b.inputs['Base Color'].default_value=base; t.b.inputs['Roughness'].default_value=rough; t.b.inputs['Metallic'].default_value=metal
    for a,v in k.items(): t.b.inputs[a.replace('_',' ')].default_value=v
    return m,t
def area(name,loc,target,size,energy,color=(1,1,1),cam=False,spread=None):
    l=bpy.data.lights.new(name,'AREA'); l.shape='RECTANGLE'; l.size,l.size_y=size; l.energy=energy; l.color=color[:3]
    if spread: l.spread=spread
    o=link(bpy.data.objects.new(name,l)); o.location=loc; o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=cam; return o
def camera(loc,target,lens=50,sensor=36):
    c=bpy.data.cameras.new('cam'); c.lens=lens; c.sensor_width=sensor; c.clip_start=.01; c.clip_end=500
    o=link(bpy.data.objects.new('cam',c)); o.location=loc; o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=o; return o
def cycles(spp=64,rx=640,ry=350,gpu=False,bounces=12,view='AgX',look='None',transparent=False,denoise=True):
    s=bpy.context.scene; s.render.engine='CYCLES'
    if gpu:
        p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices()
        for d in p.devices: d.use=(d.type=='METAL')
        s.cycles.device='GPU'
    else: s.cycles.device='CPU'
    s.cycles.samples=spp; s.cycles.use_denoising=denoise; s.cycles.max_bounces=bounces; s.cycles.transmission_bounces=bounces; s.cycles.glossy_bounces=6; s.cycles.diffuse_bounces=5
    s.cycles.transparent_max_bounces=16; s.cycles.caustics_reflective=False; s.cycles.caustics_refractive=True; s.cycles.sample_clamp_indirect=8; s.cycles.blur_glossy=.6
    s.render.resolution_x=rx; s.render.resolution_y=ry; s.render.film_transparent=transparent
    s.view_settings.view_transform=view
    try: s.view_settings.look=look
    except Exception: pass
    return s
def world(color=(0,0,0),strength=1):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(*color[:3],1); b.inputs[1].default_value=strength; return w
def render(path): 
    s=bpy.context.scene; s.render.filepath=path; bpy.ops.render.render(write_still=True)
