# clean depth of a stop: window glass is solid here, one ray through the middle of every pixel. zpass.py <stops> <W> <out>
import sys,os,time,json
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import city; from city import *
def run(stops,W0,out):
    build(); sc=bpy.context.scene; vl=sc.view_layers[0]; os.makedirs(out,exist_ok=True)
    for m in bpy.data.materials:
        if m.name.split('|')[0]=='glass':
            t=m.node_tree; o=[n for n in t.nodes if n.type=='OUTPUT_MATERIAL'][0]; e=t.nodes.new('ShaderNodeEmission'); t.links.new(e.outputs[0],o.inputs[0])
    sc.render.engine='CYCLES'; c=sc.cycles; c.samples=1; c.use_adaptive_sampling=False; c.use_denoising=False; c.max_bounces=0; c.pixel_filter_type='BOX'; c.filter_width=.01; c.use_light_tree=False; vl.use_pass_z=True; vl.pass_alpha_threshold=0
    for o in bpy.data.objects:
        if o.type=='LIGHT': o.hide_render=True
    g=bpy.data.node_groups.new('z','CompositorNodeTree'); sc.compositing_node_group=g; sc.render.use_compositing=True; r=g.nodes.new('CompositorNodeRLayers'); f=g.nodes.new('CompositorNodeOutputFile'); f.format.file_format='OPEN_EXR_MULTILAYER'; f.format.color_depth='32'; f.format.exr_codec='ZIP'; f.directory=out; f.file_output_items.new('FLOAT','z'); g.links.new([o for o in r.outputs if o.name=='Depth'][0],f.inputs['z']); q=g.nodes.new('NodeGroupOutput'); g.interface.new_socket('Image',in_out='OUTPUT',socket_type='NodeSocketColor'); g.links.new(r.outputs['Image'],q.inputs[0])
    for s in stops:
        t=time.time(); W,H,hx,hy=plate_size(s,W0); sc.render.resolution_x=W; sc.render.resolution_y=H; sc.render.resolution_percentage=100; cam=camera(s,hx=hx); f.file_name=s+'_z'; sc.render.image_settings.file_format='JPEG'; sc.render.filepath='/tmp/zz.jpg'; bpy.ops.render.render(write_still=True); print('Z',s,W,H,'%.1f'%(time.time()-t)); sys.stdout.flush()
if __name__=='__main__': run(sys.argv[1],int(sys.argv[2]),sys.argv[3])
