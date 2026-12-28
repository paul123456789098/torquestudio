# the wall machine with materials for the lens
from cine import *
COLS=[(0,.86,.52),(1,.55,.03),(.20,.68,1.),(.62,.26,1.),(1,.30,.03)]; GX=((-19,2.95),(-9.6,3.35),(0,3.75),(9.6,3.35),(19,2.95)); BZ0,BZ1=-12.95,27.0; GZ=(BZ0+BZ1)/2
_src=open(AS+'/machine.py').read(); _src=_src[:_src.index("# lathe('Z') turns")]; _src=_src[_src.index("teak=M('teak')"):].replace("SPP","0").replace("RES","0")
def m_globe(col,i):
    """coloured opal glass over a hot lamp"""
    t=NT(f'f_gl{i}'); lw=t.n('LayerWeight',{'Blend':.5}).outputs['Facing']; c=t.xyz(t.obj()); z=t.ramp(c[2],-4,4,.72,1.08); w=t.noise(t.obj(),.55,3.); hot=t.M('POWER',t.M('SUBTRACT',1.,lw),1.9); k=t.M('MULTIPLY',t.M('ADD',.16,t.M('MULTIPLY',hot,1.05)),t.M('MULTIPLY',z,t.ramp(w,.2,.8,.9,1.1))); e=t.mix(t.M('MULTIPLY',hot,.75),tuple(x**1.15 for x in col),tuple(min(1,.10+x*.92) for x in col)); em=t.n('Value'); em.outputs[0].default_value=E('SP_GE',5.); em.name='EM'
    s=t.noise(t.obj(),1.4,4.,.65); t.p(Base_Color=tuple(x*.30+.03 for x in col),Roughness=.2,Coat_Weight=1.,Coat_Roughness=t.ramp(s,.4,.75,.03,.16),Normal=t.bump(t.noise(t.obj(),.4,2.),.05,.4),Emission_Color=e,Emission_Strength=t.M('MULTIPLY',k,em.outputs[0])); return t.m
def m_back(es=2.4,art='back.jpg',lf='back_lf.png',mask='back_mask.png',dirt='glass_dirt.png',tint=(1.,.80,.56)):
    t=NT('f_back'); u=t.uv(); a=t.img(art,u); f=t.img(lf,u,'Non-Color'); d=t.sep(t.img(dirt,u,'Non-Color').outputs[0]); e=t.mix(1.,a.outputs[0],tint,'MULTIPLY'); st=t.M('MULTIPLY',t.M('POWER',t.M('MULTIPLY',f.outputs[0],1.6),1.25),es)
    wob=t.bump(t.noise(u,2.1,2.),.10,.35); t.p(Base_Color=t.mix(t.M('MULTIPLY',d[1],.8),(.004,.004,.005),(.42,.38,.33)),Roughness=t.M('ADD',.018,t.M('MULTIPLY',d[0],.30)),Specular_IOR_Level=.5,Emission_Color=e,Emission_Strength=st,Normal=wob)
    if mask:
        tr=t.n('BsdfTransparent',{0:(.93,.96,.95)}); gl=t.n('BsdfGlossy',{'Color':(1,1,1),'Roughness':t.M('ADD',.018,t.M('MULTIPLY',d[0],.30)),'Normal':wob}); fr=t.n('Fresnel',{'IOR':1.5}); m1=t.n('MixShader',{0:t.M('ADD',fr.outputs[0],t.M('MULTIPLY',d[0],.05),clamp=True),1:tr.outputs[0],2:gl.outputs[0]}); df=t.n('BsdfDiffuse',{'Color':(.42,.38,.33)}); m2=t.n('MixShader',{0:t.M('MULTIPLY',d[1],.55),1:m1.outputs[0],2:df.outputs[0]}); mx=t.n('MixShader',{0:t.img(mask,u,'Non-Color').outputs[0],1:t.b.outputs[0],2:m2.outputs[0]}); t.i(t.o,0,mx.outputs[0])
    return t.m
def reelmat(white=False):
    RW=E('SP_RW',''); white=RW=='white'; blk=RW=='black'
    t=NT('f_reel'); x=t.xyz(t.uv()); P_=t.xyz(t.n('NewGeometry').outputs['Position']); q=t.M('DIVIDE',t.M('SUBTRACT',P_[2],4.25),4.6); bl=t.M('MULTIPLY',t.M('ADD',.10,t.M('DIVIDE',1.,t.M('POWER',t.M('ADD',1.,t.M('MULTIPLY',q,q)),1.2))),E('SP_RB',.95)); i=t.n('Attribute',attribute_name='ri',attribute_type='OBJECT').outputs['Fac']; o=t.n('Attribute',attribute_name='ro',attribute_type='OBJECT').outputs['Fac']; u=t.M('DIVIDE',t.M('ADD',t.M('ADD',x[0],4.6),t.M('MULTIPLY',i,9.2)),27.6); v=t.M('DIVIDE',t.M('ADD',x[1],o),68.8); c=t.img('reels.png',t.comb(u,v)).outputs[0] if not RW else ((.8,.8,.8) if white else (0,0,0)); n=t.noise(t.uv(),1.6,4.); return t.p(Base_Color=t.mix(t.ramp(n,.45,.8,0,.12),c,(.55,.47,.36)) if not RW else c,Roughness=.42,Coat_Weight=.25 if not white else 0.,Coat_Roughness=.25,Specular_IOR_Level=.5 if not white else 0.,Emission_Color=t.mix(1.,c,(1.,.84,.62),'MULTIPLY'),Emission_Strength=bl if not blk else 0.).m
def vfdmat(es=0.):
    t=NT('f_vfd'); return t.p(Base_Color=(.004,.010,.010),Roughness=.05,Coat_Weight=1.,Coat_Roughness=.03,Emission_Color=(.10,.95,.80),Emission_Strength=es).m
def build(rows=(0.,0.,0.),white=False,keyglow=3.2,backglow=2.4,globeglow=5.):
    g=globals(); exec(compile(_src,'machine','exec'),g); P=g['P']; os.environ['SP_GE']=str(globeglow)
    mt={'teak':m_teak(),'alu':m_brushed('f_alu',uvm=((1/90.,1/30.,1),(.5,.3,0)),rough=.26,an=.4),'console':m_brushed(),'chrome':m_chrome(),'black':m_plastic('f_blk',(.012,.012,.013),.42),'ply':m_plastic('f_ply',(.13,.075,.04),.6),'rim':m_plastic('f_rim',(.03,.03,.032),.4),'reel':reelmat(white),'vfd':vfdmat()}
    for k,L in P.items():
        for o in L:
            for s in o.material_slots:
                n=s.material.name.split('.')[0] if s.material else ''
                if n in mt: s.link='OBJECT'; s.material=mt[n]
    for i in range(3):
        for o in P[f'reel{i}']: o['ri']=float(i); o['ro']=float(rows[i]); o.lightgroup='back'
    capc=((.45,.82,1.),(.45,.82,1.),(.45,.82,1.),(1.,.30,.05),(1.,.60,.06)); lb=('lb_hold.png',)*3+('lb_nudge.png','lb_start.png')
    for i in range(5):
        for o in P[f'b{i}']: m=m_cap(f'f_cap{i}',capc[i],lb[i],keyglow); o.data.materials.clear(); o.data.materials.append(m); o.lightgroup='key'
    for i,(x,r_) in enumerate(GX):
        for o in P[f'g{i}']: o.data.materials.clear(); o.data.materials.append(m_globe(COLS[i],i)); o.lightgroup=f'g{i}'; o.visible_diffuse=False; o.visible_shadow=False
    me=D.meshes.new('bg'); me.from_pydata([(-37,-19.3,GZ-19.6),(37,-19.3,GZ-19.6),(37,-19.3,GZ+19.6),(-37,-19.3,GZ+19.6)],[],[(0,1,2,3)]); uv=me.uv_layers.new(name='UVMap')
    for l,q in zip(uv.data,((0,0),(1,0),(1,1),(0,1))): l.uv=q
    b=link(D.objects.new('bg',me)); me.materials.append(m_back(backglow)); b.lightgroup='back'; P['bg']=[b]
    for z,s in ((4.25+8.0,-1),(4.25-8.0,1)): lamp('rl',(0,-17.6,z),(1.,.83,.62),900,grp='back',kind='AREA',size=(31,1.2),tgt=(0,-7.5,4.25+s*3.))
    for i,(x,r_) in enumerate(GX): lamp(f'gp{i}',(x,-11,29.0+1.9+r_*.94),COLS[i],2600*(r_/3.35)**2,r=r_*.96,grp=f'g{i}')
    return P
def parent(P,name='machine'):
    e=link(D.objects.new(name,None)); 
    for k in P:
        for o in P[k]: o.parent=e
    for o in D.objects:
        if o.type=='LIGHT' and o.name.startswith(('rl','gp')) and o.parent is None: o.parent=e
    return e
def tiles(name,col,w=10.,h=20.,gr=.22):
    t=NT(name); u=t.uv(); br=t.n('TexBrick',{'Vector':u,'Color1':(0,0,0),'Color2':(1,1,1),'Mortar':(0,0,0),'Scale':1.,'Mortar Size':gr,'Mortar Smooth':.25,'Brick Width':w,'Row Height':h},offset=0.); ce=t.n('TexWhiteNoise',noise_dimensions='2D'); fl=t.n('VectorMath',operation='FLOOR'); t.i(fl,0,t.n('VectorMath',operation='DIVIDE',**{}).outputs[0]); dv=fl.inputs[0].links[0].from_node; t.i(dv,0,u); dv.inputs[1].default_value=(w,h,1); t.i(ce,0,fl.outputs[0]); r=t.sep(ce.outputs[1])
    f=br.outputs['Fac']; n=t.noise(u,.12,3.); c=t.mix(r[0],col,tuple(x*.62 for x in col)); c=t.mix(t.M('MULTIPLY',t.noise(u,.9,5.,.65),.4),c,tuple(x*1.5 for x in col)); c=t.mix(f,c,(.16,.155,.14)); loc=t.n('VectorMath',operation='SUBTRACT'); t.i(loc,0,u); mu=t.n('VectorMath',operation='MULTIPLY'); t.i(mu,0,fl.outputs[0]); mu.inputs[1].default_value=(w,h,1); t.i(loc,1,mu.outputs[0]); q=t.xyz(loc.outputs[0]); tilt=t.M('ADD',t.M('MULTIPLY',q[0],t.M('MULTIPLY',t.M('SUBTRACT',r[1],.5),.020)),t.M('MULTIPLY',q[1],t.M('MULTIPLY',t.M('SUBTRACT',r[2],.5),.012)))
    hgt=t.M('ADD',t.M('ADD',tilt,t.M('MULTIPLY',n,.05)),t.M('MULTIPLY',f,-.16)); return t.p(Base_Color=c,Roughness=t.mix(f,(.07,)*3,(.8,)*3),Coat_Weight=t.M('SUBTRACT',1.,f),Coat_Roughness=.04,Normal=t.bump(hgt,1.,1.,t.bump(t.noise(u,2.6,3.),.010,.5))).m
def boxq(n,size,loc,m,bev=0): o=box(n,size,loc,bev,4,m); boxuv(o); return o
def pillar():
    cob=tiles('cob',(.010,.050,.33)); steel=m_chrome('stl',.12); L=[boxq('pil',(96,70,340),(0,35,18),cob)]
    for sx in (-1,1): L.append(boxq('edge',(3.4,3.4,340),(sx*48.4,.2,18),steel,1.2))
    return L,cob,steel
HCAM=dict(loc=(-66,-160,8),tgt=(-22.5,-12,1.),lens=62,sensor=54.)
