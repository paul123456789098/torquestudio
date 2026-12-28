# the same frame, the same camera, by a path tracer: what the page has to look like
import sys, os, json, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('X','1'); import bpy, numpy as np
import env; from blkit import *
from mathutils import Quaternion
J=json.load(open(sys.argv[1])); out=sys.argv[2]; W=int(sys.argv[3]); spp=int(sys.argv[4]); nm=sys.argv[5] if len(sys.argv)>5 else 'nulla'
env.studio(); sc=bpy.context.scene
KIND=dict(alu=((.775,.78,.787),1,.235),aluraw=((.70,.705,.71),1,.30),polished=((.86,.863,.868),1,.07),blasted=((.415,.432,.395),1,.42),blackened=((.07,.072,.079),1,.30),steel=((.6,.595,.585),1,.17),steelp=((.755,.75,.74),1,.075),nylon=((.0155,.0165,.0185),0,.47),rubber=((.01,.01,.011),0,.5),black=((.012,.012,.013),0,.34))
C={}
def mats(k):
    if k in C: return C[k]
    if k in ('lens','lensdark','lensbrown','mirror'):
        t={'lens':(.026,.0275,.030),'lensdark':(.02,.021,.024),'lensbrown':(.085,.04,.014),'mirror':(.05,.05,.053)}[k]; m=bpy.data.materials.new(k); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); L=nt.links; o=nt.nodes.new('ShaderNodeOutputMaterial')
        a=nt.nodes.new('ShaderNodeBsdfTransparent'); a.inputs[0].default_value=(*[c**.31 for c in t],1); g=nt.nodes.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.012; f=nt.nodes.new('ShaderNodeFresnel'); f.inputs[0].default_value=1.52 if k!='mirror' else 6.; x=nt.nodes.new('ShaderNodeMixShader'); L.new(f.outputs[0],x.inputs[0]); L.new(a.outputs[0],x.inputs[1]); L.new(g.outputs[0],x.inputs[2]); L.new(x.outputs[0],o.inputs[0]); C[k]=m; return m
    if k=='silicone': C[k]=principled(k,(.9,.92,.93),0,.22,Transmission_Weight=.85,IOR=1.41); return C[k]
    c,me,r=KIND[k]; m=principled(k,c,me,r); 
    if k in('alu','blackened','aluraw'):
        b=m.node_tree.nodes['Principled BSDF']; b.inputs['Anisotropic'].default_value=.75 if k=='alu' else .4; t=m.node_tree.nodes.new('ShaderNodeTangent'); t.direction_type='UV_MAP'; t.uv_map='mm'; m.node_tree.links.new(t.outputs[0],b.inputs['Tangent'])
    C[k]=m; return m
root,obs=load(f'/home/claude/work/geo/npz/{nm}.npz',mats)
bq=lambda q: Quaternion((q[3],q[0],-q[2],q[1])); bv=lambda v: Vector((v[0],-v[2],v[1]))*S
Q=bq(J['q']); root.rotation_mode='QUATERNION'; root.rotation_quaternion=Q; root.location=bv(J['p'])+Q@bv(J['rp'])
# the wall is there for the eye only, so that the light stays the same as in the panorama
bpy.ops.mesh.primitive_plane_add(size=60,location=(0,1.25,0),rotation=(math.pi/2,0,0)); w=bpy.context.object; m=env.emis('wall',float(os.environ.get('WALL','6.')),(.957,.965,.969)); w.data.materials.append(m)
w.visible_glossy=False; w.visible_diffuse=False; w.visible_shadow=False; w.visible_transmission=True
H=round(W*J['h']/J['W']); cam=camera((0,-J['d']*S,0),(0,0,0)); cam.data.sensor_fit='VERTICAL'; cam.data.angle=math.radians(J['fov']); 
sc=cycles(spp,W,H,gpu=False,bounces=8); sc.cycles.transparent_max_bounces=16; sc.view_settings.exposure=math.log2(float(os.environ.get('EXP','1.05'))); sc.render.image_settings.file_format='PNG'; sc.render.filepath=out
if os.environ.get('CROP'): a=[float(x) for x in os.environ['CROP'].split(',')]; sc.render.use_border=True; sc.render.use_crop_to_border=True; sc.render.border_min_x,sc.render.border_max_x,sc.render.border_min_y,sc.render.border_max_y=a
bpy.ops.render.render(write_still=True)
