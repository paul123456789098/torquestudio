# INSTALL: the crash cart from the aisle. A monitor with glass in front of it, a keyboard, the morning hall behind
import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_sonde/film') if os.path.isdir(os.path.expanduser('~/claude-blend')) else '/home/claude/work/film')
g_=globals(); kCUP=g_.get('kCUP_',300); RUNC=g_.get('RUN',1); g_['RUN']=0
from fx import *
exec(compile(open(HERE+'/desk.py').read(),'desk','exec'),g_)
SW,SH_=640,360; CX,CY,CZ=180,7600,1330      # screen size and centre
def cmats():
    dmats(); surf('mon',(.022,.023,.026),.42,smudge=.1,scr=.35,dust=.4,finger=.3,tile=240,orange=.4,edge=.4,ecol=(.12,.12,.12)); surf('monb',(.42,.41,.385),.44,smudge=.12,scr=.35,dust=.35,finger=.25,tile=300,orange=.4); surf('keyc',(.50,.485,.44),.46,smudge=.1,finger=.25,dust=.2,tile=120,var=.2); surf('keyd',(.24,.235,.22),.46,smudge=.1,finger=.25,dust=.2,tile=120); surf('keyo',(.72,.10,.014),.42,finger=.2,tile=120)
    surf('scr',(.0035,.0037,.004),.09,smudge=.035,finger=.35,dust=.10,tile=420,spec=.62)
def cart():
    G=Group('cartb')
    for z in(170,560,930): G.add(box(760,540,30,8,3,(CX,CY,z)),'monb'); G.add(box(720,500,6,2,1,(CX,CY,z+17)),'mon')
    for sx in(-1,1):
        for sy in(-1,1): G.add(tube([(CX+sx*350,CY+sy*245,95),(CX+sx*350,CY+sy*245,955)],16,18),'steel'); G.add(cyl(52,30,6,28,'X',(CX+sx*350,CY+sy*245,54)),'rubber')
    G.add(tube([(CX-360,CY-300,900),(CX-360,CY-330,925),(CX+360,CY-330,925),(CX+360,CY-300,900)],11,14),'steel')
    # monitor: deep steel case, a rounded bezel, glass
    G.add(plate([rr(SW+64,SH_+72,20,0,0,12),rr(SW,SH_,8,0,6,8)],26,5,4,'XZ',(CX,CY-13,CZ-6)),'monb'); G.add(plate([rr(SW+6,SH_+6,10,0,0,8),rr(SW-3,SH_-3,7,0,0,8)],12,1.5,2,'XZ',(CX,CY-4,CZ)),'mon'); G.add(box(SW+50,120,SH_+56,14,3,(CX,CY+72,CZ-6)),'monb'); G.add(box(420,90,240,16,3,(CX,CY+160,CZ-10)),'monb')
    G.add(box(190,150,16,4,2,(CX,CY+70,956)),'mon'); G.add(box(120,46,190,8,2,(CX,CY+120,1050)),'mon'); G.add(lathe([(6,0),(6,-2),(5,-3),(0,-3)],32,'Y',(CX+SW/2-6,CY-26,CZ-SH_/2-24),caps=False),'monb'); G.add(cyl(2.2,1.4,.3,16,'Y',(CX+SW/2-30,CY-26.4,CZ-SH_/2-24)),'ledg')
    # keyboard with real keys
    kx,ky,kz=CX-20,CY-190,952; tl=rot(5,'X'); K0=tr(kx,ky,kz)@tl; G.add(box(452,168,24,6,3,(0,0,12)),'monb',K0); rnd=random.Random(4); rows=[(15,0,19.2),(14,6,19.2),(13,10,19.2),(12,16,19.2)]
    for r in range(6):
        y=66-r*21.4-(4 if r else 0); x=-216.
        lay=[1]*15+[1]*3 if r==0 else [1]*13+[2]+[1]*3 if r==1 else [1.5]+[1]*12+[1.5]+[1]*3 if r==2 else [1.8]+[1]*11+[2.2]+[1]*3 if r==3 else [2.3]+[1]*10+[2.7]+[1]*3 if r==4 else [1.4,1.4,1.4,6.6,1.4,1.4,1.4]+[1]*3
        f=432/sum(lay)
        for i,w in enumerate(lay): ww=w*f; G.add(box(ww-2.6,18.4,11,2.6,3,(x+ww/2,y,30+rnd.uniform(-.3,.3))),'keyo' if (r==0 and i==0) else 'keyd' if (w!=1 or r==0 or i>=len(lay)-3) else 'keyc',K0); x+=ww
    P=[(kx+180,ky+84,kz+14),(kx+215,ky+130,kz+10),(kx+260,ky+210,kz+4),(kx+250,ky+330,kz+6),(kx+200,ky+420,kz-40),(kx+190,ky+450,kz-300)]; G.add(tube(racks.cat(P,12),3.2,10),'cblack')
    # a coffee can of pens and a roll of label tape
    G.add(lathe([(0,2),(36,2),(38,0),(38,96),(36.6,97.6),(35.4,96),(35.4,6),(0,6)],56,'Z',(CX+kCUP,CY-150,947),caps=False),'steel')
    for k in range(5): a=rnd.random()*6; G.add(tube([(CX+kCUP+math.cos(a)*8,CY-150+math.sin(a)*8,956),(CX+kCUP+math.cos(a)*31,CY-150+math.sin(a)*31,1090+rnd.random()*30)],3.4,10),rnd.choice(['inkd','keyo','monb','cblue']))
    G.add(lathe([(26,0),(44,0),(45,1),(45,21),(44,22),(26,22),(25,21),(25,1),(26,0)],56,'Z',(CX-318,CY-140,947),caps=False),'tag')
    o=G.build(angle=36); s=G2=Group('scrn'); s.add(plate([rr(SW,SH_,8,0,0,8)],3,.0,1,'XZ',(CX,CY-1,CZ)),'scr'); q=s.build(); q.pass_index=1; return o
if RUNC:
    lite=g_.get('LITE',0); reset(); clear('glass'); hall.mats(); racks.mats(); bedset.mats(); cmats(); hall.shell(CLOSED); P=hall.rows(variants=3 if lite else 6); hall.props(); D.objects['cart'].hide_render=True; D.objects['coil'].location=(-1700*U,9900*U,0); cart(); day(**g_.get('DAY_',{})); fill=area((-1500,5400,2500),(CX,CY,CZ),(1500,1100),g_.get('FILL',500.),(.92,.95,1.)); group('sky',[fill])
    A=dict(x=CX-330,y=CY-1180,z=1400,mm=36,f=4.,shift=(-.185,-.03),look=(CX-10,CY,1270)); A.update(g_.get('CAM',{})); o=camera(**A); v=o.rotation_quaternion@Vector((0,0,-1)); o.data.dof.focus_distance=(Vector((CX,CY-20,CZ))*U-o.location).dot(v)
    out=g_.get('OUT') or (os.path.expanduser('~/claude-blend/out/re_sonde/film/') if MAC else '/home/claude/work/film/out/')
    if g_.get('PLATE'): expose(out+TAG,W_,H_,S_,**g_.get('SH',{}))
    else: shoot(out+TAG+'.exr',W_,H_,S_,**g_.get('SH',{}))
