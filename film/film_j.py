# the big screen above the curved end: blank and even here, the lines on it are typed in the browser
from night import *
HERE=os.path.dirname(os.path.abspath(__file__))
P=args(dict(W=2880,H=1576,spp=64,pct=100,out='/home/claude/work/film/out/j',f='0:1:1',exr=True,thr=.02))
s=reset(); K=kit.build(s); B=Bowl(s,K,south=False,west=False); ground(s,K); goal(s,K,1); night(s,low=(.026,.024,.034),high=(.0045,.0075,.018),k=1.); s.world.lightgroup='amb'; L=masts(s,K,(),(.10,.05,.16,.05),glass=700)
for a_,e_ in L: a_.lightgroup='amb'
# screen: 36 x 20.25 m, faces the pitch
SX,SZ,SW,SH=149.,43.,36.,20.25; bk=K['black']; gv=K['galv']
m=M('led'); e=m.n('Emission',{'Color':(1,1,1),'Strength':2.2}); g=m.pbr(Base_Color=(.012,.012,.013),Roughness=.4); ad=m.n('AddShader',{0:g.outputs[0],1:e.outputs[0]}); m.t.links.new(ad.outputs[0],m.out.inputs['Surface'])
led=mesh_obj('led',[(SX,SW/2,SZ-SH/2),(SX,-SW/2,SZ-SH/2),(SX,-SW/2,SZ+SH/2),(SX,SW/2,SZ+SH/2)],[(0,1,2,3)],m.m,False); led.lightgroup='led'
fr=M('frame'); p=fr.pos(); fr.pbr(Base_Color=fr.mix(fr.rng(fr.noise(p,1.3,6,.7),.4,.75),(.030,.031,.034),(.060,.055,.050)),Roughness=.5,Metallic=.3); fm=fr.m
for (sy,sz,cy,cz) in ((SW+1.5,.75,0,SZ+SH/2+.375),(SW+1.5,.95,0,SZ-SH/2-.475)): box('fr',(1.3,sy,sz),(SX+.42,cy,cz),.05,2,fm)
for y_ in(-SW/2-.375,SW/2+.375): box('fr',(1.3,.75,SH),(SX+.42,y_,SZ),.05,2,fm)
box('hood',(2.1,SW+2.2,.10),(SX-.35,0,SZ+SH/2+.80),.02,2,fm); box('backb',(1.0,SW,SH),(SX+.9,0,SZ),.05,2,fm)
# lattice behind and under it
def lattice(a,b,w,n,rad=.09):
    a,b=np.array(a,float),np.array(b,float); d=(b-a)/np.linalg.norm(b-a); u=np.cross(d,[0,1.,0]); u=u/np.linalg.norm(u) if np.linalg.norm(u)>.1 else np.array([1.,0,0]); v=np.cross(d,u); C=[u+v,u-v,-u-v,-u+v]
    for c in C: tube('lt',[tuple(a+c*w/2),tuple(b+c*w/2)],rad,gv,res=2)
    for i in range(n):
        t0,t1=i/n,(i+1)/n
        for k in range(4): p0,p1=a+(b-a)*t0+C[k]*w/2,a+(b-a)*t1+C[(k+1)%4]*w/2; tube('ld',[tuple(p0),tuple(p1)],rad*.45,gv,res=1); q0=a+(b-a)*t1+C[k]*w/2; tube('ld',[tuple(q0),tuple(p1)],rad*.45,gv,res=1)
for y_ in(-13.5,-4.5,4.5,13.5): lattice((SX+1.6,y_,-2),(SX+1.6,y_,SZ-SH/2+.2),1.5,17); 
for y_ in(-13.5,13.5): lattice((SX+1.6,y_,SZ-SH/2-1.),(SX+15,y_,-2),1.1,18,.08)
# a walkway with a rail under the picture, lamps above, loudspeakers at both sides
box('walk',(1.3,SW+1.5,.12),(SX-.55,0,SZ-SH/2-1.55),.01,2,gv)
for h_ in(.55,1.1): tube('rail',[(SX-1.15,-SW/2-.7,SZ-SH/2-1.5+h_),(SX-1.15,SW/2+.7,SZ-SH/2-1.5+h_)],.028,gv)
for y_ in np.linspace(-SW/2-.7,SW/2+.7,25): tube('rail',[(SX-1.15,y_,SZ-SH/2-1.5),(SX-1.15,y_,SZ-SH/2-.4)],.024,gv,res=1)
for sg in(-1,1):
    for i in range(9): th=.045*i*i*.5; q=box('spk',(.85,1.35,.42),(SX-.2-math.sin(th)*.6,sg*(SW/2+2.6),SZ+5.4-i*.45),.03,2,bk); q.rotation_euler=(0,-th,0)
    tube('rig',[(SX,sg*(SW/2+.8),SZ+6.4),(SX-.2,sg*(SW/2+3.4),SZ+6.4)],.07,gv); tube('rig',[(SX-.2,sg*(SW/2+2.6),SZ+6.4),(SX-.2,sg*(SW/2+2.6),SZ+5.5)],.03,gv)
CAM=((74.,-27.,2.2),(147.5,-9.8,37.4),46,85,4.); cam=camera((0,0,10),(0,50,10),30,36,20,2.8); aim(cam,CAM); cam.data.dof.use_dof=False
setup(P['W'],P['H'],P['spp'],P['out'],P['pct'],P['exr'],bounces=6,thr=P['thr'],clamp=6); mist(5,260); s.render.use_motion_blur=False
from lib import groups
ng=groups(['amb','led'],P['out'],extra=('Mist',)); im=s.render.image_settings
if hasattr(im,'media_type'): im.media_type='IMAGE'
im.file_format='JPEG'; s.render.filepath=P['out']+'_0000.jpg'; t=time.time(); bpy.ops.render.render(write_still=True); open(P['out']+'_0000.exr','w').write('done'); print('FRAME',0,round(time.time()-t,1),flush=True)
