# POLICY, large print: an old control desk in the aisle. 24 hour keys, nine service switches, one key: acts or asks
import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_sonde/film') if os.path.isdir(os.path.expanduser('~/claude-blend')) else '/home/claude/work/film')
g_=globals(); RUN1=g_.get('RUN',1); g_['RUN']=0
from fx import *
exec(compile(open(HERE+'/board.py').read(),'board','exec'),g_)
SVC=['edge','auth','cart','checkout','payments','ledger']; DY,DZ,TILT=6900,985,50.; TZ=-84.
HX0=-391; KP=34.; TX=[-344+98*i for i in range(6)]; KX=(322,-92)
def dmats():
    surf('enamel',(.80,.068,.008),.31,smudge=.03,scr=.07,dust=.01,finger=.05,tile=360,orange=.06,edge=.55,ecol=(.30,.27,.24),coat=.25); surf('cap',(.33,.315,.28),.36,smudge=.10,scr=.25,dust=.18,finger=.30,tile=150,var=.16); surf('bake',(.020,.021,.023),.40,smudge=.1,scr=.3,dust=.3,finger=.2,tile=160); surf('chrome',(.80,.80,.79),.12,1,smudge=.10,scr=.35,finger=.25,tile=120); surf('ink',(.93,.91,.85),.55,smudge=.05,scr=.15); surf('inkd',(.05,.045,.04),.6); surf('deskb',(.115,.125,.128),.46,smudge=.12,scr=.6,dust=.5,tile=700,orange=.4,edge=.45,ecol=(.34,.33,.31)); surf('tag',(.66,.60,.47),.8,smudge=.1,tile=90)
    lit('capon',(.86,.82,.72),g_.get('CAPK',1.5)); emit('lampon',(1.,.42,.10),26); emit('lampoff',(.2,.05,.01),.0,(.10,.03,.015)); emit('slit',(1.,.34,.05),18)
def lit(name,col,k):
    """a key with a lamp inside: brighter in the middle, milky"""
    m,g,o=new(name); c=g('ShaderNodeTexCoord',out=3); q=g('ShaderNodeSeparateXYZ',{0:c}); d=g.m('ADD',g.m('POWER',g.m('MULTIPLY',(q,0),4.2),2.),g.m('POWER',g.m('MULTIPLY',(q,2),2.0),2.)); f=g.ramp(d,1.3,0.,.45,1.); s=tex(g,'smudge',c,160); p=g('ShaderNodeBsdfPrincipled',{'Base Color':(*col,1),'Roughness':g.m('ADD',.28,g.m('MULTIPLY',s,.12)),'Emission Color':(1.,.86,.64,1),'Emission Strength':g.m('MULTIPLY',f,k)}); g.put(o,'Surface',p); return m
def label(t,size,x,z,mt='ink',font='SG500.ttf',al='LEFT',parent=None):
    o=link(D.objects.new('lab',flat(t,size,mt,font,al))); o.matrix_world=Matrix.Translation(Vector((x,-.12,z))*U)@Matrix.Rotation(math.pi/2,4,'X'); 
    if parent: o.parent=parent; o.matrix_parent_inverse=Matrix()
    return o
def desk(p,parent=None):
    """p 0..1: every control at the same moment of its travel. Panel local: x right, z up the slope, -y towards the hand"""
    E=D.objects.new('desk',None); link(E); E.location=(0,DY*U,DZ*U); E.rotation_euler=(math.radians(-(90-TILT)),0,0); O=[]
    G=Group('dpanel'); W,H=920,350; keys=[rr(30.6,60.6,2.6,HX0+KP*k,68,6) for k in range(24)]
    G.add(plate([rr(W,H,16,0,0,12)]+keys+[circ(7.4,x,TZ,40) for x in TX]+[circ(6.6,x+31,TZ+20,32) for x in TX]+[circ(21,KX[0],KX[1],64)],4,1.1,4,'XZ',(0,0,0)),'enamel'); G.add(box(W-8,2,H-8,0,1,(0,30,0)),'bake')
    for sx in(-1,1):
        for sz in(-1,1): G.add(screw(6.2,3.2,(sx*(W/2-18),0,sz*(H/2-18))),'chrome')
    G.add(box(W-44,.5,1.6,0,1,(0,-.1,6)),'ink')
    # desk body
    G.add(plate([rr(W+34,H+34,22,0,0,12),rr(W+2,H+2,17,0,0,12)],46,3.,4,'XZ',(0,-7,0)),'deskb')
    for x in TX:
        G.add(lathe([(13.5,0),(13.5,-1.4),(12.8,-1.8),(8.6,-1.8)],48,'Y',(x,0,TZ),caps=False),'chrome'); G.add(lathe([(11.4,-1.8),(11.4,-5.8),(10.7,-6.6),(8.2,-6.6)],6,'Y',(0,0,0),caps=False),'chrome',tr(x,0,TZ)@Matrix.Rotation(.26+x,4,'Y')); G.add(lathe([(8.1,-6.4)]+[(7.8+(.32 if i%2 else 0),-6.4-.62*i) for i in range(10)]+[(7.2,-12.6),(5.4,-12.6),(4.6,-9),(0,-9)],40,'Y',(x,0,TZ),caps=False),'chrome')
        G.add(lathe([(9.,0),(9.,-1.9),(8.2,-2.8),(6.7,-2.8)],36,'Y',(x+31,0,TZ+20),caps=False),'chrome'); G.add(lathe([(6.7,-1.8),(5.2,-4.4),(2.6,-5.8),(0,-6.1)],32,'Y',(x+31,0,TZ+20),caps=False),'lampon' if p>.6 else 'lampoff')
    G.add(lathe([(29,0),(29,-1.6),(27.6,-4.2),(22.6,-5.2),(21.4,-4.4),(21.4,2),(0,2)],80,'Y',(KX[0],0,KX[1]),caps=False),'chrome'); b=G.build(angle=36); b.parent=E; O.append(b)
    e=p*p*(3-2*p)
    for k in range(24):
        G=Group(f'hk{k}'); G.add(box(29.6,20,59.6,2.6,4,(0,0,0)),'capon' if p>.6 else 'cap'); 
        o=G.build(angle=40); o.parent=E; o.matrix_local=tr(HX0+KP*k,-3.6+7.4*e+random.Random(k).uniform(-.25,.25),68)@rot(-5.5+7.*e,'X'); O.append(o)
        q=label(str(k),18.5,0,0,'inkd','SG600.ttf','CENTER'); q.parent=o; q.matrix_local=Matrix.Translation(Vector((0,-10.08,-6.5))*U)@Matrix.Rotation(math.pi/2,4,'X'); O.append(q)
    for i,x in enumerate(TX):
        G=Group(f'tg{i}'); G.add(lathe([(3.6,4),(3.7,-6),(4.1,-18),(5.4,-31),(6.3,-38),(6.2,-42),(4.9,-44.4),(2.6,-45.6),(0,-45.8)],40,'Y',caps=False),'chrome'); o=G.build(); o.parent=E; o.matrix_local=tr(x,-8.4,TZ)@rot(31-62*e,'X'); O.append(o)
    G=Group('dkey'); G.add(cyl(17.5,4,.9,64,'Y',(0,-.6,0)),'chrome'); G.add(box(3.2,30,13.,.6,2,(0,-12,0)),'steel'); out=[(-math.cos(t)*20,math.sin(t)*18.5) for t in [2*math.pi*i/60 for i in range(60)]]; G.add(plate([out,circ(5.4,11,0,28)],3.6,.9,4,'XZ',(0,0,0)),'steel',tr(1.8,-42,0)@Matrix.Rotation(-math.pi/2,4,'Z')); o=G.build(); o.parent=E; o.matrix_local=tr(KX[0],-3,KX[1])@rot(-45+90*e,'Y'); O.append(o)
    # ring and paper tag hang from the bow of the key, always straight down the slope
    G=Group('dtag'); G.add(tube([(math.cos(t)*14,0,math.sin(t)*14) for t in [2*math.pi*i/48 for i in range(48)]],1.15,12,True),'chrome',tr(0,-51,-12)@rot(12,'X')); G.add(plate([rr(38,66,6,0,-60,8),circ(4.2,0,-33,24)],1.6,.4,2,'XZ',(0,0,0)),'tag',tr(0,-46,-2)@rot(-24,'X')); o=G.build(); o.parent=E; o.matrix_local=tr(KX[0],0,KX[1]); O.append(o)
    L=[label('Hours when Sonde may act',26,HX0-15,118,font='SG600.ttf'),label('Services it may roll back',26,HX0-15,-30,font='SG600.ttf'),label('Acts',26,KX[0]+34,KX[1]+36,font='SG600.ttf'),label('Asks',26,KX[0]-34,KX[1]+36,font='SG600.ttf',al='RIGHT')]+[label(n,23.,x,-149,font='SG600.ttf',al='CENTER') for n,x in zip(SVC,TX)]
    for q in L: m=q.matrix_world.copy(); q.parent=E; q.matrix_local=m; O.append(q)
    return E,O
def pedestal():
    G=Group('ped'); c=math.radians(90-TILT); G.add(box(880,360,DZ-190,10,3,(0,DY+170,(DZ-190)/2)),'deskb'); G.add(box(930,300,22,5,2,(0,DY+80,DZ-190)),'deskb'); G.add(box(900,420,60,8,2,(0,DY+170,30)),'bake')
    G.add(tube(racks.cat([(300,DY+350,120),(340,DY+430,20),(600,DY+700,12),(1300,DY+900,12),(2300,DY+1500,12)],14),16,12),'cblack')
    for sx in(-1,1): G.add(plate([[(DY-60,DZ-190),(DY+345,DZ-190),(DY+345,DZ+96),(DY+175,DZ+88),(DY-60,DZ-168)]],8,1.,1,'YZ',(sx*455,0,0)),'deskb')
    return G.build(angle=30)
def stage():
    """a dark floor, a far wall with one tall window that only shines on the floor"""
    surf('floorq',(.030,.031,.034),.34,smudge=.13,dust=.08,scr=.10,tile=2300,var=.16,dcol=(.12,.12,.12)); surf('wallq',(.020,.021,.024),.8,tile=2600)
    G=Group('stage'); G.add(box(30000,24000,20,0,1,(0,14000,-10)),'floorq'); G.add(box(30000,40,12000,0,1,(0,21000,6000)),'wallq'); G.build()
if RUN1:
    lite=g_.get('LITE',0); reset(); racks.mats(); bedset.mats(); surf('print',(.82,.81,.76),.6); dmats(); stage(); pedestal(); c0=Vector((0,DY-10,DZ))
    K=[area((-420,6150,3700),(-20,DY+10,DZ),(1100,700),g_.get('KEY',900.),(1.,.95,.88),math.radians(64))]; group('sun',K); group('sky',[area((1500,4300,2300),c0,(1500,1200),g_.get('SKY',300.),(.74,.86,1.),math.radians(110)),area((300,20800,5200),(0,7000,0),(2600,6000),g_.get('WIN',5200.),(.62,.78,1.))])
    A=dict(mm=50,f=6.3,d=g_.get('kD',1745.),el=g_.get('kEL',27.5),shift=(0,g_.get('kSH',.080)),up=g_.get('kUP',0.)); e=math.radians(A['el']); T=Vector((0,DY,DZ)); P=T+Vector((0,-math.cos(e),math.sin(e)))*A['d']; o=lens(tuple(P),tuple(T),A['mm'],A['f'],(0,DY-20,DZ-30),A['shift'])
    out=g_.get('OUT') or (os.path.expanduser('~/claude-blend/out/re_sonde/film/') if MAC else '/home/claude/work/film/out/'); old=[]
    for i,p in enumerate(g_.get('PS',[0.,.34,.66,1.])):
        for q in old: q.hide_render=True
        E,old=desk(p); group('led',[q for q in old if q.name.startswith(('dpanel','hk'))])
        if g_.get('PLATE'):
            if i==0: expose(out+TAG+'0',W_,H_,S_,**g_.get('SH',{}))
            else: expose_crop(out+TAG+str(i),W_,H_,S_,g_.get('CROP',(.02,.98,.0,.66)),**{k:v for k,v in g_.get('SH',{}).items() if k!='dw'})
        else: shoot(out+TAG+f'{i}.exr',W_,H_,S_,**g_.get('SH',{}))
