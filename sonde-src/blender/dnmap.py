# cleans baked light maps with the render denoiser: the map becomes a glowing plane, one sample, denoise
import bpy,sys,os,glob,time
SRC,DST=sys.argv[1],sys.argv[2]; os.makedirs(DST,exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; D=bpy.data
me=D.meshes.new('p'); me.from_pydata([(-.5,-.5,0),(.5,-.5,0),(.5,.5,0),(-.5,.5,0)],[],[(0,1,2,3)]); u=me.uv_layers.new(); 
for l,c in zip(u.data,((0,0),(1,0),(1,1),(0,1))): l.uv=c
o=D.objects.new('p',me); s.collection.objects.link(o); m=D.materials.new('m'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); t=nt.nodes.new('ShaderNodeTexImage'); t.interpolation='Closest'; e=nt.nodes.new('ShaderNodeEmission'); q=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(t.outputs[0],e.inputs[0]); nt.links.new(e.outputs[0],q.inputs[0]); me.materials.append(m)
c=D.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=1; co=D.objects.new('c',c); co.location=(0,0,1); s.collection.objects.link(co); s.camera=co
s.render.engine='CYCLES'; s.cycles.samples=1; s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'; s.cycles.denoising_input_passes='RGB'; s.cycles.denoising_prefilter='NONE'; s.cycles.pixel_filter_type='BOX'; s.cycles.filter_width=.01; s.view_settings.view_transform='Raw'; s.render.image_settings.file_format='OPEN_EXR'; s.render.image_settings.color_depth='32'
for f in sorted(glob.glob(SRC+'/*.exr')):
    im=D.images.load(f); im.colorspace_settings.name='Non-Color'; t.image=im; s.render.resolution_x,s.render.resolution_y=im.size; s.render.filepath=os.path.join(DST,os.path.basename(f)); T=time.time(); bpy.ops.render.render(write_still=True); print('dn',os.path.basename(f),im.size[:],round(time.time()-T,1),flush=True)
