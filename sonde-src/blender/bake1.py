# soft light of the night, seen straight on from every side: EXR per view and light group
import os,sys,time,json
A=os.path.expanduser('~/claude-blend/assets/re_sonde'); MAC=os.path.isdir(A); sys.path.insert(0,A if MAC else '/home/claude/work/bl')
from night import *
OUT=os.path.expanduser('~/claude-blend/out/re_sonde/bake1/') if MAC else '/home/claude/work/bl/bake1/'; os.makedirs(OUT,exist_ok=True)
G_=globals(); JOB=G_.get('JOB','closed'); Q_=G_.get('Q',1.0); SP=G_.get('SPP',1.0)
def probe():
    """camera rays see white diffuse, every other ray sees the real material: the picture is pure light"""
    for m in D.materials:
        nt=m.node_tree
        if not nt or 'Material Output' not in nt.nodes: continue
        o=nt.nodes['Material Output']; src=o.inputs['Surface'].links[0].from_socket; d=nt.nodes.new('ShaderNodeBsdfDiffuse'); d.inputs['Color'].default_value=(1,1,1,1); l=nt.nodes.new('ShaderNodeLightPath'); x=nt.nodes.new('ShaderNodeMixShader')
        nt.links.new(l.outputs['Is Camera Ray'],x.inputs[0]); nt.links.new(src,x.inputs[1]); nt.links.new(d.outputs[0],x.inputs[2]); nt.links.new(x.outputs[0],o.inputs['Surface'])
def ortho(name,loc,look,up,w,h,ppmm):
    c=D.cameras.new(name); c.type='ORTHO'; c.ortho_scale=max(w,h)*U; c.clip_end=400; c.clip_start=.0005; o=D.objects.new(name,c); bpy.context.scene.collection.objects.link(o); o.location=Vector(loc)*U
    f=Vector(look).normalized(); u=Vector(up); r=f.cross(u).normalized(); u=r.cross(f); o.matrix_world=Matrix.Translation(Vector(loc)*U)@Matrix((r,u,-f)).transposed().to_4x4()
    return dict(o=o,w=max(4,round(w*ppmm*Q_)),h=max(4,round(h*ppmm*Q_)))
R=scene('N'); F,W=hall(); world((0,0,0),0); H=HALL
VI={'front':ortho('front',(0,-2000,452.5),(0,1,0),(0,0,1),608,925,1.5),'right':ortho('right',(2000,90,452.5),(-1,0,0),(0,0,1),1120,925,1.5),'top':ortho('top',(0,90,2900),(0,0,-1),(0,1,0),608,1120,1.5),
 'floorN':ortho('floorN',(0,90,2.5),(0,0,-1),(0,1,0),1500,1700,.8),'floorF':ortho('floorF',(150,-625,2.5),(0,0,-1),(0,1,0),5100,4750,.16),
 'wallB':ortho('wallB',(150,1700,1700),(0,1,0),(0,0,1),5100,3400,.14),'wallL':ortho('wallL',(-2350,-625,1700),(-1,0,0),(0,0,1),4750,3400,.14),'wallR':ortho('wallR',(2650,-625,1700),(1,0,0),(0,0,1),4750,3400,.14)}
L=lights_night(1.0); moon,fills=L[0],L[1:]; lamp(1.0); led=leds(R,1.0)
probe()
s=bpy.context.scene; s.render.engine='CYCLES'
if MAC:
    p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices()
    for d in p.devices: d.use=(d.type=='METAL')
    s.cycles.device='GPU'
s.render.use_persistent_data=True; s.cycles.max_bounces=10; s.cycles.diffuse_bounces=8; s.cycles.use_denoising=True; s.cycles.use_adaptive_sampling=False; s.cycles.caustics_reflective=s.cycles.caustics_refractive=False
s.view_layers[0].use_pass_diffuse_indirect=True; s.view_layers[0].use_pass_diffuse_direct=True
im=s.render.image_settings
try: im.media_type='MULTI_LAYER_IMAGE'
except Exception as e: print('media',e)
im.file_format='OPEN_EXR_MULTILAYER'; im.color_depth='16'; im.exr_codec='ZIP'
opal=MATS['opal'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; lampk=opal.default_value
def group(g):
    moon.hide_render=g!='moon'; 
    for f in fills: f.hide_render=g!='fill'
    opal.default_value=lampk if g=='lamp' else 0
    for l in led: l.hide_render=g!='alarm'
def shoot(v,g,tag,spp):
    c=VI[v]; s.camera=c['o']; s.render.resolution_x=c['w']; s.render.resolution_y=c['h']; s.cycles.samples=max(1,int(spp*SP)); group(g); s.render.filepath=OUT+f'{tag}_{v}_{g}.exr'; t=time.time(); bpy.ops.render.render(write_still=True); print('shot',tag,v,g,c['w'],c['h'],round(time.time()-t,1),flush=True)
T0=time.time()
SPN={'moon':1500,'fill':384,'lamp':512,'alarm':384}
if JOB=='closed':
    for v in('front','right','top','floorN'):
        for g in SPN: shoot(v,g,'c',SPN[g])
elif JOB=='far':
    for v in('floorF','wallB','wallL','wallR'):
        for g in SPN: shoot(v,g,'c',SPN[g])
elif JOB=='out':
    slide(R,1.0)
    for v in('front','right','top','floorN'):
        for g in('moon','fill','lamp'): shoot(v,g,'o',SPN[g])
    for n in rack.SERV[:-1]: R['blades'][n].visible_camera=False
    for n in('shell','clock','bedframe','room','props','globe','duvetN','pillowN','sock'): R['P'][n].visible_camera=False
    for g in('moon','fill','lamp'): shoot('top',g,'ob',SPN[g])
print('TOTAL',time.time()-T0)
