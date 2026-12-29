# version two, the mirrors see the real place. the blue hour: one head of floodlights up close. all lamps cold, and all lamps lit on a layer of its own
from night import *
P=args(dict(W=2880,H=1576,spp=72,pct=100,out='/home/claude/work/film/out/q',f='0:1:1',exr=True,thr=.015))
s=reset(); K=kit.build(s); gv,bk=K['galv'],K['black']
def lathe(name,prof,mat,n=56,smooth=True,cap=False):
    V=[];F=[]
    for r,z in prof:
        for i in range(n): a=2*math.pi*i/n; V.append((r*math.cos(a),r*math.sin(a),z))
    for j in range(len(prof)-1):
        for i in range(n): F.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    return mesh_obj(name,V,F,mat,smooth)
R=.29
al=M('spun'); p=al.co(); v=al.inst(); al.pbr(Base_Color=(.78,.79,.80),Metallic=1,Roughness=al.rng(al.noise(al.scl(p,(1,1,1)),7,5,.6),.3,.8,.06,.20),Normal=al.bump(al.add(al.voro(al.scl(p,(1,1,1)),34,'SMOOTH_F1'),al.mul(al.noise(p,90,3,.6),.2)),.004,.35))
hs=M('cast'); p=hs.pos(); hn=hs.noise(p,9,7,.7); hs.pbr(Base_Color=hs.mix(hs.rng(hn,.45,.75,0,.7),(.105,.108,.112),(.20,.175,.15)),Roughness=hs.rng(hn,.3,.8,.42,.75),Metallic=.35,Normal=hs.bump(hs.noise(p,160,3,.6),.0008,.7))
gl=M('glass'); g=gl.n('BsdfGlass',{'Color':(.97,.99,1),'Roughness':gl.rng(gl.noise(gl.vadd(gl.co(),gl.scl(gl.inst(),(3,5,7))),6,6,.7),.45,.8,0,.10),'IOR':1.46}); tr=gl.n('BsdfTransparent',{'Color':(.95,.97,.97)}); lp=gl.n('LightPath'); mx=gl.n('MixShader',{0:lp.outputs['Is Shadow Ray'],1:g.outputs[0],2:tr.outputs[0]}); gl.t.links.new(mx.outputs[0],gl.out.inputs['Surface'])
qz=M('bulb'); e=qz.n('Emission',{'Color':(1,.90,.76),'Strength':900.}); qz.t.links.new(e.outputs[0],qz.out.inputs['Surface'])
par=[(R*t,.30*t*t-.02) for t in np.linspace(.13,1,16)]; bowl=lathe('refl',par,al.m)
shellp=[(.05,-.17),(.12,-.165),(.135,-.10),(.15,-.045)]+[(R*t+.014,.30*t*t-.035) for t in np.linspace(.5,1,10)]+[(R+.030,.268),(R+.036,.292),(R+.030,.312),(R+.004,.314),(R+.002,.285)]; body=lathe('body',shellp,hs.m)
cap_=lathe('capb',[(.0001,-.172),(.05,-.17)],hs.m); glass_=lathe('glassd',[(.0001,.318),(R*.5,.316),(R*.98,.300),(R*.98,.296),(R*.5,.311),(.0001,.313)],gl.m)
bulb=lathe('blb',[(.0001,.015),(.017,.02),(.021,.04),(.021,.115),(.015,.135),(.0001,.14)],qz.m,20); hold=lathe('hld',[(.0001,-.03),(.030,-.03),(.032,.0),(.022,.018),(.0001,.02)],bk,24)
ribs=[]
for i in range(10): a=2*math.pi*i/10; q=box('rib',(.012,.055,.16),(0,0,0),.003,2,hs.m); q.location=(math.cos(a)*.150,math.sin(a)*.150,-.085); q.rotation_euler=(0,0,a+math.pi/2); ribs.append(q)
yk=[tube('yoke',[(-R-.055,0,.17),(-R-.055,0,-.24),(-R*.55,0,-.33),(R*.55,0,-.33),(R+.055,0,-.24),(R+.055,0,.17)],.013,gv,res=3),box('piv',(.05,.05,.05),(-R-.04,0,.17),.006,2,bk),box('piv',(.05,.05,.05),(R+.04,0,.17),.006,2,bk)]
cab=tube('cable',[(.03,.05,-.17),(.05,.10,-.25),(.02,.16,-.31),(-.02,.12,-.40),(-.04,.05,-.44)],.009,bk,res=3)
vis=[]
bpy.context.view_layer.update(); lamp=join([body,cap_,bowl,glass_,hold,*ribs,*yk,cab],'lamp'); hide(lamp); hide(bulb)
NC,NR=5,9; SX_,SZ_=.80,.76; pos=[];rot=[]; r=np.random.default_rng(5)
for i in range(NR):
    for j in range(NC): pos.append(((j-(NC-1)/2)*SX_,0,((NR-1)/2-i)*SZ_)); rot.append((math.radians(90+22)+r.normal(0,.022),r.normal(0,.014),r.normal(0,.035)))
pos=np.array(pos); rot=np.array(rot)
lamp.location=(0,0,-600); bulb.location=(0,0,-600); scatter('lamps',lamp,pos,rot=rot); bl=scatter('bulbs',bulb,pos,rot=rot); bl.lightgroup='on'
WX,HZ=NC*SX_,NR*SZ_
for i in range(NR+1): z=((NR)/2-i)*SZ_+.02; tube('bar',[(-WX/2-.25,.36,z),(WX/2+.25,.36,z)],.034,gv,res=3)
for x in(-WX/2-.18,-SX_*.5-.0,SX_*1.5,WX/2+.18): box('up',(.10,.10,HZ+.7),(x,.45,0),.008,2,gv)
for x in(-WX/2-.18,WX/2+.18): box('up2',(.10,.10,HZ+.7),(x,1.35,0),.008,2,gv)
for i in range(6):
    z=(i-2.5)*HZ/5; tube('cr',[(-WX/2-.18,.45,z),(-WX/2-.18,1.35,z+(HZ/5 if i<5 else 0))],.022,gv,res=2); tube('cr',[(WX/2+.18,.45,z),(WX/2+.18,1.35,z+(HZ/5 if i<5 else 0))],.022,gv,res=2); tube('cr',[(-WX/2-.18,1.35,z),(WX/2+.18,1.35,z)],.022,gv,res=2)
box('walk',(WX+1.6,1.15,.05),(0,1.0,-HZ/2-.42),.01,2,gv); tube('mast',[(-.75,.9,-HZ/2-.4),(-1.2,1.3,-40)],.12,gv,res=3); tube('mast',[(.75,.9,-HZ/2-.4),(1.2,1.3,-40)],.12,gv,res=3)
for i in range(9): z=-HZ/2-.4-i*1.6; tube('mb',[(-.75-.018*i,.9,z),(.75+.018*(i+1),.9,z-1.6)],.045,gv,res=2); tube('mb',[(.75+.018*i,.9,z),(-.75-.018*(i+1),.9,z-1.6)],.045,gv,res=2)
# blue hour: orange at the rim, clean deep blue above, thin high cloud
w=bpy.data.worlds.new('b'); s.world=w; w.use_nodes=True; t=w.node_tree; t.nodes.clear(); tc=t.nodes.new('ShaderNodeTexCoord'); sx=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(tc.outputs['Generated'],sx.inputs[0]); rp=t.nodes.new('ShaderNodeValToRGB'); t.links.new(sx.outputs[2],rp.inputs[0]); cr=rp.color_ramp; cr.elements[0].position=0; cr.elements[0].color=(.62,.235,.10,1); cr.elements[1].position=.62; cr.elements[1].color=(.018,.050,.150,1)
for q,c in((.045,(.50,.235,.150)),(.12,(.235,.205,.235)),(.24,(.090,.145,.270))): e_=cr.elements.new(q); e_.color=(*c,1)
mp=t.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.2,1.2,9.); t.links.new(tc.outputs['Generated'],mp.inputs[0]); nz=t.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=2.1; nz.inputs['Detail'].default_value=9; nz.inputs['Roughness'].default_value=.62; nz.inputs['Distortion'].default_value=.6; t.links.new(mp.outputs[0],nz.inputs[0]); mr=t.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.52; mr.inputs[2].default_value=.80; mr.inputs[3].default_value=0; mr.inputs[4].default_value=.42; t.links.new(nz.outputs[0],mr.inputs[0]); mxc=t.nodes.new('ShaderNodeMix'); mxc.data_type='RGBA'; t.links.new(mr.outputs[0],mxc.inputs[0]); t.links.new(rp.outputs[0],mxc.inputs[6]); mxc.inputs[7].default_value=(.40,.235,.215,1); b=t.nodes.new('ShaderNodeBackground'); t.links.new(mxc.outputs[2],b.inputs[0]); b.inputs[1].default_value=1.; o=t.nodes.new('ShaderNodeOutputWorld'); t.links.new(b.outputs[0],o.inputs[0]); w.lightgroup='amb'

# what the mirrors of the lamps look at: the dark bowl under them, the pitch, the track, lights of the town
from bowl import R0 as R0_,TR as TR_,RI as RI_
CX,CY,GZ=0.,-128.,-47.
def ringpt(r,a):
    c_,s_=math.cos(a),math.sin(a); return ((42.2 if c_>0 else -42.2)+r*c_,r*s_)
def ring(name,r0,z0,r1,z1,mat,n=240,m_=1):
    A=[2*math.pi*(k+.5)/n for k in range(n)]; V=[];F=[]
    for j in range(m_+1):
        q=j/m_
        for a in A: x,y=ringpt(r0+(r1-r0)*q,a); V.append((CX+x,CY+y,GZ+z0+(z1-z0)*q))
    for j in range(m_):
        for k in range(n): F.append((j*n+k,j*n+(k+1)%n,(j+1)*n+(k+1)%n,(j+1)*n+k))
    return mesh_obj(name,V,F,mat,False)
def flat(name,col,noise_=.5,sc=.4,rough=.8):
    m_=M(name); p_=m_.pos(); n_=m_.noise(p_,sc,6,.6); m_.pbr(Base_Color=m_.mix(m_.rng(n_,.3,.75,0,noise_),col,tuple(q*.35 for q in col)),Roughness=rough); return m_.m
seat_=flat('seats',(.045,.10,.30),.7,.9,.45); conc_=flat('concf',(.42,.40,.37),.5,.3); trk_=flat('trk',(.80,.19,.11),.5,.5,.6); gnd_=flat('gnd',(.085,.088,.095),.8,.05); g1=flat('gr1',(.12,.34,.06),.35,.6); g2=flat('gr2',(.08,.24,.042),.35,.6); wh_=flat('wht',(.7,.7,.7),.1)
mesh_obj('groundq',[(-2500,-2500,GZ-.6),(2500,-2500,GZ-.6),(2500,2500,GZ-.6),(-2500,2500,GZ-.6)],[(0,1,2,3)],gnd_,False)
ring('trackq',36.5,.02,49.,.02,trk_); ring('apron',49.,.05,52.,1.2,conc_)
for k in range(8): r0=52+k*6.4; ring('st%d'%k,r0,1.4+k*3.36,r0+5.9,1.4+k*3.36+3.1,seat_); ring('ga%d'%k,r0+5.9,1.4+k*3.36+3.1,r0+6.4,1.4+k*3.36+3.36,conc_)
ring('wallq',103.2,28.2,104.6,28.2,conc_); ring('backq',104.6,28.2,105.,-1,conc_)
for k in range(14): x0=-52.5+k*7.5; mesh_obj('pq%d'%k,[(CX+x0,CY-34,GZ+.04),(CX+x0+7.5,CY-34,GZ+.04),(CX+x0+7.5,CY+34,GZ+.04),(CX+x0,CY+34,GZ+.04)],[(0,1,2,3)],g1 if k%2 else g2,False)
for (a0,b0,a1,b1) in((-52.6,-34.1,52.6,-33.7),(-52.6,33.7,52.6,34.1),(-52.6,-34,-52.2,34),(52.2,-34,52.6,34),(-.2,-34,.2,34)): mesh_obj('lnq',[(CX+a0,CY+b0,GZ+.08),(CX+a1,CY+b0,GZ+.08),(CX+a1,CY+b1,GZ+.08),(CX+a0,CY+b1,GZ+.08)],[(0,1,2,3)],wh_,False)
# aisles
for k in range(56):
    a=2*math.pi*(k+.5)/56; c_,s_=math.cos(a),math.sin(a); p0=ringpt(52,a); p1=ringpt(103,a); tx_,ty_=-s_*.7,c_*.7; mesh_obj('ais',[(CX+p0[0]-tx_,CY+p0[1]-ty_,GZ+1.8),(CX+p0[0]+tx_,CY+p0[1]+ty_,GZ+1.8),(CX+p1[0]+tx_,CY+p1[1]+ty_,GZ+28.6),(CX+p1[0]-tx_,CY+p1[1]-ty_,GZ+28.6)],[(0,1,2,3)],conc_,False)
tw=M('town'); e2=tw.n('Emission',{'Color':(1,.66,.32),'Strength':60.}); tw.t.links.new(e2.outputs[0],tw.out.inputs['Surface']); bb=lathe('tb',[(.0001,-.5),(.5,-.3),(.6,0),(.5,.3),(.0001,.5)],tw.m,8); hide(bb); q_=np.random.default_rng(3); nt=900; an=q_.uniform(math.pi,2*math.pi,nt); rd=130+900*q_.random(nt)**1.4; tl=scatter('townl',bb,np.c_[CX+rd*np.cos(an),CY+rd*np.sin(an),np.full(nt,GZ+3.)+q_.uniform(0,9,nt)],rot=np.zeros((nt,3)),scale=q_.uniform(.7,2.2,nt)); tl.lightgroup='amb'; bb.location=(0,0,-900)
CAM=((-3.9,-9.2,-2.6),(-3.35,0,.25),35,9.5,3.2); cam=camera((0,0,10),(0,50,10),30,36,20,2.8); aim(cam,CAM); setup(P['W'],P['H'],P['spp'],P['out'],P['pct'],P['exr'],bounces=10,thr=P['thr'],clamp=8); s.cycles.transmission_bounces=10; mist(1,60); s.render.use_motion_blur=False
from lib import groups
from bpy_extras.object_utils import world_to_camera_view as wv
bpy.context.view_layer.update(); print('LAMPS',[[round(q,4) for q in tuple(wv(s,cam,Vector(p_)+Vector((0,-.28,-.10))))[:2]] for p_ in pos],flush=True)
ng=groups(['amb','on'],P['out'],extra=('Mist',)); im=s.render.image_settings
if hasattr(im,'media_type'): im.media_type='IMAGE'
im.file_format='JPEG'; s.render.filepath=P['out']+'_0000.jpg'; t=time.time(); bpy.ops.render.render(write_still=True); open(P['out']+'_0000.exr','w').write('done'); print('FRAME',0,round(time.time()-t,1),flush=True)
