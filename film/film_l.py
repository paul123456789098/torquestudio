# the perimeter boards at grass level: the boards themselves are blank and even, the pictures on them are played in the browser
from night import *; from turf import lawn, blade_mat
HERE=os.path.dirname(os.path.abspath(__file__))
P=args(dict(W=2880,H=1576,spp=64,pct=100,out='/home/claude/work/film/out/l',f='0:1:1',exr=True,thr=.02,on=1))
s=reset(); K=kit.build(s); B=Bowl(s,K,south=False); ground(s,K); goal(s,K,1); night(s,low=(.020,.0185,.026),k=1.); s.world.lightgroup='amb'; L=masts(s,K,(0,),(1.0,.02,.35,.02),glass=700)
for a_,e_ in L: a_.lightgroup='amb'
for o in s.objects:
    if o.name.startswith('hot'): o.lightgroup='amb'
    if o.name.startswith('track'): o.data.materials[0]=track_near()
# boards: cabinets one metre high, a black frame, a rubber lip, feet behind; they stand on the grass before the track
YB=35.6; X0,X1=-44.,44.; HB=1.0; Z0_=.09
bk=K['black']; m=M('led'); e=m.n('Emission',{'Color':(1,1,1),'Strength':3.2 if P['on'] else 0}); g=m.pbr(Base_Color=(.012,.012,.013),Roughness=.38,Specular_IOR_Level=.4); ad=m.n('AddShader',{0:g.outputs[0],1:e.outputs[0]}); m.t.links.new(ad.outputs[0],m.out.inputs['Surface'])
led=mesh_obj('led',[(X0,YB,Z0_),(X1,YB,Z0_),(X1,YB,Z0_+HB),(X0,YB,Z0_+HB)],[(0,1,2,3)],m.m,False); led.lightgroup='led'
n_=int((X1-X0)/4)
for i in range(n_+1):
    x=X0+i*4; b_=box('post',(.05,.10,HB+.10),(x,YB+.075,Z0_+HB/2),.008,2,bk)
    f_=box('foot',(.06,.62,.05),(x,YB+.36,.03),.008,2,K['galv'])
box('top',(X1-X0+.1,.10,.045),(0,YB+.045,Z0_+HB+.024),.01,2,bk); box('lip',(X1-X0+.1,.09,.075),(0,YB+.03,Z0_-.045),.01,2,bk); box('backp',(X1-X0,.03,HB),(0,YB+.10,Z0_+HB/2),.005,2,bk)
lawn((6.2,33.6),3.4,12.,blade_mat()); 
CAM=((1.4,33.05,.40),(12.5,36.6,.80),27,5.5,2.8); cam=camera((0,0,10),(0,50,10),30,36,20,2.8); aim(cam,CAM)
setup(P['W'],P['H'],P['spp'],P['out'],P['pct'],P['exr'],bounces=6,thr=P['thr'],clamp=6); mist(.5,200); s.render.use_motion_blur=False
from lib import groups
ng=groups(['amb','led'],P['out'],extra=('Mist',)); im=s.render.image_settings
if hasattr(im,'media_type'): im.media_type='IMAGE'
im.file_format='JPEG'; s.render.filepath=P['out']+'_0000.jpg'; t=time.time(); bpy.ops.render.render(write_still=True); open(P['out']+'_0000.exr','w').write('done'); print('FRAME',0,round(time.time()-t,1),flush=True)
