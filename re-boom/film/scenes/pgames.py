# the slot machine for a tall screen: one big window over two small ones, the sign in two rows
import sys,os,math,time;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import machine as mm
from machine import *
T0=time.time();a=dict(x.split('=') for x in sys.argv[sys.argv.index('--')+1:]) if '--' in sys.argv else {}
F=lambda k,d:float(a.get(k,d))
W=int(a.get('w',360));H=int(a.get('h',780));SPP=int(a.get('spp',32));DEV=a.get('dev','CPU');OUT=a.get('out',HERE+'out/pgames.exr');STEP=F('step',.011);ENV=a.get('env','env8b.hdr')
reset();wa=water();pu=puddle();asp=asphalt();mt=kit();C='/home/claude/work/boom/assets/covers/'
PU=[(.1,-2.9,2.0,1.35,.09),(-3.2,-1.1,1.0,.4,.06),(3.2,-1.2,1.0,.5,.06),(-1.2,3.2,2.4,.8,.07)]
rg=np.random.default_rng(4);ground(x0=-4.5,x1=4.5,y0=-6.2,y1=3.,step=STEP,mat=asp,wat=pu,pud=PU,rings=[(rg.uniform(-2.,2.),rg.uniform(-3.4,-1.2),.03+.40*rg.random()**1.5,.0016*(.5+rg.random())) for _ in range(30)])
mt['body']=scanpaint('body','paint_red.jpg')
W0,H0,D0,Z0=3.12,3.42,1.15,.10;mm.W0=W0
WIN=[(0.,2.44,2.50,1.70,1.6,1.68),(-.66,.98,1.10,.76,.86,.74),(.66,.98,1.10,.76,.86,.74)]
def pmachine(lamps=1.,covers=None,rk=2.2,seed=5):
    P0=lambda x,y,z:(x,y,z);B=rrect(0,Z0+H0/2,W0,H0,.26);wins=[rrect(cx,cz,w,h,.10) for cx,cz,w,h,_,_ in WIN];T=lambda me:link(bpy.data.objects.new(me.name,me))
    front=B.buffer(-.02).difference(unary_union([w.buffer(.035) for w in wins]));T(extr('front',[front],.05,.008,mt['body'],-.0,1,.02));T(extr('shell',[B,B.buffer(-.05)],D0,.02,mt['side'],-.01,2,.02));T(extr('rear',[B.buffer(-.03)],.02,.002,mt['side'],D0-.05,1,.04))
    tube('lip',[P0(x,-.012,z) for x,z in rings(B.buffer(-.015),.03)[0]],.036,mt['chrome'])
    for w in wins:
        T(extr('bez',[w.buffer(.080),w.buffer(-.004)],.13,.028,mt['chrome'],-.085,5,.012));T(extr('bez2',[w.buffer(.02),w.buffer(-.030)],.10,.012,mt['black'],-.02,3,.012));T(extr('pane',[w.buffer(.0)],.006,.001,mt['pane'],-.028,1,.03));T(extr('box',[w.buffer(.10),w.buffer(.075)],.62,.004,mt['black'],.03,1,.03))
    for i,(cx,cz,w,h,R,cell) in enumerate(WIN): o=reel('reel',w,h,R,cell,cx,cz,.075,reelmat(f'reel{i}',covers[i] if covers else None,rk,'light'));o.lightgroup='reel'+'CLR'[i]
    wire=mt['wire'];path_=rrect(0,Z0+H0/2,W0-.28,H0-.28,.17);pts=even(path_,.150);pts=pts[:len(pts)//3*3];rg=np.random.default_rng(seed)
    for i,p in enumerate(pts): bulb(P0(p[0],-.004,p[1]),wire,f'run{i%3}',.85+.3*rg.random(),lamps*1.25,r=.031,rot=rg.random()*6.28)
    for i in range(15): bulb(P0(-1.19+i*.170,-.004,1.49),wire,f'run{i%3}',.85+.3*rg.random(),lamps*1.0,r=.026,rot=rg.random()*6.28)
    s=lathe('rivet',[(.020,0),(.019,.006),(.013,.012),(.0,.014)],12,mt['chrome'])
    for p in even(rrect(0,Z0+H0/2,W0-.12,H0-.12,.21),.30,.5): o=link(bpy.data.objects.new('rv',s));o.location=P0(p[0],-.003,p[1])
    T(extr('plate',[rrect(0,.36,2.2,.22,.05)],.03,.010,mt['black'],-.022,2,.02));T(extr('plate2',[rrect(0,.36,2.26,.28,.07),rrect(0,.36,2.18,.20,.045)],.05,.012,mt['chrome'],-.045,3,.02))
    for x in(-1.15,1.15): T(extr('foot',[rrect(x,.06,.5,.12,.03)],D0-.1,.01,mt['black'],.05,1,.03))
    zb=Z0+H0+.075
    for word,cap,z in(('GAMES',.60,zb),('TOP',.60,zb+.72)):
        x=0.;gl=[]
        for ch in word: g=glyph(ch);gl.append((ch,x));x+=(g.bounds[2]+.115)*cap
        x-=.115*cap;off=-x/2;y0=.30
        for ch,xx in gl: sign_small(ch,mt,P0(off+xx,y0,z),cap,lamps,'sign',seed+ord(ch))
        for zz in(z+.10,z+cap-.10): tube('rail',[P0(off-.08,y0+.13,zz),P0(off+x+.08,y0+.13,zz)],.018,mt['steel'],False)
    for xx in np.linspace(-1.15,1.15,4): tube('post',[P0(xx,y0+.13,zb-.12),P0(xx,y0+.13,zb+(1.24 if abs(xx)<.6 else .56))],.018,mt['steel'],False)
pmachine(F('lamp',.30),[C+'goldline.png',C+'vampires.png',C+'express.png'] if a.get('art','1')=='1' else None);mm.arm(mt)
world(TEX+ENV,F('env_k',.66),rot=F('rot',-2.545),seen=F('seen',.56))
area((-2.4,4.2,5.2),(0,0,1.),4.2,1.4,(.62,.50,1.),F('top',3.6),'top','env');area((-5.0,-2.6,2.0),(-.4,0,1.4),.5,3.6,(1.,.13,.18),F('nl',7.),'neonL','left');area((5.2,-2.2,2.4),(.5,0,1.4),.5,3.8,(.36,.20,1.),F('nr',9.),'neonR','right');area((-3.4,-6.0,5.6),(.0,-.0,2.0),3.4,1.8,(.80,.72,1.),F('key',3.2),'key','env');area((-1.2,-3.0,7.4),(0,0,2.4),4.5,.7,(1.,.93,.88),F('strip',2.6),'chr','env')
CAM=Vector((F('cx',.10),F('cy',-10.4),F('cz',1.05)));OV=F('over',1.);TO=(.10,0,F('aim',2.22));FV=2*math.degrees(math.atan(F('hh',4.00)/10.4*OV))
camera(CAM,TO,FV,W,H,focus=-CAM.y,ap=F('ap',.085),ratio=1.3)
import json;json.dump({'at':list(CAM),'to':list(TO),'fov':FV,'focus':-CAM.y,'ap':F('ap',.085),'over':OV,'win':[list(w) for w in WIN]},open(OUT[:-4]+'.json','w'))
GR=['env','left','right','sign','run0','run1','run2','reelC','reelL','reelR'] if a.get('lg')=='1' else None
if GR: bpy.context.scene.world.lightgroup='env'
print('built',round(time.time()-T0,1),'s',flush=True)
render(OUT,SPP,DEV,groups=GR,dn=a.get('dn','1')=='1',thr=F('thr',.02));print('done',round(time.time()-T0,1),'s')
