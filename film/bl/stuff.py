# what the things in the rooms are made of. colours are the ones the rooms have always had; the surface comes from photo scans and from how things are woven, thrown, painted and worn
from fl import *
class N(M):
    """node trees, a little shorter"""
    def pick(s,sock): return sock
    def uvr(s): return s.n('ShaderNodeUVMap',uv_map='UV').outputs[0]
    def obj(s): return s.n('ShaderNodeTexCoord').outputs['Object']
    def geo(s,o): return s.n('ShaderNodeNewGeometry').outputs[o]
    def rnd(s): return s.geo('Random Per Island')
    def sep(s,v): x=s.n('ShaderNodeSeparateXYZ'); s.l(v,x.inputs[0]); return x.outputs[0],x.outputs[1],x.outputs[2]
    def comb(s,x,y,z=0.):
        c=s.n('ShaderNodeCombineXYZ'); s.v(c.inputs[0],x); s.v(c.inputs[1],y); s.v(c.inputs[2],z); return c.outputs[0]
    def add(s,a,b): return s.math('ADD',a,b)
    def sub(s,a,b): return s.math('SUBTRACT',a,b)
    def mul(s,a,b): return s.math('MULTIPLY',a,b)
    def fr(s,a): return s.math('FRACT',a)
    def map(s,v,sc=(1,1,1),loc=(0,0,0),rot=0.):
        m=s.n('ShaderNodeMapping'); s.l(v,m.inputs[0]); sc=(sc,)*3 if isinstance(sc,(int,float)) else sc; m.inputs['Scale'].default_value=sc; m.inputs['Location'].default_value=loc; m.inputs['Rotation'].default_value=(0,0,rot); return m.outputs[0]
    def noise(s,v,sc,det=4.,rough=.55,dist=0.,kind='FBM'):
        z=s.n('ShaderNodeTexNoise')
        try: z.noise_type=kind; z.normalize=True
        except Exception: pass
        s.l(v,z.inputs['Vector']); z.inputs['Scale'].default_value=sc; z.inputs['Detail'].default_value=det; z.inputs['Roughness'].default_value=rough; z.inputs['Distortion'].default_value=dist; return z.outputs[0]
    def vor(s,v,sc,feat='F1',rand=1.): z=s.n('ShaderNodeTexVoronoi',feature=feat); s.l(v,z.inputs['Vector']); z.inputs['Scale'].default_value=sc; z.inputs['Randomness'].default_value=rand; return z.outputs['Distance']
    def rng(s,x,a,b,lo=0.,hi=1.,smooth=True):
        r=s.n('ShaderNodeMapRange'); r.interpolation_type='SMOOTHSTEP' if smooth else 'LINEAR'; r.clamp=True; s.v(r.inputs[0],x); s.v(r.inputs[1],a); s.v(r.inputs[2],b); s.v(r.inputs[3],lo); s.v(r.inputs[4],hi); return r.outputs[0]
    def sc(s,c,f):
        """a colour, brighter or darker"""
        v=s.n('ShaderNodeVectorMath',operation='SCALE');
        if hasattr(c,'links') or hasattr(c,'is_linked'): s.l(c,v.inputs[0])
        else: v.inputs[0].default_value=tuple(c)[:3]
        s.v([i for i in v.inputs if i.name=='Scale'][0],f); return v.outputs[0]
    def mx(s,f,a,b):
        q=lambda c: c if hasattr(c,'is_linked') or hasattr(c,'links') else (*tuple(c)[:3],1); return s.mix(f,q(a),q(b))
    def bw(s,c): b=s.n('ShaderNodeRGBToBW'); s.l(c,b.inputs[0]); return b.outputs[0]
    def bump(s,h,d,n=None,k=1.):
        b=s.n('ShaderNodeBump'); s.l(h,b.inputs['Height']); s.v(b.inputs['Distance'],d); b.inputs['Strength'].default_value=k
        if n is not None: s.l(n,b.inputs['Normal'])
        return b.outputs[0]
    def bevel(s,r,n=None):
        b=s.n('ShaderNodeBevel',samples=4); b.inputs['Radius'].default_value=r
        if n is not None: s.l(n,b.inputs['Normal'])
        return b.outputs[0]
    def det(s,name,v,box=0.):
        """the scan as brightness against its average"""
        t=s.n('ShaderNodeTexImage',image=img(name+'_d.jpg',True,SCAN),interpolation='Cubic'); s.l(v,t.inputs[0])
        if box: t.projection='BOX'; t.projection_blend=box
        return s.mul(t.outputs[0],2.)
    def pr(s,col,ro=.6,nor=None,**k):
        p=s.n('ShaderNodeBsdfPrincipled'); q=dict(spec='Specular IOR Level',metal='Metallic',coat='Coat Weight',coatr='Coat Roughness',sheen='Sheen Weight',sheenr='Sheen Roughness',sheent='Sheen Tint',sss='Subsurface Weight',sssr='Subsurface Radius',ssss='Subsurface Scale',coatn='Coat Normal',an='Anisotropic',dr='Diffuse Roughness')
        c=p.inputs['Base Color']
        if hasattr(col,'links') or hasattr(col,'is_linked'): s.l(col,c)
        else: c.default_value=(*tuple(col)[:3],1)
        s.v(p.inputs['Roughness'],ro)
        if nor is not None: s.l(nor,p.inputs['Normal'])
        for a,v in k.items():
            i=p.inputs[q[a]]
            if a in('sheent',) and not hasattr(v,'links'): i.default_value=(*tuple(v)[:3],1)
            elif a=='sssr': i.default_value=v
            elif a=='coatn': s.l(v,i)
            else: s.v(i,v)
        return p.outputs[0]
    def tl(s,col,nor=None):
        d=s.n('ShaderNodeBsdfTranslucent');
        if hasattr(col,'links') or hasattr(col,'is_linked'): s.l(col,d.inputs[0])
        else: d.inputs[0].default_value=(*tuple(col)[:3],1)
        if nor is not None: s.l(nor,d.inputs['Normal'])
        return d.outputs[0]
    def mixs(s,f,a,b): x=s.n('ShaderNodeMixShader'); s.v(x.inputs[0],f); s.l(a,x.inputs[1]); s.l(b,x.inputs[2]); return x.outputs[0]
    def end(s,sh): s.l(sh,s.o.inputs['Surface']); return s.m
# ---- wood. the grain runs along a board, every board is cut out of another place
def wood(n,tex='oak',tint=(1.,.90,.88),ro=.50,size=.95,wear=1.,coat=0.):
    m=N(n); r=m.rnd(); x,y,_=m.sep(m.uvr()); w=m.noise(m.obj(),2.3,2.); v=m.comb(m.add(m.mul(y,1/size),m.mul(r,17.3)),m.add(m.mul(x,1/size),m.mul(r,9.1))); t=m.tex(img(tex+'_c.jpg',False,SCAN),v); g=m.bw(t); c=m.mix(1.,t,(*tint,1),'MULTIPLY')
    tone=m.mul(m.rng(m.fr(m.mul(r,7.77)),0,1,.78,1.17,False),m.rng(w,.3,.7,.93,1.06)); c=m.sc(c,tone); d=m.noise(m.obj(),9.,6.,.62); c=m.mx(m.mul(m.rng(d,.56,.78),.22*wear),c,m.sc(c,.55)); nr=m.bump(g,.0011); nr=m.bevel(.0030,nr); rr=m.add(m.rng(g,.08,.34,ro+.14,ro-.08,False),m.rng(d,.35,.7,-.06,.10)); return m.end(m.pr(c,rr,nr,spec=.42,coat=coat,coatr=.25))
# ---- cloth. weave, slubs, creases; what is behind it shines through a thin one
def cloth(n,col,trans=0.,crease=1.,tile=.26,big=1.3,sheen=.18,ro=.92,ext=None,hem=0.,iron=0.,fade=.06,puff=0.,weave=1.,cs=6.5):
    m=N(n); u=m.uvr(); a=m.det('linen',m.map(u,1/tile)); b=m.det('linen',m.map(u,1/big,(.37,.21,0),.03)); fine=m.add(m.mul(m.sub(a,1.),.42*weave),m.mul(m.sub(b,1.),.36*weave));
    wv=m.noise(m.map(u,(1,1,1)),1.7,2.,.5,.3); cr=m.noise(u,cs,3.,.55,1.1,'RIDGED_MULTIFRACTAL'); c2=m.noise(u,cs*3.1,2.,.5,.8); tone=m.add(m.add(1.,m.mul(fine,.55)),m.add(m.rng(wv,.3,.7,-fade,fade),m.mul(m.sub(cr,.5),.10*crease)))
    h=m.add(m.mul(cr,.0075*crease),m.mul(c2,.0032*crease)); th=1.
    if iron and ext:
        x,y,_=m.sep(u);
        for q,e0,e1,k in ((x,ext[0],ext[2],4),(y,ext[1],ext[3],3)):
            f=m.fr(m.mul(m.sub(q,e0),k/max(1e-3,e1-e0))); d=m.math('ABSOLUTE',m.sub(f,.5)); h=m.add(h,m.mul(m.rng(d,.485,.5,0.,1.),-.0022*iron)); h=m.add(h,m.mul(m.math('PINGPONG',m.mul(m.sub(q,e0),k/max(1e-3,e1-e0)),1.),.010*iron))
    if hem and ext:
        x,y,_=m.sep(u); d=m.math('MINIMUM',m.math('MINIMUM',m.sub(x,ext[0]),m.sub(ext[2],x)),m.math('MINIMUM',m.sub(y,ext[1]),m.sub(ext[3],y))); e=m.rng(d,hem-.0015,hem+.0015,1.,0.); st=m.mul(m.rng(m.math('ABSOLUTE',m.sub(d,hem-.004)),.0008,.0030,1.,0.),1.); tone=m.sub(tone,m.add(m.mul(e,.05),m.mul(st,.10))); h=m.add(h,m.mul(e,.0018)); th=m.sub(1.,m.mul(e,.45))
    c=m.sc(col,tone); n0=m.bump(h,1.); n1=m.bump(fine,.0016,n0); p=m.pr(c,ro,n1,spec=.25,sheen=sheen,sheenr=.4,sheent=[min(1,.35+q*.8) for q in col],dr=.6)
    return m.end(m.mixs(m.mul(th,trans) if trans else 0.,p,m.tl(m.sc([q**.92 for q in col],m.add(1.,m.mul(m.sub(tone,1.),1.6))),n0)) if trans else p)
def dropcloth(n,ext):
    """what a painter lays on the floor: washed cotton twill, once folded into a square, with what has fallen on it"""
    m=N(n); u=m.uvr(); a=m.det('linen',m.map(u,1/.22)); b=m.det('linen',m.map(u,1/1.1,(.37,.21,0),.03)); fine=m.add(m.mul(m.sub(a,1.),.55),m.mul(m.sub(b,1.),.40)); wv=m.noise(u,1.9,3.,.55,.4); cr=m.noise(u,7.,3.,.55,1.1,'RIDGED_MULTIFRACTAL'); x,y,_=m.sep(u); d=m.math('MINIMUM',m.math('MINIMUM',m.sub(x,ext[0]),m.sub(ext[2],x)),m.math('MINIMUM',m.sub(y,ext[1]),m.sub(ext[3],y))); st=m.rng(m.math('ABSOLUTE',m.sub(d,.020)),.0008,.0030,1.,0.); e=m.rng(d,.0215,.0245,1.,0.)
    tone=m.sub(m.add(m.add(1.,m.mul(fine,.7)),m.add(m.rng(wv,.3,.7,-.07,.06),m.mul(m.sub(cr,.5),.10))),m.add(m.mul(st,.12),m.mul(e,.05))); c=m.sc((.770,.745,.690),tone); near=m.rng(m.noise(u,1.1,2.),.44,.60,0.,1.)
    for sc_,lo,hi in((58.,.735,.750),(150.,.755,.775)): k=m.mul(m.rng(m.noise(u,sc_,1.,.4,.25),lo,hi,0.,1.),near); c=m.mx(k,c,m.sc((.014,.080,.46),1.))
    n0=m.bump(m.add(m.mul(cr,.006),m.mul(e,.0016)),1.); return m.end(m.pr(c,.93,m.bump(fine,.0016,n0),spec=.22,sheen=.12,sheenr=.4,dr=.6))
def gloss(n,col):
    """stoved enamel on pressed steel: even, a little wavy, a few faint wipes"""
    m=N(n); o=m.obj(); w=m.noise(o,2.3,2.); v=m.noise(m.map(o,(1,1,.35)),9.,4.,.6); return m.end(m.pr(m.sc(col,m.rng(w,.3,.7,.975,1.02)),m.add(.17,m.rng(v,.52,.80,0.,.07)),m.bump(w,.0016),spec=.5,coat=.9,coatr=.045))
def frost(n):
    """milky plastic: what is inside shows as a colour, not as a thing"""
    m=N(n); o=m.obj(); f=m.noise(o,9.,3.); t_=m.n('ShaderNodeBsdfTransparent'); t_.inputs[0].default_value=(.93,.95,.94,1); return m.end(m.mixs(m.rng(f,.3,.7,.50,.60),m.pr((.80,.83,.81),.32,m.bump(f,.0008),spec=.5),t_.outputs[0]))
def tinted(n,col):
    """bottle glass that also lets the light of the lamp through"""
    m=N(n); g=m.n('ShaderNodeBsdfGlass'); g.inputs['Color'].default_value=(*[q**.55 for q in col],1); g.inputs['Roughness'].default_value=.02; g.inputs['IOR'].default_value=1.48; t_=m.n('ShaderNodeBsdfTransparent'); t_.inputs[0].default_value=(*[min(1,q*1.6) for q in col],1); lp=m.n('ShaderNodeLightPath'); return m.end(m.mixs(m.math('MAXIMUM',lp.outputs['Is Shadow Ray'],lp.outputs['Is Diffuse Ray']),g.outputs[0],t_.outputs[0]))
def shell(n,col): m=N(n); o=m.obj(); f=m.noise(o,60.,3.); g=m.vor(o,420.); r=m.rnd(); return m.end(m.pr(m.sc(col,m.mul(m.rng(f,.3,.7,.92,1.05),m.rng(r,0,1,.9,1.08,False))),.48,m.bump(m.add(m.mul(f,.0010),m.mul(g,.0006)),1.),spec=.35,sss=.10,sssr=(1.,.6,.4),ssss=.004))
def curd(n,col): m=N(n); o=m.obj(); f=m.noise(o,22.,5.,.6); h=m.rng(m.vor(o,46.),.10,.20,1.,0.); c=m.mx(m.mul(h,.55),m.sc(col,m.rng(f,.3,.7,.92,1.06)),m.sc(col,.55)); return m.end(m.pr(c,.46,m.bump(m.add(m.mul(f,.0022),m.mul(h,-.0045)),1.),spec=.4,sss=.18,sssr=(1.,.6,.25),ssss=.006))
def sauce(n,col,ro=.3): m=N(n); o=m.obj(); f=m.noise(o,34.,5.,.65); g=m.noise(o,120.,3.,.6); c=m.sc(col,m.mul(m.rng(f,.3,.7,.62,1.35),m.rng(g,.3,.7,.8,1.2))); return m.end(m.pr(c,m.rng(f,.3,.7,ro*.7,ro*1.5),m.bump(m.add(m.mul(f,.006),m.mul(g,.0018)),1.),spec=.5,sss=.10,sssr=(1.,.4,.2),ssss=.004))
def leafy(n): m=N(n); o=m.obj(); f=m.noise(o,30.,4.,.6); g=m.noise(o,8.,2.); c=m.mx(m.rng(g,.36,.64),(.115,.260,.035),(.36,.50,.13)); nr=m.bump(f,.004); return m.end(m.mixs(.35,m.pr(c,.46,nr,spec=.4),m.tl((.30,.52,.08),nr)))
def velvet(n,col):
    m=N(n); o=m.obj(); a=m.det('velvet',m.map(o,1/.42),.3); nap=m.noise(o,2.6,3.,.55,1.8); nap2=m.noise(o,17.,2.,.5,.6); k=m.add(m.rng(nap,.30,.70,.93,1.06),m.mul(m.sub(nap2,.5),.07)); c=m.sc([q*.86 for q in col],m.mul(k,m.add(1.,m.mul(m.sub(a,1.),1.2)))); cr=m.noise(o,7.5,2.,.5,1.2,'RIDGED_MULTIFRACTAL'); h=m.add(m.mul(cr,.0050),m.mul(nap2,.0030)); return m.end(m.pr(c,.78,m.bump(a,.0012,m.bump(h,1.)),spec=.2,sheen=.85,sheenr=.32,sheent=[min(1,.25+q*1.25) for q in col],dr=.5))
def terry(n,col):
    m=N(n); u=m.uvr(); a=m.det('terry',m.map(u,1/.34)); w=m.noise(u,3.,2.); return m.end(m.pr(m.sc(col,m.mul(m.add(1.,m.mul(m.sub(a,1.),1.1)),m.rng(w,.3,.7,.92,1.08))),.95,m.bump(a,.006),spec=.15,sheen=.4,sheenr=.5))
def pile(n):
    """wool, strand by strand: the colour is that of the root, dark at the bottom of the pile"""
    m=N(n); a=m.n('ShaderNodeAttribute',attribute_name='col',attribute_type='GEOMETRY'); i=m.n('ShaderNodeHairInfo'); k=m.mul(m.rng(i.outputs['Random'],0,1,.76,1.22,False),m.rng(i.outputs['Intercept'],0.,.75,.42,1.06)); return m.end(m.pr(m.sc(a.outputs['Color'],k),.88,spec=.18,sheen=.25,sheenr=.5))
# ---- clay, glaze, enamel
def clay(n,col,h=.46):
    m=N(n); o=m.obj(); x,y,z=m.sep(o); a=m.det('plaster',m.map(o,1/.55),.35); b=m.det('clay',m.map(o,1/.8),.3); q=m.noise(o,5.,5.,.6,.5); q2=m.noise(m.map(o,(1,1,2.6)),9.,5.,.62,.8); zz=m.mul(z,1/h); lime=m.mul(m.rng(q2,.50,.74),m.add(m.rng(zz,.70,.86,.12,.75),m.rng(zz,.0,.22,.55,0.))); lime=m.math('MINIMUM',m.add(lime,m.mul(m.rng(q,.60,.76),.25)),.62); wet=m.mul(m.rng(zz,.05,.34,.55,0.),m.rng(q,.35,.6)); tone=m.mul(m.add(1.,m.mul(m.sub(a,1.),.55)),m.rng(q,.28,.72,.80,1.14)); tone=m.mul(tone,m.sub(1.,m.mul(wet,.42))); c=m.mx(lime,m.sc((col[0]*1.02,col[1]*1.16,col[2]*1.30),tone),(.66,.555,.465)); ring=m.noise(m.map(o,(.6,.6,1.)),62.,2.,.5); nr=m.bump(a,.0022,m.bump(m.add(m.mul(ring,.0016),m.mul(q,.0045)),1.)); return m.end(m.pr(c,m.sub(.88,m.mul(wet,.2)),m.bevel(.004,nr),spec=.22,dr=.5))
def glaze(n,col,ro=.12,speck=.5,foot=.012,coat=.6):
    m=N(n); o=m.obj(); x,y,z=m.sep(o); w=m.noise(o,11.,2.); s=m.rng(m.vor(o,95.),.10,.16,1.,0.); s=m.mul(s,m.mul(m.rng(m.noise(o,31.,1.),.52,.62),speck)); c=m.mx(s,m.sc(col,m.rng(w,.3,.7,.94,1.04)),(.24,.15,.085)); c=m.mx(m.rng(z,foot*.6,foot,1.,0.),c,(.50,.36,.25)) if foot else c; nr=m.bump(w,.0016); return m.end(m.pr(c,m.rng(w,.3,.7,ro*.8,ro*1.5),nr,spec=.5,coat=coat,coatr=.05))
def enamel(n,col,ro=.16,coat=.8,bev=.006,dirt=.10):
    m=N(n); o=m.obj(); w=m.noise(o,3.1,2.); f=m.noise(o,24.,4.,.6); c=m.sc(col,m.rng(w,.3,.7,.965,1.03)); c=m.mx(m.mul(m.rng(f,.56,.80),dirt),c,m.sc(col,.62)); nr=m.bump(w,.0024); return m.end(m.pr(c,m.add(ro,m.rng(f,.4,.75,0.,.14)),m.bevel(bev,nr),spec=.5,coat=coat,coatr=.06))
def lacquer(n,col=(.012,.012,.013)):
    m=N(n); o=m.obj(); f=m.noise(o,6.,5.,.62,.6); d=m.vor(o,260.); dust=m.mul(m.rng(d,.05,.12,1.,0.),m.rng(m.noise(o,9.,2.),.45,.65)); w=m.noise(o,2.2,1.); return m.end(m.pr(m.mx(m.mul(dust,.10),col,(.30,.29,.27)),m.add(.05,m.rng(f,.45,.75,0.,.13)),m.bevel(.004,m.bump(w,.0010)),spec=.6,coat=1.,coatr=.03))
def carpaint(n,col): m=N(n); o=m.obj(); f=m.noise(o,30.,4.); return m.end(m.pr(m.sc(col,m.rng(f,.3,.7,.92,1.08)),m.rng(f,.4,.7,.28,.42),spec=.5,metal=.25,coat=1.,coatr=.05))
def metal(n,col,ro=.30,scr=1.):
    m=N(n); o=m.obj(); f=m.noise(m.map(o,(1,1,.12)),140.,3.,.6); s=m.noise(o,7.,5.,.6); return m.end(m.pr(m.sc(col,m.rng(s,.3,.7,.86,1.05)),m.add(m.mul(m.sub(f,.5),.18*scr),m.rng(s,.35,.7,ro*.8,ro*1.45)),m.bump(f,.0003*scr),metal=1.))
def rubber(n,col=(.022,.021,.020)): m=N(n); o=m.obj(); f=m.noise(o,18.,4.); return m.end(m.pr(m.mx(m.rng(f,.45,.75,0.,.35),col,(.10,.095,.088)),m.rng(f,.3,.7,.62,.86),m.bump(f,.0008),spec=.35))
def plastic(n,col,ro=.38,drips=None,h=.27):
    m=N(n); o=m.obj(); f=m.noise(o,8.,5.,.62); c=m.sc(col,m.rng(f,.3,.7,.93,1.04)); c=m.mx(m.rng(f,.55,.8,0.,.18),c,m.sc(col,.6)); r=m.rng(f,.3,.7,ro*.85,ro*1.3)
    if drips:
        x,y,z=m.sep(o); a=m.math('ARCTAN2',y,x); q=m.comb(m.mul(a,1.),0.,0.); L=m.add(m.mul(m.rng(m.noise(q,7.5,1.),.40,.78),.17),m.mul(m.rng(m.noise(q,17.,1.),.46,.70),.10)); k=m.rng(m.sub(z,m.sub(h-.012,L)),-.002,.002); c=m.mx(k,c,m.sc(drips,m.rng(f,.3,.7,.85,1.2))); r=m.mx(k,(ro,)*3,(.30,)*3)
    return m.end(m.pr(c,r,m.bump(f,.0010),spec=.45))
def ball(n,col=(.56,.035,.018),r=.115):
    m=N(n); o=m.obj(); x,y,z=m.sep(o); f=m.noise(o,14.,5.,.62); g=m.vor(o,150.); s=m.rng(m.math('ABSOLUTE',m.sub(z,r)),.0010,.0030,1.,0.); sc_=m.mul(m.rng(m.noise(m.map(o,(1,2.4,.7)),21.,5.,.7),.58,.74),.30); c=m.sc(col,m.rng(f,.3,.7,.86,1.10)); c=m.mx(sc_,c,(.62,.30,.25)); c=m.sc(c,m.sub(1.,m.mul(s,.45))); nr=m.bump(m.add(m.mul(g,.0016),m.mul(s,-.0018)),1.); return m.end(m.pr(c,m.add(.34,m.mul(sc_,.8)),nr,spec=.45,coat=.12,coatr=.2))
def latex(n,col):
    m=N(n); o=m.obj(); w=m.noise(o,6.,1.); c=m.sc(col,m.rng(w,.3,.7,.95,1.05)); lw=m.n('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.35; k=m.rng(lw.outputs['Facing'],.2,1.,.46,.14); return m.end(m.mixs(k,m.pr(m.sc([q**1.15 for q in col],m.rng(lw.outputs['Facing'],.25,1.,1.,.70)),.16,m.bump(w,.002),spec=.55,coat=.7,coatr=.04),m.tl([min(1,q**.8) for q in col])))
def vinyl(n,col):
    m=N(n); u=m.uvr(); o=m.obj(); x,y,_=m.sep(u); p=m.noise(m.comb(m.mul(x,1.),m.mul(y,.22)),46.,2.,.5,.4,'RIDGED_MULTIFRACTAL'); seam=m.rng(m.math('ABSOLUTE',m.sub(m.fr(m.mul(y,10.)),.5)),.0,.10,1.,0.); f=m.noise(o,5.,4.); h=m.add(m.mul(p,.0042),m.mul(f,.006)); return m.end(m.pr(m.sc(col,m.rng(f,.3,.7,.90,1.08)),m.rng(f,.3,.7,.20,.34),m.bump(h,1.),spec=.5,coat=.35,coatr=.10,sss=.0))
def nylon(n,col,R,ribs=8,trans=.30,rows=None):
    """stretched between ribs: seams at the ribs, small pulls that run along them"""
    m=N(n); u=m.uvr(); x,y,_=m.sep(u); f=m.fr(m.mul(x,ribs/(2*math.pi*R))); d=m.math('MINIMUM',f,m.sub(1.,f)); w=2*math.pi*R/ribs; dm=m.mul(m.mul(d,w),m.mul(y,1/R)); seam=m.rng(dm,.0030,.0052,1.,0.); near=m.math('EXPONENT',m.mul(d,-9.)); p=m.noise(m.comb(m.mul(x,1.),m.mul(y,.16)),24.,2.,.5,.35); edge=m.rng(m.sub(m.mul(y,1/R),.965),0.,.012,0.,1.); a=m.det('linen',m.map(u,1/.5)); g=m.noise(u,3.4,3.); tone=m.mul(m.sub(1.,m.add(m.mul(seam,.30),m.mul(edge,.14))),m.mul(m.rng(g,.3,.7,.93,1.06),m.add(1.,m.mul(m.sub(a,1.),.30)))); c=m.sc(col,tone); h=m.add(m.mul(m.mul(p,near),.016),m.add(m.mul(p,.0030),m.mul(seam,.0016))); nr=m.bump(h,1.); s=m.pr(c,m.rng(g,.3,.7,.50,.66),nr,spec=.35,sheen=.12); return m.end(m.mixs(m.mul(m.sub(1.,m.mul(seam,.7)),trans),s,m.tl(m.sc([q**.9 for q in col],tone),nr)))
def leather(n,col): m=N(n); o=m.obj(); a=m.det('leather',m.map(o,1/.35),.3); f=m.noise(o,7.,4.,.6); c=m.sc(col,m.mul(m.add(1.,m.mul(m.sub(a,1.),.7)),m.rng(f,.3,.7,.76,1.20))); return m.end(m.pr(c,m.rng(f,.3,.7,.38,.58),m.bevel(.008,m.bump(a,.0024,m.bump(f,.004))),spec=.45))
def rope(n,col=(.52,.41,.26)): m=N(n); x,y,_=m.sep(m.uvr()); o=m.obj(); f=m.noise(o,90.,3.); t=m.math('SINE',m.add(m.mul(x,230.),m.mul(y,62.8))); g=m.noise(o,13.,3.); c=m.sc(col,m.mul(m.rng(t,-1,1,.80,1.08),m.mul(m.rng(f,.3,.7,.88,1.10),m.rng(g,.3,.7,.86,1.10)))); return m.end(m.pr(c,.92,m.bump(m.add(m.mul(t,.0022),m.mul(f,.0022)),1.),spec=.15,dr=.5))
def paper(n,col,trans=.12): m=N(n); o=m.obj(); f=m.noise(o,60.,4.,.7); g=m.noise(o,4.,3.); c=m.sc(col,m.mul(m.rng(f,.3,.7,.95,1.04),m.rng(g,.3,.7,.95,1.03))); nr=m.bump(m.add(m.mul(f,.0006),m.mul(g,.006)),1.); return m.end(m.mixs(trans,m.pr(c,.80,nr,spec=.25),m.tl([min(1,q**.9) for q in col],nr)))
def card(n,col=(.48,.305,.16)):
    m=N(n); u=m.uvr(); o=m.obj(); r=m.rnd(); f=m.noise(m.map(o,(1,1,.35)),75.,5.,.7); g=m.noise(o,3.4,5.,.6,.4); x,y,_=m.sep(u); cor=m.math('SINE',m.mul(y,2*math.pi/.0085)); c=m.sc(col,m.mul(m.rng(f,.3,.7,.90,1.09),m.mul(m.rng(g,.3,.7,.86,1.09),m.rng(r,0,1,.90,1.08,False)))); c=m.mx(m.rng(g,.58,.76,0.,.30),c,m.sc(col,.55)); return m.end(m.pr(c,.86,m.bevel(.005,m.bump(m.add(m.mul(cor,.00022),m.add(m.mul(g,.010),m.mul(f,.0006))),1.)),spec=.2,dr=.4))
def tape(n): m=N(n); o=m.obj(); f=m.noise(m.map(o,(4,1,1)),40.,3.); return m.end(m.pr(m.sc((.56,.385,.20),m.rng(f,.3,.7,.86,1.12)),m.rng(f,.3,.7,.16,.34),m.bump(f,.0012),spec=.5,coat=.3,coatr=.1))
def wax(n,col=(.86,.81,.71)): m=N(n); o=m.obj(); f=m.noise(o,24.,3.); return m.end(m.pr(m.sc(col,m.rng(f,.3,.7,.93,1.03)),m.rng(f,.3,.7,.34,.52),m.bump(f,.002),spec=.45,sss=.55,sssr=(1.,.55,.25),ssss=.012))
def fruit(n,col,top=(.30,.34,.03),ro=.36,pores=170.,sss=.12):
    m=N(n); o=m.obj(); r=m.rnd(); f=m.noise(o,16.,4.,.6); p=m.vor(o,pores); r2=m.fr(m.mul(r,13.7)); c=m.sc(col,m.mul(m.rng(r,0,1,.80,1.14,False),m.rng(f,.3,.7,.90,1.08))); c=m.mx(m.mul(m.rng(r2,.62,1.,0.,.40),m.rng(f,.40,.66)),c,top); c=m.mx(m.rng(f,.66,.76,0.,.35),c,m.sc(col,.42)); return m.end(m.pr(c,m.rng(f,.3,.7,ro*.85,ro*1.3),m.bump(p,.0016),spec=.45,sss=sss,sssr=(1.,.4,.1),ssss=.01))
def bread(n): m=N(n); o=m.obj(); f=m.noise(o,14.,6.,.65); g=m.noise(o,48.,4.,.7); c=m.mx(m.rng(f,.36,.66),(.30,.115,.030),(.66,.36,.125)); c=m.mx(m.rng(g,.60,.78,0.,.55),c,(.82,.70,.52)); return m.end(m.pr(c,.72,m.bump(m.add(m.mul(f,.010),m.mul(g,.003)),1.),spec=.25))
def cream(n,col): m=N(n); o=m.obj(); f=m.noise(m.map(o,(1,1,3.)),26.,3.,.55,.6); return m.end(m.pr(m.sc(col,m.rng(f,.3,.7,.94,1.03)),.5,m.bump(f,.005),spec=.35,sss=.35,sssr=(1.,.7,.5),ssss=.008))
def soil(n): m=N(n); o=m.obj(); f=m.noise(o,42.,6.,.72); v=m.vor(o,58.); s=m.mul(m.rng(m.vor(o,71.),.12,.18,1.,0.),m.rng(m.noise(o,29.,1.),.55,.60)); c=m.mx(m.rng(f,.32,.68),(.018,.012,.009),(.105,.070,.046)); c=m.mx(m.mul(s,.9),c,(.55,.52,.47)); return m.end(m.pr(c,.95,m.bump(m.add(m.mul(f,.022),m.mul(v,-.012)),1.),spec=.12))
def plain(n,col,ro=.5,spec=.4,bev=.0015,var=.08): m=N(n); o=m.obj(); f=m.noise(o,20.,4.); return m.end(m.pr(m.sc(col,m.rng(f,.3,.7,1-var,1+var)),m.rng(f,.3,.7,ro*.86,ro*1.2),m.bevel(bev),spec=spec))
def keys(n):
    """a row of white keys: the gaps between them"""
    m=N(n); x,y,_=m.sep(m.uvr()); d=m.math('ABSOLUTE',m.sub(m.fr(m.mul(m.add(x,.62),1/.02385)),.5)); g=m.rng(d,.462,.485,0.,1.); f=m.noise(m.obj(),9.,3.); return m.end(m.pr(m.mx(g,m.sc((.78,.755,.68),m.rng(f,.3,.7,.93,1.03)),(.03,.028,.025)),.22,m.bump(m.mul(g,-1.),.002),spec=.5,coat=.4,coatr=.05))
def sheer(n,col,see=.34,trans=.55,ext=None,rib=0.):
    """a thin cloth or paper: threads of uneven thickness, a doubled hem, light from behind"""
    m=N(n); u=m.uvr(); x,y,_=m.sep(u); a=m.det('linen',m.map(u,1/.42)); s1=m.noise(m.comb(m.mul(x,1.),m.mul(y,.02)),210.,2.); s2=m.noise(m.comb(m.mul(x,.02),m.mul(y,1.)),170.,2.); w=m.noise(u,2.6,3.); th=m.add(m.mul(m.sub(s1,.5),.9),m.add(m.mul(m.sub(s2,.5),.7),m.mul(m.sub(a,1.),.5))); k=m.math('MULTIPLY',see,m.sub(1.,th)) if see else None; cr=m.noise(m.map(u,(1,.5,1)),7.,3.,.55,1.,'RIDGED_MULTIFRACTAL'); nr=m.bump(m.add(m.mul(cr,.0052),m.mul(th,.0010)),1.); tone=m.mul(m.add(1.,m.mul(th,.16)),m.rng(w,.3,.7,.95,1.04))
    if ext and see: e=m.math('MAXIMUM',m.rng(m.sub(y,ext[1]),.10,.103,1.,0.),m.rng(m.sub(ext[3],y),.045,.048,1.,0.)); k=m.mul(k,m.sub(1.,m.mul(e,.72))); tone=m.sub(tone,m.mul(e,.05))
    d=m.n('ShaderNodeBsdfDiffuse'); m.l(m.sc(col,tone),d.inputs[0]); m.l(nr,d.inputs['Normal']); q=m.mixs(trans,d.outputs[0],m.tl(m.sc(col,tone),nr)); return m.end(m.mixs(k,q,m.n('ShaderNodeBsdfTransparent').outputs[0]) if see else q)
def ricepaper(n,col,e=0.):
    m=N(n); o=m.obj(); x,y,z=m.sep(o); f=m.noise(m.map(o,(1,1,.5)),85.,5.,.72); g=m.noise(o,5.,3.); w=m.rng(m.math('ABSOLUTE',m.sub(m.fr(m.mul(z,34.)),.5)),.42,.5,0.,1.); tone=m.mul(m.rng(f,.3,.7,.95,1.035),m.sub(1.,m.mul(w,.12)))
    if e: q=m.n('ShaderNodeEmission'); m.l(m.sc((1.,.70,.40),tone),q.inputs[0]); q.inputs[1].default_value=e; return m.end(q.outputs[0])
    nr=m.bump(m.add(m.mul(w,.004),m.mul(g,.006)),1.); return m.end(m.mixs(.45,m.pr(m.sc(col,tone),.85,nr,spec=.2),m.tl(m.sc(col,tone),nr)))
def book(n,col,stack=False):
    """cloth and paper bindings: a printed back, worn corners, the edge of the pages"""
    m=N(n); u=m.uvr(); r=m.rnd(); r1=m.fr(m.mul(r,31.7)); r2=m.fr(m.mul(r,57.3)); r3=m.fr(m.mul(r,91.1)); o=m.obj(); a=m.det('linen',m.map(o,1/.17),.2); f=m.noise(o,17.,5.,.65); x,y,_=m.sep(u); nn=m.geo('True Normal'); t=m.n('ShaderNodeVectorTransform',vector_type='NORMAL',convert_from='WORLD',convert_to='OBJECT'); m.l(nn,t.inputs[0]); nx,ny,nz=m.sep(t.outputs[0])
    h=m.n('ShaderNodeHueSaturation'); h.inputs['Color'].default_value=(*col,1); m.l(m.rng(r1,0,1,.485,.515,False),h.inputs['Hue']); m.l(m.rng(r2,0,1,.62,1.02,False),h.inputs['Saturation']); m.l(m.rng(r3,0,1,.55,1.12,False),h.inputs['Value']); c=m.sc(h.outputs[0],m.mul(m.add(1.,m.mul(m.sub(a,1.),m.rng(r2,.4,.6,.5,.05))),m.rng(f,.3,.7,.88,1.08)))
    if not stack:
        # sixty-four backs lie in one picture, one above the other: red is the lettering, green a field of another colour
        row=m.math('FLOOR',m.mul(r,63.99)); v=m.mul(m.add(row,m.add(.5,m.math('MULTIPLY',m.math('MINIMUM',m.math('MAXIMUM',m.mul(y,1/.052),-.49),.49),-1.))),1/64.); t_=m.n('ShaderNodeTexImage',image=img('spines.png',True,SCAN),interpolation='Cubic',extension='EXTEND'); m.l(m.comb(m.add(m.mul(x,-1/.36),.5),v),t_.inputs[0]); s=m.n('ShaderNodeSeparateColor'); m.l(t_.outputs[0],s.inputs[0]); front=m.rng(ny,-.7,-.5,1.,0.); lum=sum(q*w for q,w in zip(col,(.21,.72,.07))); ink=(.045,.040,.036) if lum>.16 else (.86,.80,.66); gold=(.62,.43,.14); inkc=m.mx(m.rng(r3,.70,.72),ink,gold if lum<.30 else ink); c=m.mx(m.mul(s.outputs[1],m.mul(front,.72)),c,m.mx(m.rng(r1,.5,.52),m.sc(h.outputs[0],.40),(.72,.67,.57))); c=m.mx(m.mul(s.outputs[0],m.mul(front,.90)),c,inkc)
        page=m.rng(nz,.5,.7)
    else: page=m.math('ADD',0.,0.)
    ln=m.noise(m.map(o,(1,1,1) if stack else (40,1,1)),420. if stack else 9.,1.); pc=m.sc((.70,.635,.515),m.rng(ln,.3,.7,.74,1.08)); c=m.mx(page,c,pc); wear=m.rng(f,.60,.78,0.,.30); c=m.mx(wear,c,m.mx(.5,c,(.66,.60,.50))); return m.end(m.pr(c,m.rng(r2,.4,.6,.78,.42),m.bevel(.0022,m.bump(a,.0010)),spec=.32))
def cover(n,col):
    """sleeves of records: a print on each, rubbed at the edges"""
    m=N(n); u=m.uvr(); r=m.rnd(); x,y,_=m.sep(u); q=m.math('SQRT',m.add(m.mul(x,x),m.mul(y,y))); a=m.rng(m.math('SINE',m.mul(q,m.rng(r,0,1,45.,130.,False))),-.1,.1); b=m.rng(m.math('SINE',m.mul(m.add(x,m.mul(y,m.rng(r,0,1,-1.,1.,False))),70.)),-.1,.1); p=m.mx(m.rng(m.fr(m.mul(r,5.3)),.5,.51),a,b); p=m.bw(p) if hasattr(p,'node') else p; f=m.noise(m.obj(),18.,5.,.65); e=m.math('MAXIMUM',m.math('ABSOLUTE',x),m.math('ABSOLUTE',y)); rub=m.mul(m.rng(e,.146,.157),m.rng(f,.40,.62)); c=m.mx(m.mul(p,.85),m.sc(col,m.rng(f,.3,.7,.9,1.08)),m.sc((.80,.74,.62),m.rng(r,0,1,.35,1.,False))); return m.end(m.pr(m.mx(m.mul(rub,.7),c,(.74,.70,.62)),.52,spec=.35,coat=.2,coatr=.25))
def record(n): m=N(n); o=m.obj(); u=m.uvr(); x,y,_=m.sep(u); g=m.math('SINE',m.mul(y,2600.)); return m.end(m.pr((.014,.0135,.013),.26,m.bump(g,.00018),spec=.55,an=.6))
def poolwater(n):
    m=N(n); p=m.geo('Position'); a=m.noise(p,3.4,1.5,.5,.4); b=m.noise(p,9.5,1.,.5,.3); nr=m.bump(m.add(m.mul(a,.010),m.mul(b,.0022)),1.); t=m.n('ShaderNodeBsdfTransparent'); t.inputs[0].default_value=(.62,.90,.95,1); g=m.n('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=0.; f=m.n('ShaderNodeFresnel'); f.inputs['IOR'].default_value=1.33; m.l(nr,g.inputs['Normal']); m.l(nr,f.inputs['Normal']); return m.end(m.mixs(f.outputs[0],t.outputs[0],g.outputs[0]))
def poolfloor(n,col=(.070,.420,.600)):
    """the net of light on the bottom"""
    m=N(n); p=m.geo('Position'); w=m.map(p,1.); q=m.noise(w,2.6,1.); s=m.vor(m.comb(m.add(m.sep(p)[0],m.mul(q,.32)),m.add(m.sep(p)[1],m.mul(q,.28))),5.2,'DISTANCE_TO_EDGE'); k=m.rng(s,.0,.10,1.,0.); return m.end(m.pr(m.sc(col,m.add(.82,m.mul(m.mul(k,k),.95))),.6,m.bump(m.noise(p,7.,2.),.01),spec=.3))
def bluewall(n,ext):
    """what a roller leaves: full in the middle, thin at the ends of the strokes, the concrete still felt under it"""
    m=N(n); u=m.uvr(); t=m.n('ShaderNodeTexImage',image=img('bluewall2.png',True,SCAN),interpolation='Cubic',extension='CLIP'); m.l(u,t.inputs[0]); s=m.n('ShaderNodeSeparateColor'); m.l(t.outputs[0],s.inputs[0]); o=m.obj(); f=m.noise(m.map(o,(1,1,.55)),75.,4.,.65); w=m.noise(o,2.2,4.,.6); thick=s.outputs[1]; c=m.sc((.012,.075,.46),m.mul(m.rng(thick,.0,1.,.80,1.16,False),m.mul(m.rng(f,.3,.7,.93,1.06),m.rng(w,.3,.7,.92,1.08)))); p=m.pr(c,m.rng(thick,0,1,.72,.46),m.bump(m.add(m.mul(f,.0016),m.mul(thick,.0026)),1.),spec=.35); aov('con','VALUE'); aout(m,'con',m.sub(1.,s.outputs[0])); q=m.n('ShaderNodeBsdfTransparent').outputs[0]; return m.end(m.mixs(s.outputs[0],q,p))
# ---- which thing is made of what
COL=dict(cotton=(.80,.785,.75),linen=(.80,.78,.74),white=(.82,.81,.79),sage=(.235,.335,.225),sky=(.245,.455,.690),coral=(.740,.130,.070),lemon=(.880,.560,.030),cobalt=(.012,.060,.400),navy=(.016,.030,.095),mustard=(.600,.315,.022),mint=(.36,.62,.52),orange=(.880,.240,.008),terra=(.520,.170,.075),yellow=(.88,.50,.03),paper=(.76,.73,.67),black=(.018,.017,.016),red=(.56,.035,.018),canvas=(.66,.54,.36),glaze=(.80,.78,.73),paint=(.040,.150,.135),enamel=(.72,.70,.65),ivory=(.80,.77,.68),milk=(.86,.85,.81),leather=(.20,.085,.035),stem=(.085,.180,.040))
def make(k,prop,ext=None):
    """paint k of a thing, or None where the old glass and lights stay"""
    c=COL.get(k); n='s_%s_%s'%(prop,k); b=prop.rstrip('0123456789')
    if b=='fridge':
        f=dict(liner=lambda: plain(n,(.80,.815,.805),.30,.5,.004,.02),mint=lambda: gloss(n,COL['mint']),mintp=lambda: plain(n,(.40,.655,.56),.26,.5,.004,.03),gasket=lambda: plain(n,(.52,.54,.52),.5,.4),frost=lambda: frost(n),gold=lambda: metal(n,(.74,.56,.26),.24,.4),foil=lambda: metal(n,(.72,.70,.64),.34,.6),egg=lambda: shell(n,(.70,.44,.27)),egg2=lambda: shell(n,(.80,.72,.62)),butter=lambda: cream(n,(.90,.72,.30)),cheese=lambda: curd(n,(.86,.60,.17)),rind=lambda: plain(n,(.50,.21,.030),.42,.4,.002,.14),
            jam=lambda: sauce(n,(.30,.012,.010),.16),mustard=lambda: sauce(n,(.72,.42,.035),.30),pesto=lambda: sauce(n,(.105,.165,.030),.34),lentil=lambda: sauce(n,(.62,.335,.060),.42),tomato=lambda: fruit(n,(.56,.035,.014),(.60,.16,.02),.20,20.),citrus=lambda: fruit(n,COL['lemon'],(.36,.44,.05),.38,150.),orange=lambda: fruit(n,COL['orange']),salad=lambda: leafy(n),label=lambda: paper(n,(.80,.765,.67),0.),board=lambda: plain(n,(.80,.80,.775),.36,.45,.0015,.03),print1=lambda: plain(n,(.52,.060,.030),.38,.45,.0,.05),print2=lambda: plain(n,(.045,.085,.045),.38,.45,.0,.05),print3=lambda: plain(n,(.055,.170,.40),.36,.45,.0,.05),lidY=lambda: plain(n,(.80,.46,.022),.28,.5,.0015,.04),lidR=lambda: plain(n,(.55,.040,.022),.28,.5,.0015,.04),redpan=lambda: gloss(n,(.50,.030,.018)),bglass=lambda: tinted(n,(.10,.30,.085)),wine=lambda: plain(n,(.020,.030,.010),.08,.5))
        if k in f: return f[k]()
    if k=='oak': return wood(n,'oak',(1.,.88,.84),.48)
    if k=='walnut': return wood(n,'walnut',(.60,.50,.40),.36,coat=.3)
    if k=='pine': return wood(n,'oak',(1.34,1.16,1.12),.66,.7,1.6)
    if k in('steel','alu'): return metal(n,(.62,.61,.60) if k=='steel' else (.70,.70,.69),.24 if k=='steel' else .38)
    if k=='rubber': return rubber(n)
    if k=='paint': return carpaint(n,c)
    if k=='leather': return leather(n,c)
    if k=='soil': return soil(n)
    if k=='rope': return rope(n)
    if k=='bread': return bread(n)
    if k=='wax': return wax(n)
    if k=='carton': return card(n)
    if k=='tape': return tape(n)
    if k=='lacquer': return lacquer(n)
    if k=='ivory': return keys(n)
    if k=='mint': return enamel(n,c,.14,.9,.014,.08)
    if k=='enamel': return enamel(n,c,.22,.6,.002)
    if k=='poolw': return poolwater(n)
    if k=='poolb': return poolfloor(n)
    if k=='voile': return sheer(n,(.86,.85,.82),.34,.55,ext)
    if k=='tentc': return sheer(n,(.84,.72,.52),0.,.62)
    if k=='stripe': return None
    if k=='stem': return plain(n,c,.6,.3)
    if k=='orange' and b in('oranges','crateA','crateB','scatter','fridge'): return fruit(n,c)
    if k=='lemon' and b in('lemons','crateL','vase','vaseY','fridge') and b[:4]!='vase': return fruit(n,c,(.36,.44,.05),.38,150.)
    if b=='lemontree': return fruit(n,c,(.36,.44,.05),.38,150.)
    if b in('sheetA','sheetB','sheetC'): return cloth(n,c or COL['linen'],.42 if k in('linen','cotton') else .13,.75,.26,1.3,.10,.92,ext,.028,.8,.03)
    if b in('cloth',): return cloth(n,c,.06,.55,.26,1.2,.10,.9,ext,.026,1.,.03)
    if b=='hammock': return cloth(n,c,.20,.9,.55,1.6,.15,.93,ext,.04,0.,.07)
    if b=='deck': return cloth(n,c,.20,.5,.55,1.6,.15,.93,None,0.,0.,.06)
    if b=='bed': return cloth(n,c,0.,1.9 if k=='sage' else 1.25,.30,1.1,.28 if k=='sage' else .15,.94,None,0.,0.,.06,cs=5. if k=='sage' else 7.5)
    if b in('tent','basket'): return cloth(n,c,0.,1.1,.34,1.2,.2,.94)
    if b in('armchair','sofa'): return velvet(n,c) if k in('mustard','sage') else cloth(n,c,0.,1.1,.34,1.2,.2,.94)
    if b=='balloons': return latex(n,c) if k!='cotton' else latex(n,(.82,.80,.77))
    if b=='umb': return nylon(n,c,.56,trans=.10) if k not in('cotton',) else nylon(n,(.80,.79,.765),.56,trans=.22)
    if b=='parasol': return nylon(n,c,1.25,8,.34) if k in('coral','cotton') else plastic(n,c,.42) if k=='white' else clay(n,c,.5)
    if b=='garland': return cloth(n,c,.35,.5,.3,.8,.1,.9)
    if b=='towel': return terry(n,c)
    if b in('potL','potM','pot'): return clay(n,c,.46 if b=='potL' else .34) if k=='terra' else glaze(n,c)
    if b in('books','shelf') and k not in('glaze',): return (book(n,c,b=='books') if not (b=='shelf' and k in('zz',)) else None)
    if b=='records' and k!='black': return cover(n,c)
    if b in('records','player') and k=='black': return record(n) if b=='records' else plain(n,c,.34,.5)
    if b=='cake' and k in('cotton','coral'): return cream(n,c)
    if b=='ball': return ball(n,c)
    if b=='pool': return vinyl(n,c)
    if b in('bucketA','bucketB','bucket'): return plastic(n,c,.36,COL['cobalt'] if k=='white' else None,.27 if b!='bucketB' else .23)
    if k=='glaze': return enamel(n,(.83,.825,.80),.10,1.,.0,.05) if b=='tub' else glaze(n,c)
    if k=='cobalt' and b in('vase','vaseY','lemons','shelf','potS'): return glaze(n,c,.10,0.,.004,.9)
    if k=='paper': return paper(n,c)
    if b in('plane',): return paper(n,c,.22)
    if b=='rolled': return rope(n) if k=='rope' else cloth(n,c,0.,.2,.2,1.,.2,.95) if k=='cotton' else terry(n,c)
    if k=='red': return plastic(n,c,.40)
    if k=='black': return plain(n,c,.42,.4)
    if k=='milk': return plastic(n,c,.4)
    if b in('vase','vaseY'): return cloth(n,c,.35,.4,.2,.5,.1,.8)
    if c: return cloth(n,c,0.,.6)
    return None
