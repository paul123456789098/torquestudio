# PRICING, clean: three drawers come out of one dark cabinet, seen from above. The lids are blank, the page prints on them
import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_sonde/film') if os.path.isdir(os.path.expanduser('~/claude-blend')) else '/home/claude/work/film')
g_=globals(); RUNQ=g_.get('RUN',1); g_['RUN']=0
from fx import *
exec(compile(open(HERE+'/price.py').read(),'price','exec'),g_)
X0=-2350.; ZL=960.; PITCH=g_.get('pPITCH',500.); PY=[7930+PITCH*(k-1) for k in range(3)]
def cabinet():
    surf('cab',(.0125,.0135,.0155),.40,smudge=.05,dust=.01,scr=.04,finger=.0,tile=900,orange=.12,edge=.35,ecol=(.16,.16,.16),dcol=(.12,.12,.12),var=.05); surf('floorq',(.0030,.0031,.0034),.60,smudge=.05,tile=1700,var=.05); surf('holeq',(.0025,.0025,.003),.8); surf('chr',(.55,.55,.56),.24,1,smudge=.10,scr=.4,tile=90)
    # local: x along the aisle, y into the cabinet, z up; placed so that the front looks to +x of the hall
    G=Group('cabin'); H=2*UU_; L=[rr(3400,1500,3,0,750,2)]+[rr(451,H+7,4,(k-1)*PITCH,ZL+H/2,6) for k in range(3)]; G.add(plate(L,3.,.6,3,'XZ',(0,0,0)),'cab'); G.add(box(3400,30,1500,0,1,(0,760,750)),'holeq')
    for k in range(3):
        x=(k-1)*PITCH
        G.add(box(470,740,1.5,0,1,(x,380,ZL-6)),'holeq')
        for sx in(-1,1): G.add(screw(4.6,2.4,(x+sx*238,0,ZL+H+22)),'chr'); G.add(screw(4.6,2.4,(x+sx*238,0,ZL-22)),'chr')
    for z in(ZL-96,ZL+H+96): G.add(box(3400,.6,2.2,0,1,(0,-3.1,z)),'holeq')
    G.add(box(9000,9000,20,0,1,(0,-3000,-10)),'floorq'); o=G.build(angle=36); o.location=(X0*U,7930*U,0); o.rotation_euler=(0,0,math.pi/2); return o
def pull():
    """a drawer with a plain lid and a bar to pull it by. Front looks to -y"""
    G=Group('plan'); h=2*UU_-.85; zc=UU_
    G.add(plate([rr(446,h,2.4,0,zc,6)],3.4,.7,3,'XZ',(0,0,0)),'lid'); G.add(tube(racks.cat([(-120,0,zc),(-120,-22,zc),(-112,-30,zc),(112,-30,zc),(120,-22,zc),(120,0,zc)],12),5.2,20),'chr')
    for sx in(-1,1): G.add(cyl(9.,2.,.5,32,'Y',(sx*120,-1.,zc)),'chr')
    G.add(plate([rr(440,LEN+20,3,0,(LEN+20)/2+2,6)],2.2,.7,3,'XY',(0,0,h-1.1)),'lid')
    for sx in(1,-1):
        G.add(box(2.4,LEN+16,h-4,.4,1,(sx*218.6,(LEN+20)/2+2,h/2-1)),'lid')
        for y in(16,LEN-14): G.add(screw(3.4,1.4,(0,0,0),'Z'),'steel',tr(sx*206,y,h)@rot(0,'X'))
        G.add(box(3,LEN+16,10,.6,2,(sx*221.4,(LEN+20)/2+2,20)),'chr')
    G.add(box(430,LEN,3,0,1,(0,(LEN+20)/2,3)),'dark'); return G.build(angle=36)
if RUNQ:
    reset(); racks.mats(); surf('lid',(.62,.605,.56),.38,smudge=.02,dust=.02,scr=.06,finger=.04,tile=560,edge=.4,ecol=(.30,.29,.27),coat=.10,dcol=(.30,.28,.25),var=.025); cabinet(); u0=pull(); s=g_.get('SLIDE',1.); PP=g_.get('POS')
    for k,y in enumerate(PY):
        o=link(D.objects.new(f'b_plan{k}',u0.data)); w=o.modifiers.new('wn','WEIGHTED_NORMAL'); w.keep_sharp=True; o.rotation_euler=(0,0,math.pi/2); o.location=Vector((X0+(PP[k]*1000 if PP else LEN*s),y,ZL))*U; o.pass_index=k+1
    u0.hide_render=True; c=Vector((X0+300,7930,ZL))
    K=[area((X0+900,7930+1900,ZL+1900),c+Vector((40,0,0)),(700,700),g_.get('KEY',900.),(1.,.91,.79),math.radians(g_.get('SPR',52)))]; group('sun',K); group('sky',[area((X0+2200,7930-1700,ZL+1500),c,(1700,1400),g_.get('SKY',240.),(.64,.80,1.),math.radians(120))])
    A=dict(d=g_.get('pDIST',9000.),el=g_.get('pEL',57.),mm=g_.get('pMM',192.),f=8.,shift=g_.get('pSH',(0,.0))); e=math.radians(A['el']); T=Vector((X0+g_.get('pTX',255.),7930,ZL+70)); P=T+Vector((math.cos(e),0,math.sin(e)))*A['d']; c=D.cameras.new('cam'); c.sensor_width=36; c.lens=A['mm']; c.clip_end=3000; c.shift_x,c.shift_y=A['shift']; o=link(D.objects.new('cam',c)); o.location=P*U; d=(T-P).normalized(); r=Vector((0,1,0)); up=r.cross(d).normalized(); up=up if up.z>0 else -up; r=d.cross(up); o.rotation_mode='QUATERNION'; o.rotation_quaternion=Matrix((r,up,-d)).transposed().to_quaternion(); bpy.context.scene.camera=o; c.dof.use_dof=True; c.dof.focus_distance=((T-P)*U).dot(d); c.dof.aperture_fstop=A['f']/10
    out=g_.get('OUT') or (os.path.expanduser('~/claude-blend/out/re_sonde/film/') if MAC else '/home/claude/work/film/out/')
    if g_.get('PLATE'): expose(out+TAG,W_,H_,S_,**g_.get('SH',{}))
    else: shoot(out+TAG+'.exr',W_,H_,S_,**g_.get('SH',{}))
    if g_.get('DBG'): print('CAM',list(o.location),bpy.context.scene.camera.name,o.name,[list(x) for x in o.matrix_world],T,P,d)
