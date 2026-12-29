# one exposure: every group of lights as its own picture, plus distance
import bpy,os,sys,json,time
def gpu_on():
    p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices()
    for d in p.devices: d.use=(d.type=='METAL')
    bpy.context.scene.cycles.device='GPU'
def groups(names):
    vl=bpy.context.scene.view_layers[0]
    for n in names:
        if n!='all' and n not in [g.name for g in vl.lightgroups]: vl.lightgroups.add(name=n)
def shoot(out,names,extra=(),still=True,prefilter=True):
    sc=bpy.context.scene; vl=sc.view_layers[0]; groups(names); vl.use_pass_z=False; vl.use_pass_mist=True; w=sc.world.mist_settings; w.start=0; w.depth=91.63; w.falloff='LINEAR'; vl.cycles.denoising_store_passes=True; sc.cycles.use_denoising=False; sc.render.use_persistent_data=True
    if 'lab' in bpy.data.node_groups: bpy.data.node_groups.remove(bpy.data.node_groups['lab'])
    g=bpy.data.node_groups.new('lab','CompositorNodeTree'); sc.compositing_node_group=g; sc.render.use_compositing=True; nd=g.nodes; r=nd.new('CompositorNodeRLayers'); fo=nd.new('CompositorNodeOutputFile'); fo.format.media_type='MULTI_LAYER_IMAGE' if hasattr(fo.format,'media_type') else fo.format.file_format; fo.format.file_format='OPEN_EXR_MULTILAYER'; fo.format.color_depth='16'; fo.format.exr_codec='DWAA'; fo.directory=os.path.dirname(out); fo.file_name=os.path.basename(out)
    R={o.name:o for o in r.outputs}
    def den(s):
        d=nd.new('CompositorNodeDenoise'); g.links.new(s,d.inputs['Image'])
        for a,b in(('Albedo','Denoising Albedo'),('Normal','Denoising Normal')):
            if b in R: g.links.new(R[b],d.inputs[a])
        d.inputs['HDR'].default_value=True; return d.outputs[0]
    P=[(n,den(R['Combined_'+n] if n!='all' else R['Image'])) for n in names]
    def snap(x,by):
        q=nd.new('ShaderNodeMath'); q.operation='SNAP'; q.inputs[1].default_value=by; g.links.new(x,q.inputs[0]); return q.outputs[0]
    P.append(('m',snap(R['Mist'],1/1024)))                                # how much air lies before every pixel, softened with it: 0 here, 1 at 91.63 m
    for q in('own','tab'):
        if q in extra: P.append((q,snap(R[q],1/256)))
    if 'alb' in extra: P.append(('alb',R['Denoising Albedo'])); P.append(('nor',R['Denoising Normal']))
    for n,s in P: fo.file_output_items.new('FLOAT' if n in('m','own','tab') else 'RGBA',n); g.links.new(s,fo.inputs[n])
    o=nd.new('NodeGroupOutput'); g.interface.new_socket('Image',in_out='OUTPUT',socket_type='NodeSocketColor'); g.links.new(R['Image'],o.inputs[0]); sc.render.image_settings.file_format='JPEG'; sc.render.filepath='/tmp/_lab.jpg' if not still else out+'_x.jpg'; t=time.time(); bpy.ops.render.render(write_still=True); c=sc.camera; json.dump(dict(W=sc.render.resolution_x,H=sc.render.resolution_y,m=[list(q) for q in c.matrix_world],lens=c.data.lens,sensor=c.data.sensor_width,sx=c.data.shift_x,sy=c.data.shift_y),open(out+'.json','w')); return time.time()-t

def zonly(out,bits='32'):
    """nothing but distance, in full floats"""
    sc=bpy.context.scene; vl=sc.view_layers[0]; vl.use_pass_z=True; vl.use_pass_mist=False; vl.cycles.denoising_store_passes=False; sc.cycles.use_denoising=False; sc.render.use_persistent_data=True
    if 'lab' in bpy.data.node_groups: bpy.data.node_groups.remove(bpy.data.node_groups['lab'])
    g=bpy.data.node_groups.new('lab','CompositorNodeTree'); sc.compositing_node_group=g; sc.render.use_compositing=True; nd=g.nodes; r=nd.new('CompositorNodeRLayers'); fo=nd.new('CompositorNodeOutputFile'); fo.format.media_type='MULTI_LAYER_IMAGE'; fo.format.file_format='OPEN_EXR_MULTILAYER'; fo.format.color_depth=bits; fo.format.exr_codec='ZIP'; fo.directory=os.path.dirname(out); fo.file_name=os.path.basename(out); fo.file_output_items.new('FLOAT','z'); R={o.name:o for o in r.outputs}; 
    if bits=='16':                                          # log steps
        def m(op,a,b=None):
            q=nd.new('ShaderNodeMath'); q.operation=op; g.links.new(a,q.inputs[0])
            if b is not None: q.inputs[1].default_value=b
            return q.outputs[0]
        x=m('LOGARITHM',m('MINIMUM',R['Depth'],1000),2); g.links.new(m('SNAP',x,1/512),fo.inputs['z'])
    else: g.links.new(R['Depth'],fo.inputs['z'])
    o=nd.new('NodeGroupOutput'); g.interface.new_socket('Image',in_out='OUTPUT',socket_type='NodeSocketColor'); g.links.new(R['Image'],o.inputs[0]); sc.render.image_settings.file_format='JPEG'; sc.render.filepath='/tmp/_lab.jpg'; t=time.time(); bpy.ops.render.render(write_still=True); return time.time()-t

def monly(out):
    """nothing but the air before every pixel, seen through the real lens"""
    sc=bpy.context.scene; vl=sc.view_layers[0]; vl.use_pass_z=False; vl.use_pass_mist=True; w=sc.world.mist_settings; w.start=0; w.depth=91.63; w.falloff='LINEAR'; vl.cycles.denoising_store_passes=False; sc.cycles.use_denoising=False; sc.render.use_persistent_data=True
    if 'lab' in bpy.data.node_groups: bpy.data.node_groups.remove(bpy.data.node_groups['lab'])
    g=bpy.data.node_groups.new('lab','CompositorNodeTree'); sc.compositing_node_group=g; sc.render.use_compositing=True; nd=g.nodes; r=nd.new('CompositorNodeRLayers'); fo=nd.new('CompositorNodeOutputFile'); fo.format.media_type='MULTI_LAYER_IMAGE'; fo.format.file_format='OPEN_EXR_MULTILAYER'; fo.format.color_depth='16'; fo.format.exr_codec='ZIP'; fo.directory=os.path.dirname(out); fo.file_name=os.path.basename(out); fo.file_output_items.new('FLOAT','m'); R={o.name:o for o in r.outputs}; q=nd.new('ShaderNodeMath'); q.operation='SNAP'; q.inputs[1].default_value=1/1024; g.links.new(R['Mist'],q.inputs[0]); g.links.new(q.outputs[0],fo.inputs['m']); o=nd.new('NodeGroupOutput'); g.interface.new_socket('Image',in_out='OUTPUT',socket_type='NodeSocketColor'); g.links.new(R['Image'],o.inputs[0]); sc.render.image_settings.file_format='JPEG'; sc.render.filepath='/tmp/_lab.jpg'; t=time.time(); bpy.ops.render.render(write_still=True); return time.time()-t
