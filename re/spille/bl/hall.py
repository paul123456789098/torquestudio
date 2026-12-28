# the gaming hall behind the wall, seen from the peephole (0,-6,150) looking along -y
import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_spille'))
import importlib,sp; importlib.reload(sp); from sp import *
MODE=os.environ.get('SP_MODE','base'); SW=int(os.environ.get('SP_W','4096')); SPP=int(os.environ.get('SP_S','160')); FLAT=os.environ.get('SP_FLAT')
src=open(AS+'/machine.py').read(); exec(compile(src[:src.index("# lathe('Z') turns")],'machine','exec')); gpu(SPP,True)
def setm(n,col,metal,rough,coat=0,emit=None,es=0,trans=0):
    b=sp._mats[n].node_tree.nodes['Principled BSDF'] if n in sp._mats else M(n).node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*col,1); b.inputs['Metallic'].default_value=metal; b.inputs['Roughness'].default_value=rough; b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.12; b.inputs['Transmission Weight'].default_value=trans
    if emit: b.inputs['Emission Color'].default_value=(*emit,1); b.inputs['Emission Strength'].default_value=es
    return sp._mats[n]
for a in (('teak',(.30,.135,.05),0,.40,.4),('ply',(.12,.08,.05),0,.6),('alu',(.75,.75,.76),1,.32),('console',(.68,.68,.69),1,.34),('chrome',(.86,.86,.87),1,.08),('black',(.02,.02,.022),0,.4),('rim',(.05,.05,.05),0,.4),('reel',(.85,.80,.68),0,.45),('vfd',(.01,.03,.03),0,.1)): setm(*a)
bpy.context.view_layer.update(); objs=[o for k in P for o in P[k]]; mach=join(objs,'mach'); mach.location=(0,0,-1000)
r_=random.Random(8); COLS=[(0,1,.55),(1,.62,.05),(.22,.75,1),(.72,.32,1),(1,.40,.05)]
def emis(name,col,s):
    m=D.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*[c*.5 for c in col],1); b.inputs['Roughness'].default_value=.2; b.inputs['Emission Color'].default_value=(*col,1); b.inputs['Emission Strength'].default_value=s; return m
def glassmat(i,s):
    m=D.materials.new('gm'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; t=nt.nodes.new('ShaderNodeTexImage'); t.image=D.images.load(AS+f'/art/g{i}.jpg',check_existing=True); b.inputs['Roughness'].default_value=.06; nt.links.new(t.outputs[0],b.inputs['Base Color']); nt.links.new(t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=s; return m
def unit(i,x,y,ang,grp):
    """a machine on the wall, centre 140 cm high; ang: direction it faces"""
    on=(MODE=='all') or (MODE=='base' and False) or MODE==f'm{grp}'; k=1. if on else .0
    R=Matrix.Translation((x,y,142))@Matrix.Rotation(ang,4,'Z'); o=dup(mach); o.location=(0,0,0); o.matrix_world=R
    # lamps have to differ from unit to unit: slot materials on the object
    for si,s in enumerate(o.material_slots):
        n_=s.material.name.split('.')[0]
        if n_ in ('lens','globe'): s.link='OBJECT'; c=COLS[(i+si)%5]; s.material=emis('lm',c if n_=='lens' else (1,.72,.42),(5.0 if n_=='lens' else 6.5)*k)
    me=D.meshes.new('gl'); me.from_pydata([(-36.4,-19.25,-12.6),(36.4,-19.25,-12.6),(36.4,-19.25,26.6),(-36.4,-19.25,26.6)],[],[(0,1,2,3)]); uv=me.uv_layers.new(name='UVMap'); 
    for l,q in zip(uv.data,((0,0),(1,0),(1,1),(0,1))): l.uv=q
    g=link(D.objects.new('gl',me)); me.materials.append(glassmat(i%9,5.2*k)); g.matrix_world=R; return o
XW,YW,HH=292.,-505.,318.
tile=M('tile',(.012,.05,.34),0,.10,coat=.6); nt=tile.node_tree; br=nt.nodes.new('ShaderNodeTexBrick'); br.offset=0; br.inputs['Scale'].default_value=1; br.inputs['Brick Width'].default_value=10; br.inputs['Row Height'].default_value=20; br.inputs['Mortar Size'].default_value=.18; br.inputs['Mortar Smooth'].default_value=.3; br.inputs['Color1'].default_value=(.012,.05,.34,1); br.inputs['Color2'].default_value=(.016,.066,.42,1); br.inputs['Mortar'].default_value=(.30,.29,.27,1)
tc=nt.nodes.new('ShaderNodeUVMap'); tc.uv_map='UVMap'; nt.links.new(tc.outputs[0],br.inputs['Vector']); b=nt.nodes['Principled BSDF']; nt.links.new(br.outputs['Color'],b.inputs['Base Color']); bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.5; bp.inputs['Distance'].default_value=.4; bp.invert=True; nt.links.new(br.outputs['Fac'],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
floor=M('floor',(.5,.48,.44),0,.16,coat=.3); nt=floor.node_tree; ch=nt.nodes.new('ShaderNodeTexChecker'); ch.inputs['Scale'].default_value=1/30.; ch.inputs['Color1'].default_value=(.56,.53,.47,1); ch.inputs['Color2'].default_value=(.028,.032,.05,1); u=nt.nodes.new('ShaderNodeUVMap'); u.uv_map='UVMap'; nt.links.new(u.outputs[0],ch.inputs['Vector']); nt.links.new(ch.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color']); ns=nt.nodes.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=.05; mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value=.07; mr.inputs['To Max'].default_value=.30; nt.links.new(u.outputs[0],ns.inputs['Vector']); nt.links.new(ns.outputs[0],mr.inputs[0]); nt.links.new(mr.outputs[0],nt.nodes['Principled BSDF'].inputs['Roughness'])
wood=M('panel',(.26,.115,.045),0,.38,coat=.2); nt=wood.node_tree; nw=nt.nodes.new('ShaderNodeTexNoise'); nw.inputs['Scale'].default_value=1; nw.inputs['Detail'].default_value=6; mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.7,.02,1); u=nt.nodes.new('ShaderNodeUVMap'); u.uv_map='UVMap'; cr=nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position=.32; cr.color_ramp.elements[0].color=(.10,.040,.015,1); cr.color_ramp.elements[1].position=.70; cr.color_ramp.elements[1].color=(.40,.19,.075,1); nt.links.new(u.outputs[0],mp.inputs[0]); nt.links.new(mp.outputs[0],nw.inputs['Vector']); nt.links.new(nw.outputs[0],cr.inputs[0]); nt.links.new(cr.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color'])
ceil=M('ceil',(.035,.05,.10),0,.7); cream=M('cream',(.74,.68,.56),0,.6); steel=M('steel',(.72,.72,.73),1,.22); seat=M('seat',(.62,.03,.02),0,.35,coat=.4); seat2=M('seat2',(.02,.09,.50),0,.35,coat=.4); lam=M('lam',(.80,.78,.72),0,.22,coat=.5); cof=M('cof',(.03,.012,.005),0,.05); glassm=M('bottle',(.75,.95,.85),0,.02,trans=1,ior=1.45); yelm=M('yelm',(.95,.45,.01),0,.3,coat=.5)
def q(name,size,loc,mat,bev=0): o=box(name,size,loc,bev,3,mat); boxuv(o); return o
q('fl',(2*XW+20,-YW+40,4),(0,YW/2,-2),floor); q('ce',(2*XW+20,-YW+40,4),(0,YW/2,HH+2),ceil)
for (sx,sy,cx,cy_) in ((2*XW+16,8,0,YW-4),(8,-YW+20,-XW-4,YW/2),(8,-YW+20,XW+4,YW/2),(2*XW+16,8,0,4)):
    q('dado',(sx,sy,100),(cx,cy_,50),tile); q('rail',(sx+ (0 if sx>9 else 5),sy+(5 if sx>9 else 0),4.5),(cx,cy_,102.3),wood,.8)
    q('pan',(sx,sy,96),(cx,cy_,152),wood); q('rail2',(sx+(0 if sx>9 else 4),sy+(4 if sx>9 else 0),3),(cx,cy_,201),wood,.6); q('up',(sx,sy,HH-202),(cx,cy_,(HH+202)/2),cream)
for i in range(6): q('beam',(2*XW,16,20),(0,-50-i*88,HH-10),wood,1.0)
# machines: far wall 5, sides 3 + 3
n_=0
for i in range(5): unit([0,3,1,6,2][i],(i-2)*106.,YW+.5,math.pi,1+(i%2)); 
for i in range(3): unit([5,8,4][i],-XW+.5,-150-i*122,math.pi/2,1+((i+1)%2)); unit([7,2,6][i],XW-.5,-150-i*122,-math.pi/2,1+(i%2))
def stool(x,y,m,h=74):
    cyl('s',18.5,7,(x,y,h),bev=2.6,v=48,mat=m); cyl('sr',19.0,1.6,(x,y,h-3.2),bev=.4,v=48,mat=steel); cyl('sp',2.4,h-6,(x,y,h/2-2),v=24,mat=steel); bpy.ops.mesh.primitive_torus_add(major_radius=15,minor_radius=1.0,location=(x,y,26)); t=bpy.context.object; t.data.materials.append(steel); smooth(t,60); o=lathe('sf',[(0,3.4),(3.4,3.2),(8,2.4),(18,1.1),(21,.7),(21,0),(0,0)],48,(0,0,0),'Z',steel); o.location=(x,y,0)
for i in range(5): stool((i-2)*106+r_.uniform(-9,9),YW+78+r_.uniform(-7,9),seat if i%2 else seat2)
for i in range(3): stool(-XW+80+r_.uniform(-6,6),-150-i*122+r_.uniform(-8,8),seat2 if i%2 else seat); stool(XW-80+r_.uniform(-6,6),-150-i*122+r_.uniform(-8,8),seat if i%2 else seat2)
# a table with cups, a bottle and coins
def table(x,y,r=36,h=72):
    cyl('tt',r,3.2,(x,y,h),bev=.7,v=96,mat=lam); cyl('te',r+.5,2.2,(x,y,h),bev=.5,v=96,mat=steel); cyl('tp',3.2,h-2,(x,y,h/2),v=32,mat=steel); o=lathe('tf',[(0,4),(4,3.8),(12,2.4),(24,1.0),(26,.6),(26,0),(0,0)],64,(0,0,0),'Z',steel); o.location=(x,y,0); return h+1.6
def cup(x,y,z,m):
    o=lathe('cup',[(0,0),(2.4,0),(2.7,.3),(3.6,2.2),(4.1,5.2),(4.2,6.2),(4.0,6.2),(3.85,5.2),(3.3,2.4),(0,1.0)],48,(0,0,0),'Z',m,50); o.location=(x,y,z+.9); c=cyl('cf',3.85,.1,(x,y,z+6.1),v=40,mat=cof); s=lathe('sau',[(0,0),(3.4,0),(6.8,1.1),(7.1,1.4),(6.8,1.45),(3.2,.5),(0,.5)],56,(0,0,0),'Z',m,50); s.location=(x,y,z); bpy.ops.mesh.primitive_torus_add(major_radius=1.7,minor_radius=.36,location=(x+4.6,y,z+4.2),rotation=(math.pi/2,0,0)); t=bpy.context.object; t.data.materials.append(m); smooth(t,60)
def bottle(x,y,z): o=lathe('bo',[(0,0),(2.9,0),(3.1,.3),(3.1,11),(2.7,13.6),(1.35,17.5),(1.25,21.6),(1.45,21.8),(1.45,22.6),(1.05,22.6),(1.05,17.6),(2.4,13.4),(2.8,11),(2.8,.8),(0,.8)],48,(0,0,0),'Z',glassm,50); o.location=(x,y,z); cyl('lb',3.16,5.6,(x,y,z+6.6),v=48,mat=yelm)
z=table(-62,-205); cup(-74,-196,z,lam); cup(-52,-218,z,yelm); bottle(-58,-190,z)
for i in range(7): a=r_.uniform(0,6.28); d_=r_.uniform(4,12); cyl('coin',1.35,.22,(-70+math.cos(a)*d_,-222+math.sin(a)*d_*.6,z+.12+.22*(i%3)),bev=.05,v=32,mat=setm('coin',(.9,.66,.32),1,.22) if i%2 else steel)
z=table(74,-300); cup(66,-290,z,lam); bottle(86,-306,z); cup(84,-284,z,M('bluc',(.02,.10,.55),0,.2,coat=.5))
for (x,y,m) in ((-112,-250,seat),(-20,-262,seat2),(118,-352,seat2),(28,-348,seat)): stool(x,y,m,46)
# sign on the far wall and pendants
B=1. if MODE in('base','all') else 0.
me=D.meshes.new('sg'); W_,H_=150,55.5; me.from_pydata([(-W_/2,YW+9,232),(W_/2,YW+9,232),(W_/2,YW+9,232+H_),(-W_/2,YW+9,232+H_)],[],[(1,0,3,2)]); uv=me.uv_layers.new(name='UVMap')
for l,qv in zip(uv.data,((0,0),(1,0),(1,1),(0,1))): l.uv=qv
sg=link(D.objects.new('sg',me)); m=D.materials.new('sgm'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; t=nt.nodes.new('ShaderNodeTexImage'); t.image=D.images.load(AS+'/art/logo.png'); nt.links.new(t.outputs[0],b.inputs['Emission Color']); nt.links.new(t.outputs[1],b.inputs['Alpha']); b.inputs['Emission Strength'].default_value=7*B; b.inputs['Base Color'].default_value=(.8,.8,.8,1); me.materials.append(m)
gl=emis('pend',(1,.66,.34),5.0*B); gl.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.8,.76,.68,1)
for (x,y) in ((-62,-205),(74,-300),(-150,-395),(170,-150)): cyl('cd',.4,HH-232,(x,y,(HH+232)/2),v=12,mat=M('dk',(.03,.03,.03),0,.5)); cyl('cp',4,7,(x,y,233),bev=1,mat=steel); sphere('pg',13.5,(x,y,217),gl,64,32)
w=D.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[1].default_value=0
sc=bpy.context.scene; sc.cycles.max_bounces=8; sc.cycles.sample_clamp_indirect=6; sc.cycles.use_adaptive_sampling=True; sc.cycles.adaptive_threshold=.02
if FLAT: cam((0,-6,150),(0,-300,138),14); render(OUT+f'/hall_{MODE}.jpg',1200,900,'JPEG')
else:
    c=D.cameras.new('p'); c.type='PANO'
    try: c.panorama_type='EQUIRECTANGULAR'
    except Exception: c.cycles.panorama_type='EQUIRECTANGULAR'
    o=link(D.objects.new('p',c)); o.location=(0,-6,150); o.rotation_euler=(math.radians(90),0,math.radians(180)); sc.camera=o; c.clip_start=1; c.clip_end=1e5
    # 150 x 110 degrees around the view axis
    sc.render.use_border=True; sc.render.use_crop_to_border=True; sc.render.border_min_x=.5-75/360; sc.render.border_max_x=.5+75/360; sc.render.border_min_y=.5-55/180; sc.render.border_max_y=.5+55/180
    render(OUT+f'/hall_{MODE}.exr',SW*2,SW,'OPEN_EXR')
