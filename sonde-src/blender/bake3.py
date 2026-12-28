# soft daylight on the whole length of the page, seen straight on: one RGB picture of pure light
import os,sys,time,json,math
A=os.path.expanduser('~/claude-blend/assets/re_sonde2'); MAC=os.path.isdir(A); sys.path.insert(0,A if MAC else '/home/claude/work/bl')
from night import *
g=globals(); PX=g.get('PX',1.4); SPP=g.get('SPP',24); UU=UU_
LIST=[('nums','blank2',2,'cream'),('stackh','blank3',3,'night'),('b0','blade',1,'led'),('b1','blade',1,'led'),('b2','blade',1,'led'),('b3','blade',1,'led'),('b4','blade',1,'led'),('slot','slot',1,'cream'),('m0','blank4',4,'cream'),('m1','blank4',4,'cream'),('m2','blank3',3,'cream'),('guardh','blank4',4,'cream'),('panel','panel',6,None),('insth','blank2',2,'graph'),('bay','bay',7,None),('under','blank3',3,'graph'),('facts','blank2',2,'graph'),('priceh','blank3',3,'cream'),('spans','spans',2,'cream'),('p0','plan2',2,'cream'),('p1','plan3',3,'orange'),('p2','plan3',3,'night'),('last','blank1',1,'cream')]
COL={'cream':(.74,.705,.61),'night':(.016,.030,.075),'graph':(.040,.043,.047),'led':(.040,.043,.047),'orange':(.82,.105,.012)}
P,Q=export.all_parts(); ALL={**P,**Q}; TOP=rack.uz(rack.CLOCK_U); z=TOP
for k,c in COL.items(): mat('b_'+k,c,0,.45)
def put(n,z,c=None):
    s=ALL[n]; o=s.copy(); 
    if c:
        o.data=s.data.copy(); 
        for i,m in enumerate(o.data.materials):
            if m.name=='blade': o.data.materials[i]=MATS['b_'+c]
    bpy.context.scene.collection.objects.link(o); o.hide_render=False; o.location=(0,0,z*U); return o
KEEP=[]
for i,(n,p,k,c) in enumerate(LIST): z-=k*UU; KEEP.append(put(p,z,c)); 
BOT=z; sh=P['shell']; sh.data=sh.data.copy(); D_=rack.uz(0)-BOT
for v in sh.data.vertices:
    if v.co.z<4.6: v.co.z-=D_*U
KEEP+= [sh,put('clock',rack.uz(rack.CLOCK_U)),put('bedframe',rack.uz(rack.BED_U)),put('room',rack.uz(rack.BED_U)),put('props',rack.uz(rack.BED_U)),put('duvetM',rack.uz(rack.BED_U))]
zz=BOT
while zz<TOP-1: r_=put('rail1',zz); r_.location.y=-.4*U; KEEP.append(r_); zz+=UU
pz=TOP-sum(k for n,p,k,c in LIST[:[l[0] for l in LIST].index('panel')+1])*UU
for i in range(9): t=put('toggle',0); t.location=((-20+i*27.6)*U,-5*U*-1*-1,(pz+196)*U); t.rotation_euler=(.32*(-1 if i in(2,7,8) else 1),0,0); KEEP.append(t)
for o in list(ALL.values()):
    if o not in KEEP: o.hide_render=True
w=D.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']; tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=-1; mr.inputs[2].default_value=1; mr.inputs[3].default_value=.45; mr.inputs[4].default_value=1.55
nt.links.new(tc.outputs['Generated'],sp.inputs[0]); nt.links.new(sp.outputs[2],mr.inputs[0]); nt.links.new(mr.outputs[0],bg.inputs[1]); bg.inputs[0].default_value=(1,1,1,1)
for m in D.materials:
    nt=m.node_tree
    if not nt or 'Material Output' not in nt.nodes: continue
    o=nt.nodes['Material Output']
    if not o.inputs['Surface'].links: continue
    src=o.inputs['Surface'].links[0].from_socket; d=nt.nodes.new('ShaderNodeBsdfDiffuse'); d.inputs['Color'].default_value=(1,1,1,1); l=nt.nodes.new('ShaderNodeLightPath'); x=nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(l.outputs['Is Camera Ray'],x.inputs[0]); nt.links.new(src,x.inputs[1]); nt.links.new(d.outputs[0],x.inputs[2]); nt.links.new(x.outputs[0],o.inputs['Surface'])
z0,z1=BOT-70,rack.uz(18)+60; H=z1-z0; W=608; c=D.cameras.new('c'); c.type='ORTHO'; c.sensor_fit='HORIZONTAL'; c.ortho_scale=W*U; c.clip_end=100; o=D.objects.new('c',c); bpy.context.scene.collection.objects.link(o); o.location=(0,-20,(z0+z1)/2*U); o.rotation_euler=(math.pi/2,0,0); s=bpy.context.scene; s.camera=o
s.render.engine='CYCLES'; s.cycles.samples=SPP; s.cycles.use_denoising=True; s.cycles.max_bounces=6; s.cycles.use_adaptive_sampling=False; s.render.resolution_x=round(W*PX); s.render.resolution_y=round(H*PX); s.view_settings.view_transform='Raw'; s.render.image_settings.file_format='OPEN_EXR'; s.render.image_settings.color_depth='16'
OUT=os.path.expanduser('~/claude-blend/out/re_sonde/') if MAC else '/home/claude/work/bl/'; s.render.filepath=OUT+'page.exr'; json.dump(dict(z0=z0,z1=z1,w=W,bottom=BOT),open(OUT+'page.json','w')); t=time.time(); bpy.ops.render.render(write_still=True); print('page',s.render.resolution_x,s.render.resolution_y,round(time.time()-t,1),'s')
