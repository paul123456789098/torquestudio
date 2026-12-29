# film kit: everything the shots are made of. Z is up, 1 unit = 20 cm.
import bpy,os,math,numpy as np
from mathutils import Vector,Matrix,Euler
HERE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
TEX=HERE+'tex/';DL=HERE+'dl/'
D=math.pi/180
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def link(o,parent=None):
    bpy.context.scene.collection.objects.link(o)
    if parent: o.parent=parent
    return o
# ---------------------------------------------------------------- node helpers
class E:
    def __init__(s,t,sock): s.t=t;s.s=sock
    def _m(s,op,b=None,c=None,clamp=False):
        n=s.t.nodes.new('ShaderNodeMath');n.operation=op;n.use_clamp=clamp;s.t.links.new(s.s,n.inputs[0])
        for i,x in((1,b),(2,c)):
            if x is None: continue
            if isinstance(x,E): s.t.links.new(x.s,n.inputs[i])
            else: n.inputs[i].default_value=x
        return E(s.t,n.outputs[0])
    def __add__(s,b): return s._m('ADD',b)
    __radd__=__add__
    def __sub__(s,b): return s._m('SUBTRACT',b)
    def __rsub__(s,b): return s._m('MULTIPLY',-1.)._m('ADD',b)
    def __mul__(s,b): return s._m('MULTIPLY',b)
    __rmul__=__mul__
    def __truediv__(s,b): return s._m('DIVIDE',b)
    def pow(s,b): return s._m('POWER',b)
    def max(s,b): return s._m('MAXIMUM',b)
    def min(s,b): return s._m('MINIMUM',b)
    def clamp(s): return s._m('ADD',0.,clamp=True)
    def exp(s): return s._m('EXPONENT')
    def step(s,a,b): # smoothstep
        n=s.t.nodes.new('ShaderNodeMapRange');n.interpolation_type='SMOOTHSTEP';s.t.links.new(s.s,n.inputs['Value'])
        for k,v in(('From Min',a),('From Max',b)):
            if isinstance(v,E): s.t.links.new(v.s,n.inputs[k])
            else: n.inputs[k].default_value=v
        return E(s.t,n.outputs[0])
class M:
    """material with short node syntax"""
    def __init__(s,name):
        s.m=bpy.data.materials.new(name);s.m.use_nodes=True;s.t=s.m.node_tree;s.t.nodes.clear()
        s.out=s.t.nodes.new('ShaderNodeOutputMaterial')
    def n(s,k,**kw):
        n=s.t.nodes.new(k)
        for a,b in kw.items(): setattr(n,a,b)
        return n
    def set(s,inp,v):
        if isinstance(v,E): s.t.links.new(v.s,inp)
        elif isinstance(v,bpy.types.NodeSocket): s.t.links.new(v,inp)
        else: inp.default_value=v
    def coord(s,k='Object'):
        if not hasattr(s,'tc'): s.tc=s.n('ShaderNodeTexCoord')
        return s.tc.outputs[k]
    def pos(s):
        if not hasattr(s,'geo'): s.geo=s.n('ShaderNodeNewGeometry')
        return s.geo.outputs['Position']
    def scale(s,v,k,loc=(0,0,0),rot=(0,0,0)):
        n=s.n('ShaderNodeMapping');s.t.links.new(v,n.inputs[0]);n.inputs['Scale'].default_value=k if isinstance(k,tuple) else (k,k,k);n.inputs['Location'].default_value=loc;n.inputs['Rotation'].default_value=rot;return n.outputs[0]
    def noise(s,v,sc,det=4,rough=.55,dist=0.,dim='3D'):
        n=s.n('ShaderNodeTexNoise',noise_dimensions=dim);s.t.links.new(v,n.inputs['Vector']);n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=det;n.inputs['Roughness'].default_value=rough;n.inputs['Distortion'].default_value=dist;return E(s.t,n.outputs[0])
    def img(s,path,v,color=False,proj='FLAT',blend=.25):
        i=bpy.data.images.load(path,check_existing=True)
        if not color: i.colorspace_settings.name='Non-Color'
        n=s.n('ShaderNodeTexImage',image=i,projection=proj);
        if proj=='BOX': n.projection_blend=blend
        s.t.links.new(v,n.inputs[0]);return n.outputs[0]
    def bw(s,c):
        n=s.n('ShaderNodeRGBToBW');s.t.links.new(c,n.inputs[0]);return E(s.t,n.outputs[0])
    def mix(s,f,a,b):
        n=s.n('ShaderNodeMix',data_type='RGBA');s.set(n.inputs[0],f);s.set(n.inputs[6],a);s.set(n.inputs[7],b);return n.outputs[2]
    def mulc(s,a,b):
        n=s.n('ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY');n.inputs[0].default_value=1.;s.set(n.inputs[6],a);s.set(n.inputs[7],b);return n.outputs[2]
    def bump(s,h,strength,dist=.01,normal=None):
        n=s.n('ShaderNodeBump');n.inputs['Strength'].default_value=strength;n.inputs['Distance'].default_value=dist;s.set(n.inputs['Height'],h)
        if normal is not None: s.t.links.new(normal,n.inputs['Normal'])
        return n.outputs[0]
    def ao(s,dist,inside=False,samples=6):
        n=s.n('ShaderNodeAmbientOcclusion',inside=inside,samples=samples);n.inputs['Distance'].default_value=dist;return E(s.t,n.outputs['AO'])
    def principled(s,**kw):
        b=s.n('ShaderNodeBsdfPrincipled')
        for k,v in kw.items(): s.set(b.inputs[k.replace('_',' ')],v)
        return b
    def done(s,sh): s.t.links.new(sh.outputs[0] if hasattr(sh,'outputs') else sh,s.out.inputs[0]);return s.m
# ---------------------------------------------------------------- materials
def paint(name='paint',col=((.22,.0030,.0135,1),(.42,.0085,.034,1)),wear=1.,coat=1.):
    """red enamel on cast steel: orange peel, wiped smears, hairline scratches, chips on the edges down to primer and steel, grime in the corners"""
    m=M(name);o=m.coord('Object');p=m.scale(o,1.)
    big=m.noise(p,1.7,5);c=m.mix(big.step(.32,.70),col[0],col[1])
    smear=m.bw(m.img(DL+'finger2_rough.jpg',m.scale(o,.55,rot=(.3,.2,.4)),proj='BOX'));imp=m.bw(m.img(DL+'imp3_1.jpg',m.scale(o,.8,rot=(.1,.5,.2)),proj='BOX'));scr=m.bw(m.img(DL+'scratch3_1.jpg',m.scale(o,.62,rot=(.2,.1,1.1)),proj='BOX'))
    # edge mask: the bevel normal differs from the true one on convex edges
    bv=m.n('ShaderNodeBevel',samples=6);bv.inputs['Radius'].default_value=.013;g=m.n('ShaderNodeNewGeometry');dt=m.n('ShaderNodeVectorMath',operation='DOT_PRODUCT');m.t.links.new(bv.outputs[0],dt.inputs[0]);m.t.links.new(g.outputs['Normal'],dt.inputs[1]);edge=(1.-E(m.t,dt.outputs['Value']))
    cavity=m.ao(.05);conv=m.ao(.03,inside=True)
    chipn=m.noise(p,34,7,.68);chipb=m.noise(p,5.5,3)
    chip=((edge*5.5+(1.-conv)*.55)*chipb.step(.40,.72)*1.5+chipn*.62).step(.86,.93)*wear
    spot=(m.noise(p,17,6,.7)*chipb.step(.50,.75)).step(.60,.635)*wear;chip=chip.max(spot)
    core=((chipn*.5+m.noise(p,60,5)*.5)).step(.50,.58)
    prim=(.030,.026,.030,1);steel=(.30,.285,.29,1);rust=(.105,.030,.012,1);under=m.mix(core,prim,m.mix(m.noise(p,24,6).step(.45,.62),steel,rust))
    dirt=(1.-cavity).step(.10,.75)*m.noise(p,7,6).step(.25,.70);c=m.mix(dirt*.75,c,(.020,.012,.014,1));c=m.mix(chip,c,under)
    met=chip*core*.85
    peel=m.noise(p,62,2,.5);n1=m.bump(peel,.055,.004);n1=m.bump((1.-chip),.75,.006,n1);n2=m.bump(scr,.10,.0015,n1)
    cr=((smear-.40)*.22+.030+imp*.03+scr*.16+dirt*.4)*coat;b=m.principled(Base_Color=c,Metallic=met,Roughness=(chip*.20+.30+dirt*.3).clamp(),Coat_Weight=(1.-chip).clamp(),Coat_Roughness=cr.max(.022).min(.6),Coat_IOR=1.52,Normal=n1)
    m.t.links.new(n2,b.inputs['Coat Normal']);return m.done(b)
def steel(name='steel',dark=1.):
    """machined dark steel that has lived outside"""
    m=M(name);o=m.coord('Object');sm=m.bw(m.img(DL+'finger2_rough.jpg',m.scale(o,.7,rot=(.6,.1,.9)),proj='BOX'));scr=m.bw(m.img(DL+'scratch3_1.jpg',m.scale(o,.9,rot=(.1,.8,.3)),proj='BOX'))
    cav=m.ao(.06);conv=m.ao(.025,inside=True);nn=m.noise(o,9,7,.62);rust=((1.-cav)*1.2+nn*.8).step(.86,1.16)
    c=m.mix(m.noise(o,3,4).step(.3,.7),(.085*dark,.078*dark,.090*dark,1),(.150*dark,.140*dark,.155*dark,1));c=m.mix((1.-conv).step(.06,.40)*.8,c,(.42,.40,.41,1));c=m.mix(rust*.75,c,(.080,.028,.013,1))
    b=m.principled(Base_Color=c,Metallic=(1.-rust*.8).clamp(),Roughness=((sm-.40)*.42+.27+scr*.18+rust*.35).clamp(),Normal=m.bump(scr,.18,.002,m.bump(m.noise(o,48,4),.10,.004)));return m.done(b)
def whitep(name='white'):
    m=M(name);o=m.coord('Object');cav=m.ao(.02);wear=(m.noise(o,40,7,.7)).step(.60,.66);sm=m.bw(m.img(DL+'finger2_rough.jpg',m.scale(o,.55,rot=(.3,.2,.4)),proj='BOX'))
    c=m.mix(m.noise(o,6,5).step(.35,.75)*.5,(.80,.78,.74,1),(.60,.56,.51,1));c=m.mix(wear*.85,c,(.24,.02,.02,1));return m.done(m.principled(Base_Color=c,Roughness=.42,Coat_Weight=.9,Coat_Roughness=((sm-.42)*.34+.06).max(.03),Normal=m.bump(m.noise(o,62,2),.10,.003)))
def gold(name='gold',rough=.20,col=(1.,.70,.33),scr_=1.):
    m=M(name);o=m.coord('Object');sm=m.bw(m.img(DL+'finger2_rough.jpg',m.scale(o,.35,rot=(.2,.3,.1)),proj='BOX'));scr=m.bw(m.img(DL+'scratch3_1.jpg',m.scale(o,.45),proj='BOX'));cav=m.ao(.10);d=(1.-cav).step(.12,.80)
    c=m.mix(d*.8,(*col,1),(.16,.075,.028,1));b=m.principled(Base_Color=c,Metallic=1.,Roughness=((sm-.42)*.40+rough+scr*(.22*scr_)+d*.25).max(.06).min(.8),Normal=m.bump(scr,.25*scr_,.004,m.bump(m.noise(o,22,5),.06,.01)));return m.done(b)
def water(name='water'):
    m=M(name);b=m.n('ShaderNodeBsdfGlass');b.inputs['IOR'].default_value=1.333;b.inputs['Roughness'].default_value=0.;b.inputs['Color'].default_value=(1,1,1,1)
    lp=m.n('ShaderNodeLightPath');tr=m.n('ShaderNodeBsdfTransparent');mx=m.n('ShaderNodeMixShader');m.t.links.new(lp.outputs['Is Shadow Ray'],mx.inputs[0]);m.t.links.new(b.outputs[0],mx.inputs[1]);m.t.links.new(tr.outputs[0],mx.inputs[2]);return m.done(mx)
def puddle(name='puddle'):
    """a sheet of water: what lies under it is seen, the sky is mirrored in it"""
    m=M(name);p=m.pos();h=m.noise(p,2.6,3,.5)*.6+m.noise(p,9.,2)*.10;nm=m.bump(h,.055,.05);fr=m.n('ShaderNodeFresnel');fr.inputs['IOR'].default_value=1.333;m.t.links.new(nm,fr.inputs['Normal']);gl=m.n('ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=.012;m.t.links.new(nm,gl.inputs['Normal']);tr=m.n('ShaderNodeBsdfTransparent');tr.inputs['Color'].default_value=(.50,.46,.52,1);mx=m.n('ShaderNodeMixShader');m.t.links.new(fr.outputs[0],mx.inputs[0]);m.t.links.new(tr.outputs[0],mx.inputs[1]);m.t.links.new(gl.outputs[0],mx.inputs[2]);return m.done(mx)
TILE=5.
def asphalt(name='asphalt'):
    m=M(name);p=m.pos();uv=m.scale(p,1./TILE);c=m.img(DL+'asph02_diff_4k.jpg',uv,color=True);r=m.bw(m.img(DL+'asph02_rough_4k.jpg',uv));nt=m.img(DL+'asph02_nor_4k.exr',uv);nm=m.n('ShaderNodeNormalMap');nm.inputs['Strength'].default_value=1.0;m.t.links.new(nt,nm.inputs['Color'])
    z=m.n('ShaderNodeSeparateXYZ');m.t.links.new(p,z.inputs[0]);wet=(1.-E(m.t,z.outputs[2]).step(.012,.085))*.75+m.noise(p,.55,4).step(.42,.62)*.45;wet=wet.clamp()
    c=m.mulc(c,m.mix(wet,(.62,.60,.66,1),(.20,.185,.215,1)));fine=m.noise(p,140,3,.6);n=m.bump(fine,.22,.004,nm.outputs[0])
    b=m.principled(Base_Color=c,Roughness=((r-.5)*.6+.52).clamp(),Coat_Weight=(wet*.95+.05).clamp(),Coat_Roughness=(.20-wet*.12+(fine-.5)*.08).max(.03),Coat_IOR=1.333,Normal=n);cn=m.bump(fine,.05,.002,None);nm2=m.n('ShaderNodeNormalMap');nm2.inputs['Strength'].default_value=.55;m.t.links.new(nt,nm2.inputs['Color']);m.t.links.new(nm2.outputs[0],b.inputs['Coat Normal']);return m.done(b)
def rope_mat(name='rope'):
    """hemp: fibres carry their distance along the cord in 's'; m['burn'] is where the fire is now"""
    m=M(name);a=m.n('ShaderNodeAttribute',attribute_name='s');v=m.n('ShaderNodeValue');v.name='burn';v.outputs[0].default_value=-9;d=E(m.t,a.outputs['Fac'])-E(m.t,v.outputs[0]);h=m.n('ShaderNodeHairInfo');rnd=E(m.t,h.outputs['Random'])
    c=m.mix(rnd,(.30,.205,.115,1),(.60,.46,.29,1));c=m.mix(1.-d.step(.02,.30+0.),c,(.050,.028,.014,1));c=m.mix(1.-d.step(.0,.07),c,(.006,.005,.005,1))
    b=m.principled(Base_Color=c,Roughness=.72,Sheen_Weight=.25,Sheen_Roughness=.5);em=m.n('ShaderNodeEmission');bb=m.n('ShaderNodeBlackbody');m.set(bb.inputs[0],((d*-26.).exp()*900+1150));m.t.links.new(bb.outputs[0],em.inputs[0]);m.set(em.inputs[1],((d*-40.).exp()*(rnd*1.3+.25)*85.).min(160.));ad=m.n('ShaderNodeAddShader');m.t.links.new(b.outputs[0],ad.inputs[0]);m.t.links.new(em.outputs[0],ad.inputs[1]);return m.done(ad)
def emit(name,col,k):
    m=M(name);e=m.n('ShaderNodeEmission');e.inputs[0].default_value=(*col,1);e.inputs[1].default_value=k;return m.done(e)
def spark_mat(name='sparks'):
    m=M(name);a=m.n('ShaderNodeAttribute',attribute_name='t');e=m.n('ShaderNodeEmission');bb=m.n('ShaderNodeBlackbody');x=E(m.t,a.outputs['Fac']);m.set(bb.inputs[0],(1.-x)*1500+1500);m.t.links.new(bb.outputs[0],e.inputs[0]);m.set(e.inputs[1],((1.-x).pow(2.6)*300));return m.done(e)
# ---------------------------------------------------------------- geometry
_mc={}
def mesh(k,mats,rotY=0.):
    """one of the precise parts; groups pick the material"""
    key=(k,round(rotY,5),tuple(sorted((a,b.name) for a,b in mats.items())))
    if key in _mc: return bpy.data.objects.new(k,_mc[key])
    z=np.load(TEX+k+'.npz');P=z['P'].astype(np.float64);N=z['N'].astype(np.float64);G=z['G'].astype(int);I=z['I'].astype(np.int64)
    if rotY: c,s=math.cos(rotY),math.sin(rotY);R=np.array([[c,0,s],[0,1,0],[-s,0,c]]);P=P@R.T;N=N@R.T
    # mine is Y up
    P=np.stack([P[:,0],-P[:,2],P[:,1]],1);N=np.stack([N[:,0],-N[:,2],N[:,1]],1)
    me=raw_mesh(k,P,I,N);ids=sorted(set(G.tolist()));slot={}
    for g in ids: slot[g]=len(me.materials);me.materials.append(mats[g])
    me.polygons.foreach_set('material_index',np.array([slot[x] for x in G[I[:,0]]],np.int32));_mc[key]=me;return bpy.data.objects.new(k,me)
def raw_mesh(name,P,I,N=None):
    me=bpy.data.meshes.new(name);n=len(I);me.vertices.add(len(P));me.vertices.foreach_set('co',np.asarray(P,np.float32).ravel());me.loops.add(n*3);me.loops.foreach_set('vertex_index',np.asarray(I,np.int32).ravel());me.polygons.add(n);me.polygons.foreach_set('loop_start',np.arange(0,n*3,3,dtype=np.int32));me.polygons.foreach_set('use_smooth',np.ones(n,bool));me.update(calc_edges=True)
    if N is not None: me.normals_split_custom_set_from_vertices(np.asarray(N,np.float32))
    return me
_h=None
def height(x,y):
    """asphalt relief at world points, from the scan"""
    global _h
    if _h is None: _h=np.load(TEX+'asph_h.npy').astype(np.float32)
    n=_h.shape[0];u=(x/TILE%1.)*n;v=((1.-y/TILE)%1.)*n;i=np.floor(u).astype(int);j=np.floor(v).astype(int);fu=u-i;fv=v-j;i0=i%n;i1=(i+1)%n;j0=j%n;j1=(j+1)%n
    return (_h[j0,i0]*(1-fu)+_h[j0,i1]*fu)*(1-fv)+(_h[j1,i0]*(1-fu)+_h[j1,i1]*fu)*fv
def vnoise(x,y,sc,seed=0):
    x=x*sc+seed*17.13;y=y*sc-seed*9.7;i=np.floor(x).astype(int);j=np.floor(y).astype(int);fx=x-i;fy=y-j;fx=fx*fx*fx*(fx*(fx*6-15)+10);fy=fy*fy*fy*(fy*(fy*6-15)+10)
    def H(a,b): q=(a*374761393+b*668265263+seed*1442695)&0xffffffff;q=((q^(q>>13))*1274126177)&0xffffffff;return ((q^(q>>16))&0xffff)/65535.
    return (H(i,j)*(1-fx)+H(i+1,j)*fx)*(1-fy)+(H(i,j+1)*(1-fx)+H(i+1,j+1)*fx)*fy
def fbm(x,y,sc,o=4,seed=0):
    s=0.;a=.5;t=0.
    for k in range(o): s=s+a*vnoise(x,y,sc*2**k,seed+k*3);t+=a;a*=.5
    return s/t
# puddles: centre x,y, half sizes, depth
PUD=[(.55,-2.35,2.05,.78,.085),(-2.9,-1.75,1.05,.42,.06),(3.6,-.6,1.2,.5,.07),(-1.2,2.2,2.4,.8,.07),(2.6,2.9,2.2,.7,.07),(-3.4,-4.6,1.4,.6,.06),(2.1,-4.9,1.2,.5,.06)]
RELIEF=.062
def ground_z(x,y,pud=PUD):
    h=(height(x,y)-.627)*RELIEF;b=.030+(fbm(x,y,.35,3,5)-.5)*.060
    for cx,cy,a,c,dp in pud:
        wx=x+(fbm(x,y,1.3,3,11)-.5)*.9;wy=y+(fbm(x,y,1.3,3,23)-.5)*.7;r=np.sqrt(((wx-cx)/a)**2+((wy-cy)/c)**2);b=b-dp*np.clip(1.25-r,0,1)**.8
    return b+h
def ground(x0=-5.5,x1=5.5,y0=-6.2,y1=5.,step=.011,mat=None,wat=None,pud=PUD,rings=None):
    nx=int((x1-x0)/step)+1;ny=int((y1-y0)/step)+1;xs=np.linspace(x0,x1,nx);ys=np.linspace(y0,y1,ny);X,Y=np.meshgrid(xs,ys);Z=np.empty_like(X)
    for j in range(0,ny,128): Z[j:j+128]=ground_z(X[j:j+128],Y[j:j+128],pud)
    P=np.stack([X.ravel(),Y.ravel(),Z.ravel()],1);a=(np.arange(ny-1)[:,None]*nx+np.arange(nx-1)[None]).ravel();I=np.concatenate([np.stack([a,a+1,a+nx+1],1),np.stack([a,a+nx+1,a+nx],1)]);me=raw_mesh('ground',P,I);me.materials.append(mat);g=link(bpy.data.objects.new('ground',me))
    # the rest of the street, coarse
    rings=[]
    def quad(a,b,c,d,nm,z,m2,sub=1):
        n=sub;u=np.linspace(0,1,n+1);U,V=np.meshgrid(u,u);X=a+(b-a)*U;Y=c+(d-c)*V;Q=np.stack([X.ravel(),Y.ravel(),np.full(X.size,z) if np.isscalar(z) else z(X,Y).ravel()],1);k=(np.arange(n)[:,None]*(n+1)+np.arange(n)[None]).ravel();J=np.concatenate([np.stack([k,k+1,k+n+2],1),np.stack([k,k+n+2,k+n+1],1)]);q=raw_mesh(nm,Q,J);q.materials.append(m2);return link(bpy.data.objects.new(nm,q))
    zf=lambda X,Y:ground_z(X,Y,pud)
    quad(x1,40,-12,40,'far_r',zf,mat,500);quad(-40,x0,-12,40,'far_l',zf,mat,500);quad(x0,x1,y1,40,'far_b',zf,mat,500);quad(x0,x1,-14,y0,'far_f',zf,mat,300)
    if rings is None: quad(-40,40,-14,40,'water',0.,wat);return g
    X0,X1,Y0,Y1=-2.6,3.4,-3.6,-1.0;quad(-40,40,Y1,40,'water',0.,wat);quad(-40,40,-14,Y0,'water',0.,wat);quad(-40,X0,Y0,Y1,'water',0.,wat);quad(X1,40,Y0,Y1,'water',0.,wat)
    nx=int((X1-X0)/.007);ny=int((Y1-Y0)/.007);X,Y=np.meshgrid(np.linspace(X0,X1,nx),np.linspace(Y0,Y1,ny));Z=np.zeros_like(X)
    for cx,cy,r0,am in rings: r=np.hypot(X-cx,Y-cy);w=.022+r0*.10;Z+=am*np.exp(-((r-r0)/w)**2)*np.cos((r-r0)*6.283/.034)*np.clip(1.2-r0*1.6,.15,1)
    e=np.clip(np.minimum(np.minimum(X-X0,X1-X),np.minimum(Y-Y0,Y1-Y))/.1,0,1);Z*=e;P=np.stack([X.ravel(),Y.ravel(),Z.ravel()],1);k=(np.arange(ny-1)[:,None]*nx+np.arange(nx-1)[None]).ravel();J=np.concatenate([np.stack([k,k+1,k+nx+1],1),np.stack([k,k+nx+1,k+nx],1)]);q=raw_mesh('ripples',P,J);q.materials.append(wat);link(bpy.data.objects.new('ripples',q));return g
def bomb(mats,at,rot=(.06,-.16,-.22),R=.735,parent=None,glow=None):
    """the shell on its place; returns the empty that carries it"""
    e=link(bpy.data.objects.new('bomb',None),parent);q=Euler(rot,'XYZ').to_matrix()
    # rotation given for Y up, order ZYX there
    A=Matrix.Rotation(rot[2],3,'Z')@Matrix.Rotation(rot[1],3,'Y')@Matrix.Rotation(rot[0],3,'X');C=Matrix(((1,0,0),(0,0,-1),(0,1,0)));e.matrix_world=Matrix.Translation(at)@(C@A@C.transposed()).to_4x4()@Matrix.Scale(R,4);ps=[]
    def add(k,ry=0.): o=link(mesh(k,mats,ry),e);o.parent=e;ps.append(o);return o
    add('p_front');w0=(46+268/12)*D
    for i in range(6): add('p_mid',w0+i*268/6*D)
    for i in range(8): add('p_up',i*math.pi/4);add('p_low',i*math.pi/4)
    for k in('neck','plug','badge'): add(k)
    e['parts']=len(ps);return e,ps
def letter(k,mats,x,z,ry,s=1.,y=0.):
    o=link(mesh(k,mats));o.matrix_world=Matrix.Translation((x,-z,y))@Matrix.Rotation(ry,4,'Z')@Matrix.Scale(s,4);return o
def world_tris(objs):
    """triangles of the objects in world space with their normals"""
    A=[];Nn=[]
    for o in objs:
        me=o.data;me.calc_loop_triangles();n=len(me.vertices);nt=len(me.loop_triangles);co=np.empty(n*3,np.float32);me.vertices.foreach_get('co',co);co=co.reshape(-1,3);tri=np.empty(nt*3,np.int32);me.loop_triangles.foreach_get('vertices',tri);tri=tri.reshape(-1,3);lo=np.empty(nt*3,np.int32);me.loop_triangles.foreach_get('loops',lo);M4=np.array(o.matrix_world);w=co@M4[:3,:3].T+M4[:3,3];nm=np.empty(len(me.loops)*3,np.float32);me.corner_normals.foreach_get('vector',nm);nm=nm.reshape(-1,3)[lo].reshape(-1,3,3)@np.linalg.inv(M4[:3,:3]);nm/=np.linalg.norm(nm,axis=2,keepdims=True)+1e-9;A.append(w[tri]);Nn.append(nm)
    return np.concatenate(A),np.concatenate(Nn)
def drops(objs,count,mat,seed=3,rmin=.0022,rmax=.016,face=None,view=None):
    """rain that has beaded up on the paint"""
    R=np.random.default_rng(seed);T,Nn=world_tris(objs);e1=T[:,1]-T[:,0];e2=T[:,2]-T[:,0];cr=np.cross(e1,e2);ar=np.linalg.norm(cr,axis=1)/2;fn=Nn.mean(1);up=fn[:,2]
    w=ar*np.clip(.35+up*.9+np.clip(1-np.abs(up),0,1)*.75,0,2)
    if view is not None: c=T.mean(1);d=np.asarray(view)-c;d/=np.linalg.norm(d,axis=1,keepdims=True);w=w*((d*fn).sum(1)>-.12)
    w=w/w.sum();k=R.choice(len(w),count,p=w);u=R.random(count);v=R.random(count);s=u+v>1;u[s]=1-u[s];v[s]=1-v[s];p=T[k,0]+u[:,None]*e1[k]+v[:,None]*e2[k];n=Nn[k,0]*(1-u-v)[:,None]+Nn[k,1]*u[:,None]+Nn[k,2]*v[:,None];n/=np.linalg.norm(n,axis=1,keepdims=True)
    r=rmin*(rmax/rmin)**(R.random(count)**2.6);# big drops drink the small ones around them
    order=np.argsort(-r);from scipy.spatial import cKDTree;tr=cKDTree(p);alive=np.ones(count,bool)
    for i in order:
        if not alive[i]: continue
        if r[i]<rmin*1.8: break
        for j in tr.query_ball_point(p[i],r[i]*1.55):
            if j!=i and r[j]<=r[i]: alive[j]=False
    p,n,r=p[alive],n[alive],r[alive];count=len(r)
    out=[]
    big=r>rmin*2.3
    for sel,(na,nb) in((big,(12,6)),(~big,(7,3))):
        if sel.any(): out.append(_caps(p[sel],n[sel],r[sel],na,nb,R,rmin,rmax,mat))
    return out
def _caps(p,n,r,na,nb,R,rmin,rmax,mat):
    count=len(r)
    a=np.arange(na)/na*2*np.pi;ph=np.linspace(0,1,nb+1)[1:]
    # cap profile: contact angle about 75 degrees
    ca=72*D;th=ph*ca;rr=np.sin(th)/np.sin(ca);zz=(np.cos(th)-np.cos(ca))/np.sin(ca);L=[[0,0,(1-np.cos(ca))/np.sin(ca)]]+[[rr[i]*np.cos(q),rr[i]*np.sin(q),zz[i]] for i in range(nb) for q in a];L=np.array(L);LN=[[0,0,1]]+[[np.sin(th[i])*np.cos(q),np.sin(th[i])*np.sin(q),np.cos(th[i])] for i in range(nb) for q in a];LN=np.array(LN)
    F=[[0,1+i,1+(i+1)%na] for i in range(na)]
    for b in range(nb-1):
        for i in range(na): A0=1+b*na+i;A1=1+b*na+(i+1)%na;B0=A0+na;B1=A1+na;F+=[[A0,B0,B1],[A0,B1,A1]]
    F=np.array(F);g=np.array([0,0,-1.]);t=g-n*(n@g)[:,None];tl=np.linalg.norm(t,axis=1);side=np.cross(n,np.where(tl[:,None]>.05,t,np.array([1,0,.01])));side/=np.linalg.norm(side,axis=1,keepdims=True);dn=np.cross(side,n);dn*=np.sign((dn@g)+1e-6)[:,None]
    st=1+np.clip(tl,0,1)*(.10+.9*np.clip((r-rmin*2)/(rmax),0,1))*R.random(count);wob=1+(R.random((count,1))-.5)*.16;hz=.78+R.random(count)*.30
    P=(p-n*r[:,None]*.03)[:,None]+(side*r[:,None])[:,None]*L[None,:,0:1]*wob[:,:,None]+(dn*(r*st)[:,None])[:,None]*L[None,:,1:2]+(n*(r*hz)[:,None])[:,None]*L[None,:,2:3]
    N=side[:,None]*LN[None,:,0:1]+(dn/st[:,None])[:,None]*LN[None,:,1:2]+(n/hz[:,None])[:,None]*LN[None,:,2:3];N/=np.linalg.norm(N,axis=2,keepdims=True);nv=len(L);I=(F[None]+(np.arange(count)*nv)[:,None,None]).reshape(-1,3);nn=np.cross(P.reshape(-1,3)[I[0,1]]-P.reshape(-1,3)[I[0,0]],P.reshape(-1,3)[I[0,2]]-P.reshape(-1,3)[I[0,0]])
    if nn@N.reshape(-1,3)[I[0,0]]<0: I=I[:,::-1]
    me=raw_mesh('drops',P.reshape(-1,3),I,N.reshape(-1,3));me.materials.append(mat);return link(bpy.data.objects.new('drops',me))
def path(points,step=.01):
    """smooth curve through the points, even steps; returns positions, tangents, two normals, lengths"""
    from scipy.interpolate import CubicSpline
    q=np.array(points,float);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1)**.5)];cs=CubicSpline(d,q);t=np.linspace(0,d[-1],6000);c=cs(t);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))];n=int(s[-1]/step)+1;S=np.linspace(0,s[-1],n);C=np.stack([np.interp(S,s,c[:,i]) for i in range(3)],1);Tn=np.gradient(C,axis=0);Tn/=np.linalg.norm(Tn,axis=1,keepdims=True)
    U=np.empty_like(Tn);u=np.cross(Tn[0],[0,0,1.] if abs(Tn[0,2])<.9 else [1.,0,0]);u/=np.linalg.norm(u)
    for i in range(n): u=u-Tn[i]*(u@Tn[i]);u/=np.linalg.norm(u);U[i]=u
    return C,Tn,U,np.cross(Tn,U),S
def curves(name,strands,radii,mat,attrs=None):
    """hair curves from a list of point arrays"""
    c=bpy.data.hair_curves.new(name);n=[len(a) for a in strands];c.add_curves(n);P=np.concatenate(strands).astype(np.float32);c.points.foreach_set('position',P.ravel()) if hasattr(c.points[0],'position') else c.attributes['position'].data.foreach_set('vector',P.ravel())
    r=c.attributes.get('radius') or c.attributes.new('radius','FLOAT','POINT');r.data.foreach_set('value',np.concatenate(radii).astype(np.float32))
    for k,v in(attrs or{}).items(): a=c.attributes.new(k,'FLOAT','POINT');a.data.foreach_set('value',np.concatenate(v).astype(np.float32))
    c.materials.append(mat);return link(bpy.data.objects.new(name,c))
def rope(points,R=.045,mat=None,burn=None,seed=5,yarns=34,fuzz=900):
    """three strands of fibres twisted together, loose hairs all over; burnt part is gone"""
    C,Tn,U,W,S=path(points,.010);rg=np.random.default_rng(seed);L=S[-1];pit=R*7.2;st=[];ra=[];at=[];i0=0 if burn is None else int(np.searchsorted(S,burn))
    lay=lambda ang,rad:C+(U*np.cos(ang)[:,None]+W*np.sin(ang)[:,None])*rad[:,None]
    for k in range(3):
        a=S/pit*2*np.pi+k*2*np.pi/3;ce=lay(a,np.full(len(S),R*.52));dr=U*np.cos(a)[:,None]+W*np.sin(a)[:,None];tg=-U*np.sin(a)[:,None]+W*np.cos(a)[:,None]
        for j in range(yarns):
            q=rg.random();rr=R*.47*math.sqrt(q);b=rg.random()*6.283-S/(pit*.66)*2*np.pi;w=1+.10*np.interp(S,np.linspace(0,L,int(L*14)+4),rg.normal(size=int(L*14)+4));pt=ce+(dr*np.cos(b)[:,None]+tg*np.sin(b)[:,None])*(rr*w)[:,None]
            e=i0+int(abs(rg.normal())*1.6);pt=pt[e:]
            if len(pt)<4: continue
            st.append(pt);ra.append(np.full(len(pt),R*(.058+.03*rg.random())));at.append(S[e:])
    nf=int(fuzz*L)
    for j in range(nf):
        i=rg.integers(i0+2,len(S)-2);a=rg.random()*6.283;o=U[i]*math.cos(a)+W[i]*math.sin(a);l=R*(.35+1.5*rg.random()**2.2);dirn=o*(.35+.9*rg.random())+Tn[i]*rg.normal()*.9+(W[i]*math.cos(a)-U[i]*math.sin(a))*rg.normal()*.6;dirn/=np.linalg.norm(dirn);cv=rg.normal(size=3)*.55;t=np.linspace(0,1,6)[:,None];pt=C[i]+o*R*.80+dirn*l*t+cv*l*t*t*.5-np.array([0,0,.25])*l*t*t;st.append(pt);ra.append(np.linspace(R*.030,R*.012,6));at.append(np.full(6,S[i]))
    ob=curves('rope',st,ra,mat,{'s':at})
    if burn is not None: mat.node_tree.nodes['burn'].outputs[0].default_value=burn
    return ob,(C,Tn,U,W,S)
def sparks(at,dirn,n,mat,seed=1,shut=1/48,speed=(1.2,9.),g=9.81*5,spread=1.,R=.0042,life=.38):
    """streaks of burning powder as the shutter sees them; speed in units per second"""
    rg=np.random.default_rng(seed);st=[];ra=[];at_=[];dirn=np.asarray(dirn,float);dirn/=np.linalg.norm(dirn)
    for i in range(n):
        v=rg.normal(size=3);v/=np.linalg.norm(v);v=v*spread+dirn*.75;v/=np.linalg.norm(v);sp=speed[0]+(speed[1]-speed[0])*rg.random()**2.4;lf=life*(.35+.9*rg.random());a=rg.random()*lf;dr=.7+1.5*rg.random();t=np.linspace(a,a+shut*(.6+.7*rg.random()),7);k=(1-np.exp(-dr*t))/dr;p=np.asarray(at)+v*sp*k[:,None]-np.array([0,0,.5*g])*(t*t)[:,None]
        z=p[:,2];p[:,2]=np.where(z<.02,.02+(.02-z)*.35,z);st.append(p);ra.append(np.linspace(.35,1.,7)*R*(.5+rg.random()));at_.append(np.full(7,min(1.,a/lf)))
    return curves('sparks',st,ra,mat,{'t':at_})
# ---------------------------------------------------------------- light, camera, render
def world(path,k=1.,rot=0.,seen=1.):
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;t=w.node_tree;t.nodes.clear();o=t.nodes.new('ShaderNodeOutputWorld');bg=t.nodes.new('ShaderNodeBackground');tx=t.nodes.new('ShaderNodeTexEnvironment');tx.image=bpy.data.images.load(path);tc=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(0,0,rot);t.links.new(tc.outputs['Generated'],mp.inputs[0]);t.links.new(mp.outputs[0],tx.inputs[0]);t.links.new(tx.outputs[0],bg.inputs[0]);lp=t.nodes.new('ShaderNodeLightPath');df=E(t,lp.outputs['Is Diffuse Ray']);t.links.new((df*(k*(1-seen))+k*seen).s,bg.inputs[1]);t.links.new(bg.outputs[0],o.inputs[0]);w.cycles.sampling_method='MANUAL';w.cycles.sample_map_resolution=1024;return w
def area(at,to,w,h,col,k,name='area',group=None,cam=False):
    d=bpy.data.lights.new(name,'AREA');d.shape='RECTANGLE';d.size=w;d.size_y=h;d.color=col;d.energy=k*math.pi*w*h;o=link(bpy.data.objects.new(name,d));z=(Vector(at)-Vector(to)).normalized();x=Vector((0,0,1)).cross(z);x=x.normalized() if x.length>1e-4 else Vector((1,0,0));y=z.cross(x);M4=Matrix((x,y,z)).transposed().to_4x4();M4.translation=Vector(at);o.matrix_world=M4;o.visible_camera=cam
    if group: o.lightgroup=group
    return o
def point(at,col,k,r=.02,name='point',group=None):
    d=bpy.data.lights.new(name,'POINT');d.shadow_soft_size=r;d.color=col;d.energy=k;o=link(bpy.data.objects.new(name,d));o.location=at;o.visible_camera=False
    if group: o.lightgroup=group
    return o
def camera(at,to,fovv,w,h,focus=None,ap=.10,blades=9,ratio=1.,roll=0.,clip=.02):
    """ap: diameter of the entrance pupil in units"""
    c=bpy.data.cameras.new('cam');c.sensor_fit='VERTICAL';c.sensor_height=24;c.lens=12/math.tan(fovv*D/2);c.clip_start=clip;c.clip_end=500;o=link(bpy.data.objects.new('cam',c));z=(Vector(at)-Vector(to)).normalized();x=Vector((0,0,1)).cross(z).normalized();y=z.cross(x);M4=Matrix((x,y,z)).transposed().to_4x4()@Matrix.Rotation(roll,4,'Z');M4.translation=Vector(at);o.matrix_world=M4
    if focus: c.dof.use_dof=True;c.dof.focus_distance=focus;c.dof.aperture_fstop=c.lens/1000/ap;c.dof.aperture_blades=blades;c.dof.aperture_ratio=ratio;c.dof.aperture_rotation=.2
    s=bpy.context.scene;s.camera=o;s.render.resolution_x=w;s.render.resolution_y=h;s.render.resolution_percentage=100;return o
def render(path,spp=64,device='CPU',thr=.02,border=None,half=True,bounces=8,z=True,groups=None,aov=(),dn=True,mist=0):
    """groups: names of light groups to keep apart (denoised later, outside)"""
    s=bpy.context.scene;vl=s.view_layers[0];vl.use_pass_z=z;s.render.engine='CYCLES';c=s.cycles
    if mist: vl.use_pass_mist=True;ms=s.world.mist_settings;ms.start=0.;ms.depth=mist;ms.falloff='LINEAR'
    if device!='CPU':
        p=bpy.context.preferences.addons['cycles'].preferences;p.compute_device_type=device;p.get_devices()
        for d in p.devices: d.use=(d.type==device)
        c.device='GPU'
    if not dn: vl.cycles.denoising_store_passes=True
    if groups:
        have={g.name for g in vl.lightgroups}
        for g in groups:
            if g not in have: vl.lightgroups.add(name=g)
        vl.cycles.denoising_store_passes=True
    c.samples=spp;c.use_adaptive_sampling=True;c.adaptive_threshold=thr;c.use_denoising=dn;c.denoiser='OPENIMAGEDENOISE';c.denoising_input_passes='RGB_ALBEDO_NORMAL'
    try: c.denoising_use_gpu=device!='CPU'
    except Exception: pass
    c.max_bounces=bounces;c.glossy_bounces=min(6,bounces);c.transmission_bounces=min(8,bounces);c.transparent_max_bounces=12 if bounces>5 else 8;c.diffuse_bounces=3 if bounces>5 else 2;c.sample_clamp_indirect=8;c.caustics_reflective=False;c.caustics_refractive=False;c.blur_glossy=.4;c.use_light_tree=True
    s.view_settings.view_transform='Standard';s.render.use_persistent_data=True
    if border: s.render.use_border=True;s.render.use_crop_to_border=False;s.render.border_min_x,s.render.border_min_y,s.render.border_max_x,s.render.border_max_y=border
    im=s.render.image_settings;ml=z or groups
    try: im.media_type='MULTI_LAYER_IMAGE' if ml else 'IMAGE'
    except Exception: pass
    im.file_format='OPEN_EXR_MULTILAYER' if ml else 'OPEN_EXR';im.color_depth='16';im.exr_codec='ZIP';s.render.filepath=path;bpy.ops.render.render(write_still=True)
