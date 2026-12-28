# four photographs for the leaflet, taken inside the same night set. SHOT 1..4, W, H, S
import os,sys,json,math
A=os.path.expanduser('~/claude-blend/assets/re_sonde2'); MAC=os.path.isdir(A); HERE=A if MAC else '/home/claude/work/bl'; sys.path.insert(0,HERE)
g=globals(); SHOT=g.get('SHOT',1); W_=g.get('W',1272); H_=g.get('H',760); S_=g.get('S',160)
from night import *
R=scene('N'); hall(); world((.35,.5,1),.006); L=lights_night(1.0)
for l in L: l.data.color=(.36,.52,1.0)
lamp(1.0,(1,.60,.28)); P=R['P']; Z=rack.uz(0)
def cables(path,scale,slide_=0,skip=()):
    v=json.load(open(path)); NN=20; mat('cable',(.88,.115,.008),0,.42); G=Group('cables')
    for c in range(40):
        q=[Vector((v[(c*NN+n)*3]*scale,v[(c*NN+n)*3+1]*scale-slide_*(1 if n<2 else max(0,1-(n-1)/8)),v[(c*NN+n)*3+2]*scale)) for n in range(NN)]
        # plug
        o=P['plug'].copy(); o.hide_render=False; bpy.context.scene.collection.objects.link(o); a=(q[0]-q[1]).normalized(); up=Vector((0,0,1)); up=(up-a*up.dot(a)); up=up.normalized() if up.length>.05 else Vector((1,0,0)); x=a.cross(up); M=Matrix((x,a,up)).transposed().to_4x4(); M.translation=q[0]*U; o.matrix_world=M
        pts=q[1:]; cr=[]
        for i in range(len(pts)-1):
            p0=pts[i-1] if i else pts[0]*2-pts[1]; p1,p2=pts[i],pts[i+1]; p3=pts[i+2] if i+2<len(pts) else p2*2-p1
            for k in range(6): t=k/6; cr.append(.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t*t*t))
        cr.append(pts[-1]); G.add(tube([tuple(p) for p in cr],1.95,12),'cable')
    return G.build(angle=80)
def glow(k=1.0,col=(1,.13,.008)):
    m=MATS['diff'].node_tree.nodes['Principled BSDF']; m.inputs['Emission Color'].default_value=(*col,1); m.inputs['Emission Strength'].default_value=4.5*k; leds(R,k*.7,(1,.16,.02))
def lens(fstop,focus):
    c=bpy.context.scene.camera; c.data.dof.use_dof=True; c.data.dof.focus_distance=(Vector(focus)*U-c.location).length; c.data.dof.aperture_fstop=fstop
def view(az,el,mm,t,f=85):
    o=cam(az,el,1000,t,f); c=o.data; c.sensor_fit='VERTICAL'; c.sensor_height=24; d=mm/2/math.tan(math.atan(12/f)); a,e=math.radians(az),math.radians(el); T=Vector(t)*U; o.location=T+Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))*d*U
if SHOT==1:
    cables(HERE+'/rest.json',1/50); area((-500,-420,520),(60,0,Z+44),(420,300),60,(1,.80,.60)); view(-38,16,84,(34,-34,Z+40)); lens(.8,(30,-44,Z+54))
def rules():
    # the time scale on the right side of every unit, as on the live model
    m=bpy.data.materials.new('rule'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.4; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(HERE+'/rule.png'); nt.links.new(t.outputs[0],b.inputs['Base Color'])
    for o,top in [(q,40.4) for q in R['blades'].values()]+[(P['ledger'],84.6)]:
        me=bpy.data.meshes.new('rule'); x=219.75*U; me.from_pydata([(x,8*U,(top-25)*U),(x,600*U,(top-25)*U),(x,600*U,top*U),(x,8*U,top*U)],[],[(0,1,2,3)]); u=me.uv_layers.new()
        for l,c in zip(u.data,((0,0),(1,0),(1,1),(0,1))): l.uv=c
        q=bpy.data.objects.new('rule',me); me.materials.append(m); bpy.context.scene.collection.objects.link(q); bpy.context.view_layer.update(); q.matrix_world=o.matrix_world
if SHOT==2:
    cables(HERE+'/rest.json',1/50,rack.slide_mm('ledger-db')); slide(R,1.0); rules(); glow(1.0); L[0].data.energy*=.35; view(52,17,430,(-30,-250,372)); lens(1.6,(-120,-400,470))
if SHOT==3:
    cables(HERE+'/fell.json',1.0); P['d0'].location=(0,0,0); o=P['d0']; bb=[Vector(c) for c in o.bound_box]; ce=sum(bb,Vector())/8; o.matrix_world=Matrix.Translation(Vector((-96,-318,5.0))*U)@Matrix.Rotation(.5,4,'Z')@Matrix.Rotation(math.pi/2*.97,4,'X')@Matrix.Translation(-ce); area((-700,-800,420),(-60,-250,0),(300,300),50,(1,.78,.55)); view(17,17,112,(-66,-288,11)); lens(.8,(-96,-322,8))
if SHOT==4:
    x,y,z,r=bed.LAMP; B=rack.uz(rack.BED_U); view(4,21,150,(x+74,y-30,B+44)); lens(1.4,(x+34,y-26,B+44))
s=bpy.context.scene; s.view_settings.exposure=.55; s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.02
if MAC:
    p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices()
    for d in p.devices: d.use=(d.type=='METAL')
    s.cycles.device='GPU'
out=(os.path.expanduser('~/claude-blend/out/re_sonde/') if MAC else '/home/claude/work/bl/')+f'ph{SHOT}{g.get("TAG","")}.png'
render(out,W_,H_,S_)
