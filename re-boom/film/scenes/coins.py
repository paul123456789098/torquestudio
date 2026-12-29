# nine big gold tokens in the wet: each one stands for a benefit and has a light of its own
import sys,os,math,time;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sign import *
import fx
T0=time.time();a=dict(x.split('=') for x in sys.argv[sys.argv.index('--')+1:]) if '--' in sys.argv else {}
F=lambda k,d:float(a.get(k,d))
W=int(a.get('w',756));H=int(a.get('h',round(W*827/1512)));SPP=int(a.get('spp',32));DEV=a.get('dev','CPU');OUT=a.get('out',HERE+'out/coins.exr');STEP=F('step',.011);ENV=a.get('env','env8.hdr')
fx.TILE=9.;fx.RELIEF=.10   # closer: a token is as wide as a palm
reset();wa=water();pu=puddle();asp=asphalt();gd=gold('gold',.17,scr_=.3);gr=gold('goldr',.26,scr_=.3)
PU=[(-1.4,-4.6,2.4,1.5,.10),(-1.9,4.9,2.6,1.6,.10)] if a.get('pt')=='1' else [(2.6,.9,2.0,1.5,.10),(-2.5,-1.5,1.3,.7,.07),(-.2,2.6,2.2,.6,.09),(4.6,-1.4,1.2,.8,.08)]
rg=np.random.default_rng(8);ground(x0=-6.,x1=6. if a.get('pt')!='1' else 2.6,y0=-4.6 if a.get('pt')!='1' else -6.4,y1=5. if a.get('pt')!='1' else 7.6,step=STEP,mat=asp,wat=pu,pud=PU)
ICON=['weekly','mobile','licensed','global','rgs','promo','wallet','custom','support']   # order as in the text
R=.62;k=R/.985;big=[];solid=[]
P=[(-3.02,1.42),(-1.60,1.60),(-.18,1.36),(-3.12,.02),(-1.66,.10),(-.24,-.06),(-2.94,-1.36),(-1.50,-1.38),(-.10,-1.44)]
def coin(x,y,k,rx,ry,rz,icon=None,lift=0.,mats=(gd,gr)):
    q=[ground_z(np.array([x+math.cos(t)*k*.9]),np.array([y+math.sin(t)*k*.9]),PU)[0] for t in np.linspace(0,6.28,12)];z=float(np.mean(q))+.10*k+lift+.012;Mw=Matrix.Translation((x,y,z))@Euler((rx,ry,0)).to_matrix().to_4x4()@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(-math.pi/2,4,'X')@Matrix.Scale(k,4)
    o=link(mesh('coin',{2:mats[0],3:mats[1]}));o.matrix_world=Mw;solid.append(o)
    if icon: q=link(mesh('r_'+icon,{2:mats[0],8:mats[0]}));q.matrix_world=Mw;solid.append(q)
    return Mw.translation
rg=np.random.default_rng(21)
for i,(x,y) in enumerate(P): c=coin(x+rg.normal()*.05,y+rg.normal()*.05,k,rg.normal()*.035,rg.normal()*.035,rg.normal()*.16,ICON[i]);big.append(c)
# small change scattered around
sm=gold('small',.19,scr_=.4);n=0
for t in range(400):
    x=rg.uniform(-5.6,5.6);y=rg.uniform(-3.4,4.6)
    if any(math.hypot(x-p[0],y-p[1])<R+.36 for p in P) or (x>.9 and rg.random()<.86): continue
    if a.get('pt')=='1' and (y>2.35 or y<-2.25 or x>1.2 or x<-4.6): continue
    coin(x,y,.27,rg.normal()*.10,rg.normal()*.10,rg.random()*6.28,None,.05*rg.random(),(sm,sm));n+=1
    if n>46: break
CAM=Vector((F('cx',-.12),F('cy',-5.5),F('cz',5.3)));bpy.context.view_layer.update();drops(solid,int(a.get('drops',9000)),wa,view=tuple(CAM),rmin=.0022,rmax=.013)
world(TEX+ENV,F('env_k',.50),rot=F('rot',-2.545),seen=.8)
area((-4.6,5.2,4.2),(-1,0,0),4.6,1.6,(.55,.42,1.),F('top',3.4),'top','top');area((-7.,-1.,2.4),(-1.,0,0),.6,4.2,(1.,.13,.18),F('nl',6.),'neonL','left');area((6.4,3.4,2.6),(.5,0,0),.6,4.6,(.40,.20,1.),F('nr',8.),'neonR','right')
col=bpy.data.collections.new('gold');bpy.context.scene.collection.children.link(col)
for o in solid: col.objects.link(o)
for x,w,k,c in((-6.6,2.6,.55,(1.,.62,.36)),(-3.6,2.6,1.55,(1.,.82,.60)),(-.9,2.4,.50,(1.,.60,.42)),(1.4,2.0,.95,(.62,.44,1.))): l=area((x,7.0,6.4),(x,7.001,0),w,9.,c,F('warm',.62)*k,'warm','warm');l.light_linking.receiver_collection=col
if a.get('pt')=='1':
    for x,w,k,c in((-5.0,1.5,.60,(1.,.62,.36)),(-2.9,1.9,1.5,(1.,.82,.60)),(-.9,1.5,.70,(1.,.64,.42)),(.45,1.9,.95,(.74,.52,1.))): l=area((x,3.3,7.4),(x,3.3,0),w,6.,c,F('warm',.62)*k,'warm','warm');l.light_linking.receiver_collection=col
for i,c in enumerate(big):
    d=bpy.data.lights.new(f'spot{i}','SPOT');d.energy=F('spot',260.);d.color=(1.,.80,.56);d.spot_size=.40;d.spot_blend=.55;d.shadow_soft_size=.10;o=link(bpy.data.objects.new(f'spot{i}',d));p=Vector((c[0]-1.7,c[1]+2.5,c[2]+2.5));z=(p-Vector(c)).normalized();o.matrix_world=Matrix.Translation(p)@z.to_track_quat('Z','Y').to_matrix().to_4x4();o.lightgroup=f's{i}';o.visible_camera=False
FV=2*math.degrees(math.atan(math.tan(math.radians(F('fov',31.)/2))*F('over',1.)));camera(CAM,(F('tx',-.12),F('ty',.06),0),FV,W,H,focus=(CAM-Vector((-1.6,0,0))).length,ap=F('ap',.085),ratio=1.25)
OV=F('over',1.);import json;json.dump({'at':list(CAM),'to':[F('tx',-.12),F('ty',.06),0],'fov':FV,'focus':(CAM-Vector((-1.6,0,0))).length,'ap':F('ap',.085),'over':OV,'coins':[list(c) for c in big]},open(OUT[:-4]+'.json','w'))
GR=['env','warm','left','right']+['s%d'%i for i in range(9)] if a.get('lg')=='1' else None
if GR: bpy.context.scene.world.lightgroup='env'
for o in bpy.data.objects:
    if o.lightgroup=='top': o.lightgroup='env'
print('built',round(time.time()-T0,1),'s',flush=True);b=[float(v) for v in a['border'].split(',')] if 'border' in a else None
render(OUT,SPP,DEV,border=b,groups=GR,dn=a.get('dn','1')=='1',thr=F('thr',.02));print('done',round(time.time()-T0,1),'s')
