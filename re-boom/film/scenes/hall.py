# the hall: two rows of slot machines, arches of lamps over the aisle, a wet black floor, and the word at the far end
import sys,os,math,time;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from machine import *
T0=time.time();a=dict(x.split('=') for x in sys.argv[sys.argv.index('--')+1:]) if '--' in sys.argv else {}
F=lambda k,d:float(a.get(k,d))
W=int(a.get('w',756));H=int(a.get('h',round(W*827/1512)));SPP=int(a.get('spp',32));DEV=a.get('dev','CPU');OUT=a.get('out',HERE+'out/hall.exr')
reset();mt=kit();LAMP=F('lamp',.30);NROW=int(a.get('rows',13));PIT=1.62;AIS=2.02;TURN=F('turn',.42)
scr=M('screen');e=scr.n('ShaderNodeEmission');e.inputs[1].default_value=F('sk',1.6);cov=a.get('art')
if cov: # look test: covers from the folder
    im=scr.img(cov,scr.coord('UV'),color=True);scr.t.links.new(im,e.inputs[0])
scr=scr.done(e)
strip=emit('strip',(1.,.10,.20),F('st',5.));strip2=emit('strip2',(.42,.20,1.),F('st',5.)*1.3)
def side(ox,h0,d,h):
    """outline of a cabinet from the side: front at the left. x depth, z height"""
    return Polygon([(0,.10),(0,.82),(-.16,.92),(-.14,1.00),(.10,1.12),(.20,1.98),(.06,2.06),(.06,2.80),(.16,2.90),(.86,2.90),(.86,.10)])
_c={}
def cab():
    """one machine, front looks to -y, centre at x 0; returns meshes with matrices, made once"""
    if _c: return _c['p']
    w=1.16;s=side(0,0,0,0).buffer(-.035).buffer(.035);P=[];A=lambda me,mw=Matrix.Identity(4),lg=None:P.append((me,mw,lg));R90=Matrix.Rotation(math.pi/2,4,'Z')
    body=extr('cab',[s],w,.014,mt['body'],-w/2,2,.03);A(body,R90@Matrix.Identity(4))            # extruded along x after the turn
    for k in(-1,1): A(extr('cheek',[s.buffer(.022),s.buffer(-.030)],.035,.010,mt['chrome'],-.0175,2,.03),R90@Matrix.Translation((0,k*(w/2+.005),0)));A(extr('led',[s.buffer(-.040),s.buffer(-.058)],.02,.002,strip if k<0 else strip2,-.01,1,.04),R90@Matrix.Translation((0,k*(w/2+.012),0)),'strips')
    # screens: lower leans back, upper stands
    def panel(cx,cz,cy,pw,ph,tilt,idn):
        Mx=Matrix.Translation((cx,cy,cz))@Matrix.Rotation(-tilt,4,'X');q=raw_mesh('scr',np.array([(-pw/2,0,-ph/2),(pw/2,0,-ph/2),(pw/2,0,ph/2),(-pw/2,0,ph/2)]),np.array([[0,1,2],[0,2,3]]));u=q.uv_layers.new(name='UVMap');u.data.foreach_set('uv',np.array([0,0,1,0,1,1,0,0,1,1,0,1],np.float32));q.materials.append(scr);A(q,Mx,'screens')
        w_=rrect(0,0,pw,ph,.03);A(extr('fr',[w_.buffer(.045),w_.buffer(-.006)],.05,.012,mt['chrome'],-.045,3,.02),Mx);A(extr('pg',[w_],.004,.001,mt['pane'],-.014,1,.06),Mx)
        return Mx
    t=math.atan2(.10,.86);_c['s1']=panel(0,1.55,.138,1.02,.68,t,0);_c['s2']=panel(0,2.43,.045,1.02,.68,0.,1)
    # buttons
    bt=emit('btn',(1.,.55,.20),7.)
    for i in range(6): A(lathe('b%d'%i,[(.0,.035),(.045,.035),(.060,.028),(.062,.0)],20,strip if i==5 else bt),Matrix.Translation((-.36+i*.145,-.02,1.055))@Matrix.Rotation(math.radians(63),4,'X'),'strips')
    _c['p']=P;return P
def put(x,y,ry,i):
    Mw=Matrix.Translation((x,y,0))@Matrix.Rotation(ry,4,'Z')
    for me,mx,lg in cab(): o=link(bpy.data.objects.new(me.name,me));o.matrix_world=Mw@mx;o.lightgroup=lg or ''
    # lamps round the top box
    rg=np.random.default_rng(i)
    for j,p in enumerate(even(rrect(0,2.43,1.13,.80,.05),.165)): bulb(Mw@Vector((p[0],.040,p[1])),mt['wire'],'run%d'%(j%3),.8+.3*rg.random(),LAMP*.30,r=.022,rz=ry)
    return Mw
SC=[]
for i in range(-1,NROW):
    y=1.2+i*PIT
    for sx in(-1,1):
        Mw=put(sx*AIS,y,-sx*(math.pi/2-TURN),(i+1)*2+(sx>0))
        for k in('s1','s2'): m=Mw@_c[k];SC.append({'p':[list(m@Vector(p)) for p in((-.51,-.004,.34),(.51,-.004,.34),(.51,-.004,-.34),(-.51,-.004,-.34))],'id':(i+1)*4+(2 if sx>0 else 0)+(1 if k=='s2' else 0)})
# floor: black stone slabs, polished and wet
fl=M('floor');p=fl.pos();sm=fl.bw(fl.img(DL+'finger2_rough.jpg',fl.scale(p,.16)));ns=fl.noise(p,.9,5);sl=fl.n('ShaderNodeTexBrick');fl.t.links.new(p,sl.inputs['Vector']);sl.inputs['Scale'].default_value=1.;sl.offset=0.;sl.inputs['Brick Width'].default_value=1.2;sl.inputs['Row Height'].default_value=1.2;sl.inputs['Mortar Size'].default_value=.008;g=E(fl.t,sl.outputs['Fac'])
fm=fl.done(fl.principled(Base_Color=fl.mix(ns.step(.35,.7),(.012,.010,.020,1),(.026,.020,.040,1)),Roughness=((sm-.42)*.30+.055+g*.4+ns*.05).max(.03),Specular_IOR_Level=.7,Normal=fl.bump(g*-1.,.3,.01,fl.bump(ns,.04,.05))))
q=raw_mesh('floor',np.array([(-9,-9,0),(9,-9,0),(9,40,0),(-9,40,0)]),np.array([[0,1,2],[0,2,3]]));q.materials.append(fm);link(bpy.data.objects.new('floor',q))
bk=M('dark');bkm=bk.done(bk.principled(Base_Color=(.018,.012,.035,1),Roughness=.5))
for x in(-4.2,4.2): q=raw_mesh('wl',np.array([(x,-9,0),(x,40,0),(x,40,6),(x,-9,6)]),np.array([[0,1,2],[0,2,3]]));q.materials.append(bkm);link(bpy.data.objects.new('wl',q))
q=raw_mesh('ceil',np.array([(-9,-9,5.2),(9,-9,5.2),(9,40,5.2),(-9,40,5.2)]),np.array([[0,1,2],[0,2,3]]));q.materials.append(bkm);link(bpy.data.objects.new('ceil',q))
# arches
for i in range(-1,NROW-1):
    y=1.2+(i+.5)*PIT;R=2.75;z0=1.35;t=np.linspace(math.radians(8),math.radians(172),60);P=[(R*math.cos(q),y,z0+R*math.sin(q)*.98) for q in t];tube('arch',P,.055,mt['chrome'],False)
    for j,q in enumerate(np.linspace(math.radians(24),math.radians(156),27)): bulb((R*.985*math.cos(q),y-.05,z0+R*.965*math.sin(q)),mt['wire'],'arch%d'%(j%3),.9+.2*((j*7)%5)/5,LAMP*.75,r=.040)
# the word at the end of the aisle
yy=1.2+NROW*PIT+2.2+F('t',0.)*PIT;sc=F('wsc',.70);ox=-2.02*sc
for k,x in(('B',0.),('O',.84),('O',1.93),('M',3.03)): sign_letter(k,(mt['side'],mt['red'],mt['wire']),(ox+x*sc,yy,F('wz',.92)),0.,sc,seed=ord(k),group='word',lamp=LAMP*2.2,gap=.150)
bpy.context.scene.world=w=bpy.data.worlds.new('w');w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.10,.06,.24,1);w.node_tree.nodes['Background'].inputs[1].default_value=.05
area((0,yy+3,3.0),(0,0,1.4),5.,3.,(.62,.22,1.),F('back',5.),'back','word').visible_glossy=False
t=F('t',0.);OV=F('over',1.);CAM=Vector((F('cx',.0),F('cy',-2.6)+t*PIT,F('cz',1.42)));FV=2*math.degrees(math.atan(F('hh',.42)*OV*(1 if W/H>1.6 else (H/W)*1.828)))
camera(CAM,(0,CAM.y+10,F('aim',1.62)),FV,W,H,focus=F('focus',5.2),ap=F('ap',.035),ratio=1.25)
import json;json.dump({'at':list(CAM),'to':[0,CAM.y+10,F('aim',1.62)],'fov':FV,'focus':F('focus',5.2),'ap':F('ap',.035),'screens':SC,'pit':PIT,'over':OV,'t':t},open(OUT[:-4]+'.json','w'))
print('built',round(time.time()-T0,1),'s',len(bpy.data.objects),'objects',flush=True)
GR=None
if a.get('lg')=='1':
    bpy.context.scene.world.lightgroup='base'
    for o in bpy.data.objects:
        if o.lightgroup in('strips','word') or o.lightgroup.startswith('run'): o.lightgroup='base'
    GR=['base','screens','arch0','arch1','arch2']
if a.get('only')=='json': sys.exit()
render(OUT,SPP,DEV,border=[float(v) for v in a['border'].split(',')] if 'border' in a else None,groups=GR,dn=a.get('dn','1')=='1',thr=F('thr',.02));print('done',round(time.time()-T0,1),'s')
