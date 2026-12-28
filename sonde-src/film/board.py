# NUMBERS: the hall in the morning. A flip-dot board of 63 x 16 discs hangs over the aisle, sun comes through the side windows
import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_sonde/film') if os.path.isdir(os.path.expanduser('~/claude-blend')) else '/home/claude/work/film')
g_=globals(); RUN0=g_.get('RUN',1); g_['RUN']=0
from fx import *
exec(compile(open(HERE+'/trace.py').read(),'trace','exec'),g_)
BC,BR,BP=56,16,150.                       # columns, rows, pitch in mm
BY0,BZ0=15200,5450                        # distance and centre height
AZM,ELM=math.radians(27),math.radians(33); DAY=Vector((-math.cos(AZM)*math.cos(ELM),math.sin(AZM)*math.cos(ELM),-math.sin(ELM)))
def day(sunk=13.,sky=1700.,hz=0.):
    s=sun(DAY,sunk,(1.,.74,.46),.0093); K=hall.skylight(sky,(.80,.88,1.),closed=CLOSED,wbig=sky*5); hall.SKY['k'].outputs[0].default_value=7.; hall.SKY['c'].outputs[0].default_value=(1.,.93,.84,1); group('sun',[s]); group('sky',K+[o for o in D.objects if o.name.startswith(('skyc','bigsky'))]); R=[o for c in D.collections if c.name.startswith('rack') for o in c.objects]+[o for o in D.objects if o.name.startswith(('b_','bg_'))]; group('led',[o for o in R if not o.name.startswith(('glow_','bg_'))]); group('glow',[o for o in R if o.name.startswith(('glow_','bg_'))])
def board(phase=0.,state=None):
    """phase 0..1: how far every disc has turned from black to orange"""
    surf('boardk',(.018,.019,.021),.42,smudge=.12,dust=.5,scr=.5,tile=1200,edge=.3,ecol=(.10,.10,.10)); surf('dotk',(.022,.023,.025),.5,smudge=.1,dust=.35,tile=300); surf('doto',(.86,.115,.014),.40,smudge=.07,dust=.12,scr=.2,tile=300)
    W,H=BC*BP,BR*BP; G=Group('board'); n=28
    # cell plate: a shallow round seat for every disc
    bm=bmesh.new()
    for r in range(BR):
        for c in range(BC):
            x=(c-(BC-1)/2)*BP; z=(r-(BR-1)/2)*BP; q=BP/2; sq=[]
            for i in range(n): a=2*math.pi*(i+.5)/n; k=1/max(abs(math.cos(a)),abs(math.sin(a))); sq.append((math.cos(a)*q*k,math.sin(a)*q*k))
            O=[bm.verts.new(((x+a)*U,0,(z+b)*U)) for a,b in sq]; I=[bm.verts.new(((x+math.cos(2*math.pi*(i+.5)/n)*71)*U,0,(z+math.sin(2*math.pi*(i+.5)/n)*71)*U)) for i in range(n)]; J=[bm.verts.new(((x+math.cos(2*math.pi*(i+.5)/n)*70)*U,34*U,(z+math.sin(2*math.pi*(i+.5)/n)*70)*U)) for i in range(n)]
            for i in range(n): k=(i+1)%n; bm.faces.new((O[i],O[k],I[k],I[i])); bm.faces.new((I[i],I[k],J[k],J[i]))
            bm.faces.new(J)
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.normal_update()
    if sum(f.normal.y*f.calc_area() for f in bm.faces)>0: bmesh.ops.reverse_faces(bm,faces=bm.faces)
    G.add(bm,'boardk'); f=150
    G.add(plate([rr(W+2*f,H+2*f,30,0,0,6),rr(W+4,H+4,6,0,0,2)],60,3,2,'XZ',(0,-26,0)),'boardk'); G.add(box(W+2*f-20,240,H+2*f-20,6,1,(0,156,0)),'boardk')
    for k in range(8): x=-W/2-f+30+k*(W+2*f-60)/7; G.add(box(46,90,H+2*f+80,3,1,(x,320,0)),'girder')
    for sx in(-1,1):
        for x in(1500,3900): G.add(cyl(13,11000,.5,10,'Z',(sx*x,320,H/2+f+5500)),'steel'); G.add(box(150,120,170,6,2,(sx*x,320,H/2+f+50)),'steel')
    for k in range(9): x=-2600+k*42; G.add(tube(racks.cat([(x,330,H/2+f-20),(x+20,360,H/2+f+200),(x-300-k*20,420,H/2+f+420+k*20),(x-1500,480,H/2+f+1300),(x-1700,500,H/2+f+5200)],10),13,10),'cblack')
    o=G.build(angle=30); o.location=(0,BY0*U,BZ0*U)
    # discs: thin, one side black, one side orange, turning on a slanted pin
    G=Group('dots'); ax=Vector((math.sin(math.radians(35)),0,math.cos(math.radians(35)))); prof=[(0,-1.3),(62.,-1.3),(63.2,-.5)]; pro2=[(63.2,.5),(62.,1.3),(0,1.3)]
    for r in range(BR):
        for c in range(BC):
            x=(c-(BC-1)/2)*BP; z=(r-(BR-1)/2)*BP; p=phase if state is None else state[r][c]; M=Matrix.Translation(Vector((x,-1.5,z))*U)@Matrix.Rotation(math.pi*p+random.Random(r*99+c).gauss(0,.028),4,ax); G.add(lathe(prof+[(63.2,0)],36,'Y',(0,0,0),False),'dotk',M); G.add(lathe([(63.2,0)]+pro2,36,'Y',(0,0,0),False),'doto',M)
    d=G.build(angle=50); d.location=(0,BY0*U,BZ0*U); return o,d
def morninghall(lite,phase,state=None):
    reset(); clear('glass'); hall.mats(); racks.mats(); bedset.mats(); hall.shell(CLOSED); P=hall.rows(variants=3 if lite else 6); c,s,L=bedset.make(morning=True); BY=12000; inst(c,(-250,BY,0),math.pi); inst(s,(1080,BY+330,0),0); hall.props(); D.objects['slip'].location=(-700*U,(BY-1300)*U,0); D.objects['slip'].rotation_euler=(0,0,.7); bedset.LAMPN['m'].inputs['Emission Strength'].default_value=0.; return board(phase,state)
if RUN0:
    st=None
    if g_.get('SHOWN'): rows=g_['SHOWN']; st=[[1. if rows[BR-1-r][c]!=' ' else 0. for c in range(BC)] for r in range(BR)]
    morninghall(g_.get('LITE',0),g_.get('PHASE',0.),st); day(**g_.get('DAY_',{})); A=dict(x=0,y=0,z=1400,mm=34,f=5.6,shift=(0,.205)); A.update(g_.get('CAM',{})); o=camera(**A); o.data.dof.focus_distance=BY0*U
    out=g_.get('OUT') or (os.path.expanduser('~/claude-blend/out/re_sonde/film/') if MAC else '/home/claude/work/film/out/')
    if g_.get('PHASES'):
        dd=[o_ for o_ in D.objects if o_.name.startswith('dots')][0]; shown=dd
        for ph in g_['PHASES']:
            shown.hide_render=True; bb,shown=board(ph); bb.hide_render=True; import fx as _q; expose_crop(out+TAG+f'{int(ph*100):03d}',W_,H_,S_,(.185,.815,.40,.78),**g_.get('SH',{}))
    elif g_.get('PLATE'): expose(out+TAG,W_,H_,S_,**g_.get('SH',{}))
    else: shoot(out+TAG+'.exr',W_,H_,S_,**g_.get('SH',{}))
