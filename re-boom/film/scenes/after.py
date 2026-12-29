# after the show: the letters lie where the blast left them, the shell is a bowl of coins, a few lamps still work
import sys,os,math,time;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sign import *
T0=time.time();a=dict(x.split('=') for x in sys.argv[sys.argv.index('--')+1:]) if '--' in sys.argv else {}
F=lambda k,d:float(a.get(k,d))
W=int(a.get('w',756));H=int(a.get('h',round(W*827/1512)));SPP=int(a.get('spp',32));DEV=a.get('dev','CPU');OUT=a.get('out',HERE+'out/after.exr');ENV=a.get('env','env8.hdr')
reset();red=paint(wear=1.35);ins=paint('inside',((.28,.0038,.0165,1),(.48,.010,.040,1)),.95,1.6);side=paint('side',((.020,.013,.050,1),(.040,.024,.090,1)),1.4,1.5);st=steel();gd=gold();wh=whitep();wa=water();pu=puddle();asp=asphalt();wire=filament('wire',2500,150);cg=gold('coins',.17,scr_=.5)
PU=[(.1,-4.2,2.2,1.7,.10),(2.9,-1.7,1.2,.5,.06),(1.2,2.6,2.6,.8,.07)] if a.get('pt')=='1' else [(-.3,-2.3,2.6,.75,.085),(2.9,-1.7,1.2,.5,.06),(-3.3,-1.2,1.1,.45,.06),(1.2,2.6,2.6,.8,.07),(-3.,3.,2.2,.7,.07)]
ground(step=F('step',.011),mat=asp,wat=pu,pud=PU);GZ=.030;solid=[]
def seat(objs,sink=.012):
    """set the group down on the street"""
    bpy.context.view_layer.update();P=np.concatenate([(lambda me,M4:(lambda c:c@M4[:3,:3].T+M4[:3,3])((lambda b:(me.vertices.foreach_get('co',b),b.reshape(-1,3))[1])(np.empty(len(me.vertices)*3,np.float32))))(o.data,np.array(o.matrix_world)) for o in objs]);k=np.argsort(P[:,2])[:max(20,len(P)//400)];g=ground_z(P[k,0],P[k,1],PU);return float((g-P[k,2]).max())-sink
def fallen(ch,x,y,rot,group,dead,seed):
    """rot: how it lies, (lean back, roll in its plane, turn)"""
    g=glyph(ch);cx=(g.bounds[0]+g.bounds[2])/2;M0=Matrix.Translation((x,y,0))@Matrix.Rotation(rot[2],4,'Z')@Matrix.Rotation(rot[0],4,'X')@Matrix.Rotation(rot[1],4,'Y')@Matrix.Translation((-cx,0,-.5));n0=len(bpy.data.objects);before=set(bpy.data.objects)
    R,_=sign_letter(ch,(side,ins,wire),(0,0,0),0.,seed=seed,group=group,lamp=0.,dead=())
    new=[o for o in bpy.data.objects if o not in before]
    for o in new: o.matrix_world=M0@o.matrix_world
    dz=seat(R);S=Matrix.Translation((0,0,dz))
    for o in new: o.matrix_world=S@o.matrix_world
    # lamps again, now on the fallen letter
    pts,_=midline(soft(glyph(ch),.016).buffer(-WALL),.108);rg=np.random.default_rng(seed);order=np.lexsort((pts[:,0],-pts[:,1]));Mw=S@M0;qr=Mw.to_3x3();c=bulbkit(.034)[3]
    for o in new:
        if o.name.startswith('wire'): o.color=(1,1,1,0)
    for j,i in enumerate(order):
        if j in dead or rg.random()<.30: continue
        p=Mw@Vector((pts[i][0],-DEP/2+TRAY-c,pts[i][1]));l=point(tuple(p),(1.,.64,.35),F('lamp',.42)*(.7+.5*rg.random()),.034*.42,'lamp',group);l.visible_glossy=True;l.visible_transmission=False
        near=min((o for o in new if o.name.startswith('wire')),key=lambda o:(o.matrix_world.translation-Mw@Vector((pts[i][0],-DEP/2+TRAY,pts[i][1]))).length);near.color=(1,1,1,1.)
    return R
PT=a.get('pt')=='1'
if PT: solid+=fallen('B',-.82,.30,(-.20,-.30,.20),'bB',(3,4,5,12,20),3);solid+=fallen('O',.02,1.02,(-.26,.9,-.10),'bO',(1,2,9,10,11),4);solid+=fallen('M',.86,.24,(-.42,.34,-.24),'bM',(0,1,2,8,15,16,22),5)
else: solid+=fallen('B',-2.02,-.05,(-.16,-.36,.16),'bB',(3,4,5,12,20),3);solid+=fallen('O',-.72,.42,(-.30,.9,-.12),'bO',(1,2,9,10,11),4);solid+=fallen('M',2.12,.22,(-.55,.40,-.26),'bM',(0,1,2,8,15,16,22),5)
# the shell: lower half stays as a bowl, the rest lies about
bm={0:st,1:red,2:gd,3:gd,4:wh};C=Matrix(((1,0,0),(0,0,-1),(0,1,0)));R_=.735
def part(k,Mw): o=link(mesh(k,bm));o.matrix_world=Mw;solid.append(o);return o
def yup(q): return (C@q@C.transposed()).to_4x4()
BX,BY=(.02,-.95) if PT else (.62,-.52)
B0=Matrix.Translation((BX,BY,.60))@Matrix.Rotation(.20,4,'X')@Matrix.Rotation(-.16,4,'Y')@Matrix.Scale(R_,4);bowl=[part('p_low',B0@yup(Matrix.Rotation(i*math.pi/4,3,'Y'))) for i in range(8)]
bpy.context.view_layer.update();dz=seat(bowl,.02);
for o in bowl: o.matrix_world=Matrix.Translation((0,0,dz))@o.matrix_world
def lay(objs,x,y,r,k=R_):
    L=[link(mesh(n,bm)) for n in objs];Mw=Matrix.Translation((x,y,0))@Euler(r).to_matrix().to_4x4()@Matrix.Scale(k,4)@Matrix.Translation((0,1.0,0) if objs[0]!='p_up' else (0,.6,-.6))
    for o in L: o.matrix_world=Mw
    bpy.context.view_layer.update();d=seat(L,.01)
    for o in L: o.matrix_world=Matrix.Translation((0,0,d))@o.matrix_world;solid.append(o)
if PT: lay(['p_front','badge'],-.86,-2.25,(-1.05,.04,.30));lay(['p_mid'],1.12,-2.05,(-1.35,.3,1.2));lay(['p_mid'],-1.75,-1.2,(1.4,.2,2.2));lay(['p_up'],1.75,-.9,(-1.2,.1,-.7))
else: lay(['p_front','badge'],-1.12,-1.22,(-1.05,.04,.30));lay(['p_mid'],1.72,-1.35,(-1.35,.3,1.2));lay(['p_mid'],-2.95,-1.5,(1.4,.2,2.2));lay(['p_up'],2.9,-.9,(-1.2,.1,-.7));lay(['neck'],3.15,.65,(1.2,.4,.5))
# coins: a heap in the bowl, a spill in front, some anywhere
rg=np.random.default_rng(31);cr=.112/.985
def coin(x,y,z,rx,ry,rz): o=link(mesh('coin',{2:cg,3:cg}));o.matrix_world=Matrix.Translation((x,y,z))@Euler((rx,ry,rz)).to_matrix().to_4x4()@Matrix.Rotation(-math.pi/2,4,'X')@Matrix.Scale(cr,4);return o
for i in range(120):
    r=.50*math.sqrt(rg.random());t=rg.random()*6.283;h=.34+.30*(1-(r/.5)**1.6)+rg.normal()*.02;coin(BX+r*math.cos(t),BY+r*math.sin(t),h,rg.normal()*.38,rg.normal()*.38,rg.random()*6.28)
n=0
while n<96:
    if n<56: d=rg.normal(size=2)*(.62,.42);x,y=BX-.07+d[0],BY-.90+d[1]
    else: x,y=rg.uniform(-4,4),rg.uniform(-2.9,2.4)
    if (x-BX)**2+(y-BY)**2<.36: continue
    z=max(float(ground_z(np.array([x]),np.array([y]),PU)[0]),-.004);coin(x,y,z+.016+(.014*rg.random() if n<56 else 0),rg.normal()*.09,rg.normal()*.09,rg.random()*6.28);n+=1
CAM=Vector((F('cx',.10),F('cy',-5.6),F('cz',.70)));bpy.context.view_layer.update();drops(solid,int(a.get('drops',40000)),wa,view=tuple(CAM),rmin=.0013,rmax=.0095)
d=bpy.data.lights.new('gold','SPOT');d.energy=F('goldk',150.);d.color=(1.,.80,.55);d.spot_size=.62;d.spot_blend=.8;d.shadow_soft_size=.16;o=link(bpy.data.objects.new('gold',d));p=Vector((BX-1.12,BY-2.38,3.6));o.matrix_world=Matrix.Translation(p)@(p-Vector((BX-.07,BY-.33,.30))).to_track_quat('Z','Y').to_matrix().to_4x4();o.lightgroup='gold';o.visible_camera=False
point((BX,BY,.72),(1.,.40,.12),F('ember',2.2),.16,'ember','ember')
world(TEX+ENV,F('env_k',.60),rot=F('rot',-2.545),seen=F('seen',.5));bpy.context.scene.world.lightgroup='env'
area((-2.4,4.2,4.8),(0,0,.5),4.2,1.4,(.62,.50,1.),F('top',3.6),'top','env');area((-5.6,-1.6,1.4),(-.6,0,.4),.5,3.0,(1.,.13,.18),F('nl',7.),'neonL','left');area((5.8,-.8,1.8),(.8,0,.4),.5,3.2,(.36,.20,1.),F('nr',9.),'neonR','right');area((-3.4,-4.6,3.8),(.2,-.4,.4),2.6,1.5,(.86,.80,1.),F('key',1.6),'key','env')
TO=(F('tx',.10),0,F('aim',1.34));OV=F('over',1.);FV=2*math.degrees(math.atan(F('hh',.262)*OV*(1 if W/H>1.6 else (H/W)*1.828)));camera(CAM,TO,FV,W,H,focus=F('focus',4.75),ap=F('ap',.052),ratio=1.3)
import json;json.dump({'at':list(CAM),'to':list(TO),'fov':FV,'focus':F('focus',4.75),'ap':F('ap',.052),'over':OV,'ember':[BX,BY,.72]},open(OUT[:-4]+'.json','w'))
GR=['env','left','right','bB','bO','bM','ember','gold'] if a.get('lg')=='1' else None
print('built',round(time.time()-T0,1),'s',flush=True);render(OUT,SPP,DEV,groups=GR,dn=a.get('dn','1')=='1',thr=F('thr',.02));print('done',round(time.time()-T0,1),'s')
