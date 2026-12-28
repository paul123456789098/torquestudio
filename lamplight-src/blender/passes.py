# path-traced light passes of one stop: ambient, practicals, title letters, white lamp (direct and bounced), depth
import sys,os,time,json
HERE=os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() and os.path.exists(globals().get('__file__','')) else os.path.expanduser('~/claude-blend/assets/re_lamplight')
sys.path.insert(0,HERE)
import city; from city import *
def cyc(sc,spp,gpu,thr=.02):
    sc.render.engine='CYCLES'
    if gpu:
        p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices()
        for d in p.devices: d.use=(d.type=='METAL')
        sc.cycles.device='GPU'
    c=sc.cycles; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=thr; c.use_denoising=False; c.use_light_tree=True; c.max_bounces=8; c.diffuse_bounces=4; c.glossy_bounces=4; c.transparent_max_bounces=16; c.transmission_bounces=4; c.sample_clamp_indirect=8; c.sample_clamp_direct=0; c.caustics_reflective=False; c.caustics_refractive=False; c.blur_glossy=.3
    sc.render.use_persistent_data=True; sc.view_settings.view_transform='Raw'
def comp(sc,vl,out,items,rl_build):
    g=bpy.data.node_groups.new('c','CompositorNodeTree'); sc.compositing_node_group=g; sc.render.use_compositing=True; nd=g.nodes
    r=nd.new('CompositorNodeRLayers'); fo=nd.new('CompositorNodeOutputFile'); fo.format.file_format='OPEN_EXR_MULTILAYER'; fo.format.color_depth='16'; fo.format.exr_codec='DWAA'; fo.directory=os.path.dirname(out); fo.file_name=os.path.basename(out)
    R={o.name:o for o in r.outputs}
    def den(sock):
        d=nd.new('CompositorNodeDenoise'); g.links.new(sock,d.inputs['Image']); 
        for a,b in (('Albedo','Denoising Albedo'),('Normal','Denoising Normal')):
            if b in R: g.links.new(R[b],d.inputs[a])
        d.inputs['HDR'].default_value=True; return d.outputs[0]
    def mix(a,b,mode):
        m=nd.new('ShaderNodeMix'); m.data_type='RGBA'; m.blend_type=mode; m.clamp_result=False; m.inputs[0].default_value=1; g.links.new(a,m.inputs[6]); g.links.new(b,m.inputs[7]); return m.outputs[2]
    for name,sock in rl_build(R,den,mix):
        fo.file_output_items.new('FLOAT' if name=='z' else 'RGBA',name); g.links.new(sock,fo.inputs[name])
    # a composite output keeps the render valid
    o=nd.new('NodeGroupOutput'); g.interface.new_socket('Image',in_out='OUTPUT',socket_type='NodeSocketColor'); g.links.new(R['Image'],o.inputs[0])
def render_passes(stop,W,spp=256,spp2=96,gpu=False,out='/tmp/pv/',built=False,which='12',win=None):
    t=time.time()
    if not built: build()
    W,H,hx,hy=plate_size(stop,W); win=(stop in 'GHIJK') if win is None else win
    sc=bpy.context.scene; vl=sc.view_layers[0]; sc.render.resolution_x=W; sc.render.resolution_y=H; sc.render.resolution_percentage=100
    cam=camera(stop,hx=hx); cyc(sc,spp,gpu); vl.cycles.denoising_store_passes=True; vl.use_pass_z=True
    for a in ('use_pass_diffuse_direct','use_pass_diffuse_indirect','use_pass_diffuse_color','use_pass_glossy_direct','use_pass_glossy_indirect','use_pass_glossy_color','use_pass_transmission_direct','use_pass_transmission_indirect','use_pass_transmission_color','use_pass_emit'): setattr(vl,a,True)
    lampo=bpy.data.objects['LAMP']; others=[o for o in bpy.data.objects if (o.type=='LIGHT' and o is not lampo) or o.name.startswith('EMIT_') or getattr(o,'lightgroup','') in('win','prac') and o.type=='MESH']+[bpy.data.objects['lantern_proxy']]
    sc.render.image_settings.file_format='JPEG'; name=stop if isinstance(stop,str) else stop['name']
    print('build %.1f'%(time.time()-t)); 
    if '1' in which:
        t=time.time(); lampo.hide_render=True; 
        comp(sc,vl,os.path.join(out,name+'_s'),None,lambda R,den,mix:[('amb',den(R['Combined_amb'])),('prac',den(R['Combined_prac'])),]+([('win',den(R['Combined_win']))] if win else [])+[('z',R['Depth'])])
        sc.render.filepath=os.path.join(out,name+'_tmp1.jpg'); bpy.ops.render.render(write_still=True); print('PASS1 %s %.1fs'%(name,time.time()-t))
    if '2' in which:
        t=time.time(); lampo.hide_render=False; st=[]
        for o in others: st.append((o,o.hide_render)); 
        for o in others:
            if o.type=='LIGHT' or o.name=='lantern_proxy': o.hide_render=True
        w=sc.world.node_tree.nodes['Background'].inputs[1]; w0=w.default_value; w.default_value=0
        # emissive meshes stay in the picture but do not shine
        em=[]
        for m in bpy.data.materials:
            if m.name.split('|')[0] in('emit','neon','blind','img','paper','room','glow'):
                for n in m.node_tree.nodes:
                    if n.type=='EMISSION' or n.type=='BSDF_PRINCIPLED':
                        s=n.inputs.get('Strength') or n.inputs.get('Emission Strength'); 
                        lk=[l for l in m.node_tree.links if l.to_socket==s]; em.append((m,s,s.default_value,lk[0].from_socket if lk else None))
                        for l in lk: m.node_tree.links.remove(l)
                        s.default_value=0
        sc.cycles.samples=spp2
        def b2(R,den,mix):
            dd=mix(den(R['Diffuse Direct']),R['Diffuse Color'],'MULTIPLY'); gd=mix(den(R['Glossy Direct']),R['Glossy Color'],'MULTIPLY'); di=mix(den(R['Diffuse Indirect']),R['Diffuse Color'],'MULTIPLY'); gi=mix(den(R['Glossy Indirect']),R['Glossy Color'],'MULTIPLY')
            return [('wd',mix(dd,gd,'ADD')),('wi',mix(di,gi,'ADD'))]
        comp(sc,vl,os.path.join(out,name+'_w'),None,b2); sc.render.filepath=os.path.join(out,name+'_tmp2.jpg'); bpy.ops.render.render(write_still=True); print('PASS2 %s %.1fs'%(name,time.time()-t))
        w.default_value=w0; lampo.hide_render=True
        for o,h in st: o.hide_render=h
        for m,s,v,l in em:
            s.default_value=v
            if l: m.node_tree.links.new(l,s)
    M=cam.matrix_world; json.dump(dict(name=name,W=W,H=H,hx=hx,hy=hy,m=[list(r) for r in M]),open(os.path.join(out,name+'_cam.json'),'w'))
def render_pano(W=1536,spp=128,spp2=96,gpu=False,out='/tmp/pv/',built=False,at=(0,0,1.83)):
    """what the lantern sees around itself, same light passes, equirectangular, middle of the picture looks to +Y"""
    STOPS['P']=dict(p=at,yaw=0,pitch=0,fov=42); keep=city.plate_size; g=globals(); g['plate_size']=lambda st,w:(w,w//2,1.0,.5); c0=g['camera']
    def cam(st,hx=None,**k):
        o=c0(st,hx=1.0); c=o.data; c.type='PANO'
        for tgt in (c,getattr(c,'cycles',None)):
            try: tgt.panorama_type='EQUIRECTANGULAR'
            except Exception: pass
        return o
    g['camera']=cam
    try:
        if not built: build()
        bpy.data.objects['pedestal'].hide_render=True; bpy.data.objects['lantern_proxy'].hide_render=True; render_passes('P',W,spp,spp2,gpu,out,True,'12',False); bpy.data.objects['pedestal'].hide_render=False
    finally: g['camera']=c0; g['plate_size']=keep
if __name__=='__main__' and len(sys.argv)>3 and sys.argv[1]=='pano': render_pano(int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),False,sys.argv[5],False)
elif __name__=='__main__' and len(sys.argv)>3:
    a=sys.argv
    for k,c in enumerate(a[1]): render_passes(c,int(a[2]),int(a[3]),int(a[4]),False,a[5],built=k>0)
