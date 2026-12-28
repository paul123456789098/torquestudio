# the whole ground at night from under the roof: every mast on its own layer, and one even light for the spot in the visitor's hand
from night import *
HERE=os.path.dirname(os.path.abspath(__file__))
P=args(dict(W=2880,H=1576,spp=48,pct=100,out='/home/claude/work/film/out/f',f='0:1:1',exr=True,thr=.02,box=(0,1,0,1)))
s=reset(); K=kit.build(s); B=Bowl(s,K,south=False); ground(s,K); goal(s,K,1); goal(s,K,-1)
def pitch():
    m=M('pitch'); p=m.pos(); x,y,z=m.sep(p); w1=m.mul(m.sub(m.noise(p,.55,4,.6),.5),.75); xx=m.add(x,w1); yy=m.add(y,m.mul(m.sub(m.noise(p,.45,4,.6),.5),.8))
    st=m.rng(m.math('PINGPONG',m.math('FRACT',m.mul(m.add(xx,50.),1/11.)),.5),.238,.262); cr=m.rng(m.math('PINGPONG',m.math('FRACT',m.mul(m.add(yy,32.),1/12.8)),.5),.235,.265)
    a=m.noise(p,.10,7,.68); b=m.noise(p,1.1,8,.74); f=m.noise(p,9,6,.78); g=m.noise(m.scl(p,(1,1,1)),34,3,.7); v=m.voro(p,5.5,'SMOOTH_F1')
    c=m.mix(st,(.021,.066,.008),(.050,.128,.016)); c=m.mix(m.mul(cr,.34),c,(.074,.150,.022)); c=m.mix(m.rng(a,.38,.72,0,.55),c,(.066,.092,.020)); c=m.mix(m.rng(b,.46,.78,0,.70),c,(.012,.036,.005)); c=m.mix(m.rng(b,.50,.26,0,.42),c,(.105,.150,.034))
    k=m.rng(m.add(m.mul(f,.62),m.mul(g,.38)),.36,.64,.38,1.72,True); c=m.mix(1.,c,m.scl(c,(1,1,1)),'MIX'); hs=m.n('HueSaturation',{'Color':c,'Value':k,'Saturation':m.rng(f,.3,.7,1.12,.88)}); c=hs.outputs[0]
    def spot(x0,y0,rx,ry): return m.rng(m.math('SQRT',m.add(m.math('POWER',m.mul(m.sub(x,x0),1/rx),2.),m.math('POWER',m.mul(m.sub(y,y0),1/ry),2.))),1.,.20,0,1,True)
    wr=m.math('MAXIMUM',spot(48.6,0,4.6,6.6),m.math('MAXIMUM',spot(-48.6,0,4.6,6.6),m.math('MAXIMUM',m.mul(spot(0,0,5,5),.55),m.math('MAXIMUM',m.mul(spot(39,0,2.2,2.2),.7),m.math('MAXIMUM',m.mul(spot(-39,0,2.2,2.2),.7),m.mul(spot(0,-34.6,38,1.5),.6)))))); mud=m.mul(wr,m.rng(m.add(m.mul(b,.6),m.mul(f,.5)),.42,.72,.05,1)); c=m.mix(m.mul(mud,.72),c,m.mix(f,(.050,.036,.018),(.150,.118,.062)))
    dv=m.mul(m.rng(v,.075,.03,0,1),m.rng(m.noise(p,.35,3,.6),.54,.66,0,1)); c=m.mix(m.mul(dv,.6),c,(.075,.060,.030))
    m.pbr(Base_Color=c,Roughness=.82,Specular_IOR_Level=.10,Specular_Tint=(.8,1,.6,1),Normal=m.bump(m.add(m.mul(f,.7),m.add(m.mul(g,.5),m.mul(b,.8))),.055,1.)); return m.m
def chalk():
    # hand painted lines: soft edges, thin where the grass shows through
    m=M('chalk'); p=m.pos(); b=m.noise(p,2.2,6,.7); f=m.noise(p,26,4,.75); k=m.rng(m.add(m.mul(b,.5),m.mul(f,.62)),.42,.66,.30,1.); tr=m.n('BsdfTransparent',{'Color':(1,1,1)}); d=m.pbr(Base_Color=(.60,.62,.57),Roughness=.85,Specular_IOR_Level=.1); mx=m.n('MixShader',{0:k,1:tr.outputs[0],2:d.outputs[0]}); m.t.links.new(mx.outputs[0],m.out.inputs['Surface']); return m.m
CH=chalk()
for o in s.objects:
    if o.name.startswith('inner'): o.data.materials[0]=pitch()
    if o.name.startswith(('ln','circle')): o.data.materials[0]=CH
night(s,low=(.020,.0185,.026),k=1.); s.world.lightgroup='amb'; L=masts(s,K,(0,2),(1,1,1,1),glass=700)
for i,(a_,e_) in enumerate(L): a_.lightgroup='m%d'%i
for o in s.objects:
    if o.name=='hot0': o.lightgroup='m0'
    if o.name=='hot2': o.lightgroup='m2'
# the city around: street lamps in rows, windows, a few red ones on the masts
cr_=np.random.default_rng(21); L_=[];C_=[]
for k in range(30):
    a_=cr_.uniform(-.95,.95)+math.pi/2; r0_=cr_.uniform(170,900); p0_=np.array([math.cos(a_)*r0_,math.sin(a_)*r0_+60]); d_=cr_.choice([0,math.pi/2])+.35; n_=int(cr_.integers(14,60)); st_=cr_.uniform(22,38); q=p0_+np.arange(n_)[:,None]*st_*np.array([math.cos(d_),math.sin(d_)]); q=q[(np.hypot(q[:,0],q[:,1])>150)&(q[:,1]>110)]; L_.append(np.c_[q,np.full(len(q),7.)]); C_.append(np.tile([.2 if cr_.random()<.7 else .75,cr_.random(),0],(len(q),1)))
nq=1500; a_=cr_.uniform(-1.0,1.0,nq)+math.pi/2; r_=160+3300*cr_.random(nq)**1.7; q=np.c_[np.cos(a_)*r_,np.sin(a_)*r_+60,cr_.uniform(0,1,nq)**2*(10+14*(cr_.random(nq)<.15))]; q=q[q[:,1]>112]; L_.append(q); C_.append(np.c_[cr_.random(len(q)),cr_.random(len(q)),np.ones(len(q))]); L_=np.vstack(L_); C_=np.vstack(C_); dist=np.hypot(L_[:,0],L_[:,1]+83)
cm=M('city'); v=cm.inst(); a1,a2,a3=cm.sep(v); e_=cm.n('Emission',{'Color':cm.mix(a1,(1,.42,.12),(1,.86,.66)),'Strength':cm.mul(cm.math('POWER',cm.rng(a2,0,1,.35,1.5),3.),3.2)}); cm.t.links.new(e_.outputs[0],cm.out.inputs['Surface'])
for a_ in('emission_sampling',):
    try: setattr(cm.m.cycles,a_,'NONE')
    except Exception as ex: print(ex)
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=1); cs=bpy.context.object; cs.data.materials.append(cm.m); hide(cs); CT=scatter('city',cs,L_,scale=.00052*dist*np.where(C_[:,2]>0,.62,1.),var=C_); CT.lightgroup='amb'
for o in s.objects:
    if o.name=='land': m=M('landn'); m.pbr(Base_Color=m.mix(m.noise(m.pos(),.012,7,.6),(.010,.011,.012),(.030,.030,.032)),Roughness=1); o.data.materials[0]=m.m
fl=area((0,0,140),(0,0,0),(260,220),2.6e6,(1,.97,.92)); fl.visible_camera=False; fl.lightgroup='flat'
CAM=((0,-83,41.),(0,16,5.5),23,95,4.); cam=camera((0,0,10),(0,50,10),30,36,20,2.8); aim(cam,CAM); cam.data.dof.use_dof=False
setup(P['W'],P['H'],P['spp'],P['out'],P['pct'],P['exr'],bounces=5,thr=P['thr'],clamp=6); mist(20,320); s.render.use_motion_blur=False
if 'box' in P: r_=s.render; r_.use_border=True; r_.use_crop_to_border=True; r_.border_min_x,r_.border_max_x,r_.border_min_y,r_.border_max_y=P['box']
from lib import groups
ng=groups(['m0','m1','m2','m3','amb','flat'],P['out'],extra=('Mist',)); im=s.render.image_settings
if hasattr(im,'media_type'): im.media_type='IMAGE'
im.file_format='JPEG'; s.render.filepath=P['out']+'_0000.jpg'; t=time.time(); bpy.ops.render.render(write_still=True); open(P['out']+'_0000.exr','w').write('done'); print('FRAME',0,round(time.time()-t,1),flush=True)
