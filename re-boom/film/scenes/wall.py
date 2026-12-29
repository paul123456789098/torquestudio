# a long brick wall in the wet dark: six light boxes that wake up when the fire runs past them
import sys,os,math,time;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from machine import *
T0=time.time();a=dict(x.split('=') for x in sys.argv[sys.argv.index('--')+1:]) if '--' in sys.argv else {}
F=lambda k,d:float(a.get(k,d))
PXU=F('pxu',180.);X0,X1=F('x0',-1.4),F('x1',13.4);ZA,ZB=F('za',-.10),F('zb',2.50);W=int((X1-X0)*PXU);H=int((ZB-ZA)*PXU);SPP=int(a.get('spp',32));DEV=a.get('dev','CPU');OUT=a.get('out',HERE+'out/wall.exr');STEP=F('step',.012)
MODE=a.get('mode','wall')   # wall: everything but the rope; rope: the rope alone on nothing
reset();mt=kit();BT=8.4;halo=emit('halo',(1.,1.,1.),F('hk',34.))
def brick():
    m=M('brick');p=m.pos();s=m.n('ShaderNodeSeparateXYZ');m.t.links.new(p,s.inputs[0]);c=m.n('ShaderNodeCombineXYZ');m.t.links.new(s.outputs[0],c.inputs[0]);m.t.links.new(s.outputs[2],c.inputs[1]);uv=m.scale(c.outputs[0],1/BT);col=m.img(TEX+'brick_col.jpg',uv,color=True);h=m.bw(m.img(TEX+'brick_h.jpg',uv));r=m.bw(m.img(TEX+'brick_r.jpg',uv));z=E(m.t,s.outputs[2])
    big=m.noise(p,.8,5);streak=m.noise(m.scale(p,(5.,1.,.35)),1.,5);wet=((1.-z.step(.0,1.1))*.8+streak.step(.50,.68)*.7+big.step(.45,.7)*.35).clamp();soot=m.noise(p,1.7,6).step(.35,.7)
    col=m.mulc(col,m.mix(wet,(.46,.40,.50,1),(.17,.135,.19,1)));col=m.mix(soot*.45,col,(.016,.013,.02,1));n=m.bump(h,.55,.012,m.bump(m.noise(p,90,4,.65),.25,.004))
    b=m.principled(Base_Color=col,Roughness=((r-.76)*.8+.78-wet*.30).clamp(),Coat_Weight=(wet*.85).clamp(),Coat_Roughness=(.24-wet*.12),Coat_IOR=1.333,Normal=n);m.t.links.new(n,b.inputs['Coat Normal']);return m.done(b)
import cv2
hm=cv2.GaussianBlur(cv2.imread(TEX+'brick_h.jpg',0).astype(np.float32)/255,(0,0),2.2);hn=hm.shape[0]
def relief(x,z):
    u=((x/BT)%1.)*hn;v=((1-z/BT)%1.)*hn;return hm[v.astype(int)%hn,u.astype(int)%hn]
NEWS=[(1.95+i*1.66,(1.90 if i%2==0 else .56)) for i in range(6)];PW,PH=1.38,.92
if MODE=='wall':
    nx=int((X1-X0+1)/STEP);nz=int((ZB-ZA+.3)/STEP);xs=np.linspace(X0-.5,X1+.5,nx);zs=np.linspace(ZA-.1,ZB+.2,nz);X,Z=np.meshgrid(xs,zs);Y=-(relief(X,Z)-.7)*.045-(fbm(X,Z,.7,3,4)-.5)*.05;P=np.stack([X.ravel(),Y.ravel(),Z.ravel()],1);k=(np.arange(nz-1)[:,None]*nx+np.arange(nx-1)[None]).ravel();me=raw_mesh('wall',P,np.concatenate([np.stack([k,k+1,k+nx+1],1),np.stack([k,k+nx+1,k+nx],1)]));me.materials.append(brick());link(bpy.data.objects.new('wall',me))
    rg=np.random.default_rng(3)
    for i,(cx,cz) in enumerate(NEWS):
        w=rrect(cx,cz,PW,PH,.05);o=w.buffer(.135);T=lambda me:link(bpy.data.objects.new(me.name,me))
        T(extr('nb',[o,o.buffer(-.03)],.18,.014,mt['side'],-.30,2,.02));T(extr('nf',[o.buffer(-.012),w.buffer(-.004)],.03,.008,mt['red'],-.27,2,.02));T(extr('ni',[w.buffer(.022),w.buffer(-.012)],.05,.010,mt['chrome'],-.30,3,.012))
        p=raw_mesh('panel',np.array([(cx-PW/2,-.245,cz-PH/2),(cx+PW/2,-.245,cz-PH/2),(cx+PW/2,-.245,cz+PH/2),(cx-PW/2,-.245,cz+PH/2)]),np.array([[0,1,2],[0,2,3]]));em=M('pn');e=em.n('ShaderNodeEmission');e.inputs[1].default_value=F('pk',1.5);p.materials.append(em.done(e));q=link(bpy.data.objects.new('panel',p));q.lightgroup='boxes'
        T(extr('ng',[w],.005,.001,mt['pane'],-.262,1,.05));hl=T(extr('halo',[o.buffer(-.05),o.buffer(-.075)],.004,.0005,halo,-.112,1,.05));hl.lightgroup='boxes';hl.visible_camera=False;T(extr('nback',[o.buffer(-.02)],.01,.001,mt['black'],-.125,1,.05))
        for j,pt in enumerate(even(w.buffer(.073),.150)): bulb((pt[0],-.262,pt[1]),mt['wire'],'bulbs',.8+.35*rg.random(),F('lamp',.30)*.42,r=.024,rot=rg.random()*6.28)
        # conduit from box to box
        s=1 if cz>1.2 else -1;tube('pipe',[(cx+.45*s,-.05,cz+s*.62),(cx+.45*s,-.05,max(2.8,ZB+.3) if s>0 else min(-.4,ZA-.3))],.022,mt['steel'],False)
def rope_path():
    q=[(-3.2,-.17,2.75),(-1.6,-.17,2.55),(-.72,-.17,2.05),(-.30,-.17,1.50)];x=.3;i=0;nails=[]
    while x<X1+2: q.append((x,-.17,1.255-.045*(i%2)+.012*math.sin(i*2.3)));nails.append((x,1.255)) if i%2==0 else None;x+=.62;i+=1
    return q,nails
q,nails=rope_path()
if MODE=='wall':
    nl=lathe('nail',[(.0,.20),(.030,.20),(.032,.188),(.030,.18),(.010,.178),(.010,0)],14,mt['steel'])
    for x,z in nails: o=link(bpy.data.objects.new('nail',nl));o.location=(x,-.01,z-.045)
else:
    rm=rope_mat();ob,(C,Tn,U,Wn,S)=rope(q,R=.040,mat=rm,seed=8,yarns=30,fuzz=700);np.save(HERE+'out/wall_rope.npy',np.c_[C,S])
bpy.context.scene.world=w=bpy.data.worlds.new('w');w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.10,.07,.22,1);w.node_tree.nodes['Background'].inputs[1].default_value=F('amb',.55)
for x in(-2.,3.6,9.2,14.8): area((x+1.2,-3.2,5.0),(x,0,1.2),1.8,.5,(.46,.28,1.),F('vio',30.),'vio','env')
for x in(.6,6.6,12.4): area((x-1.8,-2.6,.1),(x,0,1.0),1.6,.35,(1.,.12,.20),F('red',11.),'redl','env')
if a.get('redg')=='0':
    for o in bpy.data.objects:
        if o.name.startswith('redl'): o.visible_glossy=False
cam=bpy.data.cameras.new('c');cam.type='ORTHO';cam.sensor_fit='HORIZONTAL';cam.ortho_scale=X1-X0;c=link(bpy.data.objects.new('c',cam));c.matrix_world=Matrix.Translation(((X0+X1)/2,-20,(ZA+ZB)/2))@Matrix.Rotation(math.pi/2,4,'X');s=bpy.context.scene;s.camera=c;s.render.resolution_x=W;s.render.resolution_y=H;s.render.resolution_percentage=100
import json;json.dump({'X0':X0,'X1':X1,'ZA':ZA,'ZB':ZB,'news':[list(n) for n in NEWS],'pw':PW,'ph':PH},open(OUT[:-4]+'.json','w'))
print('built',round(time.time()-T0,1),'s',W,H,flush=True)
if MODE=='rope': s.render.film_transparent=True
GR=None
if a.get('lg')=='1' and MODE=='wall': bpy.context.scene.world.lightgroup='env';GR=['env','boxes','bulbs']
import fx
render(OUT,SPP,DEV,border=[float(v) for v in a['border'].split(',')] if 'border' in a else None,groups=GR,dn=a.get('dn','1')=='1',thr=F('thr',.02))
if MODE=='rope': pass
print('done',round(time.time()-T0,1),'s')
