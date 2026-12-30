# leaves and wood for Cycles. colours of both sides of a leaf and of the light that comes through it
from fl import *
sys.path.insert(0,ROOT+'geo/')
def _blades(L):
    """leaves as triangles: six points, folded along the rib. uv: x tone, y kind"""
    P,D,N,ln,wd,tn,kd=L[:,:3],L[:,3:6],L[:,6:9],L[:,9:10],L[:,10:11],L[:,11],L[:,12]; S=np.cross(D,N); w=ln*wd*.5; f=w*.38; q=[P,P+D*ln*.32+S*w+N*f,P+D*ln*.32-S*w+N*f,P+D*ln*.70+S*w*.72+N*f*.7,P+D*ln*.70-S*w*.72+N*f*.7,P+D*ln]; m=[P+D*ln*.32,P+D*ln*.70]
    V=np.stack(q+m,1).reshape(-1,3).astype(np.float32); o=np.arange(len(L))[:,None]*8; F=np.concatenate([o+np.array(t) for t in ((0,6,1),(0,2,6),(1,6,7),(1,7,3),(6,2,4),(6,4,7),(3,7,5),(7,4,5))],1).reshape(-1,3).astype(np.int32); return V,F,np.repeat(np.stack([tn,kd],1),8,0).astype(np.float32)

try: import plants as PL
except Exception: PL=None
# kind: face dark, face light, back dark, back light, through dark, through light, gloss
LEAF={0:((.070,.098,.046),(.150,.180,.092),(.235,.262,.198),(.330,.352,.275),(.105,.136,.052),(.172,.208,.090),.42),1:((.300,.020,.125),(.480,.085,.285),(.300,.020,.125),(.480,.085,.285),(.250,.016,.100),(.370,.052,.205),.80),2:((.040,.092,.020),(.105,.185,.040),(.070,.130,.040),(.130,.200,.065),(.150,.290,.020),(.260,.420,.045),.40),3:((.030,.078,.017),(.090,.165,.036),(.060,.110,.035),(.115,.175,.055),(.120,.250,.018),(.220,.380,.040),.38),4:((.105,.150,.036),(.290,.300,.105),(.105,.150,.036),(.290,.300,.105),(.150,.230,.030),(.360,.380,.090),.55),5:((.024,.070,.014),(.070,.140,.028),(.060,.115,.032),(.100,.165,.050),(.120,.260,.015),(.210,.360,.030),.28),6:((.52,.44,.33),(.72,.64,.50),(.52,.44,.33),(.72,.64,.50),(.55,.47,.35),(.74,.66,.52),.9),7:((.026,.080,.020),(.070,.150,.036),(.060,.120,.040),(.095,.160,.055),(.110,.260,.018),(.190,.360,.035),.30),8:((.020,.044,.020),(.062,.100,.044),(.028,.054,.028),(.070,.104,.052),(.016,.040,.008),(.050,.096,.020),.50)}
WOOD=dict(olive=(.150,.128,.100),vine=(.110,.080,.055),stalk=(.10,.17,.05))
_lm={}
def leafmat(k):
    if k in _lm:
        try: _lm[k].name; return _lm[k]
        except Exception: pass
    f0,f1,b0,b1,t0,t1,gl=LEAF[k]; m=M('leaf%d'%k); u=m.n('ShaderNodeUVMap',uv_map='UV'); x=m.n('ShaderNodeSeparateXYZ'); m.l(u.outputs[0],x.inputs[0]); g=m.n('ShaderNodeNewGeometry'); mx=lambda a,b: m.mix(x.outputs[0],(*a,1),(*b,1)); col=m.mix(g.outputs['Backfacing'],mx(f0,f1),mx(b0,b1)); p=m.n('ShaderNodeBsdfPrincipled'); m.l(col,p.inputs['Base Color']); p.inputs['Roughness'].default_value=gl; p.inputs['Specular IOR Level'].default_value=.45 if gl<.6 else .1; t=m.n('ShaderNodeBsdfTranslucent'); m.l(mx(t0,t1),t.inputs[0]); a=m.n('ShaderNodeAddShader'); m.l(p.outputs[0],a.inputs[0]); m.l(t.outputs[0],a.inputs[1]); m.l(a.outputs[0],m.o.inputs['Surface']); _lm[k]=m.m; return m.m
def woodmat(k='olive'):
    m=M('wood_'+k); c=WOOD[k]; s=m.n('ShaderNodeBsdfPrincipled'); s.inputs['Roughness'].default_value=.85; s.inputs['Specular IOR Level'].default_value=.2; g=m.n('ShaderNodeNewGeometry'); mp=m.n('ShaderNodeMapping'); m.l(g.outputs['Position'],mp.inputs[0]); mp.inputs['Scale'].default_value=(34,34,5); z=m.n('ShaderNodeTexNoise'); m.l(mp.outputs[0],z.inputs['Vector']); z.inputs['Scale'].default_value=1.; z.inputs['Detail'].default_value=5.; r=m.n('ShaderNodeValToRGB'); m.l(z.outputs[0],r.inputs[0]); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[0].color=(*[q*.45 for q in c],1); r.color_ramp.elements[1].position=.68; r.color_ramp.elements[1].color=(*[min(1,q*1.45) for q in c],1); m.l(r.outputs[0],s.inputs['Base Color']); b=m.n('ShaderNodeBump'); b.inputs['Distance'].default_value=.018; m.l(z.outputs[0],b.inputs['Height']); m.l(b.outputs[0],s.inputs['Normal']); m.l(s.outputs[0],m.o.inputs['Surface']); return m.m
def plant(name,q,wd='olive',cam=True,loc=(0,0,0)):
    """leaves of one kind make one object"""
    L,V,F=q.out() if hasattr(q,'out') else q; o=[]
    for k in np.unique(L[:,12]).astype(int):
        v,f,u=_blades(L[L[:,12]==k]); a=obj('%s_l%d'%(name,k),mesh(name,v,f,u,False),leafmat(k)); a.location=loc; a.visible_camera=cam; a.visible_glossy=cam; o.append(a)
    if len(V): w=obj(name+'_w',mesh(name+'w',V,F,None,True),woodmat(wd)); w.location=loc; w.visible_camera=cam; w.visible_glossy=cam; o.append(w)
    return o
if __name__=='__main__':
    W=int(sys.argv[sys.argv.index('--')+1]) if '--' in sys.argv else 720; sc=setup(W,round(W*.62),40,.05); c=flat('c',(.62,.605,.575),.6,.2)
    obj('floor',mesh('f',[(-20,-20,0),(20,-20,0),(20,20,0),(-20,20,0)],[(0,1,2,3)]),c); obj('wall',mesh('w',[(-20,3.2,0),(20,3.2,0),(20,3.2,7.2),(-20,3.2,7.2)],[(0,1,2,3)]),c); obj('wt',mesh('t',[(-20,3.2,7.2),(20,3.2,7.2),(20,3.8,7.2),(-20,3.8,7.2)],[(0,1,2,3)]),c)
    plant('olive',PL.move(PL.olive(),(-3.2,0,0))); plant('boug',PL.bougain(lambda u: np.array([1.5+u*5.5,3.2,7.2]),(0,-1,0)),'vine'); plant('trail',PL.trail([((x,3.2,7.2),1.) for x in np.linspace(-9.,.8,60)],lambda p:(0,-1,0)),'vine'); plant('reeds',PL.reeds([(1.4+i*.55,1.2+.2*math.sin(i*2.),0,1.) for i in range(9)],plume=.8),'stalk'); plant('big',PL.move(PL.bigleaf(),(.2,.4,0)),'stalk')
    sun(42,200,13.,(1.,.90,.76)); sky(42,200,.30,sat=.9); cam((0,-13,2.6),(0,0,3.),52.); render('/home/claude/og/film/out/green.exr',False)
# ---- version of the rooms: every leaf has its own bend, a rib, side veins, a wavy edge
def _prof(k,u):
    b=lambda a,q,r: np.sin(np.pi*np.clip(u,0,1)**a)**q*(1-.35*r*u)
    if k==0: return b(.86,.92,0)
    if k==5: return b(.80,.72,.3)
    if k==1: return np.clip(u*9,0,1)**.5*np.clip(1-u,0,1)**.62*(1+.9*u)
    if k==2: return b(.62,.80,.4)
    if k==3: return np.clip(u*11,0,1)**.55*np.clip(1-u,0,1)**.80*(1+.55*u)
    if k==7: return b(.70,.74,.25)
    return b(.8,.8,0)
def leaves2(L,k,seed=1):
    r=np.random.default_rng(seed); n=len(L); P,D,N,ln,wd,tn=L[:,:3],L[:,3:6],L[:,6:9],L[:,9],L[:,10],L[:,11]; fern=k==3 and wd.mean()<.45; nu,nv=(30,9) if k==7 else (9,3) if k in(1,3) and not fern else (8,2) if k==5 or k==2 else (6,2) if not fern else (7,2)
    u=np.linspace(0,1,nu+1); v=np.linspace(-1,1,2*nv+1); pr=_prof(0 if fern else k,u); pr=pr/pr.max(); D=D/np.linalg.norm(D,axis=1,keepdims=True); N=N-D*(N*D).sum(1,keepdims=True); N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9; S=np.cross(D,N)
    kap={0:(.05,.55),5:(.25,.85),1:(-.1,.6),2:(.1,.7),3:(.15,.9),7:(.75,1.35)}.get(k,(.1,.6)); kp=r.uniform(*kap,n); up=np.sign(N[:,2]+1e-6) if k!=1 else 1.; kp=kp*np.where(up>=0,1,-1) if k in(5,7,2) else kp; fo={0:.30,5:.34,1:.16,2:.26,3:.20,7:.30}.get(k,.25)*r.uniform(.5,1.35,n); cu=r.uniform(-.10,.28,n); wv={7:.055,1:.09,3:.05}.get(k,.03)*r.uniform(.4,1.4,n); ph=r.uniform(0,6.28,n); wn={7:15.,1:8.,3:9.}.get(k,8.)*r.uniform(.8,1.2,n)
    th=kp[:,None]*u[None]**1.35; du=1/nu; cx=np.concatenate([np.zeros((n,1)),np.cumsum((np.cos(th[:,1:])+np.cos(th[:,:-1]))*.5*du,1)],1); cz=np.concatenate([np.zeros((n,1)),-np.cumsum((np.sin(th[:,1:])+np.sin(th[:,:-1]))*.5*du,1)],1); M_=P[:,None]+ln[:,None,None]*(cx[...,None]*D[:,None]+cz[...,None]*N[:,None]); nn=np.cos(th)[...,None]*N[:,None]+np.sin(th)[...,None]*D[:,None]; hw=(ln*wd*.5)[:,None]*pr[None]; tw=r.normal(0,.18,n)[:,None]*u[None]
    side=S[:,None]*np.cos(tw)[...,None]+nn*np.sin(tw)[...,None]; X=[]
    for q in v: z=fo[:,None]*abs(q)-cu[:,None]*q*q+wv[:,None]*np.sin(u[None]*wn[:,None]+ph[:,None]+(0 if q>0 else 2.2))*q*q*np.clip(u[None]*4,0,1)*2.; X.append(M_+side*(hw*q)[...,None]*(1-.06*abs(q))+nn*(hw*z)[...,None]*1.)
    V=np.stack(X,2).reshape(-1,3).astype(np.float32); m=(nu+1)*(2*nv+1); a=np.arange(m).reshape(nu+1,2*nv+1); f=np.stack([a[:-1,:-1],a[1:,:-1],a[1:,1:],a[:-1,1:]],-1).reshape(-1,4); F=(np.arange(n)[:,None,None]*m+f[None]).reshape(-1,4).astype(np.int32); uv=np.stack(np.meshgrid(u,v,indexing='ij'),-1).reshape(-1,2); asp=(pr[:,None]*np.ones(2*nv+1)).reshape(-1); U=np.tile(uv,(n,1)).astype(np.float32); T=np.repeat(np.stack([tn,r.random(n)],1),m,0).astype(np.float32); return V,F,U,T
_l2={}
def leafmat2(k,fern=False):
    q=(k,fern)
    if q in _l2:
        try: _l2[q].name; return _l2[q]
        except Exception: pass
    from stuff import N
    f0,f1,b0,b1,t0,t1,gl=LEAF[k]; m=N('leafb%d%d'%(k,fern)); u,v,_=m.sep(m.uvr()); t=m.n('ShaderNodeUVMap',uv_map='T'); tn,rd,_=m.sep(t.outputs[0]); bf=m.geo('Backfacing'); av=m.math('ABSOLUTE',v); mx=lambda a,b: m.mix(tn,(*a,1),(*b,1)); col=m.mix(bf,mx(f0,f1),mx(b0,b1)); nv,sl,w={7:(15.,.34,.12),5:(8.,.30,.14),0:(5.,.35,.12),1:(6.,.42,.16),2:(7.,.36,.14),3:(6.,.45,.14)}.get(k,(6.,.35,.14))
    pos=m.geo('Position'); mo=m.noise(pos,34.,3.); d=m.math('ABSOLUTE',m.sub(m.fr(m.mul(m.sub(u,m.mul(av,sl)),nv)),.5)); vein=m.mul(m.rng(d,.5-w,.5,0.,1.),m.rng(av,.96,.55,0.,1.)); rib=m.rng(av,.10 if k==7 else .16,.02,0.,1.); vv=m.math('MAXIMUM',m.mul(vein,.55),rib); fern and None
    tone=m.mul(m.rng(rd,0,1,.80,1.16,False),m.rng(mo,.3,.7,.90,1.10)); c=m.sc(col,m.mul(tone,m.add(1.,m.mul(vv,.0)))); lite=(.34,.40,.20) if k not in(1,) else (.62,.16,.36); c=m.mx(m.mul(vv,.34 if k!=1 else .30),c,lite); edge=m.mul(m.rng(av,.80,1.,0.,1.),m.rng(rd,.55,1.,0.,.45)); c=m.mx(edge,c,(.30,.26,.06) if k!=1 else (.42,.10,.20)); age=m.mul(m.rng(rd,.955,.975),m.rng(mo,.35,.6)); c=m.mx(m.mul(age,.8),c,(.42,.30,.07) if k!=1 else (.40,.20,.13))
    pil=m.math('SINE',m.mul(m.sub(u,m.mul(av,sl)),nv*2*math.pi)); h=m.add(m.mul(rib,-.0030 if k==7 else -.0008),m.add(m.mul(vein,-.0016 if k==7 else -.0004),m.mul(pil,.0013 if k==7 else .0002))); nr=m.bump(h,1.); p=m.pr(c,m.rng(mo,.3,.7,gl*.82,min(1.,gl*1.25)),nr,spec=.48 if gl<.6 else .22,coat=.25 if k in(5,7) else 0.,coatr=.22); th=m.mix(tn,(*t0,1),(*t1,1)); th=m.sc(th,m.mul(tone,m.sub(1.,m.mul(vv,.45)))); th=m.mx(age,th,(.36,.22,.03)) if k!=1 else th; a=m.n('ShaderNodeAddShader'); m.l(p,a.inputs[0]); m.l(m.tl(th,nr),a.inputs[1]); _l2[q]=m.end(a.outputs[0]); return m.m
def bark2(k='olive'):
    from stuff import N
    m=N('bark2_'+k); c=WOOD[k]; o=m.geo('Position')
    if k=='stalk': f=m.noise(m.map(o,(60,60,7)),1.,3.); g=m.noise(o,6.,3.); return m.end(m.pr(m.mx(m.rng(g,.35,.65),m.sc((.12,.20,.055),m.rng(f,.3,.7,.8,1.15)),m.sc((.20,.24,.09),m.rng(f,.3,.7,.8,1.15))),.5,m.bump(f,.0015),spec=.35))
    w=m.noise(o,7.,3.); p=m.comb(m.add(m.sep(o)[0],m.mul(w,.035)),m.add(m.sep(o)[1],m.mul(w,.03)),m.mul(m.sep(o)[2],.16)); a=m.noise(p,46.,4.,.62,.4,'RIDGED_MULTIFRACTAL'); b=m.noise(p,130.,3.,.6); fis=m.rng(a,.30,.62); t=m.mul(m.add(m.mul(fis,.75),.45),m.rng(b,.3,.7,.80,1.18)); moss=m.mul(m.rng(m.noise(o,5.,4.),.54,.70),.35); col=m.mx(moss,m.sc([q*2.1 for q in c],t),(.10,.115,.060)); col=m.mx(m.mul(m.rng(a,.55,.75),.35),col,(.30,.275,.235)); return m.end(m.pr(col,.90,m.bump(m.add(m.mul(a,.014),m.mul(b,.0035)),1.),spec=.18,dr=.5))
_b2={}
def plant2(name,q,wd='olive'):
    L,V,F=q; o=[]
    for k in np.unique(L[:,12]).astype(int):
        A=L[L[:,12]==k]; v,f,u,t=leaves2(A,k); me=mesh(name,v,f,u,True); l=me.uv_layers.new(name='T'); l.data.foreach_set('uv',t[f.ravel()].ravel()); o.append(obj('%s_l%d'%(name,k),me,leafmat2(k,A[:,10].mean()<.45)))
    if len(V):
        try: _b2[wd].name
        except Exception: _b2[wd]=bark2(wd)
        o.append(obj(name+'_w',mesh(name+'w',V,F,None,True),_b2[wd]))
    return o
