"""Finishes as they behave in front of a macro lens."""
from fb import *
STEEL=(.76,.775,.80); NAVY=(.0,.0061,.0331); BRAND=(.0168,.181,.965)
def smudge(t,p,scale=2.2,lo=0.,hi=1.):
    """slow variation of polish: wiped oil, breath, handling"""
    a=t.noise(p,scale,5,.62,.6); return t.rng(a,.36,.66,lo,hi,True)
def hair(t,p,seed,scale,stretch,rot,cut=.62):
    """sparse straight hairlines in one direction"""
    x,y,z=t.xyz(p); c,s=math.cos(rot),math.sin(rot); u=t.m('ADD',t.m('MULTIPLY',x,c),t.m('MULTIPLY',y,s)); v=t.m('SUBTRACT',t.m('MULTIPLY',y,c),t.m('MULTIPLY',x,s))
    n=t.noise(t.comb(t.m('MULTIPLY',u,scale/stretch),t.m('MULTIPLY',v,scale),seed),1.,1.,.5); return t.rng(n,cut,cut+.14,0,1,True)
def scratches(t,p,scale=170.,k=5,seed=3.):
    r=np.random.default_rng(int(seed*10)); s=None
    for i in range(k):
        q=hair(t,p,seed+i*7.31,scale*r.uniform(.6,1.5),r.uniform(40,130),r.uniform(0,math.pi),r.uniform(.66,.74)); s=q if s is None else t.m('MAXIMUM',s,q)
    return s
def polar(t,p):
    x,y,z=t.xyz(p); r=t.m('SQRT',t.m('ADD',t.m('ADD',t.m('MULTIPLY',x,x),t.m('MULTIPLY',y,y)),1e-9)); return t.m('DIVIDE',x,r),t.m('DIVIDE',y,r),r,z
def sunray(name,base=STEEL,rough=.17,aniso=.82,depth=1.,cut=6.5e-5):
    """dial finish: lines brushed outwards from the centre"""
    m=principled(name,Base_Color=base,Metallic=1.,Roughness=rough,Anisotropic=aniso); t=NT(m); p=t.pos(); cx,cy,r,z=polar(t,p)
    def rays(K,L,seed,detail=2.): return t.noise(t.comb(t.m('MULTIPLY',cx,K),t.m('MULTIPLY',cy,K),t.m('ADD',t.m('MULTIPLY',r,L),seed)),1.,detail,.6)
    a=rays(420.,2.6,1.,2.); b=rays(150.,1.3,7.,3.); c=rays(1100.,5.,3.,1.)
    h=t.m('ADD',t.m('ADD',t.m('MULTIPLY',a,1.),t.m('MULTIPLY',b,1.5)),t.m('MULTIPLY',c,.45))
    deep=t.rng(rays(260.,1.1,21.,1.),.70,.80,0,1,True); h=t.m('SUBTRACT',h,t.m('MULTIPLY',deep,1.2))       # a few lines the wheel cut deeper
    n=t.bump(h,cut*depth); s=scratches(t,p,150.,4,2.); n=t.bump(t.m('MULTIPLY',s,-1.),2.6e-5,1.,n)
    t.L.new(n,t.b.inputs['Normal']); tg=t.n('Tangent',direction_type='RADIAL',axis='Z'); t.L.new(tg.outputs[0],t.b.inputs['Tangent'])
    sm=smudge(t,p,1.7); g=t.rng(t.noise(p,900.,2,.6),.3,.7,-.02,.02); t.L.new(t.m('ADD',t.m('ADD',t.rng(b,.3,.7,rough*.82,rough*1.2),t.m('MULTIPLY',sm,.055)),g),t.b.inputs['Roughness']); return m
def polished(name,base=STEEL,rough=.05,wear=1.,grain=0.):
    m=principled(name,Base_Color=base,Metallic=1.,Roughness=rough); t=NT(m); p=t.pos(); sm=smudge(t,p,3.1); s=scratches(t,p,190.,5,5.)
    lum=t.noise(p,34.,3,.5); n=t.bump(lum,9e-5*wear)                                    # hand polish never leaves a perfect mirror
    n=t.bump(t.m('MULTIPLY',s,-1.),2.4e-5*wear,1.,n); t.L.new(n,t.b.inputs['Normal'])
    t.L.new(t.m('ADD',t.m('ADD',rough,t.m('MULTIPLY',sm,.07*wear)),t.m('MULTIPLY',s,.10*wear)),t.b.inputs['Roughness']); return m
def blued(name,rough=.09,film=(29.5,35.),wear=1.):
    """heat blued steel: oxide film over iron, colour drifts with the heat"""
    m=principled(name,Base_Color=(.50,.49,.485),Metallic=1.,Roughness=rough,Thin_Film_IOR=2.8); t=NT(m); p=t.pos()
    d=t.rng(t.noise(p,2.3,3,.55,.4),.32,.68,film[0],film[1]); t.L.new(d,t.b.inputs['Thin Film Thickness'])
    sm=smudge(t,p,3.7); s=scratches(t,p,180.,5,9.); lum=t.noise(p,30.,3,.5); n=t.bump(lum,7e-5*wear); n=t.bump(t.m('MULTIPLY',s,-1.),2.2e-5*wear,1.,n); t.L.new(n,t.b.inputs['Normal'])
    t.L.new(t.m('ADD',t.m('ADD',rough,t.m('MULTIPLY',sm,.06*wear)),t.m('MULTIPLY',s,.10*wear)),t.b.inputs['Roughness']); return m
def point(t): return t.n('NewGeometry').outputs['Pointiness']
def dot(t,p,v): x=t.n('VectorMath',operation='DOT_PRODUCT'); t.L.new(p,x.inputs[0]); x.inputs[1].default_value=tuple(v); return x.outputs['Value']
def nicks(t,p,scale=300.,k=5,seed=3.,cut=(.67,.74)):
    """hair scratches that lie right on a surface of any direction"""
    r=np.random.default_rng(int(seed*10)); s=None
    for i in range(k):
        v=r.normal(size=3); v/=np.linalg.norm(v); u=np.cross(v,r.normal(size=3)); u/=np.linalg.norm(u); q=scale*r.uniform(.6,1.5); c=r.uniform(*cut)
        n=t.noise(t.comb(t.m('MULTIPLY',dot(t,p,u),q/r.uniform(40,130)),t.m('MULTIPLY',dot(t,p,v),q),seed+i*7.31),1.,1.,.5); n=t.rng(n,c,c+.12,0,1,True); s=n if s is None else t.m('MAXIMUM',s,n)
    return s
def around(t,p): cx,cy,r,z=polar(t,p); return t.comb(t.m('ARCTAN2',cy,cx),z,0.),cx,cy,r,z
def aged(name,rough=.12,film=(29.5,34.5),run=None,wear=1.,lines=1.,flat=.512):
    """heat blued steel after some years in a pocket: on every ridge the oxide is thinner, violet at first, straw after it, gone in places; tool marks go across the edge (run=0), round it (run=1) or were polished out (None)"""
    m=principled(name,Base_Color=(.50,.49,.485),Metallic=1.,Roughness=rough,Thin_Film_IOR=2.8); t=NT(m); p=t.pos(); k=point(t)
    big=t.noise(p,2.3,3,.55,.4); mid=t.noise(p,52.,5,.70); fine=t.noise(p,330.,3,.62); grit=t.noise(p,1500.,2,.6)
    q=t.m('ADD',k,t.m('ADD',t.m('MULTIPLY',t.m('SUBTRACT',mid,.5),.050),t.m('MULTIPLY',t.m('SUBTRACT',fine,.5),.030))); thin=t.rng(q,flat+.008,flat+.045,0,1,True); bare=t.m('MULTIPLY',t.rng(q,flat+.036,flat+.056,0,1,True),wear); dirt=t.m('MULTIPLY',t.rng(q,.470,.425,0,1,True),t.rng(mid,.3,.6,.4,1.))
    d=t.m('ADD',t.rng(big,.32,.68,film[0],film[1]),t.m('ADD',t.m('MULTIPLY',t.m('SUBTRACT',mid,.5),2.4),t.m('MULTIPLY',thin,-5.5*wear))); d=t.m('MULTIPLY',d,t.m('SUBTRACT',1.,bare)); t.L.new(d,t.b.inputs['Thin Film Thickness']); t.L.new(t.mix(dirt,t.mix(bare,(.50,.49,.485),(.72,.73,.75)),(.10,.10,.11)),t.b.inputs['Base Color'])
    s=nicks(t,p,300.,4,9.); n=t.bump(t.noise(p,26.,3,.5),1.5e-4*wear); r_=t.m('ADD',rough,t.m('MULTIPLY',t.m('SUBTRACT',fine,.5),.12))
    if run is not None:
        e,cx,cy,r,z=around(t,p); u=(lambda K,L:t.comb(t.m('MULTIPLY',cx,L),t.m('MULTIPLY',cy,L),t.m('MULTIPLY',t.m('ADD',z,t.m('MULTIPLY',r,1.7)),K))) if run else (lambda K,L:t.comb(t.m('MULTIPLY',cx,K),t.m('MULTIPLY',cy,K),t.m('MULTIPLY',z,L)))
        a=t.noise(u(760.,3.) if run else u(620.,15.),1.,3,.65); b=t.noise(u(190.,5.) if run else u(170.,8.),1.,2,.6); n=t.bump(t.m('ADD',a,t.m('MULTIPLY',b,1.4)),7e-5*lines,1.,n); r_=t.m('ADD',r_,t.m('MULTIPLY',t.m('SUBTRACT',a,.5),.24*lines))
    n=t.bump(grit,1.3e-5,1.,n); n=t.bump(t.m('MULTIPLY',s,-1.),3.2e-5*wear,1.,n); t.L.new(n,t.b.inputs['Normal'])
    t.L.new(t.m('ADD',t.m('ADD',r_,t.m('MULTIPLY',smudge(t,p,3.7),.07)),t.m('ADD',t.m('MULTIPLY',s,.12),t.m('ADD',t.m('MULTIPLY',bare,.10),t.m('MULTIPLY',dirt,.35)))),t.b.inputs['Roughness']); return m
def dirtmap():
    """how far the nearest letter, stud or wall is on the unrolled edge, see mkdirt.py"""
    im=bpy.data.images.get('dirt')
    if im: return im
    for q in (HERE,os.environ.get('SPIKO_GEO',''),'/home/claude/film/geo'):
        f=os.path.join(q,'dirt.npz')
        if os.path.exists(f): break
    d=np.load(f)['d'].astype(np.float32)/255; h,w=d.shape; im=bpy.data.images.new('dirt',w,h,alpha=False); im.colorspace_settings.name='Non-Color'; a=np.ones((h,w,4),np.float32); a[...,:3]=d[...,None]; im.pixels.foreach_set(a.ravel()); im.pack(); return im
def band(name,base=STEEL,rough=.20):
    """the turned track with the words on it: lines of three sizes, single strokes that shine more or less, hair scratches, a little old dirt in the corners"""
    m=principled(name,Base_Color=base,Metallic=1.,Roughness=rough,Anisotropic=.72); t=NT(m); p=t.pos(); ep,cx,cy,r,z=around(t,p)
    def ln(K,L,seed,d=2.): return t.noise(t.comb(t.m('MULTIPLY',cx,L),t.m('MULTIPLY',cy,L),t.m('ADD',t.m('MULTIPLY',z,K),seed)),1.,d,.6)
    a=ln(700.,5.,0.,3.); b=ln(210.,9.,5.); e=t.rng(ln(380.,3.4,13.,1.),.66,.78,0,1,True); fine=t.noise(p,620.,3,.6); s=None; g=np.random.default_rng(4)
    for i in range(6): # most of them run with the lines, two cross the track
        q=hair(t,ep,i*5.17,g.uniform(260,520),g.uniform(50,130),g.normal(0,.16) if i<4 else g.uniform(.5,2.6),g.uniform(.66,.73)); s=q if s is None else t.m('MAXIMUM',s,q)
    h=t.m('SUBTRACT',t.m('ADD',a,t.m('MULTIPLY',b,1.7)),t.m('MULTIPLY',e,1.6)); n=t.bump(t.noise(p,24.,3,.5),1.5e-4); n=t.bump(h,1.0e-4,1.,n); n=t.bump(t.m('MULTIPLY',s,-1.),4.2e-5,1.,n); t.L.new(n,t.b.inputs['Normal']); tg=t.n('Tangent',direction_type='RADIAL',axis='Z'); t.L.new(tg.outputs[0],t.b.inputs['Tangent']); t.b.inputs['Anisotropic Rotation'].default_value=.25
    x=t.n('TexImage',interpolation='Linear',extension='REPEAT'); x.image=dirtmap(); th,_,_=t.xyz(ep); t.L.new(t.comb(t.m('DIVIDE',th,math.pi/2),t.m('DIVIDE',t.m('ADD',z,.04),.08),0.),x.inputs[0]); dirt=t.m('MULTIPLY',t.rng(x.outputs[0],.10,.85,0,1,True),t.rng(t.noise(p,120.,4,.65),.32,.62,.12,1.,True))
    k=t.m('ADD',t.m('ADD',t.m('MULTIPLY',a,.50),t.m('MULTIPLY',b,.35)),t.m('MULTIPLY',fine,.15)); f=t.m('MULTIPLY',t.m('SUBTRACT',t.rng(k,.36,.64,.62,1.14),t.m('MULTIPLY',e,.20)),t.m('SUBTRACT',1.,t.m('MULTIPLY',dirt,.60))); t.L.new(t.comb(*[t.m('MULTIPLY',f,q) for q in base]),t.b.inputs['Base Color'])
    t.L.new(t.m('ADD',t.m('ADD',t.rng(k,.36,.64,rough+.09,rough-.06),t.m('MULTIPLY',smudge(t,p,3.),.08)),t.m('ADD',t.m('MULTIPLY',s,.14),t.m('MULTIPLY',dirt,.22))),t.b.inputs['Roughness']); return m
def paper(name,base=(.86,.865,.875),tooth=1.):
    """heavy white cotton paper"""
    m=principled(name,Base_Color=base,Metallic=0.,Roughness=.72,Specular_IOR_Level=.35); t=NT(m); p=t.pos()
    a=t.noise(p,38.,4,.62,.8); b=t.noise(p,150.,4,.65,1.6); c=t.noise(p,520.,2,.6,.6)
    n=t.bump(t.m('ADD',t.m('ADD',t.m('MULTIPLY',a,1.),t.m('MULTIPLY',b,.42)),t.m('MULTIPLY',c,.10)),.0105*tooth); t.L.new(n,t.b.inputs['Normal']); return m
def flat(name,base,rough=.8,spec=.3): return principled(name,Base_Color=base,Metallic=0.,Roughness=rough,Specular_IOR_Level=spec)

def satin(name,base=STEEL,rough=.24,axis='Z',dens=900.):
    """fine lines running round the axis (turned band) """
    m=principled(name,Base_Color=base,Metallic=1.,Roughness=rough,Anisotropic=.7); t=NT(m); p=t.pos(); cx,cy,r,z=polar(t,p)
    a=t.noise(t.comb(t.m('MULTIPLY',cx,1.6),t.m('MULTIPLY',cy,1.6),t.m('MULTIPLY',z,dens)),1.,2,.6); b=t.noise(t.comb(t.m('MULTIPLY',cx,5.),t.m('MULTIPLY',cy,5.),t.m('MULTIPLY',z,dens*.3)),1.,2,.6)
    n=t.bump(t.m('ADD',a,b),5e-5); t.L.new(n,t.b.inputs['Normal']); tg=t.n('Tangent',direction_type='RADIAL',axis='Z'); t.L.new(tg.outputs[0],t.b.inputs['Tangent']); t.b.inputs['Anisotropic Rotation'].default_value=.25
    t.L.new(t.m('ADD',rough,t.m('MULTIPLY',smudge(t,p,3.),.07)),t.b.inputs['Roughness']); return m
def lacquer(name,base=(.84,.85,.865),rough=.17):
    """white satin acrylic: soft reflection at grazing angles, handled surface"""
    m=principled(name,Base_Color=base,Metallic=0.,Roughness=rough,IOR=1.49); t=NT(m); p=t.pos(); sm=t.rng(t.noise(p,.9,5,.62,.5),.35,.65,0,1,True); s=None
    r=np.random.default_rng(8)
    for i in range(5):
        q=hair(t,p,i*3.7,r.uniform(28,60),r.uniform(60,160),r.uniform(0,math.pi),r.uniform(.70,.76)); s=q if s is None else t.m('MAXIMUM',s,q)
    lum=t.noise(p,3.,3,.5); fine=t.noise(p,420.,3,.6); n=t.bump(lum,.0016); n=t.bump(fine,6e-5,1.,n); n=t.bump(t.m('MULTIPLY',s,-1.),1.1e-4,1.,n); t.L.new(n,t.b.inputs['Normal'])
    t.L.new(t.m('ADD',t.m('ADD',rough,t.m('MULTIPLY',sm,.10)),t.m('MULTIPLY',s,.12)),t.b.inputs['Roughness']); return m
def dustmat(name='dust',base=(.62,.63,.66)): return principled(name,Base_Color=base,Metallic=0.,Roughness=.9,Subsurface_Weight=0.)
# ---------------------------------------------------------------- movement finishes
def worlddir(t,x,y,z=0.):
    v=t.n('VectorTransform',vector_type='VECTOR',convert_from='OBJECT',convert_to='WORLD'); t.L.new(t.comb(x,y,z),v.inputs[0]); return v.outputs[0]
def _wear(t,p,rough,sm=.05,sc=0.):
    r=t.m('ADD',rough,t.m('MULTIPLY',smudge(t,p,4.),sm)); 
    if sc: r=t.m('ADD',r,t.m('MULTIPLY',scratches(t,p,240.,3,4.),sc))
    t.L.new(r,t.b.inputs['Roughness'])
def geneva(name,pitch=16.5,ang=-.62,base=(.70,.715,.74),rough=.19):
    m=principled(name,Base_Color=base,Metallic=1.,Roughness=rough,Anisotropic=.80); t=NT(m); p=t.pos(); x,y,z=t.xyz(p); c,s=math.cos(ang),math.sin(ang)
    u=t.m('ADD',t.m('MULTIPLY',x,c),t.m('MULTIPLY',y,s)); v=t.m('SUBTRACT',t.m('MULTIPLY',y,c),t.m('MULTIPLY',x,s)); q=t.m('MULTIPLY',u,pitch); f=t.m('SUBTRACT',t.m('FRACT',q),.5); ix=t.m('FLOOR',q)
    ra=.60; ca=t.m('SQRT',t.m('SUBTRACT',ra*ra,t.m('MULTIPLY',f,f))); w=t.m('ADD',v,t.m('DIVIDE',ca,pitch)); k=t.m('DIVIDE',f,ca)   # arcs left by the travelling wheel
    tx=t.m('SUBTRACT',c,t.m('MULTIPLY',k,s)); ty=t.m('ADD',s,t.m('MULTIPLY',k,c)); t.L.new(worlddir(t,tx,ty),t.b.inputs['Tangent']); t.b.inputs['Anisotropic Rotation'].default_value=.25
    a=t.noise(t.comb(t.m('MULTIPLY',w,520.),t.m('MULTIPLY',ix,7.31),t.m('MULTIPLY',f,1.4)),1.,3,.65); b=t.noise(t.comb(t.m('MULTIPLY',w,130.),t.m('MULTIPLY',ix,3.17),4.),1.,2,.6)
    h=t.m('ADD',t.m('MULTIPLY',t.m('ADD',a,b),5.5e-5),t.m('MULTIPLY',t.m('MULTIPLY',f,f),-.034/pitch)); t.L.new(t.bump(h,1.),t.b.inputs['Normal']); _wear(t,p,rough,.05); return m
def perlage(name,s=1/27.,base=(.60,.615,.64),rough=.22):
    m=principled(name,Base_Color=base,Metallic=1.,Roughness=rough,Anisotropic=.78); t=NT(m); p=t.pos(); N=192; R=.80
    im=bpy.data.images.get('perl') or bpy.data.images.new('perl',N,N,float_buffer=True,alpha=False); y,x=np.mgrid[0:N,0:N]; x=(x+.5)/N; y=(y+.5)/N; out=np.zeros((N,N,4),np.float32); out[...,3]=1; got=np.zeros((N,N),bool)
    for dj in (1,0,-1):
        for di in (1,0,-1):
            dx,dy=x-(di+.5),y-(dj+.5); hit=(dx*dx+dy*dy<R*R)&~got; out[hit,0]=dx[hit]/2+.5; out[hit,1]=dy[hit]/2+.5; out[hit,2]=((di+1)*3+dj+1)/9.; got|=hit
    im.colorspace_settings.name='Non-Color'; im.pixels.foreach_set(out.ravel()); im.pack()
    X,Y,Z=t.xyz(p); q=t.n('TexImage',interpolation='Closest',extension='REPEAT'); q.image=im; uv=t.comb(t.m('DIVIDE',X,s),t.m('DIVIDE',Y,s),0.); t.L.new(uv,q.inputs[0]); r,g,b=t.xyz(q.outputs[0]); dx=t.m('MULTIPLY',t.m('SUBTRACT',r,.5),2.); dy=t.m('MULTIPLY',t.m('SUBTRACT',g,.5),2.); d=t.m('SQRT',t.m('ADD',t.m('ADD',t.m('MULTIPLY',dx,dx),t.m('MULTIPLY',dy,dy)),1e-6))
    ci=t.m('SUBTRACT',t.m('DIVIDE',X,s),dx); cj=t.m('SUBTRACT',t.m('DIVIDE',Y,s),dy); a=t.noise(t.comb(t.m('MULTIPLY',d,24.),t.m('MULTIPLY',ci,3.7),t.m('MULTIPLY',cj,5.3)),1.,3,.65)
    t.L.new(t.bump(a,6e-5),t.b.inputs['Normal']); t.L.new(worlddir(t,t.m('MULTIPLY',dy,-1.),dx),t.b.inputs['Tangent']); t.b.inputs['Anisotropic Rotation'].default_value=.25; _wear(t,p,rough,.04); return m
def turned(name,base=(.70,.715,.74),rough=.17,K=620.,spiral=0.,aniso=.8,film=None,amp=1.,sm=.05,tone=0.):
    m=principled(name,Base_Color=base,Metallic=1.,Roughness=rough,Anisotropic=aniso); t=NT(m); p=t.pos(); cx,cy,r,z=polar(t,p)
    w=t.m('MULTIPLY',r,K); 
    if spiral: w=t.m('ADD',w,t.m('MULTIPLY',t.m('ARCTAN2',cy,cx),spiral))
    a=t.noise(t.comb(w,t.m('MULTIPLY',cx,.6),t.m('MULTIPLY',cy,.6)),1.,3,.65); t.L.new(t.bump(a,6e-5*amp),t.b.inputs['Normal']); tg=t.n('Tangent',direction_type='RADIAL',axis='Z'); t.L.new(tg.outputs[0],t.b.inputs['Tangent']); t.b.inputs['Anisotropic Rotation'].default_value=.25+(.075 if spiral else 0.); _wear(t,p,rough,sm)
    if tone: f=t.rng(a,.30,.70,1-tone,1+tone*.55); t.L.new(t.comb(*[t.m('MULTIPLY',f,q) for q in base]),t.b.inputs['Base Color'])
    if film: t.b.inputs['Thin Film IOR'].default_value=2.8; t.b.inputs['Thin Film Thickness'].default_value=film
    return m
def guilloche(name,N=96,M_=90.,amp=1.1,rough=.12,film=33.,base=(.50,.49,.485),cut=.16):
    """waves cut by a rose engine, then blued"""
    m=principled(name,Base_Color=base,Metallic=1.,Roughness=rough); t=NT(m); p=t.pos(); cx,cy,r,z=polar(t,p); th=t.m('ARCTAN2',cy,cx); ph=t.m('ADD',t.m('MULTIPLY',th,float(N)),t.m('MULTIPLY',t.m('SINE',t.m('MULTIPLY',r,M_)),amp))
    h=t.m('MULTIPLY',t.m('ABSOLUTE',t.m('SINE',t.m('MULTIPLY',ph,.5))),t.m('MULTIPLY',r,cut*2./N)); n=t.bump(h,1.); n=t.bump(t.noise(p,900.,2,.6),1.2e-5,1.,n); t.L.new(n,t.b.inputs['Normal']); _wear(t,p,rough,.05)
    if film: t.b.inputs['Thin Film IOR'].default_value=2.8; t.b.inputs['Thin Film Thickness'].default_value=film
    return m
def ruby(name): return principled(name,Base_Color=(.86,.012,.075),Metallic=0.,Roughness=.0,IOR=1.76,Transmission_Weight=1.)
def crystal(name,ref=.018,tint=(.45,.55,1.)):
    """sapphire with blue antireflective coating: nearly nothing but a faint cold reflection"""
    m=bpy.data.materials.new(name); m.use_nodes=True; t=NT(m); t.N.remove(t.b); g=t.n('BsdfAnisotropic') if False else t.n('BsdfGlossy'); g.inputs[0].default_value=(*tint,1); g.inputs['Roughness'].default_value=.0; tr=t.n('BsdfTransparent'); mx=t.n('MixShader'); lw=t.n('LayerWeight'); lw.inputs[0].default_value=.5
    f=t.m('ADD',ref,t.m('MULTIPLY',t.m('POWER',lw.outputs['Facing'],5.),.75)); p=t.pos(); sm=t.m('MULTIPLY',smudge(t,p,1.9),.05); t.L.new(sm,g.inputs['Roughness']); t.L.new(f,mx.inputs[0]); t.L.new(tr.outputs[0],mx.inputs[1]); t.L.new(g.outputs[0],mx.inputs[2]); t.L.new(mx.outputs[0],t.out.inputs[0]); return m
def lacquered(name,base,rough=.25,coat=1.): return principled(name,Base_Color=base,Metallic=0.,Roughness=.4,Coat_Weight=coat,Coat_Roughness=rough)
def movement():
    G=(.70,.715,.74); g2=principled
    return dict(geneva=geneva('geneva'),geneva2=geneva('geneva2',28.,.28),perl=perlage('perl'),pol_b=polished('pol_b',(.80,.815,.84),.045,.8),pol=polished('polm',(.80,.815,.84),.04,.8),sideb=principled('sideb',Base_Color=(.62,.64,.67),Metallic=1.,Roughness=.26),turn=turned('turn'),turnp=turned('turnp',(.58,.60,.63),.22,480.),brushs=turned('brushs',G,.2,300.,aniso=.5),snail=turned('snail',G,.15,520.,34.),sunb=sunray('sunb',(.70,.715,.74),.16),
        blue=blued('bluem',.05),flinb=guilloche('flinb'),spring=blued('spring',.14,(31.,34.),.3),gold=polished('gold',(.93,.70,.40),.06,.6),dayb=turned('dayb',(.50,.49,.485),.17,900.,film=32.),print=flat('print',(.86,.88,.91),.45,.4),ink=flat('ink',(.004,.012,.07),.35,.5),redix=lacquered('redix',(.62,.004,.02),.12),dark=flat('darkm',(.01,.011,.014),.5,.3),ruby=ruby('ruby'),glass=crystal('glass'))
def enamel(name,col,N=180,M_=26.):
    """clear coloured glass fired over an engraved silver ground"""
    m=principled(name,Base_Color=col,Metallic=1.,Roughness=.16,Coat_Weight=1.,Coat_Roughness=.015,Coat_IOR=1.54); t=NT(m); p=t.pos(); cx,cy,r,z=polar(t,p); th=t.m('ARCTAN2',cy,cx); ph=t.m('ADD',t.m('MULTIPLY',th,float(N)),t.m('MULTIPLY',t.m('SINE',t.m('MULTIPLY',r,M_)),1.1))
    h=t.m('MULTIPLY',t.m('ABSOLUTE',t.m('SINE',t.m('MULTIPLY',ph,.5))),t.m('MULTIPLY',r,.20*2./N)); t.L.new(t.bump(h,1.),t.b.inputs['Normal']); t.L.new(t.bump(t.noise(p,9.,3,.5),1.1e-3),t.b.inputs['Coat Normal']); return m
def redsteel(name,rough=.07,wear=1.):
    m=polished(name,(.52,.008,.030),rough,wear); return m
def faces(): return dict(sun=sunray('sunf'),blue=blued('bluef',.055),red=redsteel('redf'),pol=polished('polf'),flag=sunray('flagf',(.80,.815,.84),.18,.8,.8),en_red=enamel('en_red',(.55,.0015,.010)),en_navy=enamel('en_navy',(.0012,.014,.20)))
def brushed(name,base=(.70,.715,.74),rough=.2,K=420.,axis='x',L=1.6,aniso=.8,film=None,metal=1.,coat=0.,sm=.06,big=1.,amp=1.,tone=0.,ridge=None,wear=1.):
    """long straight lines; the grain runs along `axis`; amp cuts it deeper, tone lets single strokes shine more or less"""
    m=principled(name,Base_Color=base,Metallic=metal,Roughness=rough,Anisotropic=aniso,Coat_Weight=coat,Coat_Roughness=.06); t=NT(m); p=t.pos(); x,y,z=t.xyz(p); u,v=(x,y) if axis=='x' else (y,x)
    a=t.noise(t.comb(t.m('MULTIPLY',u,L),t.m('MULTIPLY',v,K),t.m('MULTIPLY',z,K)),1.,3,.65); b=t.noise(t.comb(t.m('MULTIPLY',u,L*.4),t.m('MULTIPLY',v,K*.22),t.m('MULTIPLY',z,K*.22)),1.,3,.6); h=t.m('ADD',a,t.m('MULTIPLY',b,1.4))
    if amp>1: deep=t.rng(t.noise(t.comb(t.m('MULTIPLY',u,L*.6),t.m('MULTIPLY',v,K*.6),t.m('ADD',t.m('MULTIPLY',z,K*.6),17.)),1.,1.,.5),.66,.80,0,1,True); h=t.m('SUBTRACT',h,t.m('MULTIPLY',deep,1.5))
    n=t.bump(h,6e-5*amp); n=t.bump(t.m('MULTIPLY',scratches(t,p,110./big**.5,3,6.),-1.),2.6e-5*big**.5,1.,n); t.L.new(n,t.b.inputs['Normal'])
    t.L.new(worlddir(t,1. if axis=='x' else 0.,0. if axis=='x' else 1.),t.b.inputs['Tangent']); t.b.inputs['Anisotropic Rotation'].default_value=.25; r=t.m('ADD',rough,t.m('MULTIPLY',smudge(t,t.scale(p,1./big),4.),sm))
    if tone:
        k=t.m('ADD',t.m('MULTIPLY',a,.6),t.m('MULTIPLY',b,.4)); f=t.rng(k,.34,.66,1-tone,1+tone*.55); c=t.comb(*[t.m('MULTIPLY',f,q) for q in base]); t.L.new(c,t.b.inputs['Base Color']); r=t.m('ADD',r,t.rng(k,.34,.66,tone*.16,-tone*.12))
    if film:
        t.b.inputs['Thin Film IOR'].default_value=2.8; t.b.inputs['Thin Film Thickness'].default_value=film
        if ridge: # the oxide is thinner on the ridges and gone where hands pass most
            mid=t.noise(p,14.,5,.70); fine=t.noise(p,90.,3,.62); q=t.m('ADD',point(t),t.m('ADD',t.m('MULTIPLY',t.m('SUBTRACT',mid,.5),.060),t.m('MULTIPLY',t.m('SUBTRACT',fine,.5),.040))); thin=t.rng(q,ridge+.010,ridge+.055,0,1,True); bare=t.m('MULTIPLY',t.rng(q,ridge+.045,ridge+.075,0,1,True),wear)
            d=t.m('ADD',t.m('ADD',film,t.m('MULTIPLY',t.m('SUBTRACT',t.noise(p,1.1,3,.55,.4),.5),2.4)),t.m('ADD',t.m('MULTIPLY',t.m('SUBTRACT',mid,.5),.9),t.m('MULTIPLY',thin,-5.5*wear))); t.L.new(t.m('MULTIPLY',d,t.m('SUBTRACT',1.,bare)),t.b.inputs['Thin Film Thickness']); r=t.m('ADD',r,t.m('MULTIPLY',bare,.10))
    t.L.new(r,t.b.inputs['Roughness']); return m
def props():
    S=(.76,.775,.80)
    return dict(bez=turned('bez',(.72,.735,.76),.17,420.),pol_b=polished('ppol_b',(.80,.815,.84),.05),sideb=principled('psideb',Base_Color=(.62,.64,.67),Metallic=1.,Roughness=.26),dark=flat('pdark',(.004,.005,.009),.6,.2),floorb=guilloche('pfloor',150,30.,.9,.13,32.),wallb=principled('pwallb',Base_Color=(.52,.54,.58),Metallic=1.,Roughness=.22),blue=blued('pblue',.06),ink=flat('pink',(.004,.012,.07),.35,.5),pol=polished('ppol',(.80,.815,.84),.05),quills=polished('pquill',(.82,.835,.86),.035,.6),
        brushx=brushed('brushx',S,.19),brushy=brushed('brushy',S,.19,axis='y'),brusha=brushed('brusha',S,.2,120.),gsun=sunray('gsun',S,.16),gturn=turned('gturn',S,.16,420.),flinb2=guilloche('flinb2',140,34.,.8,.12,32.),ruby=ruby('pruby'),pol_f=polished('pol_f',(.80,.815,.84),.045),word=blued('pword',.07,(29.,34.)),porc=blued('pporc',.06,(29.,34.5)))
def edge(t,r=.012,n=6):
    """how close a sharp edge is, whatever the mesh: the rounded normal against the true one"""
    b=t.n('Bevel'); b.samples=n; b.inputs['Radius'].default_value=r; x=t.n('VectorMath',operation='DOT_PRODUCT'); t.L.new(b.outputs[0],x.inputs[0]); t.L.new(t.n('NewGeometry').outputs['Normal'],x.inputs[1]); return t.m('SUBTRACT',1.,x.outputs['Value'])
def quill(name,axis='x',film=32.2,rough=.115,K=210.,amp=1.,bare=1.,haze=1.):
    """a blued steel quill finished by hand: ground along its length on a stone, wiped with a finger, bare on the ridges where hands pass"""
    m=principled(name,Base_Color=(.50,.49,.485),Metallic=1.,Roughness=rough,Anisotropic=.45,Thin_Film_IOR=2.8); t=NT(m); p=t.pos(); x,y,z=t.xyz(p); u,v=(x,y) if axis=='x' else (y,x)
    g=lambda L,k,o,d=2.: t.noise(t.comb(t.m('MULTIPLY',u,L),t.m('MULTIPLY',v,k),t.m('ADD',t.m('MULTIPLY',z,k),o)),1.,d,.62)
    a=g(3.2,K,0.,3.); b=g(1.4,K*.24,9.); deep=t.rng(g(1.9,K*.55,17.,1.),.68,.80,0,1,True); lum=t.noise(p,19.,3,.5); fine=t.noise(p,210.,3,.62); mid=t.noise(p,31.,5,.68)
    n=t.bump(lum,2.2e-4*haze); n=t.bump(t.m('SUBTRACT',t.m('ADD',a,t.m('MULTIPLY',b,1.5)),t.m('MULTIPLY',deep,1.6)),1.15e-4*amp,1.,n); s=nicks(t,p,120.,5,4.,(.68,.75)); n=t.bump(t.m('MULTIPLY',s,-1.),1.1e-4,1.,n); t.L.new(n,t.b.inputs['Normal'])
    e=edge(t); q=t.m('ADD',e,t.m('ADD',t.m('MULTIPLY',t.m('SUBTRACT',mid,.5),.10),t.m('MULTIPLY',t.m('SUBTRACT',fine,.5),.06))); worn=t.m('MULTIPLY',t.rng(q,.05,.10,0,1,True),bare); near=t.rng(q,.012,.06,0,1,True)
    d=t.m('ADD',t.m('ADD',film,t.m('MULTIPLY',t.m('SUBTRACT',t.noise(p,1.3,3,.55,.4),.5),1.6)),t.m('MULTIPLY',near,-1.3)); t.L.new(t.m('MULTIPLY',d,t.m('SUBTRACT',1.,worn)),t.b.inputs['Thin Film Thickness']); t.L.new(t.mix(worn,(.50,.49,.485),(.74,.75,.77)),t.b.inputs['Base Color'])
    h=t.rng(t.noise(p,3.1,6,.66,1.2),.50,.62,0,1,True); r=t.m('ADD',t.m('ADD',rough,t.m('MULTIPLY',t.m('SUBTRACT',a,.5),.20)),t.m('ADD',t.m('MULTIPLY',h,.085*haze),t.m('ADD',t.m('MULTIPLY',s,.16),t.m('MULTIPLY',worn,.10)))); t.L.new(r,t.b.inputs['Roughness'])
    t.L.new(worlddir(t,1. if axis=='x' else 0.,0. if axis=='x' else 1.),t.b.inputs['Tangent']); t.b.inputs['Anisotropic Rotation'].default_value=.25; return m
