# every shot of the film: set, sun, camera path. SHOT(t) gives the camera at a point of the path
import sys,os
sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_obragris/film3/') if sys.platform=='darwin' else '/home/claude/og/film/bl')
from fl import *
def water(name='water',live=False,deep=(.105,.112,.100)):
    m=M(name)
    if live: s=m.n('ShaderNodeBsdfDiffuse'); s.inputs[0].default_value=(*deep,1); m.l(s.outputs[0],m.o.inputs['Surface']); return m.m
    tr=m.n('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(.80,.86,.84,1); g=m.n('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=0.; f=m.n('ShaderNodeFresnel'); f.inputs['IOR'].default_value=1.33
    nz=m.n('ShaderNodeTexNoise'); gm=m.n('ShaderNodeNewGeometry'); mp=m.n('ShaderNodeMapping'); m.l(gm.outputs['Position'],mp.inputs[0]); mp.inputs['Scale'].default_value=(1.1,.45,1); m.l(mp.outputs[0],nz.inputs['Vector']); nz.inputs['Scale'].default_value=1.; nz.inputs['Detail'].default_value=2.; b=m.n('ShaderNodeBump'); b.inputs['Distance'].default_value=.012; b.inputs['Strength'].default_value=1.; m.l(nz.outputs[0],b.inputs['Height']); m.l(b.outputs[0],g.inputs['Normal']); m.l(b.outputs[0],f.inputs['Normal'])
    x=m.n('ShaderNodeMixShader'); m.l(f.outputs[0],x.inputs[0]); m.l(tr.outputs[0],x.inputs[1]); m.l(g.outputs[0],x.inputs[2]); m.l(x.outputs[0],m.o.inputs['Surface']); return m.m
def mats(live=False):
    import fl; d={k:concrete(k,None,1,1) for k in fl.CLEAN if k not in('floor','cf','ribd2')}
    for k in('floor','cf'): d[k]=concrete(k,None,1,1) if live or k=='cf' else mirror(k,fl.CLEAN[k])
    d.update(sand=flat('sand',(.42,.36,.28)),soil=flat('soil',(.075,.060,.046),.95,.1),water=water(live=live)); return d
def lerp(a,b,t): return a+(b-a)*t
def ss(a,b,x): t=min(1,max(0,(x-a)/(b-a))); return t*t*(3-2*t)
XI=9.2475
SUN={'court':(16,214),'hall':(36,14),'slit':(54,68),'well':(72,200)}
PX,PZ,OW,OH,CW,DP,NC,NR=9.0,5.6,8.0,4.6,1.0,5.8,6,4
def bay(i):
    r=i//NC; c=i%NC; c=c if r%2==0 else NC-1-c; return -NC*PX/2+PX*(c+.5),CW+PZ*(NR-1-r)
# hour: height of the sun, its side (+ from the right), strength, colour, sky strength
DAY={6:(1.3,42,4.0,(1.,.44,.19),.10),7:(4.6,37,7.5,(1.,.60,.31),.12),8:(9.0,34,10.5,(1.,.72,.45),.15),9:(13.5,31,13.,(1.,.80,.58),.17),10:(18,27,14.,(1.,.86,.68),.19),11:(22,20,15.,(1.,.90,.76),.20),12:(25,10,15.5,(1.,.92,.80),.21),13:(26,-7,15.5,(1.,.92,.80),.21),14:(23,-17,15.,(1.,.90,.76),.20),15:(19,-24,14.,(1.,.87,.70),.19),16:(15,-29,13.,(1.,.82,.61),.17),17:(10.5,-33,11.5,(1.,.74,.48),.15),18:(6.2,-37,9.,(1.,.62,.33),.13),19:(2.2,-41,5.5,(1.,.44,.18),.11)}
def hour(h):
    if h in DAY: el,ph,st,co,sk=DAY[h]; sun(el,180-ph,st,co); sky(max(el,1.5),180-ph,sk,sat=.62); return el,180-ph
    c,k={20:((.22,.31,.56),1.5),21:((.17,.23,.41),1.4),22:((.13,.19,.38),.80),23:((.15,.20,.35),1.5),0:((.15,.20,.34),2.6),1:((.15,.20,.34),2.4),2:((.15,.19,.32),2.4),3:((.15,.20,.34),2.7),4:((.16,.21,.36),1.5),5:((.36,.39,.55),3.6)}[h]
    w=bpy.context.scene.world or bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; t=w.node_tree; t.nodes.clear(); o=t.nodes.new('ShaderNodeOutputWorld'); b=t.nodes.new('ShaderNodeBackground'); g=t.nodes.new('ShaderNodeTexGradient'); r=t.nodes.new('ShaderNodeValToRGB'); tc=t.nodes.new('ShaderNodeTexCoord'); mp=t.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,math.pi/2,0); t.links.new(tc.outputs['Generated'],mp.inputs[0]); t.links.new(mp.outputs[0],g.inputs[0]); t.links.new(g.outputs[0],r.inputs[0]); hz=(1.5,1.05,.85) if h in (5,20) else (1.25,1.15,1.05); r.color_ramp.elements[0].color=(*[a*q for a,q in zip(c,hz)],1); r.color_ramp.elements[1].position=.6; r.color_ramp.elements[1].color=(*c,1); t.links.new(r.outputs[0],b.inputs[0]); b.inputs[1].default_value=k; t.links.new(b.outputs[0],o.inputs[0]); return None
def cams(shot,t):
    """position, look direction (unit), hfov, roll"""
    if shot=='hall':
        # t 0: the first screen, low over the water, a lens shifted up as for buildings. then across the hall and through the I
        y=lerp(-32.2,.2,t**1.12); x=lerp(0.,XI,ss(.06,.66,t)); z=lerp(1.75,4.5,ss(.10,.86,t)); lx=lerp(0.,XI,ss(0,.58,t)); lz=lerp(1.75,4.62,ss(.06,.84,t)); return (x,y,z),Vector((lx-x,(6.-y),lz-z)).normalized(),lerp(69.,66.,ss(0,.6,t)),.0385*(1-ss(.02,.6,t))
    if shot=='hallf': return (0.,-26.,11.),Vector((0,7.,-11.)).normalized(),72.   # from above: the floor behind the ledge, which no frame of the flight sees
    if shot=='halle': return (0.,-31.,1.83),Vector((0,1,0)),69.
    if shot[:3]=='bay': x,z=bay(int(shot[3:])); return (x,-8.8,z+2.11),Vector((0,1,0)),59.1
    if shot=='court':
        z=lerp(-.6,11.8,t**.85); tilt=lerp(1.0,0.,ss(.02,.92,t)); return (0,-43.,z),Vector((0,math.cos(tilt),math.sin(tilt))).normalized(),66.
    if shot=='slit':
        # from inside the letter I to the first step on the floor of the well, one walk
        y=lerp(-1.3,50.,t); t=min(1.,max(0.,t)); z=lerp(2.2,1.75,ss(.1,1.,t)); x=lerp(.20,.0,ss(.55,.92,t)); up=.0207+.10*math.sin(math.pi*min(1,t*1.12)); return (x,y,z),Vector((-.13*math.sin(math.pi*min(1,t*1.08)),1,up)).normalized(),66.
    if shot=='wellx': return (0.,0.,31.5),Vector((0.,-.001,1.)).normalized(),98.   # straight up on the axis: the whole edge of the middle opening
    if shot=='welld': return (0.,-8.5,3.2),Vector((0.,math.cos(-.92),math.sin(-.92))).normalized(),90.   # down from the door: the floor that is seen from outside
    if shot=='wellv': return (.03,-17.5,1.80),Vector((0.,math.cos(.19),math.sin(.19))).normalized(),44.   # through the door, from where one stands before going in
    if shot=='wellu': return (0.,-8.5,1.95),Vector((0.,math.cos(.56),math.sin(.56))).normalized(),92.   # up from the door: the turns of the ribbon that are seen from outside
    if shot=='well':
        W=[(.33+.105*k,5.2,4.92+4.872*k,.24-.13*k,.085) for k in range(6)]
        r,z,yaw,tilt=path([(0,8.2,1.75,0,.0207),(.075,4.6,1.75,0,.20),(.135,.9,1.8,.0,1.36),(.19,.3,2.3,.05,1.50),(.265,3.2,3.9,.19,.62)]+W+[(.905,4.2,31.3,-.47,.50),(.935,2.6,32.6,-.495,.86),(.965,1.2,33.9,-.5,.98),(1.,0,35.9,-.5,1.0)],t); a=yaw*2*math.pi
        return (-r*math.sin(a),-r*math.cos(a),z),Vector((math.sin(a)*math.cos(tilt),math.cos(a)*math.cos(tilt),math.sin(tilt))),66.
# in the well the sun goes with the climb: it stands behind the lens, so every word has its discs of light. (how far, height, side)
SUNW=[(0.,72.,214.),(.19,73.,226.),(.33,75.,244.),(.435,72.,212.),(.54,69.,176.),(.645,64.,139.),(.75,56.,102.),(.855,43.,64.),(1.,37.,46.)]
def sunw(t): return path(SUNW,t)
def aim(el,az):
    for o in bpy.data.objects:
        if o.type=='LIGHT' and o.data.type=='SUN': o.rotation_euler=sundir(el,az).to_track_quat('Z','Y').to_euler()
def path(K,t):
    """smooth way through keyframes, no overshoot"""
    K=[tuple(map(float,k)) for k in K]; n=len(K); t=min(max(t,K[0][0]),K[-1][0]); i=max(0,min(n-2,next((k-1 for k in range(1,n) if K[k][0]>=t),n-2))); out=[]
    for c in range(1,len(K[0])):
        d=[(K[k+1][c]-K[k][c])/(K[k+1][0]-K[k][0]) for k in range(n-1)]
        def m(k):
            if k==0: return d[0]
            if k==n-1: return d[-1]
            if d[k-1]*d[k]<=0: return 0.
            h0,h1=K[k][0]-K[k-1][0],K[k+1][0]-K[k][0]; w1,w2=2*h1+h0,h1+2*h0; return (w1+w2)/(w1/d[k-1]+w2/d[k])
        h=K[i+1][0]-K[i][0]; u=(t-K[i][0])/h; a,b=K[i][c],K[i+1][c]; out.append((2*u**3-3*u*u+1)*a+(u**3-2*u*u+u)*h*m(i)+(3*u*u-2*u**3)*b+(u**3-u*u)*h*m(i+1))
    return out
_P={}
def reset():
    import fl,green; fl._im.clear(); _M2.clear(); _P.clear(); _S.clear(); green._l2.clear(); green._b2.clear(); green._lm.clear()
    for b in (bpy.data.meshes,bpy.data.materials,bpy.data.lights,bpy.data.cameras,bpy.data.images):
        for q in list(b):
            if q.users==0: b.remove(q)
def person(k,loc,turn=0.,cam=False,mat=None,sc=1.,cut=0.):
    d=_P.setdefault('d',np.load(GEO+'people.npz')); f=d['F_'+k]; f=f[d['V_'+k][f][:,:,2].mean(1)>cut] if cut else f; o=obj('p_'+k,mesh('p_'+k,d['V_'+k],f,None,True),mat or flat('cloth',(.05,.045,.04),.9,.1)); o.location=loc; o.rotation_euler=(0,0,math.radians(turn)); o.scale=(sc,)*3; o.visible_camera=cam; o.visible_glossy=cam; return o
_M2={}
def pm(k):
    """paints and cloths of the props"""
    if k in _M2: return _M2[k]
    def p(col,r=.6,sp=.5,metal=0.,sheen=0.,trans=0.,tex=None,sc=1.,bump=0.):
        m=M('p_'+k); s=m.n('ShaderNodeBsdfPrincipled'); s.inputs['Roughness'].default_value=r; s.inputs['Specular IOR Level'].default_value=sp; s.inputs['Metallic'].default_value=metal; s.inputs['Base Color'].default_value=(*col,1)
        if tex: t=m.tex(img(tex,False,SCAN),m.uv((sc,sc),(.2,.3),math.pi/2 if 'oak' in tex else 0.)); m.l(m.mix(1.,t,(*col,1),'MULTIPLY'),s.inputs['Base Color']); b=m.n('ShaderNodeBump'); b.inputs['Distance'].default_value=bump; m.l(t,b.inputs['Height']); m.l(b.outputs[0],s.inputs['Normal'])
        if trans:
            d=m.n('ShaderNodeBsdfTranslucent'); d.inputs[0].default_value=(*[min(1,c*1.0) for c in col],1); x=m.n('ShaderNodeMixShader'); x.inputs[0].default_value=trans; m.l(s.outputs[0],x.inputs[1]); m.l(d.outputs[0],x.inputs[2]); m.l(x.outputs[0],m.o.inputs['Surface'])
        else: m.l(s.outputs[0],m.o.inputs['Surface'])
        return m.m
    def glow(c,e): m=M('p_'+k); q=m.n('ShaderNodeEmission'); q.inputs[0].default_value=(*c,1); q.inputs[1].default_value=e; m.l(q.outputs[0],m.o.inputs['Surface']); return m.m
    def glassy(c,ior=1.45,thin=.0):
        m=M('p_'+k); g=m.n('ShaderNodeBsdfGlass'); g.inputs['Color'].default_value=(*c,1); g.inputs['Roughness'].default_value=0.; g.inputs['IOR'].default_value=ior; t=m.n('ShaderNodeBsdfTransparent'); t.inputs[0].default_value=(*[q**.5*.94 for q in c],1); l=m.n('ShaderNodeLightPath'); x=m.n('ShaderNodeMixShader'); m.l(m.math('MAXIMUM',l.outputs['Is Shadow Ray'],l.outputs['Is Diffuse Ray']),x.inputs[0]); m.l(g.outputs[0],x.inputs[1]); m.l(t.outputs[0],x.inputs[2]); m.l(x.outputs[0],m.o.inputs['Surface']); return m.m
    def sheer(c,see=.30,trans=.5):
        m=M('p_'+k); d=m.n('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value=(*c,1); t=m.n('ShaderNodeBsdfTranslucent'); t.inputs[0].default_value=(*c,1); q=m.n('ShaderNodeBsdfTransparent'); x=m.n('ShaderNodeMixShader'); x.inputs[0].default_value=trans; m.l(d.outputs[0],x.inputs[1]); m.l(t.outputs[0],x.inputs[2]); y=m.n('ShaderNodeMixShader'); y.inputs[0].default_value=see; m.l(x.outputs[0],y.inputs[1]); m.l(q.outputs[0],y.inputs[2]); m.l(y.outputs[0],m.o.inputs['Surface']); return m.m
    def pool():
        m=M('p_'+k); t=m.n('ShaderNodeBsdfTransparent'); t.inputs[0].default_value=(.60,.90,.95,1); g=m.n('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=0.; f=m.n('ShaderNodeFresnel'); f.inputs['IOR'].default_value=1.33; nz=m.n('ShaderNodeTexNoise'); gm=m.n('ShaderNodeNewGeometry'); m.l(gm.outputs['Position'],nz.inputs['Vector']); nz.inputs['Scale'].default_value=5.; b=m.n('ShaderNodeBump'); b.inputs['Distance'].default_value=.02; m.l(nz.outputs[0],b.inputs['Height']); m.l(b.outputs[0],g.inputs['Normal']); m.l(b.outputs[0],f.inputs['Normal']); x=m.n('ShaderNodeMixShader'); m.l(f.outputs[0],x.inputs[0]); m.l(t.outputs[0],x.inputs[1]); m.l(g.outputs[0],x.inputs[2]); m.l(x.outputs[0],m.o.inputs['Surface']); return m.m
    def stripe():
        m=M('p_'+k); u=m.n('ShaderNodeUVMap',uv_map='UV'); x=m.n('ShaderNodeSeparateXYZ'); m.l(u.outputs[0],x.inputs[0]); f=m.math('GREATER_THAN',m.math('FRACT',m.math('MULTIPLY',x.outputs[0],6.)),.5); s=m.n('ShaderNodeBsdfPrincipled'); m.l(m.mix(f,(.80,.78,.73,1),(.72,.15,.09,1)),s.inputs['Base Color']); s.inputs['Roughness'].default_value=.95; m.l(s.outputs[0],m.o.inputs['Surface']); return m.m
    OAK='oak_wood_planks_diff.jpg'; L_=LIT.get
    r=dict(oak=lambda: p((1.05,1.,.95),.55,.4,tex=OAK,sc=1.1,bump=.0006),walnut=lambda: p((.42,.32,.25),.42,.5,tex=OAK,sc=1.3,bump=.0004),pine=lambda: p((1.35,1.25,1.12),.7,.3,tex=OAK,sc=1.6,bump=.0006),steel=lambda: p((.62,.61,.60),.28,.5,1.),alu=lambda: p((.70,.70,.69),.42,.5,1.),rubber=lambda: p((.022,.021,.020),.75),paint=lambda: p((.040,.150,.135),.25,.5),leather=lambda: p((.20,.085,.035),.5),glaze=lambda: p((.80,.78,.73),.16,.5),red=lambda: p((.56,.035,.018),.38),linen=lambda: p((.80,.78,.74),.9,.2,trans=.42),canvas=lambda: p((.66,.54,.36),.9,.2,trans=.25),rope=lambda: p((.52,.41,.26),.9,.2),yellow=lambda: p((.88,.50,.03),.6,.3,trans=.35),black=lambda: p((.018,.017,.016),.42),enamel=lambda: p((.72,.70,.65),.28),paper=lambda: p((.76,.73,.67),.85,.2),
        cotton=lambda: p((.80,.785,.75),.92,.15),white=lambda: p((.82,.81,.79),.40,.45),sage=lambda: p((.235,.335,.225),.92,.15),sky=lambda: p((.245,.455,.690),.85,.2),coral=lambda: p((.740,.130,.070),.75,.25),lemon=lambda: p((.880,.560,.030),.55,.35),cobalt=lambda: p((.012,.060,.400),.42,.45),navy=lambda: p((.016,.030,.095),.85,.2),mustard=lambda: p((.600,.315,.022),.90,.15),mint=lambda: p((.36,.62,.52),.22,.5),orange=lambda: p((.880,.240,.008),.42,.4),terra=lambda: p((.520,.170,.075),.80,.2),soil=lambda: p((.050,.034,.024),.95,.1),stem=lambda: p((.085,.180,.040),.6,.3),bread=lambda: p((.560,.270,.075),.75,.25),ivory=lambda: p((.80,.77,.68),.25,.5),lacquer=lambda: p((.012,.012,.013),.05,.7),milk=lambda: p((.86,.85,.81),.35,.45),carton=lambda: p((.480,.305,.160),.85,.2),tape=lambda: p((.620,.450,.240),.30,.4),wax=lambda: p((.86,.81,.71),.55,.4,trans=.25),poolb=lambda: p((.070,.420,.600),.7,.3),
        cglass=lambda: glassy((.96,.985,.975)),gglass=lambda: glassy((.16,.42,.13)),voile=lambda: sheer((.86,.85,.82),.34,.55),tentc=lambda: sheer((.84,.72,.52),.0,.62),poolw=pool,stripe=stripe,
        bulb=lambda: glow((1,.62,.30),BULB[0]),bulb2=lambda: glow((1.,.66,.34),L_('bulb2',4.)),flame=lambda: glow((1.,.50,.16),L_('flame',30.)),fridgel=lambda: glow((.84,.94,1.),L_('fridge',7.)),paperlamp=lambda: glow((1.,.70,.40),L_('paper',5.)) if L_('paper') else sheer((.86,.84,.78),0.,.45))[k]()
    _M2[k]=r; return r
BULB=[60.]; LIT={}; LAN=(-1.15,1.2,1.0,10.); _mt={}
_S={}
def stuff_(p,k,ext,sm):
    """the substance of a painted part of a thing; the lights and the clear glass stay what they were"""
    import stuff; q=(p,k,sm)
    if q in _S:
        try: _S[q].name; return _S[q]
        except Exception: pass
    if p=='pages': m=stuff.paper('s_pages',(.74,.68,.56))
    elif p=='paperlamp': m=stuff.ricepaper('s_lamp',(.86,.84,.78),LIT.get('paper',0.))
    elif k=='shelf' and sm: m=stuff.clay('s_sh_t',stuff.COL['terra'],.2) if p=='terra' else stuff.ball('s_sh_'+p,stuff.COL[p],.065) if p in('lemon','coral') else stuff.glaze('s_sh_'+p,stuff.COL[p])
    elif p in('bulb','bulb2','flame','fridgel','cglass','gglass','sage' if k=='zz' else 'zz'): m=pm(p)
    else: m=stuff.make(p,k,ext) or pm(p)
    _S[q]=m; return m
def weld(me,smooth):
    if len(me.vertices)<260000: import bmesh; b=bmesh.new(); b.from_mesh(me); bmesh.ops.remove_doubles(b,verts=b.verts,dist=6e-5); b.to_mesh(me); b.free()
    if smooth: me.set_sharp_from_angle(angle=math.radians(42))
    return me
def put(k,loc,turn=0.,sc=1.,tilt=0.,cam=True,shadow=True,paint={}):
    if k in WOOL: return wool(k,loc,turn,sc)
    d=_P.setdefault('fr',np.load(GEO+'fridge.npz')) if k=='fridge' else _P.setdefault('q',np.load(GEO+'props6.npz')); out=[]
    for i,q in enumerate(d['names']):
        n,m,sm=str(q).split('|')
        if n!=k: continue
        V,F,U=d['V%d'%i],d['F%d'%i],d['U%d'%i]; ext=(float(U[:,0].min()),float(U[:,1].min()),float(U[:,0].max()),float(U[:,1].max())); me=mesh('q_'+k,V,F,U,sm=='1'); k in('sheetA','sheetB','sheetC','cloth','cloth1','curtainA','curtainB') or weld(me,sm=='1'); o=obj('q_%s_%s'%(k,m),me,stuff_(paint.get(m,m),k,ext,sm=='1')); o.location=loc; o.rotation_euler=(tilt,0,math.radians(turn)); o.scale=(sc,)*3; o.visible_camera=cam; o.visible_shadow=shadow; out.append(o)
    return out
# rugs and towels are made strand by strand
WOOL=dict(rugA=(2.9,1.9,.0125,.0040),rugB=(3.1,2.1,.0125,.0040),rugC=(2.5,2.5,.0130,.0040),towel=(1.7,.85,.0065,.0032))
def spread(loc,turn,w,d,seed=6):
    """a painter's cloth on the floor: still square from its folds, pushed together a little where somebody walked"""
    import stuff; r=np.random.default_rng(seed); nx,ny=360,180; u,v=np.meshgrid(np.linspace(0,1,nx),np.linspace(0,1,ny)); x,y=(u-.5)*w,(v-.5)*d
    def nz(f,s): g=np.random.default_rng(s).random((40,40)); a=(x/f+7.3)%39; b=(y/f+11.1)%39; i,j=np.floor(a).astype(int),np.floor(b).astype(int); p,q=a-i,b-j; p,q=p*p*(3-2*p),q*q*(3-2*q); i2,j2=(i+1)%40,(j+1)%40; return (g[j,i]*(1-p)+g[j,i2]*p)*(1-q)+(g[j2,i]*(1-p)+g[j2,i2]*p)*q
    h=.0030+.0016*nz(.30,1); X=x+.10*(nz(.5,2)-.5); Y=y+.10*(nz(.45,3)-.5)
    for k in(1,2,3): q=X*.12+x*.88-(k/4-.5)*w; h+=(.0060 if k%2 else .0042)*np.exp(-(q/.010)**2)+.0050*np.exp(-(q/.055)**2)
    q=Y*.12+y*.88; h+=.0055*np.exp(-(q/.010)**2)+.0045*np.exp(-(q/.05)**2)
    for i in range(9): # short ridges, lying as the feet have pushed them
        cx,cy,a,L,H=r.uniform(-.46,.46)*w,r.uniform(-.42,.42)*d,r.uniform(-.7,.7)+(math.pi/2 if r.random()<.55 else 0),r.uniform(.16,.42),r.uniform(.009,.021); s,c=math.sin(a),math.cos(a); p=(X-cx)*c+(Y-cy)*s; q=-(X-cx)*s+(Y-cy)*c+.05*np.sin(p*5.+i); wd=r.uniform(.018,.034); h+=H*np.exp(-(q/wd)**2)*np.exp(-(p/L)**4)
    e=np.minimum(np.minimum(u,1-u)*w,np.minimum(v,1-v)*d); h=h*(.35+.65*np.clip(e/.07,0,1))+.004*np.exp(-((u-1)*w/.20)**2-((v-0)*d/.18)**2); x=x+.012*np.sin(y*3.+1.)*(u-.5)*2+.006*np.sin(y*9.); y=y+.014*np.sin(x*2.3+.4)*(v-.5)*2+.006*np.sin(x*7.+2.)
    V=np.stack([x.ravel(),y.ravel(),h.ravel()],1); i=(np.arange(ny-1)[:,None]*nx+np.arange(nx-1)[None]).ravel(); F=np.stack([i,i+1,i+nx+1,i+nx],1); o=obj('drop',mesh('drop',V,F,np.stack([(u*w).ravel(),(v*d).ravel()],1),True),stuff.dropcloth('dropcloth',(0.,0.,w,d))); o.location=loc; o.rotation_euler=(0,0,math.radians(turn)); return o
def dyed(k,x,y,r):
    import stuff; C=stuff.COL; w,dp,_,_=WOOL[k]; n=len(x); wob=lambda a,s: .0055*np.sin(a*7.+s*3.1)+.0035*np.sin(a*19.+s*5.7)+.0025*r.normal(size=n)
    if k=='rugA': m=['coral','cotton','coral','cotton','lemon','cotton','coral','cotton','coral']; i=np.floor((x+w/2)/w*9.+0.); i=np.floor((x+w/2+wob(y,np.round((x+w/2)/w*9.)))/w*9.); T=np.array([C[q] for q in m]); c=T[np.clip(i,0,8).astype(int)]
    elif k=='rugC': m=['terra','cotton','terra','mustard','cotton','terra']; q=np.hypot(x,y); a=np.arctan2(y,x); i=np.floor((w/2-(q+wob(a*1.,1.)))/(w/2/6.)); T=np.array([C[z] for z in m]); c=T[np.clip(i,0,5).astype(int)]
    elif k=='rugB':
        c=np.tile(np.array(C['navy']),(n,1)); m=['cotton','coral','lemon','sage','sky']
        for i,(a,b,e,g) in enumerate([(-.72,-.32,.42,.34),(.0,-.32,.36,.52),(.72,.10,.40,.36),(-.55,.42,.52,.34),(.55,-.52,.36,.22),(.22,.55,.44,.26)]): X=x+wob(y,i); Y=y+wob(x,i+3); s_=(X>a*w/2-e*w/4)&(X<a*w/2+e*w/4)&(Y>b*dp/2-g*dp/3)&(Y<b*dp/2+g*dp/3); c[s_]=C[m[i%5]]
    else: s_=((x*6.+.06*wob(y,1)*20)%1.)>.5; c=np.where(s_[:,None],np.array([(.80,.78,.73)]),np.array([(.72,.15,.09)]))
    return np.asarray(c,np.float32)
def wool(k,loc,turn,sc):
    import stuff; w,dp,h,st=WOOL[k]; r=np.random.default_rng(len(k)*7+ord(k[-1])); rnd=k=='rugC'; bump=lambda x,y: .0045*np.sin(x*2.3+1.)*np.sin(y*2.9+.4)+.0030*np.sin(x*5.1+y*3.7)+.0045+(.0035*np.sin(x*3.+y*6.)+.0035 if k=='towel' else 0)
    ex=lambda x,y: ((x/(w/2+.006*np.sin(y*5.+1.)+.004*np.sin(y*13.)))**2<1)&((y/(dp/2+.006*np.sin(x*4.)+.004*np.sin(x*11.+2.)))**2<1) if not rnd else np.hypot(x,y)<w/2+.006*np.sin(np.arctan2(y,x)*5)+.004*np.sin(np.arctan2(y,x)*13)
    X,Y=np.meshgrid(np.arange(-w/2-.02,w/2+.02,st),np.arange(-dp/2-.02,dp/2+.02,st)); x=X.ravel()+r.uniform(-.45,.45,X.size)*st; y=Y.ravel()+r.uniform(-.45,.45,X.size)*st; q=ex(x,y); x,y=x[q].astype(np.float32),y[q].astype(np.float32); n=len(x); z=bump(x,y); C=dyed(k,x,y,r)
    # nap, tufts that stick together, and every strand a will of its own
    a=.9*np.sin(x*3.1+y*1.7)+.7*np.sin(x*1.3-y*4.1+2.)+r.normal(0,.55,n); lean=.42+.20*np.sin(x*2.2+y*2.6)+r.normal(0,.16,n); L=h*r.uniform(.72,1.12,n)*(1+.10*np.sin(x*11.)*np.sin(y*12.)); P_=np.zeros((n,4,3),np.float32); t=np.array([0,.34,.68,1.]); P_[:,:,0]=x[:,None]+(np.cos(a)*lean*L)[:,None]*t**1.5; P_[:,:,1]=y[:,None]+(np.sin(a)*lean*L)[:,None]*t**1.5; P_[:,:,2]=z[:,None]+.001+(L*np.sqrt(np.clip(1-lean**2*.7,.2,1)))[:,None]*t; P_[:,1:]+=r.normal(0,.0006,(n,3,3)); C=C*r.uniform(.86,1.12,n)[:,None]*(1+.05*np.sin(x*1.9+y*2.3))[:,None]; R_=np.tile(np.array([.0017,.0018,.0016,.0010]),(n,1))*(.8 if k=='towel' else 1.)
    if k in('rugA','rugB'):
        # fringe at both ends, in small bundles
        f=[];c=[]
        for s_ in(-1,1):
            for y0 in np.arange(-dp/2+.01,dp/2-.005,.0165):
                d=np.array([s_*1.,r.normal(0,.30)]); e=r.uniform(.055,.080); o=r.normal(0,.35)
                for j in range(9): q=np.array([s_*(w/2-.004),y0+r.uniform(-.0045,.0045)]); g=r.normal(0,.16); p=np.stack([q+d*e*t_+np.array([0,(o+g)*e*.35*t_*t_]) for t_ in t]); f.append(np.c_[p,np.array([.006,.0075,.0045,.0025])+r.uniform(0,.003)]); c.append(np.array(stuff.COL['cotton'])*r.uniform(.78,1.0))
        P_=np.concatenate([P_,np.array(f,np.float32)]); C=np.concatenate([C,np.array(c)]); R_=np.concatenate([R_,np.full((len(f),4),.0011)])
    n=len(P_); hc=bpy.data.hair_curves.new('wool_'+k); hc.add_curves([4]*n); hc.attributes['position'].data.foreach_set('vector',P_.astype(np.float32).ravel()) if 'position' in hc.attributes else hc.points.foreach_set('position',P_.ravel()); ra=hc.attributes.get('radius') or hc.attributes.new('radius','FLOAT','POINT'); ra.data.foreach_set('value',R_.astype(np.float32).ravel()); ca=hc.attributes.new('col','FLOAT_COLOR','CURVE'); ca.data.foreach_set('color',np.c_[C,np.ones(n)].astype(np.float32).ravel()); m=stuff.pile('wool'); hc.materials.append(m); o=bpy.data.objects.new('wool_'+k,hc); bpy.context.scene.collection.objects.link(o)
    # the back it is knotted into
    if rnd: g_=np.linspace(0,1,40); a_=np.linspace(0,2*math.pi,121); G_,A_=np.meshgrid(g_,a_,indexing='ij'); bx,by=G_*(w/2-.003)*np.cos(A_),G_*(w/2-.003)*np.sin(A_)
    else: bx,by=np.meshgrid(np.linspace(-w/2+.002,w/2-.002,220),np.linspace(-dp/2+.002,dp/2-.002,150),indexing='ij')
    i=np.arange(bx.size).reshape(bx.shape); F=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4); me=mesh('back',np.stack([bx,by,bump(bx,by)+.0012],-1).reshape(-1,3),F,None,True); ca=me.attributes.new('col','FLOAT_COLOR','POINT'); ca.data.foreach_set('color',np.c_[dyed(k,bx.ravel(),by.ravel(),r),np.ones(bx.size)].astype(np.float32).ravel()); b=obj('back',me,m)
    for q in(o,b): q.location=loc; q.rotation_euler=(0,0,math.radians(turn)); q.scale=(sc,)*3
    return [o,b]
def lamp(loc,power,col=(1.,.60,.30),r=.035,spot=None,look=None,blend=.3):
    l=bpy.data.lights.new('l','SPOT' if spot else 'POINT'); l.energy=power; l.color=col; l.shadow_soft_size=r; o=bpy.data.objects.new('l',l); bpy.context.scene.collection.objects.link(o); o.location=loc
    if spot: l.spot_size=math.radians(spot); l.spot_blend=blend; o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    return o
def globe(loc,r,power,col=(1.,.60,.30),L=26.):
    """a ball of opal glass on the floor: the lens sees it glow, a little less at the rim; the light comes from inside it"""
    lamp(loc,power,col,r*.8); bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=48,radius=r,location=loc); o=bpy.context.object; o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); o.visible_shadow=False; o.visible_diffuse=False
    m=bpy.data.materials.new('opal'); m.use_nodes=True; n=m.node_tree.nodes; n.clear(); e=n.new('ShaderNodeEmission'); u=n.new('ShaderNodeOutputMaterial'); w=n.new('ShaderNodeLayerWeight'); w.inputs[0].default_value=.5; g=n.new('ShaderNodeMapRange'); g.inputs[1].default_value=0.; g.inputs[2].default_value=1.; g.inputs[3].default_value=L; g.inputs[4].default_value=L*.42
    m.node_tree.links.new(w.outputs['Facing'],g.inputs[0]); m.node_tree.links.new(g.outputs[0],e.inputs[1]); e.inputs[0].default_value=(1.,.74,.46,1); m.node_tree.links.new(e.outputs[0],u.inputs[0]); o.data.materials.append(m); return o
def strip(loc,power,col,w,h):
    """light through a door left ajar; faces +x"""
    l=bpy.data.lights.new('s','AREA'); l.shape='RECTANGLE'; l.size=w; l.size_y=h; l.energy=power; l.color=col; o=bpy.data.objects.new('s',l); bpy.context.scene.collection.objects.link(o); o.matrix_world=Matrix.Translation(Vector(loc))@Vector((1,0,0)).to_track_quat('-Z','Z').to_matrix().to_4x4(); return o
def block(x,z,top,y=-14.,x0=-40,x1=40):
    """something far off that hides the low sun up to a height"""
    o=obj('block',mesh('block',[(x+x0,y,z-20),(x+x1,y,z-20),(x+x1,y,z+top),(x+x0,y,z+top)],[(0,1,2,3)]),flat('blk',(.1,.1,.1))); o.visible_camera=False; o.visible_glossy=False; o.visible_diffuse=False; return o
def sprout(k,loc,turn=0.,sc=1.):
    """a plant out of the garden file, in a room"""
    import green; d=_P.setdefault('g',np.load(GEO+'garden.npz')); L,V,F=[d['room|%s|%s'%(k,a)] for a in 'LVF']; c,q=math.cos(math.radians(turn)),math.sin(math.radians(turn)); M_=np.array([[c,q,0],[-q,c,0],[0,0,1]],np.float32); L=L.copy(); t=np.array(loc,np.float32); L[:,:3]=L[:,:3]@M_*sc+t; L[:,3:6]=L[:,3:6]@M_; L[:,6:9]=L[:,6:9]@M_; L[:,9]*=sc; green.plant2('r_'+k,(L,(V@M_*sc+t).astype(np.float32),F),'stalk' if k in('big1','big2','big3','fern') else 'olive' if k in('olive','lemon') else 'vine')
    if k=='lemon':
        r=np.random.default_rng(5); P=L[r.choice(len(L),24,replace=False),:3]
        for p in P: bpy.ops.mesh.primitive_uv_sphere_add(segments=28,ring_count=18,radius=.036*sc,location=(float(p[0]),float(p[1]),float(p[2])-.04)); o=bpy.context.object; o.scale=(1,1,1.28); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); o.data.materials.append(stuff_('lemon','lemontree',None,True))
def cord(P,r,m=None):
    cv=bpy.data.curves.new('cord','CURVE'); cv.dimensions='3D'; cv.bevel_depth=r; cv.bevel_resolution=2; sp=cv.splines.new('POLY'); sp.points.add(len(P)-1)
    for q,p in zip(sp.points,P): q.co=(*[float(v) for v in p],1.)
    c=bpy.data.objects.new('cord',cv); bpy.context.scene.collection.objects.link(c); c.data.materials.append(m or flat('cord',(.50,.42,.31),.9,.15)); return c
def stand_(loc,turn,tilt,sc):
    """what a bicycle in the middle of a room leans on"""
    from mathutils import Euler; R=np.array(Euler((tilt,0,math.radians(turn))).to_matrix()); p=np.array(loc)+R@(np.array([-.155,.035,.262])*sc); q0=np.array(loc)+R@(np.array([-.235,.060,.03])*sc); d=R@np.array([0,1.,0]); d[2]=0; q=q0+d*.150*sc; q[2]=loc[2]+.006; m=flat('kick',(.55,.55,.54),.3,.6); cord([p,q],.0072,m); cord([q-R@np.array([.022,0,0]),q+R@np.array([.022,0,0])],.0075,m)
def tie(loc,turn,sc,cam,yw,L=3.6):
    """the far end of the hammock goes back to a hook in the wall: from the lens it lies where it always lay"""
    c,s=math.cos(math.radians(turn)),math.sin(math.radians(turn)); W=lambda p: np.array([loc[0]+sc*(c*p[0]-s*p[1]),loc[1]+sc*(s*p[0]+c*p[1]),loc[2]+sc*p[2]]); E=W((L/2+.75,0,.42)); cam=np.array(cam); A=cam+(E-cam)*((yw-cam[1])/(E[1]-cam[1])); H=W((L/2,0,0)); R=H+(A-H)*(.62/np.linalg.norm(A-H)); m=flat('cord',(.50,.42,.31),.9,.15)
    for j in range(-3,4): cord([W((L/2,j*.016,abs(j)*.004)),R],.0041,m)
    cord([R,A],.0075,m); cord([A+[0,.004,0],A-[0,.03,0]],.013,flat('hook',(.45,.45,.44),.35,.5))
def hanger(loc,top,sc=1.):
    """what a hanging plant hangs in: a clay bowl on three cords that meet and go up to a hook"""
    pr=[(0,-.165),(.088,-.165),(.104,-.156),(.150,-.030),(.158,-.004),(.166,.0),(.167,.010),(.160,.015),(.150,.010),(.142,-.030),(0,-.034)]; n=72; V=[];F=[];U=[]; L=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(np.array(pr),axis=0).T))])
    for j,(r,zz) in enumerate(pr):
        for i in range(n+1): a=i/n*2*math.pi; V.append((r*sc*math.cos(a),r*sc*math.sin(a),zz*sc)); U.append((a*.15,float(L[j])))
    for j in range(len(pr)-1):
        for i in range(n): a=j*(n+1)+i; F.append((a,a+1,a+n+2,a+n+1))
    o=obj('bowl',mesh('bowl',np.array(V),F,U,True),stuff_('terra','potM',None,True)); o.location=loc; hy=min(.72*sc,(top-loc[2])*.8); m=flat('cord',(.50,.42,.31),.9,.15)
    for i in range(3): a=i*2*math.pi/3+.5; cord([(loc[0]+.160*sc*math.cos(a),loc[1]+.160*sc*math.sin(a),loc[2]-.02*sc),(loc[0]+.163*sc*math.cos(a),loc[1]+.163*sc*math.sin(a),loc[2]+.012*sc),(loc[0],loc[1],loc[2]+hy)],.0036,m)
    cord([(loc[0],loc[1],loc[2]+hy-.01),(loc[0],loc[1],top-.001)],.0042,m); cord([(loc[0]-.0001,loc[1],top-.03),(loc[0],loc[1],top)],.010,m)
def picture(loc,w,h,fn,k=1.,noise=True):
    """a film thrown on the wall"""
    o=obj('pic',mesh('pic',[(loc[0]-w/2,loc[1],loc[2]-h/2),(loc[0]+w/2,loc[1],loc[2]-h/2),(loc[0]+w/2,loc[1],loc[2]+h/2),(loc[0]-w/2,loc[1],loc[2]+h/2)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)])); m=M('pic'); t=m.tex(img(fn,False,GEO),m.uv(),ext='EXTEND'); e=m.n('ShaderNodeEmission'); m.l(t,e.inputs[0]); e.inputs[1].default_value=k; m.l(e.outputs[0],m.o.inputs['Surface']); o.data.materials.append(m.m); return o
def room(i,h,kind='full'):
    # the side walls of the court stay out of the way of a low sun; what lives in the room
    x,z=bay(i); LIT.clear()
    for n in ('cleft','cright','cnear','wing'):
        o=bpy.data.objects.get(n)
        if o: bpy.data.objects.remove(o,do_unlink=True)
    K=1.18; own=dict(swing2=1.,strings=1.,garland=1.,balloons=1.,pend=1.,curtainA=1.,curtainB=1.,shelf=1.04,ladder=1.,sheetA=1.06,sheetB=1.06,sheetC=1.06)
    def at(dx,y,dz=0.): u=(y-3.4)/2.35; return (x+dx*(1+(K-1)*(1-min(1.,abs(dx)/3.9))),y+(y-3.4)*(K-1)*max(0.,1-u*u) if y>0 else y,z+(dz*K if dz<3.3 else dz))   # things are a little larger than life, so that the room is not a hall
    P=lambda k,dx,y,turn=0.,**q: person(k,(x+dx,y,z),turn,**(dict(cut=.26,**q) if y<0 else q))
    def T(k,dx,y,dz=0.,turn=0.,sc=1.,**q): k0=own.get(k,K); return put(k,at(dx,y,dz) if k not in('swing2','curtainA','curtainB','shelf','ladder','balloons') else (x+dx,y,z+dz),turn,sc*k0,**q)
    def G(k,dx,y,pot=None,turn=0.,sc=1.,dz=None):
        if pot: T(pot,dx,y,0,turn,sc=sc)
        sprout(k,at(dx,y,(dz if dz is not None else dict(potL=.395,potM=.29,potW=.36,potS=.17)[pot]*sc)),turn,K)
    if h==6: block(x,z,1.15); T('curtainB',-3.05,1.75,.10,-6); T('bed',-.95,3.75,0,3); G('big2',3.35,4.9,'potL',40); T('books',-2.35,4.35,0,20); T('cup',.35,2.35,0,30); T('rugA',.75,2.5,0,4,sc=.8); T('plampB',-2.5,4.6,OH)
    if h==7: P('w_stretch',1.7,-.75,-170); T('rugB',-1.5,3.2,0,-5); T('armchair',-2.55,4.45,0,-32); G('olive',.35,4.95,'potL',10); G('fern',-3.45,2.2,'potW',0); T('ball',.6,2.3,0); T('books',-1.35,3.0,.016,24)
    if h==8:
        T('table',-1.45,3.25,0,3); T('cloth1',-1.45,3.25,0,3); T('chair',-2.0,2.45,0,172); T('chair',-.65,4.1,0,12); T('chair',-2.05,4.05,0,-14); T('cup',-1.9,3.02,.749,40); T('cup',-.80,3.45,.749,-60); T('oranges',-1.40,3.42,.749); T('loaf',-1.02,3.05,.749,-20); T('vaseY',-2.2,3.52,.749); P('m_cup',2.2,-.8,75); P('w_stand',2.9,-.5,120); T('plampA',-1.45,3.3,OH); G('lemon',.75,5.0,'potL',0); G('big3',-3.5,5.1,'potM',20)
    if h==9:
        T('bike',-1.75,5.38,0,2,tilt=-.12); P('g_run',1.6,-.5,-80); P('k_run',2.6,-.9,-80); T('ball',-.05,3.0,0); T('crateB',-3.35,4.95,0,8); G('olive',.65,5.0,'potL',60); T('books',.1,4.1,0,-30); T('umb0',-3.3,2.6,.36,30,tilt=1.15); G('fern',3.45,4.9,'potW')
    if h==10:
        for k,dx,c in (('sheetA',-2.35,'cotton'),('sheetB',-.05,'sky'),('sheetC',1.85,'lemon')): T(k,dx,2.6,2.35,paint={'linen':c} if c!='cotton' else {})
        q0=[at(0,2.6,2.35)]; rp=[(x-OW/2,q0[0][1],q0[0][2]+.055)]
        for k,dx,w in (('sheetA',-2.35,2.3),('sheetB',-.05,1.9),('sheetC',1.85,1.5)): c=at(dx,2.6,2.35); rp+=[(c[0]+(t-.5)*w*1.06,c[1],c[2]+(.0035-.05*math.sin(math.pi*t))*1.06) for t in (.03,.35,.66,.97)]
        rp.append((x+OW/2,q0[0][1],q0[0][2]+.055)); cv=bpy.data.curves.new('line','CURVE'); cv.dimensions='3D'; cv.bevel_depth=.0042; cv.bevel_resolution=3; sp=cv.splines.new('POLY'); sp.points.add(len(rp)-1)
        for n_,p_ in enumerate(rp): sp.points[n_].co=(*p_,1.)
        lo=bpy.data.objects.new('line',cv); bpy.context.scene.collection.objects.link(lo); lo.data.materials.append(flat('line',(.55,.50,.42),.9,.2)) # the line gives under the washing and runs through every peg
        T('basket',-.95,2.2,0,0); T('basket',2.9,3.2,0,40,sc=.9); G('boug',-3.35,4.95,'potL',0); G('big1',3.4,5.1,'potW',70)
    if h==11:
        import stuff; obj('blue',mesh('blue',[(x-3.70,5.795,z),(x+.30,5.795,z),(x+.30,5.795,z+3.60),(x-3.70,5.795,z+3.60)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)]),stuff.bluewall('bluewall',None))
        T('ladder',-1.05,4.95,0,0,tilt=-.20); P('w_reach',1.2,-.14,-160); T('bucketA',-2.0,4.35,0,20); T('bucketB',-1.65,4.7,0,-40); T('roller',-2.55,4.2,0,30); spread(at(-2.2,4.2),8.,1.7*1.7*K,.85*1.7*K); G('lemon',3.35,4.9,'potL',0); T('stool',.55,3.2,0); T('cup',.55,3.2,.617,20)
    if h==12: T('pool',-1.55,2.85,0); T('ball',-1.1,2.6,.36); T('parasol',.45,3.9,0,0); T('towel',.75,2.2,0,-14); T('deck',2.0,3.1,0,-155); G('big2',-3.4,5.0,'potL',10); G('boug',3.45,5.05,'potL',90); T('lemons',1.25,2.35,0,0)
    if h==13:
        T('table',-1.45,3.0,0,0); T('table',.90,3.0,0,0); T('cloth',-.27,3.0,0,0)
        for j,(dx,y,t) in enumerate(((-2.0,2.1,176),(-.85,2.05,188),(.30,2.1,172),(1.45,2.12,184),(-2.0,3.92,-4),(-.85,3.88,9),(.30,3.95,-12),(1.45,3.9,3))): T('chair',dx,y,0,t)
        T('plates',-.27,3.0,.749); T('glasses',-.27,3.0,.749); T('bottles',-.27,3.0,.749); T('oranges',-1.35,2.98,.749); T('vase',.45,3.02,.749); T('loaf',1.55,3.05,.749,20); T('lemons',.95,2.95,.749,0,sc=.8); G('boug',-3.45,5.0,'potL',0); G('olive',3.4,4.95,'potL',30); T('plampA',-1.5,3.0,OH); T('plampA',.95,3.0,OH)
    if h==14: T('hammock',-1.0,3.2,1.75,8); tie(at(-1.0,3.2,1.75),8,K,(x,-8.8,z+2.11),5.795); G('big2',-3.3,4.7,'potL',0); G('big2',-2.2,5.15,'potL',130,1.); G('fern',-3.35,2.2,'potW'); G('big1',-.6,5.2,'potM',60); G('olive',3.35,4.7,'potL',0); G('fern',.75,4.9,'potW'); sprout('hang',(x-1.7,5.0,z+OH-1.0),0,1.15); hanger((x-1.7,5.0,z+OH-1.0),z+OH,1.15); sprout('hang',(x+2.5,2.2,z+OH-.9),50,.95); hanger((x+2.5,2.2,z+OH-.9),z+OH,.95); T('books',-.3,2.6,0,30); T('cup',.0,2.45,0)
    if h==15:
        for k,dx,y,t,q in (('umb0',-2.75,2.35,30,1.15),('umb1',-1.55,3.35,-20,1.05),('umb2',-.35,2.45,65,1.2),('umb',-2.95,4.35,-60,1.1),('umb3',.75,3.55,10,1.12),('umb4',-1.0,4.75,140,1.0),('umb5',2.35,2.75,-40,1.18)): T(k,dx,y,.34,t,tilt=q,sc=1.08)
        G('big1',3.4,5.0,'potL',0); G('lemon',-3.5,5.15,'potM',0)
    if h==16: T('balloons',-.55,3.4,0); T('garland',0.,2.0,OH-.12); T('table',-1.55,4.2,0,2); T('cloth1',-1.55,4.2,0,2); T('cake',-1.55,4.15,.749); T('swing2',1.55,2.7,0,8); T('stool',-3.1,3.3,0); T('crateL',.55,5.05,0,-12); G('fern',3.45,5.0,'potW'); T('ball',-.1,2.3,0); T('rugC',-1.6,2.6,0,0,sc=.8)
    if h==17: P('w_walk',-2.9,-.8,95); P('g_run',-1.9,-.5,100); P('m_walk',-4.1,-1.0,95); T('bike',2.0,2.2,0,-24,tilt=-.10); stand_(at(2.0,2.2,0),-24,-.10,K); T('crateA',-1.9,3.6,0,12); T('crateB',-2.5,4.0,0,-20); T('crateA',-2.2,3.85,.30,30); T('scatter',-.6,3.0,0,0); T('oranges',-3.0,2.6,0,0); G('lemon',.45,5.0,'potL',0)
    if h==18: P('w_dance',-2.45,-.75,-95); P('m_dance',-1.78,-.75,95); T('rugC',-1.2,3.2,0,0,sc=1.05); T('stool',-3.2,4.6,0); T('player',-3.2,4.6,.617,10); T('records',-1.9,4.5,0,0); LIT['bulb2']=9.; T('strings',0.,2.3,OH-.10); G('olive',.55,5.0,'potL',90); T('bottles',2.6,3.0,0,0,sc=.8)
    if h==19: block(x,z,1.25); T('deck',-1.35,2.9,0,-150); G('lemon',-3.1,4.6,'potL',0); G('lemon',-2.05,5.05,'potM',120); G('lemon',.55,4.85,'potL',240); T('crateL',-.35,4.1,0,18); T('lemons',-.65,2.7,0,0); T('rugA',-1.2,2.9,0,-6,sc=.85); G('boug',3.45,4.95,'potL',0)
    if h==20: BULB[0]=160.; T('pend',-1.35,3.0,OH); T('table',-1.35,3.0,0,3); T('chair',-1.95,2.2,0,170); T('chair',-.6,3.8,0,6); T('chair',-1.95,3.85,0,-12); T('plates',-1.30,3.0,.744,3,sc=.55); T('bottles',-1.6,3.02,.744); T('oranges',-1.05,3.05,.744,0,sc=.9); T('glasses',-1.35,3.0,.744,3,sc=.55); lamp((*at(-1.35,3.0)[:2],z+OH-2.3-.20),620.,r=.03); T('shelf',-2.42,5.62,0,0); G('big2',.45,5.05,'potL',0); T('armchair',2.75,3.5,0,-60)
    if h==21: T('tent',-1.35,3.55,0,-8); globe((*at(-1.25,3.9)[:2],z+.30),.11,170.,(1.,.62,.32)); T('rugB',-.9,2.3,0,3); T('books',.55,2.7,0,25); T('stool',1.35,3.4,0); T('cup',1.35,3.4,.617,0); LIT['bulb2']=7.; T('strings',0.,2.1,OH-.08); G('big1',3.4,5.0,'potL',0); G('olive',-3.55,5.1,'potM',0); T('ball',.05,3.4,0)
    if h==22:
        o=load('lantern.npz',dict(plate=_mt['plate'],stand=_mt['stand']))
        for k,q in o.items(): q.location=(x+LAN[0],LAN[1],z+LAN[2]); q.rotation_euler=(0,0,0 if k in('stand',) else math.radians(-LAN[3])); q.visible_camera=k in('stand',)
        if kind=='lamp':
            dark(); l=lamp((x+LAN[0],LAN[1],z+LAN[2]+.13),900.,(1.,.70,.42),.006); l.data.use_nodes=True; t=l.data.node_tree; e=[n for n in t.nodes if n.type=='EMISSION'][0]; p=t.nodes.new('ShaderNodeLightPath'); m=t.nodes.new('ShaderNodeMath'); m.operation='GREATER_THAN'; m.inputs[1].default_value=1.5; t.links.new(p.outputs['Ray Depth'],m.inputs[0]); t.links.new(m.outputs[0],e.inputs['Strength'])
    if h==23: BULB[0]=200.; T('shelf',-2.42,5.62,0,0); T('flamp',-2.75,4.3,0,20); T('armchair',-1.75,3.9,0,-24); T('rugA',-1.2,3.2,0,4); T('books',-.75,3.6,.016); T('stool',-.85,4.35,0); T('cup',-.85,4.35,.617,0); fx,fy=at(-2.75,4.3)[:2]; lamp((fx+.18*K,fy+.06*K,z+1.44*K),420.,(1.,.56,.26),.028); G('olive',.55,5.05,'potL',0); G('fern',3.4,4.9,'potW')
    if h==0: sun(27,180+24,1.9,(.62,.78,1.),.009); T('piano',-1.35,2.75,0,14); T('pstool',-1.15,2.1,0,14); T('plampC',-2.9,4.8,OH); G('big2',.75,5.1,'potL',0)
    if h==1: picture((x-1.75,5.780,z+1.95),3.35,1.832,'late2.jpg',1.25); T('sofa',-1.65,2.75,0,180); T('rugB',-1.6,3.6,0,0); T('stool',.75,2.6,0); T('oranges',.75,2.6,.617,0,sc=.8); G('big2',-3.55,4.6,'potL',0); G('fern',3.35,4.8,'potW')
    if h==2: sun(5.5,180-30,.9,(1.,.80,.52),.004); LIT['fridge']=120.; T('fridge',-2.15,4.95,0,-8); T('stool',-.55,3.7,0,20); T('milk' if 0 else 'cup',-.55,3.7,.617,0); T('rugC',-1.5,3.4,0,0,sc=.7); G('big1',.65,5.0,'potL',0); T('chair',2.9,4.2,0,-50); T('ball',.6,2.9,0)
    if h==3:
        T('tub',-1.5,3.1,0,14,sc=1.22); LIT['flame']=55.; T('candles',-1.5,3.1,0,0); sun(36,180-14,1.6,(.62,.78,1.),.009); G('fern',-3.4,4.9,'potW'); G('big2',.6,5.0,'potL',0); T('towel',.35,2.6,0,20); sprout('hang',(x-2.9,3.6,z+OH-.85),0,1.05); hanger((x-2.9,3.6,z+OH-.85),z+OH,1.05)
        cx,cy=at(-1.5,3.1)[:2]
        for q in np.load(GEO+'candles.npy')[::4]: lamp((cx+q[0]*K,cy+q[1]*K,z+.34),5.5,(1.,.52,.20),.02)
    if h==4: strip((x-OW/2+.02,3.9,z+1.06),320.,(1.,.72,.45),.16,2.1); T('cartons',-1.65,3.9,0,0); T('rolled',.55,5.05,0,0); G('olive',-3.3,5.0,'potL',0); T('chair',.35,3.3,0,160); T('player',.35,3.3,.47,10); BULB[0]=110.; T('flamp',2.7,4.6,0,170); fx,fy=at(2.7,4.6)[:2]; lamp((fx-.18*K,fy-.04*K,z+1.44*K),150.,(1.,.56,.26),.028); T('ball',-2.9,2.6,0)
    if h==5:
        r=np.random.default_rng(12)
        for q in range(38): u=r.random(); T('plane',-3.4+6.2*u+r.normal(0,.2),1.7+3.4*r.random(),1.0+3.0*(.5+.5*math.sin(u*3.6+.4))*r.uniform(.72,1.)+r.normal(0,.12),-62+r.normal(0,16),sc=r.uniform(1.25,1.9),tilt=r.normal(.16,.22),paint={'paper':['paper','paper','coral','sky','lemon'][q%5]})
        T('chair',-2.5,4.2,0,30); T('curtainB',-3.1,1.7,.10,8); T('books',-2.5,4.2,.47,20); G('big1',3.4,4.95,'potL',0)
def eyesky(fn,rot,k,flip=False):
    """a photographed sky for the lens; the light on the concrete stays the computed one"""
    w=bpy.context.scene.world; t=w.node_tree; o=[n for n in t.nodes if n.type=='OUTPUT_WORLD'][0]; old=o.inputs[0].links[0].from_socket; e=t.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(SCAN+fn); m=t.nodes.new('ShaderNodeMapping'); c=t.nodes.new('ShaderNodeTexCoord'); t.links.new(c.outputs['Generated'],m.inputs[0]); m.inputs['Rotation'].default_value=(0,0,math.radians(rot)); t.links.new(m.outputs[0],e.inputs[0]); b=t.nodes.new('ShaderNodeBackground'); t.links.new(e.outputs[0],b.inputs[0]); b.inputs[1].default_value=k; l=t.nodes.new('ShaderNodeLightPath'); x=t.nodes.new('ShaderNodeMixShader'); t.links.new(l.outputs['Is Camera Ray'],x.inputs[0]); t.links.new(old,x.inputs[1]); t.links.new(b.outputs[0],x.inputs[2]); t.links.new(x.outputs[0],o.inputs[0])
def clear(k=1.):
    """a clean blue sky for the lens; the light on the walls stays the computed one"""
    w=bpy.context.scene.world; t=w.node_tree; o=[n for n in t.nodes if n.type=='OUTPUT_WORLD'][0]; old=o.inputs[0].links[0].from_socket; c=t.nodes.new('ShaderNodeTexCoord'); x=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(c.outputs['Generated'],x.inputs[0]); r=t.nodes.new('ShaderNodeValToRGB'); t.links.new(x.outputs[2],r.inputs[0]); r.color_ramp.elements[0].color=(1.5,1.75,2.0,1); r.color_ramp.elements[1].color=(.26,.62,1.55,1); r.color_ramp.elements[1].position=.75; b=t.nodes.new('ShaderNodeBackground'); t.links.new(r.outputs[0],b.inputs[0]); b.inputs[1].default_value=k; l=t.nodes.new('ShaderNodeLightPath'); m=t.nodes.new('ShaderNodeMixShader'); t.links.new(l.outputs['Is Camera Ray'],m.inputs[0]); t.links.new(old,m.inputs[1]); t.links.new(b.outputs[0],m.inputs[2]); t.links.new(m.outputs[0],o.inputs[0])
def indirect_only():
    """the sun lights nothing directly: only what has bounced once is seen"""
    for l in bpy.data.lights:
        if l.type=='SUN':
            l.use_nodes=True; t=l.node_tree; e=[n for n in t.nodes if n.type=='EMISSION'][0]; p=t.nodes.new('ShaderNodeLightPath'); m=t.nodes.new('ShaderNodeMath'); m.operation='GREATER_THAN'; m.inputs[1].default_value=1.5; t.links.new(p.outputs['Ray Depth'],m.inputs[0]); t.links.new(m.outputs[0],e.inputs['Strength'])
def dark():
    w=bpy.context.scene.world or bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; w.node_tree.nodes.clear(); o=w.node_tree.nodes.new('ShaderNodeOutputWorld'); b=w.node_tree.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value=(0,0,0,1); w.node_tree.links.new(b.outputs[0],o.inputs[0])
HSKY=.42
def garden(k,cam=False,only=None):
    """what grows there: leaves throw their shadow and their colour, the lens does not see them in the frames of the page"""
    import green; d=np.load(GEO+'garden.npz')
    for n in sorted({q.split('|')[1] for q in d.files if q.split('|')[0]==k}):
        if only and n not in only: continue
        green.plant('pl_'+n,[d['%s|%s|%s'%(k,n,a)] for a in 'LVF'],'vine' if n in('slit_b','slit_g','well_g') else 'olive',cam)
def build(shot,live=False,kind='full',cfg={}):
    m=mats(live); _mt.clear(); _mt.update(m)
    if shot[:3]=='bay':
        i=int(shot[3:].rstrip('abc')); load('court.npz',m); h=(6+i)%24; hour(h); room(i,h,kind); return
    el,az=SUN[shot[:4] if shot[:4] in('hall','well') else shot]
    if shot[:4]=='hall':
        o=load('hero_tall.npz',m); el,az=cfg.get('el',el),cfg.get('az',az)
        if kind=='solid':
            for n in ('letters','letters_side'): bpy.data.objects.remove(o[n],do_unlink=True)
            obj('solid',mesh('solid',[(-16,0,-1),(16,0,-1),(16,0,18.4),(-16,0,18.4),(-16,.8,-1),(16,.8,-1),(16,.8,18.4),(-16,.8,18.4)],[(0,1,2,3),(7,6,5,4),(3,2,6,7)],[(-1,-1),(31,-1),(31,18.4),(-1,18.4)]*2),m['lw'])
        if kind in('full','ind'): sun(el,az,12.,(1.,.80,.56))
        if kind=='ind': dark(); indirect_only()
        else: sky(36,14,HSKY,sat=.55)
    if shot=='slit': o=load('slit.npz',m); bpy.data.objects.remove(o['near'],do_unlink=True); sun(el,az,13.); sky(el,az,.40,sat=.6)
    if shot[:4]=='well': letters(load('well.npz',m),m); sun(el,az,21.); sky(el,az,1.0,sat=.7); clear(); live and indirect_only()
    if shot=='court': load('court.npz',m); sun(el,az,10.,(1.,.70,.43)); sky(el,az,.40); clear(.8); kind=='old' and grown()
def letters(o,m):
    """dark inlay at the bottom of the letters; the floor of the ramp stops at the back of the parapet they are cut into"""
    for k,q in o.items():
        if k.startswith('ribbon_in'): q.data.materials[0]=m['ribd']
        if k=='ramp': V=np.empty(len(q.data.vertices)*3,np.float32); q.data.vertices.foreach_get('co',V); V=V.reshape(-1,3); d=np.hypot(V[:,0],V[:,1]); V[:,:2]*=np.where(d<7.6,7.711/d,1.)[:,None]; q.data.vertices.foreach_set('co',V.ravel()); q.data.update()
def grown():
    """the same front ten years on: the creeper has come"""
    d=np.load(GEO+'ivy.npz'); m=M('leaf'); u=m.n('ShaderNodeUVMap',uv_map='UV'); x=m.n('ShaderNodeSeparateXYZ'); m.l(u.outputs[0],x.inputs[0]); r=m.n('ShaderNodeValToRGB'); e=r.color_ramp; m.l(x.outputs[0],r.inputs[0])
    for i,(p,c) in enumerate(((.0,(.085,.170,.045)),(.42,(.150,.260,.060)),(.60,(.36,.31,.065)),(.74,(.52,.180,.035)),(1.,(.46,.048,.022)))):
        q=e.elements[i] if i<2 else e.elements.new(p); q.position=p; q.color=(*c,1)
    b=m.n('ShaderNodeBsdfPrincipled'); m.l(r.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.48; b.inputs['Specular IOR Level'].default_value=.4; t=m.n('ShaderNodeBsdfTranslucent'); h=m.n('ShaderNodeHueSaturation'); h.inputs['Value'].default_value=1.7; m.l(r.outputs[0],h.inputs['Color']); m.l(h.outputs[0],t.inputs[0]); k=m.n('ShaderNodeMixShader'); k.inputs[0].default_value=.38; m.l(b.outputs[0],k.inputs[1]); m.l(t.outputs[0],k.inputs[2]); m.l(k.outputs[0],m.o.inputs['Surface'])
    one=m.n('ShaderNodeValue'); one.outputs[0].default_value=1.
    for nm,src in (('tau',x.outputs[1]),('cov',one.outputs[0])):
        aov(nm,'VALUE'); aout(m,nm,src)
    obj('ivy',mesh('ivy',d['V'],d['F'],d['U']),m.m)
def shmap(fn,el,az,c,ext,n=1024):
    """depth seen from the sun, for the air"""
    sc=bpy.context.scene; S=sundir(el,az); cd=bpy.data.cameras.new('s'); o=bpy.data.objects.new('s',cd); sc.collection.objects.link(o); cd.type='ORTHO'; cd.ortho_scale=ext; cd.clip_end=400; q=S.to_track_quat('Z','Y'); o.matrix_world=Matrix.Translation(Vector(c)+S*150)@q.to_matrix().to_4x4(); old=(sc.camera,sc.render.resolution_x,sc.render.resolution_y,sc.cycles.samples,sc.cycles.use_denoising,sc.cycles.max_bounces); sc.camera=o; sc.render.resolution_x=sc.render.resolution_y=n; sc.cycles.samples=1; sc.cycles.use_denoising=False; sc.cycles.max_bounces=0; render(fn,False); sc.camera,sc.render.resolution_x,sc.render.resolution_y,sc.cycles.samples,sc.cycles.use_denoising,sc.cycles.max_bounces=old; return np.array(o.matrix_world)
if __name__=='__main__' and not MAC:
    a=dict(x.split('=') for x in sys.argv[sys.argv.index('--')+1:]); sh=a['shot']; W=int(a.get('w',640)); sc=setup(W,round(W*827/1512),int(a.get('spp',32)),float(a.get('thr',.04))); build(sh,'live' in a,a.get('kind','full')); passes('position','normal','diffuse_color'); el,az=SUN.get(sh,(9,214))
    if 'sm' in a: M_=shmap('/home/claude/og/film/out/sm_%s.exr'%sh,el,az,{'slit':(0,22,8),'well':(0,0,17),'court':(0,-30,14)}[sh],{'slit':56,'well':46,'court':150}[sh]); np.save('/home/claude/og/film/out/sm_%s.npy'%sh,M_)
    for t in a.get('t','0.3').split(','):
        p,d,f,*sv=cams(sh,float(t)); o=cam(p,Vector(p)+d,f,0.,(0,sv[0] if sv else 0)); n='%s_%s'%(sh,t.replace('.','')); render('/home/claude/og/film/out/%s.exr'%n,False); np.save('/home/claude/og/film/out/%s_cam.npy'%n,np.array(o.matrix_world)); bpy.data.objects.remove(o)
