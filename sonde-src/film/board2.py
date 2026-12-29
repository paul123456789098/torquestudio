# NUMBERS, close: the same flip-dot board on a painted wall, straight on. Nothing else in the picture
import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_sonde/film') if os.path.isdir(os.path.expanduser('~/claude-blend')) else '/home/claude/work/film')
g_=globals(); RUN1=g_.get('RUN',1); g_['RUN']=0
from fx import *
exec(compile(open(HERE+'/board.py').read(),'board','exec'),g_)
def clean():
    """wiped this morning: black is black"""
    surf('boardk',(.0105,.011,.0125),.40,smudge=.05,dust=.05,scr=.35,tile=1200,edge=.35,ecol=(.09,.09,.09),dcol=(.12,.12,.12),var=.05,spec=.25); surf('dotk',(.0080,.0084,.0095),.46,smudge=.05,dust=.03,tile=300,dcol=(.12,.12,.12),var=.05,spec=.22); surf('doto',(.88,.062,.008),.38,smudge=.05,dust=.03,scr=.15,tile=300,var=.05,spec=.3)
def wall():
    surf('plaster',(.205,.195,.175),.85,smudge=.14,dust=.10,scr=.04,tile=3600,orange=.4,var=.12); surf('dado',(.020,.0235,.027),.42,smudge=.06,dust=.05,scr=.06,finger=.04,tile=3000,orange=.4,var=.08,dcol=(.10,.10,.10)); surf('stripe',(.42,.40,.35),.6,smudge=.1,tile=900)
    G=Group('wall2'); G.add(box(26000,60,8200,0,1,(0,30,8300)),'plaster'); G.add(box(26000,64,4200,0,1,(0,28,2100)),'dado'); o=G.build(); o.location=(0,(BY0+330)*U,0); return o
def light2():
    """one tall window behind the camera: a calm even patch of morning sun over the whole board, shade below it"""
    d=Vector((-.40,.80,-.45)).normalized(); s=sun(d,g_.get('SUN',9.),(1.,.80,.56),g_.get('ANG',.020)); group('sun',[s]); w=BY0+330; gy=w-9000.; k=9000./d.y; q=lambda x,z:(x-d.x*k,gy,z-d.z*k)
    P=g_.get('PATCH',(-6400.,5700.,3890.,7900.)); x0,x1,z0,z1=P; big=60000.; surf('gob',(.02,.02,.02),.9); m=MATS['gob']; bars=g_.get('BARS',[(-4650.,190.),(4350.,190.)]); V=[];F=[]
    def quad(a,b,c,e): n=len(V); V.extend([Vector(q(a,c))*U,Vector(q(b,c))*U,Vector(q(b,e))*U,Vector(q(a,e))*U]); F.append((n,n+1,n+2,n+3))
    quad(-big,x0,-big,big); quad(x1,big,-big,big); quad(x0,x1,-big,z0); quad(x0,x1,z1,big)
    for x,t in bars: quad(x-t/2,x+t/2,z0,z1)
    me=D.meshes.new('gobo'); me.from_pydata(V,[],F); me.materials.append(m); g=D.objects.new('gobo',me); link(g); g.visible_camera=False; g.visible_diffuse=False; g.visible_glossy=False; g.visible_transmission=False
    A=[area((-5200,BY0-9500,8200),(-600,BY0,4300),(5200,4200),g_.get('SKY',5200.),(.70,.83,1.),math.radians(150)),area((9000,BY0-5200,9500),(0,BY0,5400),(3000,5000),g_.get('SKY2',900.),(1.,.90,.78),math.radians(150))]; group('sky',A)
if RUN1:
    st=None; reset(); clear('glass'); hall.mats(); racks.mats(); bedset.mats(); wall()
    if g_.get('SHOWN'): rows=g_['SHOWN']; st=[[1. if rows[BR-1-r][c]!=' ' else 0. for c in range(BC)] for r in range(BR)]
    bo,dd=board(g_.get('PHASE',0.),st); clean()
    for o in list(D.objects):
        if o.name.startswith('board') and False: pass
    light2(); FW=g_.get('FW',10086.); mm=g_.get('MM',50.); zc=g_.get('ZC',4640.); cz=g_.get('CZ',3300.); cx=g_.get('CX',0.); d=mm/36*FW; o=lens((cx,BY0-d,cz),(cx,BY0,cz),mm,g_.get('F',5.6),(0,BY0,cz),(-cx/FW,(zc-cz)/FW))
    out=g_.get('OUT') or (os.path.expanduser('~/claude-blend/out/re_sonde/film/') if MAC else '/home/claude/work/film/out/')
    if g_.get('PHASES'):
        shown=dd
        for ph in g_['PHASES']:
            p=out+TAG+f'{int(ph*100):03d}'
            if os.path.exists(p+'.exr') and not g_.get('AGAIN'): continue
            shown.hide_render=True; bb,shown=board(ph); bb.hide_render=True; clean(); expose_crop(p,W_,H_,S_,g_.get('CROP',(.068,.932,.41,.875)),**g_.get('SH',{}))
    elif g_.get('PLATE'): expose(out+TAG,W_,H_,S_,**g_.get('SH',{}))
    else: shoot(out+TAG+'.exr',W_,H_,S_,**g_.get('SH',{}))
