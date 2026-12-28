import bpy, bmesh, math, os, sys, time, numpy as np
from mathutils import Vector, Matrix
H=os.path.expanduser('~/claude-blend'); A=H+'/assets/re_clover'; O=H+'/out/re_clover'; sys.path.append(H+'/assets')
PX=.00025
LAZ,LEL=math.radians(222),math.radians(40)
KEY=Vector((math.cos(LAZ)*math.cos(LEL),-math.sin(LAZ)*math.cos(LEL),math.sin(LEL)))   # toward the light, blender axes (y up on page)
def reset(rx,ry,spp,view='Standard'):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; import cgpu; cgpu.enable(spp)
    sc.render.resolution_x=rx; sc.render.resolution_y=ry; sc.render.resolution_percentage=100; c=sc.cycles; c.use_denoising=True; c.max_bounces=18; c.transmission_bounces=16; c.glossy_bounces=8; c.diffuse_bounces=5; c.sample_clamp_indirect=0; c.sample_clamp_direct=0; c.use_adaptive_sampling=True; c.adaptive_threshold=.01
    sc.view_settings.view_transform=view; w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(0,0,0,1); return sc
def mat(name,col,rough=.6,metal=0,emit=0,ecol=None,spec=.5):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Specular IOR Level'].default_value=spec
    if emit: b.inputs['Emission Color'].default_value=(*(ecol or col),1); b.inputs['Emission Strength'].default_value=emit
    return m
def box(name,size,loc,m,look=None,rot=None):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object; o.name=name; o.scale=size
    if look is not None: o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    if rot: o.rotation_euler=rot
    o.data.materials.append(m); return o
def soft(name,loc,w,h,rad,col=(1,1,1),look=(0,0,0),depth=.05,seams=True):
    """softbox: deep black lip, diffuser with hot centre and stitched seams"""
    q=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y'); M=Matrix.Translation(loc)@q.to_matrix().to_4x4()
    m=bpy.data.materials.new(name); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; N.clear(); out=N.new('ShaderNodeOutputMaterial'); em=N.new('ShaderNodeEmission'); em.inputs[0].default_value=(*col,1)
    tc=N.new('ShaderNodeTexCoord'); gr=N.new('ShaderNodeVectorMath'); gr.operation='LENGTH'; L.new(tc.outputs['Object'],gr.inputs[0]); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=0; mr.inputs[2].default_value=.72; mr.inputs[3].default_value=1.25*rad; mr.inputs[4].default_value=.62*rad; mr.interpolation_type='SMOOTHSTEP'; L.new(gr.outputs['Value'],mr.inputs[0])
    ns=N.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=5; L.new(tc.outputs['Object'],ns.inputs['Vector']); mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY_ADD'; L.new(ns.outputs[0],mu.inputs[0]); mu.inputs[1].default_value=.10*rad; L.new(mr.outputs[0],mu.inputs[2]); L.new(mu.outputs[0],em.inputs[1]); L.new(em.outputs[0],out.inputs[0])
    bpy.ops.mesh.primitive_plane_add(size=1); p=bpy.context.object; p.matrix_world=M@Matrix.Diagonal((w,h,1,1)); p.data.materials.append(m)
    blk=mat(name+'k',(.012,.012,.014),.5)
    for sx,sy,sw,sh in((0,1,w+.03,.012),(0,-1,w+.03,.012),(1,0,.012,h+.03),(-1,0,.012,h+.03)):
        bpy.ops.mesh.primitive_cube_add(size=1); e=bpy.context.object; e.matrix_world=M@Matrix.Translation((sx*(w/2+.006),sy*(h/2+.006),-depth/2+.004))@Matrix.Diagonal((sw,sh,depth,1)); e.data.materials.append(blk)
    bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=.72,radius2=.12,depth=1); e=bpy.context.object; e.matrix_world=M@Matrix.Translation((0,0,.13))@Matrix.Diagonal((w*.98,h*.98,.24,1))@Matrix.Rotation(math.pi/4,4,'Z'); e.data.materials.append(blk)
    return p
def room(table=(.80,.82,.845),lamp=True,tablemat=None,keymul=1.0):
    wall=mat('wall',(.72,.74,.76),.9); dark=mat('dark',(.03,.032,.036),.7); fl=mat('floor',(.22,.23,.24),.5); W=mat('white',(.86,.87,.88),.7)
    box('floor',(6,6,.02),(0,0,-.92),fl); box('ceil',(6,6,.02),(0,0,2.3),mat('ceil',(.10,.105,.115),.9))
    for s in((3,0),(-3,0),(0,3),(0,-3)): box('wall',(.02 if s[0] else 6,.02 if s[1] else 6,3.3),(s[0],s[1],.7),wall)
    # table: sheet with a rounded front edge
    t=box('table',(1.7,1.3,.012),(0,0,-.006),tablemat or mat('table',table,.55,spec=.3)); 
    # window with panes on the +y wall
    day=mat('day',(.75,.88,1),.5,0,9.0,(.80,.90,1.0))
    for i in range(3):
        for j in range(3): box('pane',(.44,.01,.56),(1.0+i*.48,2.97,.35+j*.60),day)
    # tubes on the ceiling, a door gap, rail
    tube=mat('tube',(1,1,1),.5,0,14,(1,.97,.92))
    for x in(-1.2,1.3): box('tube',(.05,1.5,.03),(x,-.6,2.25),tube)
    box('rail',(4,.05,.05),(0,.9,2.0),dark); box('rail2',(.05,4,.05),(-1.5,0,2.02),dark)
    soft('over',(.33,.36,.78),.70,.50,5.6,(1.0,.995,.985),(0,0,0)); soft('silk',(-.46,-.30,.72),.34,.44,3.0,(.92,.96,1.0),(0,0,0)); soft('strip',(.86,-.20,.34),.13,.86,5.0,(.93,.97,1.0),(0,0,.02)); soft('strip2',(-.10,-.86,.28),.74,.09,3.6,(.95,.98,1),(0,0,.02))
    box('bounce',(.50,.004,.30),(-.52,-.62,.17),W,rot=(math.radians(8),0,math.radians(-38)))
    for loc,rot,sz in(((-.72,-.10,.20),(0,0,math.radians(78)),(.62,.006,.42)),((.30,.78,.20),(0,0,math.radians(-14)),(.66,.006,.40)),((.62,-.62,.16),(0,0,math.radians(52)),(.40,.006,.30))): box('flag',sz,loc,dark,rot=rot)
    # camera on a boom
    box('cam',(.13,.10,.08),(0,0,.70),dark); bpy.ops.mesh.primitive_cylinder_add(radius=.035,depth=.07,location=(0,0,.64)); bpy.context.object.data.materials.append(dark); box('boom',(1.6,.03,.03),(.75,.02,.76),mat('steel',(.5,.5,.52),.3,1)); box('stand',(.03,.03,1.9),(1.45,.02,.0),dark)
    # hard key: lens disc in a housing
    p=KEY*1.35
    if lamp:
        l=bpy.data.lights.new('key','AREA'); l.shape='DISK'; l.size=.050; l.energy=1.0; ko=bpy.data.objects.new('key',l); bpy.context.scene.collection.objects.link(ko); ko.location=p; ko.rotation_euler=(-KEY).to_track_quat('-Z','Y').to_euler()
        l.energy=KEYW*keymul; ko.visible_camera=True
    else:
        bpy.ops.mesh.primitive_circle_add(radius=.030,fill_type='NGON',vertices=48); d=bpy.context.object; d.location=p; d.rotation_euler=KEY.to_track_quat('Z','Y').to_euler(); d.data.materials.append(mat('kd',(1,1,1),.5,0,420,(1,.985,.95)))
    bpy.ops.mesh.primitive_cylinder_add(radius=.055,depth=.18); h=bpy.context.object; h.location=p+KEY*.092; h.rotation_euler=KEY.to_track_quat('Z','Y').to_euler(); h.data.materials.append(dark)
    for k in range(4):
        q=KEY.to_track_quat('Z','Y'); M=Matrix.Translation(p)@q.to_matrix().to_4x4()@Matrix.Rotation(k*math.pi/2,4,'Z')@Matrix.Translation((.075,0,-.03))@Matrix.Rotation(math.radians(-35),4,'Y')@Matrix.Diagonal((.004,.10,.09,1)); bpy.ops.mesh.primitive_cube_add(size=1); b=bpy.context.object; b.matrix_world=M; b.data.materials.append(dark)
    return t
KEYW=3.4
def mesh(name,v,f,n=None):
    me=bpy.data.meshes.new(name); me.from_pydata([],[],[]); nv=len(v); nf=len(f); k=f.shape[1]
    me.vertices.add(nv); me.vertices.foreach_set('co',v.astype(np.float32).ravel()); me.loops.add(nf*k); me.loops.foreach_set('vertex_index',f.astype(np.int32).ravel()); me.polygons.add(nf); me.polygons.foreach_set('loop_start',np.arange(0,nf*k,k,dtype=np.int32)); me.update(calc_edges=True); me.validate()
    me.polygons.foreach_set('use_smooth',np.ones(nf,dtype=bool))
    if n is not None: me.normals_split_custom_set_from_vertices(n.astype(np.float32))
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); return o
def glassmat(sig=(.0021,.00085,.00022)):
    m=bpy.data.materials.new('glass'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; N.clear(); out=N.new('ShaderNodeOutputMaterial'); g=N.new('ShaderNodeBsdfRefraction'); g=None
    b=N.new('ShaderNodeBsdfGlass'); b.inputs['Roughness'].default_value=0; b.inputs['IOR'].default_value=1.52; b.inputs['Color'].default_value=(1,1,1,1); L.new(b.outputs[0],out.inputs[0])
    v=N.new('ShaderNodeVolumeAbsorption'); s=np.array(sig)/PX; mx=s.max(); v.inputs['Color'].default_value=(*(1-s/mx),1); v.inputs['Density'].default_value=float(mx); L.new(v.outputs[0],out.inputs[1]); return m
