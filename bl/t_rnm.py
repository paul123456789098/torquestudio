import os,sys; os.environ['OG_ROOT']='/home/claude/og/bl'; os.environ['OG_OUT']='/home/claude/og/out'
sys.path.insert(0,'/home/claude/og/bl'); from kit import *
reset(); sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=16; sc.cycles.device='CPU'
o=mesh('p',[(-1,0,-1),(1,0,-1),(1,0,1),(-1,0,1)],[(0,1,2,3)])
if o.data.polygons[0].normal.z<0: o.data.flip_normals()
m=bpy.data.materials.new('m'); m.use_nodes=True; N,L=m.node_tree.nodes,m.node_tree.links; N.clear(); out=N.new('ShaderNodeOutputMaterial'); d=N.new('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value=(.5,.5,.5,1); L.new(d.outputs[0],out.inputs[0])
g=N.new('ShaderNodeNewGeometry'); lp=N.new('ShaderNodeLightPath'); mx=N.new('ShaderNodeMix'); mx.data_type='VECTOR'; L.new(lp.outputs['Is Camera Ray'],mx.inputs[0]); L.new(g.outputs['Normal'],mx.inputs[4]); mx.inputs[5].default_value=(math.sqrt(.5),0,math.sqrt(.5)); L.new(mx.outputs[1],d.inputs['Normal'])
o.data.materials.append(m)
l=bpy.data.lights.new('s','SUN'); l.energy=math.pi; l.angle=0; lo=link(bpy.data.objects.new('s',l)); lo.rotation_euler=Vector((math.sqrt(.5),0,math.sqrt(.5))).to_track_quat('Z','Y').to_euler()
sel(o); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.uv.smart_project(); bpy.ops.object.mode_set(mode='OBJECT')
im=bpy.data.images.new('b',64,64,float_buffer=True,alpha=False); t=N.new('ShaderNodeTexImage'); t.image=im; N.active=t; t.select=True
bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},margin=2); a=np.array(im.pixels[:]).reshape(64,64,4); print('BAKE camera-ray tilt value',a[32,32,:3],'(1.0 = tilt used, 0.707 = ignored)')
