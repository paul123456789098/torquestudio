# where the cards of the five stacks are, as the lens sees them: soft edges and all. nice python3.13 t/mask.py  -> frames/final/cabinet/NNN_c.png. the page colours exactly these points
import sys,os,time,re; _op=open; FILM='/home/claude/film'; OUTF=os.environ.get('OUTF',FILM+'/frames/final')
src=_op(FILM+'/bl/t_cabinet.py').read(); src=re.sub(r'start\(2560,1440,\d+\)','start(2560,1440,32,False)',src); src=re.sub(r'\broll\(','zroll(',src)
def zroll(name,keys,pose,cam_,ids=False,left=None,out=None,need=0):
    import bpy,numpy as np,OpenEXR,cv2
    sc=bpy.context.scene; c=sc.cycles; c.use_adaptive_sampling=False; c.max_bounces=0; c.diffuse_bounces=c.glossy_bounces=c.transmission_bounces=0; c.use_light_tree=False
    def em(n,v): m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); e=t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(v,v,v,1); o=t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(e.outputs[0],o.inputs[0]); return m
    W,B=em('w1',1.),em('b0',0.)
    for o in bpy.data.objects:
        if o.type=='LIGHT': o.hide_render=True
        elif o.type in('MESH','CURVE'):
            for s in o.material_slots: s.link='OBJECT'; s.material=W if o.name=='cards' else B
    for k,u in keys:
        p='%s/%s/%03d_c.png'%(OUTF,name,k)
        if os.path.exists(p): continue
        r=pose(u); bpy.context.view_layer.update(); zc=cam_.matrix_world.translation.z
        if not -31.8<zc<-1.: continue
        t=time.time(); tmp='/tmp/_c%d.exr'%os.getpid(); q=sc.render; q.image_settings.media_type='MULTI_LAYER_IMAGE'; q.image_settings.file_format='OPEN_EXR_MULTILAYER'; q.image_settings.color_depth='16'; q.filepath=tmp; bpy.ops.render.render(write_still=True)
        f=OpenEXR.File(tmp,separate_channels=True); ch={n:v.pixels for z in f.parts for n,v in z.channels.items()}; a=ch[next(n for n in ch if n.endswith('Combined.G'))].astype(np.float32); cv2.imwrite(p,(np.clip(a,0,1)*255+.5).astype(np.uint8)); print('C',name,k,'%.1f'%zc,'%.1fs'%(time.time()-t),flush=True)
    return True
exec(compile(src,'task','exec'),dict(__name__='__task__',left=lambda:1e9,FILM=FILM,OUTF=OUTF,TASK='x',STEP=1,zroll=zroll))
