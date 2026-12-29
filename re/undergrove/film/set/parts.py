# the things that stand in front of the camera
from lib import *
PR=json.load(open(GEO+'/can_profile.json')); H=PR['H']; RAD=PR['R']
INK={1:(.010,.090,.050),2:(.16,.36,.030),3:(.36,.012,.030),4:(.050,.022,.012),5:(.022,.070,.42)}

# ── aluminium, print, varnish ──
def m_can(k=1,wet=0.):
    m=Mat(f'can{k}'); u=m.uv(); t=m.n('TexImage',{'Vector':u},image=image(f'{GEO}/label{k}.png'),interpolation='Cubic',extension='REPEAT').outputs[0]
    ink=m.ramp(t,.16,.30); cream=m.ramp(t,.70,.86); p=m.obj()
    # ironing marks run up the wall, rolling grain is finer still
    lines=m.noise(m.scaled(u,(520,2.2,1)),1.,3,.6).outputs[0]; fine=m.noise(m.scaled(u,(2600,14,1)),1.,2,.5).outputs[0]; smudge=m.noise(m.scaled(p,(.035,.035,.035)),1.,6,.62,.6).outputs[0]
    col=m.mix(ink,(.905,.900,.885,1),(*INK[k],1)); col=m.mix(cream,col,(.76,.70,.585,1)); col=m.mix(m.mul(m.n('CombineXYZ',{0:1.,1:1.,2:1.}).outputs[0],1.) if False else m.math('MULTIPLY',m.ramp(smudge,.42,.72),.10),col,(.42,.38,.33,1))
    sp=m.n('TexVoronoi',{'Vector':m.pos(),'Scale':.62,'Randomness':1.}); hh=m.n('SeparateXYZ',{0:m.pos()}).outputs[2]; low=m.math('SUBTRACT',m.ramp(hh,24.,1.,0.,.34),.02); mud=m.math('MULTIPLY',m.ramp(m.math('SUBTRACT',m.math('ADD',low,m.math('MULTIPLY',m.noise(m.pos(),.9,4,.6).outputs[0],.10)),sp.outputs[0]),.0,.06),1.); col=m.mix(mud,col,(.045,.028,.016,1)); metal=m.math('SUBTRACT',1.,m.math('ADD',m.math('MULTIPLY',ink,.16),m.math('MULTIPLY',cream,.90)),clamp=True)
    ro=m.mixf(ink,m.mixf(lines,.20,.33),m.mixf(fine,.30,.42)); ro=m.math('ADD',ro,m.math('MULTIPLY',m.ramp(smudge,.40,.75),.12)); metal=m.math('MULTIPLY',metal,m.math('SUBTRACT',1.,mud)); ro=m.mixf(mud,ro,.8)
    nb=m.bump(m.math('ADD',m.math('MULTIPLY',lines,.7),m.math('MULTIPLY',fine,.3)),.018,.55); b=m.bsdf(Base_Color=col,Metallic=metal,Roughness=ro,Anisotropic=.55,Coat_Weight=m.mixf(ink,.06,.55),Coat_Roughness=.16,Coat_IOR=1.5,Normal=nb)
    tg=m.n('Tangent',direction_type='RADIAL',axis='Z').outputs[0]; m.set(b.inputs['Tangent'],tg); return m.done(b)
def m_metal(name='metal',col=(.90,.895,.88),rough=.22,lines=1.):
    m=Mat(name); p=m.obj(); n=m.noise(m.scaled(p,(.6,.6,9)),1.,4,.6).outputs[0]; s=m.noise(p,.35,5,.6).outputs[0]; b=m.bsdf(Base_Color=(*col,1),Metallic=1.,Roughness=m.math('ADD',m.mixf(n,rough*.8,rough*1.35),m.math('MULTIPLY',m.ramp(s,.5,.8),.10)),Normal=m.bump(n,.02,.3*lines)); return m.done(b)
def m_lid(k,rough=.20):
    c={1:(.10,.40,.24),2:(.44,.62,.10),3:(.70,.05,.12),4:(.26,.13,.075),5:(.12,.24,.78)}[k]; m=Mat(f'lid{k}'); p=m.obj(); n=m.noise(m.scaled(p,(.3,7,7)),1.,3,.6).outputs[0]; b=m.bsdf(Base_Color=(*c,1),Metallic=1.,Roughness=m.mixf(n,rough*.8,rough*1.3),Coat_Weight=.4,Coat_Roughness=.12,Normal=m.bump(n,.012,.25)); return m.done(b)
def dent(co,seed=3,a=.10):
    """real cans are never perfect: a tenth of a millimetre of slow waviness"""
    n=co.copy(); r=np.hypot(co[:,0],co[:,2])+1e-9; k=fbm(co*[1,.55,1],.032,3,.5,2.1,seed)*a*sm(6,20,co[:,1])*sm(134,122,co[:,1]); n[:,0]+=co[:,0]/r*k; n[:,2]+=co[:,2]/r*k; return n
def can(k=1,open_=0.,closed=False,name='can',seg=384,lid=True,tab_deg=0.):
    """returns the group. open_: 0..1, the front half slides round behind the back half"""
    g=link(D.objects.new(name,None)); wall=np.array(PR['outer']); skin=m_can(k); al=m_metal(name+'al'); inn=m_metal(name+'in',(.62,.52,.34),.34,.6); cut=m_metal(name+'cut',(.93,.93,.92),.12,.2); parts=[]
    def part(nm,co,f,mat,uv=None,rot=0.,grow=0.,flip=False):
        if grow: r=np.hypot(co[:,0],co[:,2]); co=co*np.stack([1+grow/np.maximum(r,1)]*3,1)*[1,0,1]+co*[0,1,0]
        if rot: a=rot; co=np.stack([co[:,0]*math.cos(a)+co[:,2]*math.sin(a),co[:,1],-co[:,0]*math.sin(a)+co[:,2]*math.cos(a)],1)
        o=mesh(f'{name}_{nm}',B(co),f[:,::-1] if flip else f,mat,uv=uv); o.parent=g; parts.append(o); return o
    if open_<=0: co,f,uv=lathe(wall,seg*2+1); uv[:,1]/=H; part('body',dent(co),f,skin,uv)
    else:
        sys.path.append(AS); a=open_*math.pi
        def inner(p,T=.26): n=np.gradient(p,axis=0); n=nz(np.stack([n[:,1],-n[:,0]],1)); return np.stack([np.maximum(0,p[:,0]-n[:,0]*T),p[:,1]-n[:,1]*T],1)
        iw=inner(wall)
        for nm,a0,a1,rot,gr in(('back',90,270,0,0),('front',-90,90,a,.34)):
            co,f,uv=lathe(wall,seg+1,a0,a1); uv[:,1]/=H; part(nm+'o',dent(co) if nm=='back' else dent(co),f,skin,uv,rot,gr)
            co,f,uv=lathe(iw,seg+1,a0,a1); part(nm+'i',co,f[:,::-1],inn,None,rot,gr)
            for ang in(a0,a1): t=math.radians(ang); e=np.concatenate([np.stack([p[:,0]*math.sin(t),p[:,1],p[:,0]*math.cos(t)],1) for p in(wall,iw)]); n=len(wall); i=np.arange(n-1); part(nm+f'e{ang}',e,np.stack([i,i+1,i+1+n,i+n],1),cut,None,rot,gr)
    for nm in('seam','ring'): co,f,uv=lathe(np.array(PR[nm]),seg*2+1); part(nm,co,f,al)
    if lid:
        z=np.load(GEO+('/panel_closed_hi.npz' if closed else '/panel_open.npz')); part('panel',z['co']+[0,PR['panelY'],0],z['tri'],m_lid(k)); z=np.load(GEO+'/tab.npz'); part('tab',z['co']+[0,PR['panelY']+.62,0],z['tri'],m_metal(name+'tab',(.90,.895,.88),.18))
    return g

def can_door(k=1,name='can',seg=300,sun_side=1):
    g=link(D.objects.new(name,None)); wall=np.array(PR['outer']); skin=m_can(k); al=m_metal(name+'al'); inn=m_metal(name+'in',(.66,.60,.47),.30,.6); cut=m_metal(name+'cut',(.95,.95,.94),.10,.2); fr=link(D.objects.new(name+'front',None)); fr.parent=g
    def part(nm,co,f,mat,uv=None,par=g,grow=0.):
        if grow: r=np.hypot(co[:,0],co[:,2]); s=1+grow/np.maximum(r,1); co=np.stack([co[:,0]*s,co[:,1],co[:,2]*s],1)
        o=mesh(f'{name}_{nm}',B(co),f,mat,uv=uv); o.parent=par; return o
    def inner(p,T=.26): n=np.gradient(p,axis=0); n=nz(np.stack([n[:,1],-n[:,0]],1)); return np.stack([np.maximum(0,p[:,0]-n[:,0]*T),p[:,1]-n[:,1]*T],1)
    iw=inner(wall)
    for nm,a0,a1,par,gr in(('back',90,270,g,0.),('front',-90,90,fr,.34)):
        co,f,uv=lathe(wall,seg+1,a0,a1); uv[:,1]/=H; part(nm+'o',dent(co),f,skin,uv,par,gr); co,f,uv=lathe(iw,seg+1,a0,a1); part(nm+'i',co,f[:,::-1],inn,None,par,gr)
        for ang in(a0,a1): t=math.radians(ang); e=np.concatenate([np.stack([q[:,0]*math.sin(t),q[:,1],q[:,0]*math.cos(t)],1) for q in(wall,iw)]); n=len(wall); i=np.arange(n-1); part(nm+f'e{ang}',e,np.stack([i,i+1,i+1+n,i+n],1),cut,None,par,gr)
    for nm in('seam','ring'): co,f,uv=lathe(np.array(PR[nm]),seg*2+1); part(nm,co,f,al)
    z=np.load(GEO+'/panel_open.npz'); part('panel',z['co']+[0,PR['panelY'],0],z['tri'],m_lid(k)); z=np.load(GEO+'/tab.npz'); part('tab',z['co']+[0,PR['panelY']+.62,0],z['tri'],m_metal(name+'tab',(.90,.895,.88),.18)); return g,fr
# ── condensation: lens-shaped drops that hang on the wall, bigger ones have run and left a clean track ──
def drops_lib(name,n=8,sub=4,seed=1,sag=.0,flat=.62):
    r=np.random.default_rng(seed); obs=[]; w=water(name+'w')
    for i in range(n):
        k=22 if sub>3 else 10; nr=9 if sub>3 else 4; th=np.arange(k)/k*2*np.pi; out=1+.10*np.sin(th*2+r.uniform(0,6))*r.uniform(.2,1)+.05*np.sin(th*3+r.uniform(0,6)); hh=flat*r.uniform(.8,1.15); v=[[0,-sag*.25,hh]]; f=[]
        for j in range(1,nr+1): q=math.sin(j/nr*math.pi/2); z=hh*math.sqrt(max(0,1-q*q))**.92; rr=q*out; v+=[[rr[a]*math.cos(th[a]),rr[a]*math.sin(th[a])*(1+sag*.5)-sag*.25*(1-q)-(sag*.22 if math.sin(th[a])<0 else -sag*.25)*q*abs(math.sin(th[a])),z] for a in range(k)]
        for a in range(k): f.append([0,1+a,1+(a+1)%k,1+(a+1)%k])
        for j in range(nr-1):
            for a in range(k): p=1+j*k; f.append([p+a,p+k+a,p+k+(a+1)%k,p+(a+1)%k])
        v.append([0,0,0]); c=len(v)-1; p=1+(nr-1)*k
        for a in range(k): f.append([c,p+(a+1)%k,p+a,p+a])
        f=np.array(f); tri=np.concatenate([f[:,[0,1,2]],f[f[:,2]!=f[:,3]][:,[0,2,3]]]); o=mesh(f'{name}{i:02d}',v,tri,w); obs.append(o)
    return coll(name,obs)
def dew_on_can(g,seed=5,dens=1.,y0=9.,y1=139.,front=None,name='dew'):
    """drops as points on the wall: big first, small ones only where nothing sits yet and no track has been wiped"""
    r=np.random.default_rng(seed); w=np.array(PR['outer']); ys=np.linspace(y0,y1,600); i=np.argsort(w[:,1]); R=lambda y:np.interp(y,w[i,1],w[i,0]); C=2*np.pi*RAD; cell=2.4; gx=int(C/cell); gy=int((y1-y0)/cell)+2; G=[[[] for _ in range(gy)] for _ in range(gx)]; A=[]
    def free(x,y,s):
        a=int(x/cell); b=int((y-y0)/cell)
        for da in(-1,0,1):
            for db in(-1,0,1):
                if 0<=b+db<gy:
                    for(X,Y,S) in G[(a+da)%gx][b+db]:
                        dx=abs(X-x); dx=min(dx,C-dx)
                        if dx*dx+(Y-y)**2<((S+s)*1.02)**2: return False
        return True
    tr=[]
    def put(n,lo,hi,pw):
        u=r.random(int(n*dens)); s=(lo**(1-pw)+u*(hi**(1-pw)-lo**(1-pw)))**(1/(1-pw)); s=-np.sort(-s); xs=r.uniform(0,C,len(s)); yy=y0+(y1-y0)*r.random(len(s))
        for x,y,q in zip(xs,yy,s):
            if q<1.0 and any(min(abs(x-t[0]),C-abs(x-t[0]))<t[3]*(.80+.2*math.sin(y*.8+t[0])) and t[1]<y<t[2] for t in tr) and r.random()<.93: continue
            if free(x,y,q): A.append((x,y,q)); G[int(x/cell)%gx][int((y-y0)/cell)].append((x,y,q))
    for _ in range(int(16*dens)): x=r.uniform(0,C); y=r.uniform(y0+4,y1-25); l=r.uniform(14,60); s=r.uniform(1.15,1.75); tr.append((x,y,min(y+l,y1),s*.78)); A.append((x,y,s)); G[int(x/cell)%gx][int((y-y0)/cell)].append((x,y,s))
    put(420,.95,1.9,2.6); put(3800,.42,.95,2.2); put(26000,.17,.42,2.2); put(52000,.075,.17,1.6); A=np.array(A); log(name,len(A))
    th=A[:,0]/RAD; rr=R(A[:,1]); e=.5; sl=(R(A[:,1]+e)-R(A[:,1]-e))/(2*e); n=nz(np.stack([np.sin(th),-sl,np.cos(th)],1)); p=np.stack([rr*np.sin(th),A[:,1],rr*np.cos(th)],1)-n*.015
    if front is not None: keep=front(p); p,n,A=p[keep],n[keep],A[keep]
    up=nz(np.array([0,1,0])-n*n[:,1:2]); X=np.cross(up,n); M=np.stack([B(X),B(up),B(n)],2); q=quat_m(M); s=A[:,2]*np.where(A[:,1]>y1-16,.55+.45*sm(y1,y1-16,A[:,1]),1); big=s>.62; o=[]
    for nm,mk,sub,sg in((name+'B',big,4,.42),(name+'S',~big,2,.10)):
        c=drops_lib(nm,8,sub,seed,sg,.60 if sub>3 else .66); x=scatter(nm+'p',c,B(p[mk]),s[mk],q[mk]*[1,1,1,1],seed=seed); x.parent=g; o.append(x)
    return o

# ── chicory ──
def m_leaf():
    m=Mat('leaf'); u=m.uv(); c=m.attr('c').outputs['Vector']; a=m.n('TexImage',{'Vector':u},image=image(GEO+'/leaf_a.png','sRGB')).outputs[0]; t=m.n('VectorMath',{0:c,1:m.mul(a,2.25)},operation='MULTIPLY').outputs[0]; nm=m.n('TexImage',{'Vector':u},image=image(GEO+'/leaf_n.png')).outputs[0]
    h=m.n('SeparateColor',{0:nm}); p=m.obj(); mott=m.noise(p,.12,5,.6).outputs[0]; t=m.mix(m.math('MULTIPLY',m.ramp(mott,.45,.8),.35),t,(.30,.30,.045,1)); vein=m.math('SUBTRACT',1.,m.ramp(h.outputs[2],.35,.75)); cells=m.n('TexVoronoi',{'Vector':p,'Scale':1.6}).outputs[0]; hb=m.math('ADD',m.math('MULTIPLY',m.noise(p,1.1,4,.55).outputs[0],.6),m.math('MULTIPLY',cells,.25))
    nn=m.bump(hb,.10,.8,m.n('NormalMap',{'Color':nm,'Strength':1.0}).outputs[0]); b=m.bsdf(Base_Color=t,Roughness=m.mixf(cells,.34,.50),Normal=nn,Specular_IOR_Level=.5,Coat_Weight=.12,Coat_Roughness=.28)
    vein=m.math('MAXIMUM',vein,m.ramp(m.math('ABSOLUTE',m.math('SUBTRACT',m.n('SeparateXYZ',{0:u}).outputs[0],.5)),.034,.012)); glow=m.n('VectorMath',{0:t,1:(3.15,3.05,.56)},operation='MULTIPLY').outputs[0]; glow=m.mix(m.math('MULTIPLY',vein,.62),glow,m.n('VectorMath',{0:glow,1:(.34,.33,.30)},operation='MULTIPLY').outputs[0]); tr=m.n('BsdfTranslucent',{0:glow,'Normal':nn}); return m.done(m.shmix(m.mixf(vein,.62,.36),b,tr))
def m_plain(name,tr,rough=.45,gain=(1.1,1.1,1.),petal=False):
    m=Mat(name); c=m.attr('c').outputs['Vector']; u=m.uv(); p=m.obj()
    if petal:
        c=m.mix(.34,c,(.36,.39,.72,1))
        x=m.n('SeparateXYZ',{0:u}); st=m.noise(m.scaled(u,(34,1.4,1)),1.,3,.55).outputs[0]; c=m.mix(m.math('MULTIPLY',m.ramp(st,.38,.70),.55),c,m.n('VectorMath',{0:c,1:(.55,.58,.80)},operation='MULTIPLY').outputs[0]); nn=m.bump(st,.12,.7)
    else: st=m.noise(m.scaled(u,(9,30,1)),1.,4,.6).outputs[0]; c=m.mix(m.math('MULTIPLY',st,.35),c,m.mul(c,.55)); nn=m.bump(st,.08,.6)
    b=m.bsdf(Base_Color=c,Roughness=rough,Normal=nn,Sheen_Weight=.25 if petal else .08,Sheen_Roughness=.4)
    if not tr: m.set(b.inputs['Subsurface Weight'],.25); m.set(b.inputs['Subsurface Radius'],(1.2,1.5,.5)); m.set(b.inputs['Subsurface Scale'],1.); return m.done(b)
    t=m.n('BsdfTranslucent',{0:m.n('VectorMath',{0:c,1:gain},operation='MULTIPLY').outputs[0],'Normal':nn}); return m.done(m.shmix(tr,b,t))
def plant(parent=None,dew=1.,seed=3,below=True):
    z=np.load(GEO+'/plant.npz'); v,f,mm,c,u=z['v'],z['f'],z['m'],z['c'],z['u']; ms={0:m_plain('stem',0),1:m_leaf(),2:m_plain('petal',.56,.52,(1.55,1.52,1.28),True),3:m_plain('anther',0,.5),4:m_plain('hair',.6,.5,(1.6,1.6,1.4))}; g=link(D.objects.new('plant',None)); g.parent=parent; r=np.random.default_rng(seed)
    for k in ms:
        s=f[mm[f[:,0]]==k]
        if not len(s): continue
        q=np.unique(s); rm=np.full(len(v),-1); rm[q]=np.arange(len(q)); o=mesh(f'pl{k}',B(v[q]),rm[s],ms[k],uv=np.stack([u[q][:,0],1-u[q][:,1]],1),attrs={'c':('FLOAT_VECTOR',c[q])}); o.parent=g
        if k in(1,2) and dew>0:
            a,b_,d=v[s[:,0]],v[s[:,1]],v[s[:,2]]; nn=np.cross(b_-a,d-a); ar=np.linalg.norm(nn,axis=1)/2; nn=nz(nn); nn*=np.sign(nn[:,1:2]+1e-9); w=ar*sm(.05,.6,nn[:,1]); N=int((2600 if k==1 else 900)*dew); i=r.choice(len(s),N,p=w/w.sum()); x=r.random((N,2)); e=x.sum(1)>1; x[e]=1-x[e]; p=a[i]+(b_[i]-a[i])*x[:,:1]+(d[i]-a[i])*x[:,1:]; R=.16*(1-r.random(N)*.985)**(-1/2.1); R=np.minimum(R,1.7 if k==1 else 1.1); y=p[:,1]>H-2; so=scatter(f'dewl{k}',drops_lib(f'dl{k}',6,4,seed+k,0,.78),B(p[y]-nn[i][y]*.02),R[y],quat_z(B(nn[i][y]),r=r)); so.parent=g
        if k in(1,2) and dew>0:
            # beads that gathered on the rims in the night, the heavy ones hang below
            E_=np.sort(np.concatenate([s[:,[0,1]],s[:,[1,2]],s[:,[2,0]]]),1); ue,ct=np.unique(E_,axis=0,return_counts=True); ue=ue[ct==1]; a,b_=v[ue[:,0]],v[ue[:,1]]; ln=np.linalg.norm(b_-a,axis=1); cen=np.zeros((len(v),3)); w_=np.zeros(len(v)); fc=v[s].mean(1); [np.add.at(cen,s[:,j],fc) for j in range(3)]; [np.add.at(w_,s[:,j],1.) for j in range(3)]; outw=nz((a+b_)/2-(cen[ue[:,0]]+cen[ue[:,1]])/np.maximum(w_[ue[:,0]]+w_[ue[:,1]],1)[:,None]); wt=ln*(.25+.75*np.clip(.35-outw[:,1],0,1)); N=int((230 if k==1 else 90)*dew); i=r.choice(len(ue),N,p=wt/wt.sum()); x=r.random((N,1)); p=a[i]*(1-x)+b_[i]*x; R=np.minimum((.34 if k==1 else .20)*(1-r.random(N)*.97)**(-1/1.8),1.55 if k==1 else .75); y=p[:,1]>H-2; so=scatter(f'dewr{k}',drops_lib(f'dr{k}',5,4,seed+20+k,0.,1.1),B(p[y]+outw[i][y]*R[y][:,None]*.55-np.array([0,.25,0])*R[y][:,None]),R[y],None,seed=seed+k); so.parent=g
    return g

# ── ground: crumbs of every size laid on a swell of earth ──
HUM=np.array([(.060,.037,.022),(.044,.027,.016),(.074,.046,.027),(.034,.021,.013),(.092,.057,.033)]); CLAY=np.array([(.085,.049,.026),(.068,.038,.020),(.105,.063,.034)]); STONE=np.array([(.17,.145,.115),(.12,.10,.078),(.23,.205,.17),(.10,.072,.05),(.27,.25,.22)])
def m_soil(name='soil',wet=.55,kind=True):
    m=Mat(name); c=m.attr('c',kind).outputs['Vector']; p=m.pos(); n=m.noise(p,1.4,7,.68).outputs[0]; n2=m.noise(p,7.,4,.6).outputs[0]; c=m.mul(c,m.mixf(n,.55,1.5)); w=m.math('MULTIPLY',m.ramp(m.noise(p,.11,4,.6).outputs[0],.38,.62),wet); b=m.bsdf(Base_Color=m.mix(w,c,m.mul(c,.52)),Roughness=m.mixf(w,.92,.38),Specular_IOR_Level=m.mixf(w,.22,.42),Normal=m.bump(m.math('ADD',n,m.math('MULTIPLY',n2,.35)),.16,.9)); return m.done(b)
def m_stone():
    m=Mat('stone'); c=m.attr('c',True).outputs['Vector']; p=m.pos(); n=m.noise(p,.9,8,.62).outputs[0]; s=m.n('TexVoronoi',{'Vector':p,'Scale':3.2}).outputs[0]; c=m.mul(c,m.mixf(n,.55,1.45)); c=m.mix(m.math('MULTIPLY',m.ramp(s,.18,.05),.5),c,(.05,.045,.04,1)); b=m.bsdf(Base_Color=c,Roughness=m.mixf(n,.35,.75),Normal=m.bump(n,.12,.7)); return m.done(b)
def clods(name,n,sub,seed,kind='clod'):
    o=[]; mat=None
    for i in range(n):
        v,f=ico(sub); r=np.random.default_rng(seed+i); s=r.uniform(.70,1.18,3)
        if kind=='clod': rad=1+.42*fbm(v,1.3,4,.6,2.1,seed+i*3)+.26*fbm(v,5.5,4,.62,2.1,seed+i*3+1)+.13*fbm(v,15,3,.6,2.1,seed+i*3+2)-.12*np.clip(fbm(v,8,3,.55,2,seed+i+90,ridged=True),0,1)
        elif kind=='stone': rad=1+.24*fbm(v,.9,2,.5,2,seed+i)+.05*fbm(v,3.4,4,.5,2,seed+i+7)
        elif kind=='flake': rad=1+.30*fbm(v,1.6,3,.5,2,seed+i); s=s*[1,.55,.13]
        o.append(mesh(f'{name}{i:02d}',v*rad[:,None]*s,f))
    return coll(name,o)
def dress(c,m):
    for o in c.objects: o.data.materials.clear(); o.data.materials.append(m)
    return c
class Ground:
    def __init__(s,half=420.,n=900,seed=2,height=None,amp=1.):
        s.h=half; s.n=n; s.r=np.random.default_rng(seed); a=np.linspace(-half,half,n); X,Z=np.meshgrid(a,a,indexing='ij'); s.X,s.Z=X,Z; q=np.stack([X.ravel(),0*X.ravel(),Z.ravel()],1); H_=amp*(9*fbm(q,.0085,3,.5,2.1,seed)+4.2*fbm(q,.028,4,.55,2.1,seed+1)+1.7*fbm(q,.11,4,.55,2.1,seed+2)+.5*fbm(q,.45,3,.55,2.1,seed+3)); s.H=H_.reshape(n,n); s.cs=a[1]-a[0]
        if height is not None: s.H=height(X,Z,s.H)
    def at(s,x,z):
        i=np.clip((np.asarray(x)+s.h)/s.cs,0,s.n-1.001); j=np.clip((np.asarray(z)+s.h)/s.cs,0,s.n-1.001); a=i.astype(int); b=j.astype(int); u=i-a; v=j-b; return (s.H[a,b]*(1-u)+s.H[a+1,b]*u)*(1-v)+(s.H[a,b+1]*(1-u)+s.H[a+1,b+1]*u)*v
    def base(s,mat):
        q=np.stack([s.X,s.H,s.Z],-1).reshape(-1,3); return mesh('ground',B(q),grid(s.n,s.n)[:,::-1],mat,attrs={'c':('FLOAT_VECTOR',np.tile(HUM[0],(len(q),1)))})
    def spread(s,name,c,n,lo,hi,pw,R,col,emb=(-.25,.45),cx=0.,cz=0.,keep=None,cv=.14,raise_=False,ring=.0):
        r=s.r; a=r.uniform(0,2*np.pi,n); d=R*np.sqrt(ring+(1-ring)*r.random(n))**(1.35 if ring==0 else 1); x=cx+d*np.cos(a); z=cz+d*np.sin(a); u=r.random(n); q=(lo**(1-pw)+u*(hi**(1-pw)-lo**(1-pw)))**(1/(1-pw)); k=np.ones(n,bool) if keep is None else keep(x,z,q); x,z,q=x[k],z[k],q[k]; n=len(x)
        y=s.at(x,z)+q*r.uniform(*emb,n); cc=np.clip(np.asarray(col)[r.integers(0,len(col),n)]*(1+cv*r.normal(size=(n,1)))*(1+.05*r.normal(size=(n,3))),.003,1); o=scatter(name,c,B(np.stack([x,y,z],1)),q,rquat(n,r),cc,seed=int(r.integers(1e6)))
        if raise_:
            for X,Z,Q,Y in zip(x,z,q,y):
                i0,i1=int(max(0,(X-Q+s.h)/s.cs)),int(min(s.n,(X+Q+s.h)/s.cs+2)); j0,j1=int(max(0,(Z-Q+s.h)/s.cs)),int(min(s.n,(Z+Q+s.h)/s.cs+2)); d2=(s.X[i0:i1,j0:j1]-X)**2+(s.Z[i0:i1,j0:j1]-Z)**2; s.H[i0:i1,j0:j1]=np.maximum(s.H[i0:i1,j0:j1],np.where(d2<Q*Q,Y+.8*np.sqrt(np.maximum(0,Q*Q-d2)),-1e9))
        return o

# ── moss: a shoot is a stem with a spiral of small keeled leaves ──
def m_moss():
    m=Mat('moss'); k=m.attr('k').outputs[0]; c=m.attr('c',True).outputs['Vector']; col=m.mix(k,(.030,.026,.008,1),(.150,.185,.028,1)); col=m.n('VectorMath',{0:col,1:c},operation='MULTIPLY').outputs[0]; b=m.bsdf(Base_Color=col,Roughness=.36); t=m.n('BsdfTranslucent',{0:m.n('VectorMath',{0:col,1:(1.9,2.0,.6)},operation='MULTIPLY').outputs[0]}); return m.done(m.shmix(.46,b,t))
def moss_lib(name='moss',n=7,seed=11,leaves=46):
    mt=m_moss(); obs=[]
    for i in range(n):
        r=np.random.default_rng(seed+i); L=r.uniform(.8,1.2); st=curve([(0,-.25,0),(r.normal()*.05,.35*L,r.normal()*.05),(r.normal()*.16,.75*L,r.normal()*.16),(r.normal()*.24,1.0*L,r.normal()*.24)],20); b=Bag(); v,f=tube(st,np.linspace(.030,.016,20),5); b.add(v,f,k=np.full(len(v),.25)); nl=int(leaves*r.uniform(.8,1.2))
        for j in range(nl):
            t=(j+.5)/nl; p=np.array([np.interp(t,np.linspace(0,1,20),st[:,a]) for a in range(3)]); a=j*2.39996+r.normal()*.25; d=np.array([math.cos(a),0,math.sin(a)]); up=.35+1.15*t+r.normal()*.15; l=(.20+.17*math.sin(min(1,t*1.15)*math.pi*.9))*r.uniform(.8,1.2); q=np.linspace(0,1,5); bend=np.stack([d[0]*q*l*math.cos(up)*(1-.25*q),q*l*math.sin(up)-(.10*q*q*l),d[2]*q*l*math.cos(up)*(1-.25*q)],1); w=l*.17*np.array([.55,1.,.92,.55,.03]); sd=np.cross(d,[0,1,0]); V=np.concatenate([p+bend+sd*w[:,None]*-1+[0,.0,0],p+bend-np.array([0,1,0])*(w*.55)[:,None],p+bend+sd*w[:,None]]); i5=np.arange(4); F=np.concatenate([np.stack([i5,i5+1,i5+6,i5+5],1),np.stack([i5+5,i5+6,i5+11,i5+10],1)]); b.add(V,F,k=np.tile(.35+.65*q,3)*(.55+.45*t))
        obs.append(b.obj(f'{name}{i:02d}',mt))
    return coll(name,obs)
def spore_lib(name='spore',n=6,seed=71):
    """fruiting moss: a wire of a stalk and a small leaning capsule"""
    m=Mat('spore'); k=m.attr('k').outputs[0]; c=m.attr('c',True).outputs['Vector']; col=m.mix(k,(.20,.050,.018,1),(.22,.150,.035,1)); col=m.n('VectorMath',{0:col,1:c},operation='MULTIPLY').outputs[0]; b=m.bsdf(Base_Color=col,Roughness=.3); t=m.n('BsdfTranslucent',{0:m.mul(col,2.2)}); mt=m.done(m.shmix(.4,b,t)); o=[]
    for i in range(n):
        r=np.random.default_rng(seed+i); a=r.uniform(0,6.28); d=np.array([math.cos(a),0,math.sin(a)]); q=np.linspace(0,1,18)[:,None]; P=np.array([[0,1,0]])*q+d*(.10*q**2+.05*np.sin(q*3+i)); P=np.concatenate([P,P[-1]+d*np.array([[.02],[.045],[.07]])+np.array([[0,.018,0],[0,.018,0],[0,.0,0]])]); b=Bag(); v,f=tube(P,np.full(len(P),.0085),6); b.add(v,f,k=np.zeros(len(v))); e=P[-1]; ax=nz((d*.8+np.array([0,-.55,0]))[None])[0]; q=np.linspace(0,1,12); prof=.034*np.sin(np.minimum(1,q*1.12)*math.pi)**.7+.006; v,f=tube(e+ax*(q[:,None]*.17),prof,10); b.add(v,f,k=.35+.65*np.repeat(q,10)); o.append(b.obj(f'{name}{i:02d}',mt))
    return coll(name,o)
def qrot(q,v): w=q[:,:1]; u=q[:,1:]; t=2*np.cross(u,v); return v+w*t+np.cross(u,t)
# ── grass ──
def m_grass(dry=.25):
    m=Mat('grass'); k=m.attr('k').outputs[0]; c=m.attr('c',True).outputs['Vector']; col=m.mix(k,(.075,.115,.020,1),(.175,.245,.045,1)); col=m.n('VectorMath',{0:col,1:c},operation='MULTIPLY').outputs[0]; u=m.attr('w').outputs[0]; st=m.math('SINE',m.math('MULTIPLY',u,34.)); nn=m.bump(st,.05,.5); b=m.bsdf(Base_Color=col,Roughness=.36,Normal=nn); t=m.n('BsdfTranslucent',{0:m.n('VectorMath',{0:col,1:(1.7,1.9,.5)},operation='MULTIPLY').outputs[0],'Normal':nn}); return m.done(m.shmix(.45,b,t))
LINES={}
def grass_lib(name='grass',n=12,seed=21,seg=14,w=.018,droop=(.05,.75)):
    mt=m_grass(); obs=[]; LINES[name]=[]
    for i in range(n):
        r=np.random.default_rng(seed+i); a=r.uniform(0,6.28); dr=r.uniform(*droop); d=np.array([math.cos(a),0,math.sin(a)]); q=np.linspace(0,1,seg); P=np.stack([d[0]*dr*q**2.1,q*(1-.32*dr*q**1.6),d[2]*dr*q**2.1],1)+np.stack([.015*np.sin(q*5+i),0*q,.015*np.cos(q*4+i)],1); T=nz(np.gradient(P,axis=0)); sd=nz(np.cross(T,d+[.01,.02,.01])); tw=r.uniform(-.9,.9)*q; nn=np.cross(sd,T); sd=sd*np.cos(tw)[:,None]+nn*np.sin(tw)[:,None]; nn=np.cross(sd,T); W=w*r.uniform(.7,1.3)*np.minimum(1,(1-q)*2.6+.02)**.8*(.55+.45*np.minimum(1,q*5)); V=np.concatenate([P-sd*W[:,None]+nn*(W*.35)[:,None],P,P+sd*W[:,None]+nn*(W*.35)[:,None]]); s=np.arange(seg-1); F=np.concatenate([np.stack([s,s+1,s+1+seg,s+seg],1),np.stack([s+seg,s+1+seg,s+1+2*seg,s+2*seg],1)]); b=Bag(); b.add(V,F,k=np.tile(q,3),w=np.repeat([-1.,0.,1.],seg)); obs.append(b.obj(f'{name}{i:02d}',mt)); LINES.setdefault(name,[]).append((P,W))
    return coll(name,obs)
def tint(n,r,base=(1,1,1),v=.22,dry=.18):
    c=np.array(base)*(1+v*r.normal(size=(n,1)))*(1+.07*r.normal(size=(n,3))); d=r.random(n)<dry; c[d]*=[1.9,1.25,1.1]; return np.clip(c,.15,3)
