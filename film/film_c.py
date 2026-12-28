# reel C: one seat, thirty years. the camera does not move; days, seasons and age run over it
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
_here=os.path.dirname(os.path.abspath(__file__)); _s=open(_here+'/film_b.py').read().split("LIST=[int(q)")[0]; exec(compile(_s,_here+'/film_b.py','exec'))
NF=48; CAMF=522
for o in list(s.objects):
    if o.name.startswith(('ballslive','heroballs')): bpy.data.objects.remove(o)
# global dials used by every material
dial={}
def knob(t,k):
    v=t.nodes.new('ShaderNodeValue'); v.name='k_'+k; dial.setdefault(k,[]).append(v); return v.outputs[0]
def weather(mat,fade,fk=1.):
    t=mat.node_tree; N,L=t.nodes,t.links; b=[x for x in N if x.type=='BSDF_PRINCIPLED'][0]; bc,ro=b.inputs['Base Color'],b.inputs['Roughness']
    def src(i): return i.links[0].from_socket if i.is_linked else None
    m=M.__new__(M); m.m=mat; m.t=t; m.out=None
    p=m.pos(); nz=m.sep(m.nor())[2]; c=src(bc) or tuple(bc.default_value)[:3]; r=src(ro) or ro.default_value; n1=m.noise(p,7,6,.7); n2=m.noise(p,38,5,.6)
    age,wet,snow=knob(t,'age'),knob(t,'wet'),knob(t,'snow'); sh=m.vadd(m.co(),m.scl(m.inst(),(11,7,3)))
    # sun bleaches from above, chalk and grime settle
    fa=m.math('MULTIPLY',age,m.rng(m.noise(sh,3.2,5,.6),.25,.7,.55,1.0),clamp=True); c=m.mix(m.mul(fa,fk),c,fade); gr=m.math('MULTIPLY',age,m.rng(m.add(n1,m.mul(n2,.4)),.62,.92,0,.75),clamp=True); c=m.mix(gr,c,(.075,.066,.05)); r=m.add(r,m.mul(fa,.22))
    we=m.math('MULTIPLY',wet,m.rng(n1,.3,.6,.55,1),clamp=True); c=m.mix(we,c,c,'MULTIPLY') if False else m.mix(m.mul(we,.55),c,(.004,.006,.012)); r=m.mixf(we,r,.10)
    k=m.math('MULTIPLY',m.rng(m.add(m.add(nz,m.mul(m.sub(n1,.5),.7)),m.mul(m.sub(snow,1),1.5)),.35,.60,0,1,True),m.math('GREATER_THAN',snow,.01)); c=m.mix(k,c,(.80,.83,.88)); r=m.mixf(k,r,.85); L.new(c,bc); L.new(r,ro)
for k,f in(('navy',(.17,.215,.30)),('navyU',(.17,.22,.31)),('coral',(.74,.40,.31)),('conc',(.17,.16,.145)),('black',(.09,.06,.045)),('galv',(.22,.15,.11))): weather(K[k],f)
def setk(**v):
    for a,x in v.items():
        for q in dial[a]: q.outputs[0].default_value=float(x)
# snow has a body: pillows on the pans and on the top edges, a blanket on the steps
sm=M('snow'); o=sm.co(); sm.pbr(Base_Color=(.80,.83,.88),Roughness=.7,Subsurface_Weight=.6,Subsurface_Radius=(.03,.045,.06),Subsurface_Scale=.6,Normal=sm.bump(sm.add(sm.noise(sm.pos(),26,6,.6),sm.mul(sm.noise(sm.pos(),190,3,.6),.25)),.012,.8))
def lump(name,w,d,h,seed,ex=.62):
    # a loaf of snow: rounded block, flat underneath, a little uneven
    r_=np.random.default_rng(seed); g=r_.random((8,3))*6.28; nu,nv=72,30; V=[];F=[]; sg=lambda q,e:math.copysign(abs(q)**e,q)
    for j in range(nv+1):
        ph=-math.pi/2+math.pi*j/nv
        for i in range(nu):
            th=2*math.pi*i/nu; x=w/2*sg(math.cos(ph),ex)*sg(math.cos(th),ex); y=d/2*sg(math.cos(ph),ex)*sg(math.sin(th),ex); z=h*sg(math.sin(ph),.8); z=z if z>0 else z*.16
            k=1+.10*math.sin(x*13+g[0,0])*math.sin(y*21+g[1,0])+.06*math.sin(x*31+y*17+g[2,0]); z=z*k*(1+.16*math.sin(x*6.5+g[3,0])) if z>0 else z; V.append((x*(1+.03*math.sin(y*40+g[4,0])),y*(1+.07*math.sin(x*19+g[5,0])),z))
    for j in range(nv):
        for i in range(nu): F.append((j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i))
    return mesh_obj(name,V,F,sm.m,True)
nr=north&(np.abs(col-ONE[1])<16)&(row<19)&(row>2); ix=np.where(nr)[0]; Pn=B.P[ix]; rj=np.random.default_rng(12); capA=lump('cap',.475,.205,.088,1); capB=lump('pil',.43,.39,.095,2); isone=one[ix]
topc=scatter_live('caps',capA,len(ix),scale=.86+.24*rj.random(len(ix)),pos=Pn+[0,.066,.846],rot=np.c_[rj.normal(-.03,.03,len(ix)),rj.normal(0,.03,len(ix)),rj.normal(0,.03,len(ix))]); pil=scatter_live('pill',capB,1,scale=np.array([1.]),pos=B.P[one]+[0,-.20,.452],rot=np.array([[0,0,.05]]))
rowsn=[]
for r_ in range(3,20):
    xs_=np.linspace(-13.5,4.5,170); ys_=np.linspace(R0+r_*TR+.01,R0+(r_+1)*TR-.0,9); V=[];F=[]
    for i,yy in enumerate(ys_):
        for j,xx in enumerate(xs_): e=min(i,8-i)/2.; V.append((xx,yy,rowz(r_)+.075*min(1,.35+e)*(1+.35*math.sin(xx*2.1+r_*1.7)*math.sin(yy*5+xx*.7))))
    nx=len(xs_)
    for i in range(8):
        for j in range(nx-1): a_=i*nx+j; F.append((a_,a_+1,a_+nx+1,a_+nx))
    rowsn.append(tri('snowrow',V,F,sm.m,True))
# leaves of one autumn
lm=M('leaf'); lv=lm.inst(); lc=lm.mix(lm.sep(lv)[0],(.36,.095,.018),(.42,.24,.045)); lm.pbr(Base_Color=lc,Roughness=.6); LV=[];ang_=np.linspace(0,2*math.pi,22)[:-1]
for a_ in ang_: q=.045*(1+.35*math.cos(a_*5)+.25*math.cos(a_)); LV.append((q*math.cos(a_),q*.8*math.sin(a_),.010*math.sin(a_*2)))
leaf=mesh_obj('leaf',LV,[tuple(range(len(LV)))],lm.m); nl=420; lp=np.c_[rj.uniform(-11,3,nl),rj.uniform(R0+3*TR,R0+18*TR,nl),np.zeros(nl)]; lp[:,2]=[rowz(int((y-R0)/TR))+.012 for y in lp[:,1]]; onp=rj.random(nl)<.035; lp[onp]=(B.P[one][0]+[0,-.18,.455])+np.c_[rj.uniform(-.15,.15,onp.sum()),rj.uniform(-.13,.12,onp.sum()),np.zeros(onp.sum())]
leaves=scatter_live('leaves',leaf,nl,pos=lp,rot=rj.uniform(-.5,.5,(nl,3))+np.c_[np.zeros((nl,2)),rj.uniform(0,6,nl)],scale=rj.uniform(.7,1.3,nl))
SL=[o for o in s.objects if o.type=='LIGHT'][0]; aim(cam,path(KEYS,CAMF),shake=hand(CAMF,1.0,2)); s.render.use_motion_blur=False
FL=area((40,8,34),(-4,60,6),(6,5),26000,(1,.93,.82)); FL.visible_camera=False
FL2=area((-60,6,30),(-4,60,6),(6,5),26000,(1,.93,.82)); FL2.visible_camera=False
# name: sun elevation, sun side in degrees (minus: from the left), sun power, sun colour, sky colour, sky power, lamps right, lamps left, snow, wet, leaves
GOLD=(1,.50,.20); LOW=(1,.36,.12); DAY=(1,.93,.84); MORN=(1,.66,.42)
LOOK=dict(gold=(21,79,6.0,(1,.56,.26),(.34,.46,.86),.40,0,0,0,0,0),noon=(46,34,5.2,DAY,(.36,.55,1.),.55,0,0,0,0,0),blue=(-1,0,0,DAY,(.10,.20,.55),.34,0,0,0,0,0),night=(-1,0,0,DAY,(.05,.08,.20),.05,1,0,0,0,0),leaf=(23,-75,6.0,(1,.62,.32),(.34,.48,.86),.46,0,0,0,0,1),rain=(-1,0,0,DAY,(.42,.50,.62),.20,.5,.25,0,1,.35),snow=(-1,0,0,DAY,(.80,.88,1.),.85,0,0,1,0,0),snowsun=(20,-77,5.0,MORN,(.40,.56,1.),.48,0,0,1,0,0),snownight=(-1,0,0,DAY,(.05,.09,.24),.07,0,1,.8,0,0),dawn=(19,-81,5.6,(1,.44,.20),(.42,.46,.80),.34,0,0,0,.4,0),left=(-1,0,0,DAY,(.05,.08,.2),.05,0,1,0,.7,0),grey=(-1,0,0,DAY,(.80,.86,.95),.62,0,0,0,0,0),high=(34,-52,5.4,(1,.86,.70),(.36,.54,1.),.45,0,0,0,0,0))
SEQL='gold blue noon leaf night snow dawn noon rain gold snownight high blue leaf left snowsun noon gold rain night high snow blue dawn leaf noon left gold snownight high rain blue snowsun noon dawn gold'.split(); NF=len(SEQL)
def sky_flat(c,k,up=.45):
    w=bpy.data.worlds.new('d'); s.world=w; w.use_nodes=True; t=w.node_tree; t.nodes.clear(); tc=t.nodes.new('ShaderNodeTexCoord'); sx=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(tc.outputs['Generated'],sx.inputs[0]); rp=t.nodes.new('ShaderNodeValToRGB'); t.links.new(sx.outputs[2],rp.inputs[0]); el=rp.color_ramp.elements; el[0].position=0; el[0].color=(*[min(1,q*.55+.45*max(c)) for q in c],1); el[1].position=up; el[1].color=(*c,1); b=t.nodes.new('ShaderNodeBackground'); t.links.new(rp.outputs[0],b.inputs[0]); b.inputs[1].default_value=k; o=t.nodes.new('ShaderNodeOutputWorld'); t.links.new(b.outputs[0],o.inputs[0])
UPN=pans_at(CAMF)
LIST=[int(q) for q in P['f'].split(',')] if ',' in P['f'] else list(range(*map(int,P['f'].split(':'))))
s.render.use_persistent_data=False
for f in LIST:
    t=time.time()
    if f>=10**6 or t>float(os.environ.get('TX_LIMIT','9e18')) or os.path.exists(f"{P['out']}_{f:04d}.exr") and 'TX_LIMIT' in os.environ: continue
    s.frame_set(f); el,sd,pw,sc,kc,kp,fr_,fl_,snow,wet,autumn=LOOK[SEQL[f]]; setk(age=.9*(f/(NF-1))**1.15,wet=wet,snow=snow)
    a_=math.radians(sd); e_=math.radians(max(el,2)); d=-np.array([math.sin(a_)*math.cos(e_),-math.cos(a_)*math.cos(e_),math.sin(e_)]); SL.rotation_mode='QUATERNION'; SL.rotation_quaternion=Vector(d).to_track_quat('-Z','Y'); SL.data.energy=pw; SL.data.color=sc; SL.data.angle=math.radians(.55); FL.data.energy=26000*fr_+.01; FL2.data.energy=26000*fl_+.01; sky_flat(kc,kp)
    r_=r.copy(); r_[:,0]=UPN; feed(pans,f,r0=r_,r1=r_)
    for o_ in(topc,pil): o_.hide_render=snow<.12
    for o_ in rowsn: o_.hide_render=snow<.12; o_.location.z=-.085*(1-snow)
    n_=len(ix); feed(topc,f,p0=Pn+[0,.066,.846-.05*(1-snow)],p1=Pn+[0,.066,.846-.05*(1-snow)]); feed(pil,f,p0=B.P[one]+[0,-.20,.452-.07*(1-snow)],p1=B.P[one]+[0,-.20,.452-.07*(1-snow)]); leaves.hide_render=not autumn
    s.frame_set(f); bpy.context.view_layer.update(); s.render.filepath=f"{P['out']}_{f:04d}"; bpy.ops.render.render(write_still=True); print('FRAME',f,round(time.time()-t,1),flush=True)
