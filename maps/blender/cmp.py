# the first screen of the page rebuilt in Cycles from the same numbers: same camera, sun, room, paint
import bpy,os,sys,math,json
import numpy as np
from mathutils import Quaternion
H=os.path.expanduser('~/claude-blend/'); sys.path.append(H+'assets'); import cgpu
A=H+'assets/re_tx/'; OUT=H+'out/re_tx/'; J=json.load(open(A+'hero.json')); U=.01
bpy.ops.wm.read_factory_settings(use_empty=True); cgpu.enable(220); sc=bpy.context.scene; sc.cycles.use_denoising=True; sc.cycles.max_bounces=8
ox,oy=J['org']; T=lambda x,y,z:((x-ox)*U,-z*U,(-y-oy)*U)   # page px -> board: x right, z up, -y to the viewer
def mat(n,c,r,m=0,bump=.0,coat=0):
    k=bpy.data.materials.new(n); k.use_nodes=True; N=k.node_tree.nodes; L=k.node_tree.links; b=N['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=m
    if bump:
        tc=N.new('ShaderNodeTexCoord'); t=N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=36; t.inputs['Detail'].default_value=3; q=N.new('ShaderNodeBump'); q.inputs['Strength'].default_value=bump; q.inputs['Distance'].default_value=.01; L.new(tc.outputs['Object'],t.inputs['Vector']); L.new(t.outputs['Fac'],q.inputs['Height']); L.new(q.outputs[0],b.inputs['Normal'])
    return k
def mesh(n,v,f,m,uv=None,smooth=False):
    me=bpy.data.meshes.new(n); me.from_pydata([tuple(p) for p in v],[],[tuple(int(i) for i in q) for q in f]); me.update()
    if uv is not None:
        l=me.uv_layers.new(name='u'); li=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',li); l.data.foreach_set('uv',np.asarray(uv,np.float32)[li].ravel())
    if smooth: me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool))
    o=bpy.data.objects.new(n,me); sc.collection.objects.link(o); me.materials.append(m); return o
W=J['W']; HH=J['H']
plate=mat('plate',J['plate'][:3],J['plate'][3],bump=.10); s=J['lw']/2+600
mesh('plate',[T(-s,-900,0),T(s,-900,0),T(s,J['h']+900,0),T(-s,J['h']+900,0)],[(0,3,2,1)],plate)
# raised shapes: the same outlines, extruded, with the same rounded rim
by={}
for g in J['geo']: by.setdefault(g['id'],[]).extend(g['c'])
def relief(name,cont,h,bev,m):
    c=bpy.data.curves.new(name,'CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; b=bev*U; c.extrude=max(h*U/2-b,.0005); c.bevel_depth=b; c.bevel_resolution=4; c.offset=-b
    for q in cont:
        if len(q)<3: continue
        sp=c.splines.new('POLY'); sp.points.add(len(q)-1); sp.points.foreach_set('co',np.asarray([((x-ox)*U,(-y-oy)*U,0,1) for x,y in q],np.float32).ravel()); sp.use_cyclic_u=True
    o=bpy.data.objects.new(name,c); sc.collection.objects.link(o); o.rotation_euler=(math.pi/2,0,0); o.location=(0,-h*U/2,0); c.materials.append(m)
for i,sh in enumerate(J['shapes']):
    if not sh or str(i) not in {str(k) for k in by}: continue
    relief('s%d'%i,by[i],sh['hn'],sh.get('bev',2.4),mat('m%d'%i,sh['color'],sh.get('rough',.35),sh.get('metal',0)))
def rr(cx,cy,hw,hh,r):
    P=[]
    for (sx,sy,a) in((1,-1,-90),(1,1,0),(-1,1,90),(-1,-1,180)):
        for k in range(13): t=math.radians(a+90*k/12); P.append((cx+sx*(hw-r)+math.cos(t)*r,cy+sy*(hh-r)+math.sin(t)*r))
    return P
for i,k in enumerate(J['keys']): relief('k%d'%i,[rr(k['cx'],k['cy'],k['hw'],k['hh'],k['r'])],k['h'],2.6,mat('km%d'%i,k['col'],.30))
chrome=mat('chrome',(.82,.82,.81),.04,1)
# a sphere with the page's own texture coordinates
def ball(n=96):
    r=n//2; v=[]; uv=[]; f=[]
    for j in range(r+1):
        for i in range(n+1): a=(i/n-.5)*2*math.pi; t=j/r*math.pi; v.append((math.sin(a)*math.sin(t),math.cos(t),math.cos(a)*math.sin(t))); uv.append((i/n,1-j/r))
    for j in range(r):
        for i in range(n): a=j*(n+1)+i; f.append((a,a+n+1,a+n+2,a+1))
    return np.array(v),f,uv
V,F,UV=ball(48); me=mesh('b0',V,F,chrome,UV,True).data; bpy.data.objects['b0'].hide_render=True
for i,(x,y,z) in enumerate(J['balls']): o=bpy.data.objects.new('b',me); sc.collection.objects.link(o); o.location=T(x,y,z); o.scale=(.1,.1,.1); o.rotation_euler=(math.pi/2,0,0)
for (x,y,r,h) in J['pins']:
    bpy.ops.mesh.primitive_cylinder_add(radius=r*U,depth=(h-r)*U,location=T(x,y,(h-r)/2),rotation=(math.pi/2,0,0),vertices=40); o=bpy.context.object; bpy.ops.object.shade_smooth(); o.data.materials.append(chrome); o=bpy.data.objects.new('p',me); sc.collection.objects.link(o); o.location=T(x,y,h-r); o.scale=(r*U,)*3
V,F,UV=ball(160)
for b in J['big']:
    t=b['type']; im=lambda n,cs: (lambda g:(setattr(g.colorspace_settings,'name',cs),g)[1])(bpy.data.images.load(A+n)); k=mat(t,(.5,.5,.5),.3); N=k.node_tree.nodes; L=k.node_tree.links; p=N['Principled BSDF']
    c=N.new('ShaderNodeTexImage'); c.image=im(t+'_c.webp','sRGB'); L.new(c.outputs[0],p.inputs['Base Color']); g=N.new('ShaderNodeTexImage'); g.image=im(t+'_nm.png','Non-Color'); nm=N.new('ShaderNodeNormalMap'); nm.uv_map='u'; L.new(g.outputs[0],nm.inputs['Color']); L.new(nm.outputs[0],p.inputs['Normal']); q=N.new('ShaderNodeTexImage'); q.image=im(t+'_r.png','Non-Color'); L.new(q.outputs[0],p.inputs['Roughness'])
    Q=Quaternion((b['q'][3],b['q'][0],b['q'][1],b['q'][2])); R=Q.to_matrix(); vv=V@np.array(R).T; o=mesh(t,[(a[0],-a[2],a[1]) for a in vv],F,k,UV,True); o.location=T(b['x'],b['y'],b['z']); o.scale=(b['r']*U,)*3
# sun and room
S=J['sun']; c=J['sunC']; m=max(c); l=bpy.data.lights.new('sun','SUN'); l.energy=m*math.pi; l.color=[v/m for v in c]; l.angle=2*math.atan(.026); o=bpy.data.objects.new('sun',l); sc.collection.objects.link(o)
from mathutils import Vector
o.rotation_euler=Vector((S[0],-S[2],S[1])).to_track_quat('Z','Y').to_euler()
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; N=w.node_tree.nodes; L=w.node_tree.links; bg=N['Background']; e=N.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(OUT+'room.exr'); mp=N.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,0,math.pi/2); tc=N.new('ShaderNodeTexCoord'); L.new(tc.outputs['Generated'],mp.inputs[0]); L.new(mp.outputs[0],e.inputs[0]); hs=N.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=.3; L.new(e.outputs[0],hs.inputs['Color']); L.new(hs.outputs[0],bg.inputs[0])
lp=N.new('ShaderNodeLightPath'); mx=N.new('ShaderNodeMapRange'); mx.inputs['To Min'].default_value=1; mx.inputs['To Max'].default_value=J['amb']; L.new(lp.outputs['Is Diffuse Ray'],mx.inputs['Value']); L.new(mx.outputs[0],bg.inputs[1])
k=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',k); sc.collection.objects.link(cam); sc.camera=cam; k.sensor_fit='HORIZONTAL'; k.sensor_width=36; k.lens=36*J['D']/W; k.shift_x=-J['ex']/W; k.shift_y=-J['ey']/W; cam.location=(J['ex']*U,-J['D']*U,J['ey']*U); cam.rotation_euler=(math.pi/2,0,0)
sc.render.resolution_x=int(W*2); sc.render.resolution_y=int(round(HH*2)); sc.render.resolution_percentage=100; sc.view_settings.view_transform='Raw'; sc.render.image_settings.file_format='OPEN_EXR'; sc.render.image_settings.color_depth='16'; sc.render.filepath=OUT+'hero_ref.exr'; bpy.ops.render.render(write_still=True); print('SHOT hero_ref')
