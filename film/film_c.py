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
    k=m.math('MULTIPLY',m.rng(m.add(m.add(nz,m.mul(m.sub(n1,.5),.7)),m.mul(m.sub(snow,1),1.5)),.35,.60,0,1,True),m.math('GREATER_THAN',snow,.01)); c=m.mix(k,c,(.80,.83,.88)); r=m.mixf(k,r,.85); L.new(c,bc)
    # rain stands on it in beads and runs together
    def bead(scale,off,th):
        x=m.n('TexVoronoi',{'Vector':m.vadd(sh,off),'Scale':scale,'Randomness':1}); d=x.outputs['Distance']; cr,cg,cb=m.sep(x.outputs['Color']); rad=m.rng(cr,0,1,.12,.42); q=m.math('DIVIDE',d,rad); return m.mul(m.math('GREATER_THAN',cg,th),m.math('SQRT',m.math('SUBTRACT',1,m.mul(q,q),clamp=True)))
    if mat.name.split('.')[0] in('navy','navyU','coral','badge'):
        bd=m.math('MAXIMUM',m.math('MAXIMUM',bead(74,(0,0,0),.34),m.mul(bead(150,(4,2,9),.30),.55)),m.mul(bead(320,(8,1,3),.35),.28)); bd=m.mul(bd,m.math('GREATER_THAN',wet,.3)); r=m.mixf(m.rng(bd,.02,.2),r,.03); L.new(r,ro); nb=b.inputs['Normal']; bu=t.nodes.new('ShaderNodeBump'); bu.inputs['Distance'].default_value=.0021; bu.inputs['Strength'].default_value=1.; L.new(bd,bu.inputs['Height'])
        if nb.is_linked: L.new(nb.links[0].from_socket,bu.inputs['Normal'])
        L.new(bu.outputs[0],nb)
    else: L.new(r,ro)
for k,f in(('navy',(.17,.215,.30)),('navyU',(.17,.22,.31)),('coral',(.74,.40,.31)),('conc',(.17,.16,.145)),('black',(.09,.06,.045)),('galv',(.22,.15,.11))): weather(K[k],f)
def setk(**v):
    for a,x in v.items():
        for q in dial[a]: q.outputs[0].default_value=float(x)
# snow has a body: it lies along every rim and on the one open seat, grainy and uneven, a blanket on the steps
sm=M('snow'); sp_=sm.pos(); sh1=sm.noise(sp_,34,6,.62); sh2=sm.noise(sp_,620,3,.6); sm.pbr(Base_Color=sm.mix(sm.rng(sh1,.35,.7),(.90,.92,.95),(.80,.84,.90)),Roughness=.72,Specular_IOR_Level=.35,Subsurface_Weight=.75,Subsurface_Radius=(.020,.034,.052),Subsurface_Scale=.5,Normal=sm.bump(sm.add(sm.mul(sh1,2.4),sm.mul(sh2,.42)),.0052,1.))
def waves(seed,lo,hi,n=26):
    q=np.random.default_rng(seed); k=2*math.pi/np.exp(q.uniform(math.log(lo),math.log(hi),n)); a=q.uniform(0,6.28,n); f=q.uniform(0,6.28,n); w_=(1/k)/np.sqrt(((1/k)**2).sum()/2); kx,ky=k*np.cos(a),k*np.sin(a)
    return lambda x,y:float((w_*np.sin(kx*x+ky*y+f)).sum())
def ridge(name,W_,D_,H_,rc,flat,seed):
    # along the rounded top of a seat: it follows the curve down and thins out
    n1,n2,n3=waves(seed,.05,.22),waves(seed+50,.04,.16),waves(seed+90,.007,.028); nu,nv=110,26; V=[];F=[]
    for i in range(nu+1):
        u_=i/nu*2-1; x=u_*W_/2; e=max(0,abs(x)-flat); z0=-(rc-math.sqrt(max(1e-6,rc*rc-min(e,rc*.98)**2))); en=max(0,1-abs(u_)**4.5)**.55; h_=H_*en*(1+.30*n1(x,0)); d_=D_/2*(.25+.75*en)*(1+.20*n2(x,1))
        for j in range(nv+1):
            v_=math.pi*(j/nv*1.16-.08); cv_,sv_=math.cos(v_),math.sin(v_); y=d_*math.copysign(abs(cv_)**.72,cv_)*(1+.10*max(0,1-abs(sv_)*2.4)); z=z0+(h_*max(0,sv_)**.66 if sv_>0 else sv_*.012); g=.0021*n3(x*1.0+v_*.04,y+z)*en; V.append((x,y+g*cv_,z+g*max(0,sv_)))
    for i in range(nu):
        for j in range(nv): a_=i*(nv+1)+j; F.append((a_,a_+nv+1,a_+nv+2,a_+1))
        F.append((i*(nv+1),i*(nv+1)+nv,(i+1)*(nv+1)+nv,(i+1)*(nv+1)))
    return mesh_obj(name,V,F,sm.m,True)
def pillow(name,W_,D_,H_,seed):
    n1,n2,n3=waves(seed,.09,.40),waves(seed+50,.05,.2),waves(seed+90,.008,.03); O=rrect(W_,D_,(.06,.075),30); N_=len(O); nr_=34; V=[(0,0,H_)];F=[]
    for k in range(1,nr_+1):
        t_=(k/nr_)**.8
        for q in O: w_=1+.030*n2(q[0]*2,q[1]*2)*t_; x,y=q*t_*w_; z=H_*max(0,1-t_**5.5)**.5*(1+.17*n1(x,y))+.0021*n3(x,y)*(t_<.985); V.append((x,y,z if k<nr_ else -.004))
    for i in range(N_): F.append((0,1+i,1+(i+1)%N_))
    for k in range(nr_-1):
        for i in range(N_): a_=1+k*N_; F.append((a_+i,a_+N_+i,a_+N_+(i+1)%N_,a_+(i+1)%N_))
    return mesh_obj(name,V,F,sm.m,True)
nr=north&(np.abs(col-ONE[1])<16)&(row<19)&(row>2); ix=np.where(nr)[0]; Pn=B.P[ix]; rj=np.random.default_rng(12); isone=one[ix]; caps=[]; ang_=UP[ix]; far=np.c_[np.zeros(len(ix)),-.405*np.cos(ang_)+.012*np.sin(ang_),-.405*np.sin(ang_)-.012*np.cos(ang_)]
print('rim of a folded pan above its hinge',far[0].round(3),'hinge in the seat',(p[ix]-Pn)[0].round(3),flush=True)
for k_ in range(6):
    w1=np.arange(len(ix))%6==k_; cA=ridge('capA%d'%k_,.395,.058,.040,.105,.1225,200+k_*7); cB=ridge('capB%d'%k_,.375,.046,.032,.075,.143,400+k_*7); n_=int(w1.sum())
    oA=scatter_live('capsA%d'%k_,cA,n_,scale=rj.uniform(.92,1.08,n_),rot=np.c_[np.zeros((n_,2)),(rj.random(n_)<.5)*math.pi],pos=np.zeros((n_,3))); pA=Pn[w1]+[0,.0655,.665]+[0,.197*math.cos(math.radians(80))-.0,.197*math.sin(math.radians(80))+.004]
    w2=w1&~isone; n2_=int(w2.sum()); oB=scatter_live('capsB%d'%k_,cB,n2_,scale=rj.uniform(.9,1.08,n2_),rot=np.c_[np.zeros((n2_,2)),(rj.random(n2_)<.5)*math.pi],pos=np.zeros((n2_,3))); pB=p[ix][w2]+far[w2]+[0,0,.006]
    caps+=[(oA,pA),(oB,pB)]
capP=pillow('pil',.425,.392,.052,900); pil=scatter_live('pill',capP,1,scale=np.array([1.]),pos=B.P[one]+[0,-.197,.452],rot=np.array([[0,0,0.]]))
rowsn=[]
for r_ in range(3,20):
    xs_=np.linspace(-13.5,4.5,170); ys_=np.linspace(R0+r_*TR+.01,R0+(r_+1)*TR-.0,9); V=[];F=[]
    for i,yy in enumerate(ys_):
        for j,xx in enumerate(xs_): e=min(i,8-i)/2.; V.append((xx,yy,rowz(r_)+.075*min(1,.35+e)*(1+.35*math.sin(xx*2.1+r_*1.7)*math.sin(yy*5+xx*.7))))
    nx=len(xs_)
    for i in range(8):
        for j in range(nx-1): a_=i*nx+j; F.append((a_,a_+1,a_+nx+1,a_+nx))
    rowsn.append(tri('snowrow',V,F,sm.m,True))
# leaves of one autumn: birch, dry, every one curled its own way
def leafmat():
    lm=M('leaf'); v1,v2,v3=lm.sep(lm.inst()); o=lm.co(); lx,ly,lz=lm.sep(o); sh_=lm.vadd(o,lm.scl(lm.inst(),(3,5,7))); n1=lm.noise(sh_,38,5,.65); n2=lm.noise(sh_,240,3,.6)
    c=lm.mix(v1,(.46,.235,.035),(.27,.105,.022)); c=lm.mix(lm.rng(v2,.62,.95),c,(.13,.055,.018)); rib=lm.math('ABSOLUTE',ly); side=lm.math('ABSOLUTE',lm.sub(lm.math('FRACT',lm.mul(lm.sub(lx,lm.mul(rib,.85)),130)),.5)); vein=lm.math('MAXIMUM',lm.rng(rib,.0004,.0012,1,0),lm.mul(lm.rng(side,.04,.10,1,0),.55))
    c=lm.mix(lm.rng(n1,.48,.74,0,.75),c,(.10,.042,.015)); c=lm.mix(lm.mul(lm.rng(n2,.60,.72),.5),c,(.05,.022,.010)); c=lm.mix(lm.mul(vein,.45),c,(.50,.34,.13)); b_=lm.pbr(Base_Color=c,Roughness=lm.rng(n1,.3,.7,.42,.66),Specular_IOR_Level=.4,Normal=lm.bump(lm.add(lm.mul(vein,1.0),lm.mul(n1,.8)),.0008,.9)); tr_=lm.n('BsdfTranslucent',{'Color':lm.mix(.5,c,(.55,.26,.04))}); mx=lm.n('MixShader',{0:.22,1:b_.outputs[0],2:tr_.outputs[0]}); lm.t.links.new(mx.outputs[0],lm.out.inputs['Surface']); return lm.m
def leafmesh(name,seed,mat):
    q=np.random.default_rng(seed); L_,W_=.062,.021; nt,ns=18,8; V=[];F=[]; c1,c2,c3,c4=q.uniform(-1,1,4)
    for i in range(nt+1):
        t_=i/nt; w_=W_*max(.0004/W_,math.sin(math.pi*t_**.78)**.85*(1.08-.42*t_)); w_*=1+.055*math.sin(t_*62)*(0<i<nt)
        for j in range(ns+1):
            u_=(j/ns*2-1); y=w_*u_; x=(t_-.5)*L_-.004*abs(u_); z=.0065*(abs(u_)**1.7)*(1.0+.6*c1)*math.sin(math.pi*t_)+.010*c2*(t_-.5)**2*4+.0045*c3*u_*(t_-.5)*2+.0015*math.sin(t_*19+c4*3)*u_; V.append((x,y,z))
    for i in range(nt):
        for j in range(ns): a_=i*(ns+1)+j; F.append((a_,a_+1,a_+ns+2,a_+ns+1))
    lo=mesh_obj(name,V,F,mat,True); st_=tube(name+'s',[(-.031-.0018*k*(1+.12*k),.0007*k*c1,.0009*k*c2) for k in range(9)],.00045,mat,res=2); return join([lo,st_],name)
lmat=leafmat(); leaves=[]; seatc=B.P[one][0]
for k_ in range(4):
    lf=leafmesh('leaf%d'%k_,20+k_,lmat); nl=150; q_=np.random.default_rng(60+k_); lp=np.c_[q_.uniform(-11,3,nl),q_.uniform(R0+3*TR,R0+18*TR,nl),np.zeros(nl)]; lp[:,2]=[rowz(int((y-R0)/TR))+.008 for y in lp[:,1]]; rt=np.c_[q_.normal(0,.22,(nl,2)),q_.uniform(0,6.28,nl)]
    on=[(-.095,-.235,.0),(.10,-.155,.0),(.035,-.31,.0),(-.03,-.105,.02),(.155,-.30,.0),(-.145,-.13,.0),(.01,-.215,.004)][k_*2:k_*2+2]
    for j,(ax,ay,az) in enumerate(on): lp[j]=seatc+[ax,ay,.449+az]; rt[j]=[q_.normal(0,.10),q_.normal(0,.10),q_.uniform(0,6.28)]
    leaves.append(scatter_live('leaves%d'%k_,lf,nl,pos=lp,rot=rt,scale=q_.uniform(.8,1.25,nl)))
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
    for o_ in[c_[0] for c_ in caps]+[pil]: o_.hide_render=snow<.12
    for o_ in rowsn: o_.hide_render=snow<.12; o_.location.z=-.085*(1-snow)
    [feed(o_,f,p0=q_-[0,0,.016*(1-snow)],p1=q_-[0,0,.016*(1-snow)]) for o_,q_ in caps]; feed(pil,f,p0=B.P[one]+[0,-.20,.452-.02*(1-snow)],p1=B.P[one]+[0,-.20,.452-.02*(1-snow)]); [setattr(o_,'hide_render',not autumn) for o_ in leaves]
    s.frame_set(f); bpy.context.view_layer.update(); s.render.filepath=f"{P['out']}_{f:04d}"; bpy.ops.render.render(write_still=True); print('FRAME',f,round(time.time()-t,1),flush=True)
