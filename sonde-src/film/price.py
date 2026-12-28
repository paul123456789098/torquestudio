# PRICING: from above. Three plans are three units in three racks, the one that fits comes forward
import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_sonde/film') if os.path.isdir(os.path.expanduser('~/claude-blend')) else '/home/claude/work/film')
g_=globals(); RUNP=g_.get('RUN',1); g_['RUN']=0
from fx import *
exec(compile(open(HERE+'/wall.py').read(),'wall','exec'),g_)
PY=[7324,7930,8536]; UP=20; LEN=570.
def unit():
    """2U with a plain lid, made to be printed on. Front looks to -y"""
    G=Group('plan'); h=2*UU_-.85; zc=UU_
    G.add(plate([rr(482.6,h,2.,0,zc,6),rr(446,76,4,0,zc,8)],3.4,.6,3,'XZ',(0,0,0)),'lid')
    for r in range(2): G.add(rack.hexgrille(89,8,5.0,2.1,3.6,0,zc+(r-.5)*38,1.0),'lid')
    G.add(box(448,1,78,0,1,(0,9.2,zc)),'diff')
    for sx in(1,-1): G.add(tube([(sx*232,0,18),(sx*232,-24,18),(sx*232,-30,24),(sx*232,-30,66),(sx*232,-24,72),(sx*232,0,72)],4.4,16),'steel')
    G.add(plate([rr(440,LEN+20,3,0,(LEN+20)/2+2,6)],2.2,.7,3,'XY',(0,0,h-1.1)),'lid')
    for sx in(1,-1):
        G.add(box(2.4,LEN+16,h-4,.4,1,(sx*218.6,(LEN+20)/2+2,h/2-1)),'lid')
        for y in(16,LEN-14): G.add(screw(3.4,1.4,(0,0,0),'Z'),'steel',tr(sx*206,y,h)@rot(0,'X'))
        G.add(box(3,LEN+16,10,.6,2,(sx*221.4,(LEN+20)/2+2,20)),'steel')
    G.add(box(430,LEN,3,0,1,(0,(LEN+20)/2,3)),'dark'); return G.build(angle=36)
if RUNP:
    lite=g_.get('LITE',0); reset(); clear('glass'); hall.mats(); racks.mats(); bedset.mats(); surf('lid',(.47,.468,.455),.34,smudge=.09,dust=.20,scr=.50,finger=.22,tile=420,edge=.3,ecol=(.7,.7,.7)); D.materials['lid'].node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.25
    hall.shell(CLOSED); P=hall.rows(variants=3 if lite else 6,skip={(-1,1,3),(-1,1,4),(-1,1,5),(-1,1,6),(-1,1,7)} if False else {(-1,1,4),(-1,1,5),(-1,1,6)})
    for k,y in enumerate(PY): c=racks.make(400+k,f'rackP{k}',keep=(UP,UP+2)); inst(c,(-hall.AIS,y,0),math.pi/2)
    u0=unit(); g0=racks.split(u0,'diff','plan_g'); s=g_.get('SLIDE',1.)
    for k,y in enumerate(PY):
        E=D.objects.new(f'pe{k}',None); link(E); E.location=(-hall.AIS*U,y*U,(racks.ZU+UP*UU_)*U); E.rotation_euler=(0,0,math.pi/2)
        for src,n in((u0,'b_plan'),(g0,'bg_plan')): o=u0 if False else link(D.objects.new(f'{n}{k}',src.data)); w=o.modifiers.new('wn','WEIGHTED_NORMAL'); w.keep_sharp=True; o.parent=E; o.location=(0,-LEN*s*U,0); o.pass_index=k+1
    for o in(u0,g0): o.hide_render=True
    hall.props(); D.objects['coil'].hide_render=True; day(**g_.get('DAY_',{})); racks.WAVE['k'].outputs[0].default_value=g_.get('GLOW',9.); racks.WAVE['a'].outputs[0].default_value=-1e6
    fill=area((600,7930,2900),(-2000,7930,900),(1800,1400),g_.get('FILL',500.),(.92,.95,1.)); group('sky',[fill])
    A=dict(x=-600,y=7930,z=2620,mm=38,f=5.6,shift=(0,-.035),look=(-2030,7930,960)); A.update(g_.get('CAM',{})); c=D.cameras.new('cam'); c.sensor_width=36; c.lens=A['mm']; c.clip_end=3000; c.shift_x,c.shift_y=A['shift']; o=link(D.objects.new('cam',c)); o.location=Vector((A['x'],A['y'],A['z']))*U; d=(Vector(A['look'])*U-o.location).normalized(); r=Vector((0,1,0)); up=r.cross(d).normalized(); up=up if up.z>0 else -up; r=d.cross(up); o.rotation_mode='QUATERNION'; o.rotation_quaternion=Matrix((r,up,-d)).transposed().to_quaternion(); bpy.context.scene.camera=o; c.dof.use_dof=True; c.dof.focus_distance=(Vector((-2060,7930,1045))*U-o.location).dot(d); c.dof.aperture_fstop=A['f']/10
    out=g_.get('OUT') or (os.path.expanduser('~/claude-blend/out/re_sonde/film/') if MAC else '/home/claude/work/film/out/')
    if g_.get('PLATE'): expose(out+TAG,W_,H_,S_,**g_.get('SH',{}))
    else: shoot(out+TAG+'.exr',W_,H_,S_,**g_.get('SH',{}))
