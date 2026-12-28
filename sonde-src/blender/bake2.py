# the bedroom: light only, into UV2. lamp (rgb), sky (open front and window), sun (what the oval patch throws back)
import bpy,os,sys,time,math
from mathutils import Vector
A=os.path.expanduser('~/claude-blend/assets/re_sonde/'); MAC=os.path.isdir(A); A=A if MAC else '/home/claude/work/bl/'
OUT=os.path.expanduser('~/claude-blend/out/re_sonde/bake2/') if MAC else '/home/claude/work/bl/'+globals().get('DIR','bake2')+'/'; os.makedirs(OUT,exist_ok=True)
g=globals(); JOB=g.get('JOB','N'); Q=g.get('Q',1.0); SP=g.get('SPP',1.0); D=bpy.data; U=.01
bpy.ops.wm.open_mainfile(filepath=A+'room.blend'); s=bpy.context.scene; s.render.engine='CYCLES'
if MAC:
    p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices()
    for d in p.devices: d.use=(d.type=='METAL')
    s.cycles.device='GPU'
s.cycles.max_bounces=12; s.cycles.diffuse_bounces=10; s.cycles.caustics_reflective=s.cycles.caustics_refractive=False; s.cycles.use_adaptive_sampling=False
O={o.name:o for o in D.objects}; NIGHT=('duvetN','pillowN','sock'); DAY=('duvetM','pillowM','mug')
for n in NIGHT: O[n].hide_render=JOB!='N'
for n in DAY: O[n].hide_render=JOB=='N'
w=D.worlds.new('w'); s.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=(1,1,1,1)
opal=D.materials['opal'].node_tree.nodes['Principled BSDF']; opal.inputs['Emission Color'].default_value=(1,1,1,1)
sl=D.lights.new('sun','SUN'); sl.energy=math.pi; sl.angle=.02; so=D.objects.new('sun',sl); s.collection.objects.link(so)
for x in('hallfloor','wall_back','wall_left','wall_right','wall_front','ceil'):
    if x in O: O[x].hide_render=True
def group(k):
    bg.inputs[1].default_value=1.0 if k=='sky' else 0; opal.inputs['Emission Strength'].default_value=60 if k=='lamp' else 0; so.hide_render=k!='sun'
    # the globe is the lamp itself: it never shadows its own light
def bake(n,k,size,spp):
    o=O[n]; size=max(64,int(size*Q)); im=D.images.new(f'{n}_{k}',size,size,float_buffer=True,alpha=False); im.colorspace_settings.name='Non-Color'; nodes=[]
    for ms in o.material_slots:
        nt=ms.material.node_tree; t=nt.nodes.new('ShaderNodeTexImage'); t.image=im; t.interpolation='Linear'; uv=nt.nodes.new('ShaderNodeUVMap'); uv.uv_map='UV2'; nt.links.new(uv.outputs[0],t.inputs[0]); nt.nodes.active=t; nodes+=[(nt,t),(nt,uv)]
        pr=nt.nodes.get('Principled BSDF'); 
        if pr: pr['m']=pr.inputs['Metallic'].default_value; pr.inputs['Metallic'].default_value=0
    o.data.uv_layers.active=o.data.uv_layers['UV2']
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; group(k); s.cycles.samples=max(1,int(spp*SP)); t=time.time()
    bpy.ops.object.bake(type='DIFFUSE',pass_filter={'INDIRECT'} if k=='sun' else {'DIRECT','INDIRECT'},margin=max(3,int(10*Q)),margin_type='EXTEND',use_clear=True)
    for ms in o.material_slots:
        pr=ms.material.node_tree.nodes.get('Principled BSDF')
        if pr and 'm' in pr: pr.inputs['Metallic'].default_value=pr['m']
    for nt,x in nodes: nt.nodes.remove(x)
    im.filepath_raw=OUT+f'{JOB}_{n}_{k}.exr'; im.file_format='OPEN_EXR'; im.save(); print('bake',JOB,n,k,size,s.cycles.samples,round(time.time()-t,1),flush=True)
so.rotation_euler=Vector((-1.5,1.0,-.06)).normalized().to_track_quat('-Z','Y').to_euler()
T=time.time()
SZ={'room':2048,'props':2048,'globe':128,'duvetN':1024,'duvetM':1024,'pillowN':512,'pillowM':512,'sock':256,'mug':128}
L=('room','props','globe')+(NIGHT if JOB=='N' else DAY)
for n in L:
    for k,spp in ((('lamp',1024),('sky',768)) if JOB=='N' else (('sky',768),('sun',1024))):
        if globals().get('ONLY') and f'{n}.{k}' not in ONLY: continue
        bake(n,k,SZ[n],spp)
print('TOTAL',round(time.time()-T,1))
