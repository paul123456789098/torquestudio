# every shot of the film: set, sun, camera path. SHOT(t) gives the camera at a point of the path
import sys,os
sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_obragris/film/') if sys.platform=='darwin' else '/home/claude/og/film/bl')
from fl import *
def water(name='water',live=False,deep=(.105,.112,.100)):
    m=M(name)
    if live: s=m.n('ShaderNodeBsdfDiffuse'); s.inputs[0].default_value=(*deep,1); m.l(s.outputs[0],m.o.inputs['Surface']); return m.m
    tr=m.n('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(.80,.86,.84,1); g=m.n('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=0.; f=m.n('ShaderNodeFresnel'); f.inputs['IOR'].default_value=1.33
    nz=m.n('ShaderNodeTexNoise'); gm=m.n('ShaderNodeNewGeometry'); mp=m.n('ShaderNodeMapping'); m.l(gm.outputs['Position'],mp.inputs[0]); mp.inputs['Scale'].default_value=(1.1,.45,1); m.l(mp.outputs[0],nz.inputs['Vector']); nz.inputs['Scale'].default_value=1.; nz.inputs['Detail'].default_value=2.; b=m.n('ShaderNodeBump'); b.inputs['Distance'].default_value=.012; b.inputs['Strength'].default_value=1.; m.l(nz.outputs[0],b.inputs['Height']); m.l(b.outputs[0],g.inputs['Normal']); m.l(b.outputs[0],f.inputs['Normal'])
    x=m.n('ShaderNodeMixShader'); m.l(f.outputs[0],x.inputs[0]); m.l(tr.outputs[0],x.inputs[1]); m.l(g.outputs[0],x.inputs[2]); m.l(x.outputs[0],m.o.inputs['Surface']); return m.m
def mats(live=False):
    c=concrete; return dict(lw=c('lw','lw_tall',30,17.4,tint=(1.16,1.15,1.13)),lw2=c('lw2','lw_tall',30,17.4),bw=c('bw','bw',46,17.4,tint=(1.16,1.15,1.13)),sr=c('sr','bw',46,17.4),fin=c('fin','fin',8,17.4,tint=(1.16,1.15,1.13)),ceil=c('ceil','ceil',27.7,46),reveal=c('reveal','g8',8,8),cap=c('cap','g8',8,8,off=(3,2)),floor=c('floor','floor',30,76,tint=(1.25,1.23,1.2),water=not live,ext='EXTEND',rmin=.36 if live else 0.),sand=flat('sand',(.42,.36,.28)),
        sl=c('sl','sl',46,19),sf=c('sf','sf',12,24),sfw=c('sfw','sfw',20,20,tint=(1.6,1.58,1.54)),plate=c('plate','rib',26,1.8,tint=(.9,.9,.9)),stand=c('stand','g8',8,8),ledge=c('ledge','lg',5.2,2.4,off=(2.6,-.355),tint=(.80,.72,.63)),drum=c('drum','bw',46,17.4,tint=(1.45,1.45,1.43)),fa=c('fa','fa',72,31),fas=c('fas','rib',26,1.8),bk=c('bk','bk',32,12.6),cf=c('cf','cf',82,64,water=not live,ext='EXTEND',rmin=.36 if live else 0.),rf=c('rf','sfw',20,20),rib=c('rib','rib',26,1.8,tint=(1.5,1.5,1.48)),ribd=c('ribd','rib',26,1.8,off=(3.,0.),tint=(.36,.33,.30)),ceilw=c('ceilw','ceil',27.7,46,tint=(1.4,1.4,1.38)),water=water(live=live))
def lerp(a,b,t): return a+(b-a)*t
def ss(a,b,x): t=min(1,max(0,(x-a)/(b-a))); return t*t*(3-2*t)
XI=9.249
SUN={'court':(16,214),'hall':(36,14),'slit':(62,34),'well':(62,200)}
PX,PZ,OW,OH,CW,DP,NC,NR=9.0,5.6,8.0,4.6,1.0,5.8,6,4
def bay(i):
    r=i//NC; c=i%NC; c=c if r%2==0 else NC-1-c; return -NC*PX/2+PX*(c+.5),CW+PZ*(NR-1-r)
# hour: height of the sun, its side (+ from the right), strength, colour, sky strength
DAY={6:(1.3,42,4.0,(1.,.42,.17),.10),7:(4.6,37,7.5,(1.,.58,.29),.12),8:(9.5,34,10.5,(1.,.70,.42),.14),9:(16,30,13.,(1.,.79,.56),.15),10:(24,25,14.,(1.,.85,.66),.16),11:(33,17,15.,(1.,.89,.74),.17),12:(43,7,15.5,(1.,.91,.78),.18),13:(46,-5,15.5,(1.,.91,.78),.18),14:(40,-14,15.,(1.,.89,.74),.17),15:(31,-22,14.,(1.,.86,.68),.16),16:(22,-28,13.,(1.,.80,.58),.15),17:(13.5,-33,11.5,(1.,.72,.45),.14),18:(6.2,-37,9.,(1.,.60,.31),.13),19:(2.2,-41,5.5,(1.,.42,.16),.11)}
def hour(h):
    if h in DAY: el,ph,st,co,sk=DAY[h]; sun(el,180-ph,st,co); sky(max(el,1.5),180-ph,sk,sat=.62); return el,180-ph
    c,k={20:((.22,.31,.56),1.5),21:((.17,.23,.41),1.4),22:((.13,.19,.38),.80),23:((.15,.20,.35),1.5),0:((.15,.20,.34),2.6),1:((.15,.20,.34),2.4),2:((.15,.19,.32),2.4),3:((.15,.20,.34),2.7),4:((.16,.21,.36),1.5),5:((.36,.39,.55),3.6)}[h]
    w=bpy.context.scene.world or bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; t=w.node_tree; t.nodes.clear(); o=t.nodes.new('ShaderNodeOutputWorld'); b=t.nodes.new('ShaderNodeBackground'); g=t.nodes.new('ShaderNodeTexGradient'); r=t.nodes.new('ShaderNodeValToRGB'); tc=t.nodes.new('ShaderNodeTexCoord'); mp=t.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,math.pi/2,0); t.links.new(tc.outputs['Generated'],mp.inputs[0]); t.links.new(mp.outputs[0],g.inputs[0]); t.links.new(g.outputs[0],r.inputs[0]); hz=(1.5,1.05,.85) if h in (5,20) else (1.25,1.15,1.05); r.color_ramp.elements[0].color=(*[a*q for a,q in zip(c,hz)],1); r.color_ramp.elements[1].position=.6; r.color_ramp.elements[1].color=(*c,1); t.links.new(r.outputs[0],b.inputs[0]); b.inputs[1].default_value=k; t.links.new(b.outputs[0],o.inputs[0]); return None
def cams(shot,t):
    """position, look direction (unit), hfov, roll"""
    if shot=='hall':
        # t 0: the first screen, a lens shifted up as for buildings. then over the ledge and through the I
        y=lerp(-31.,-.9,t**1.15); x=lerp(0.,XI,ss(.05,.62,t)); z=lerp(3.3,5.2,ss(.0,.75,t)); lz=lerp(3.3,5.5,ss(0,.8,t)); lx=lerp(0.,XI,ss(0,.55,t)); return (x,y,z),Vector((lx-x,(4.-y),lz-z)).normalized(),lerp(69.,62.,ss(0,.6,t)),.0333*(1-ss(.02,.6,t))
    if shot=='hallf': return (0.,-26.,11.),Vector((0,7.,-11.)).normalized(),72.   # from above: the floor behind the ledge, which no frame of the flight sees
    if shot=='halle': return (0.,-31.,1.83),Vector((0,1,0)),69.
    if shot[:3]=='bay': x,z=bay(int(shot[3:])); return (x,-8.8,z+2.11),Vector((0,1,0)),59.1
    if shot=='court':
        z=lerp(-.6,11.8,t**.85); tilt=lerp(1.50,0.,ss(.02,.92,t)); return (0,-43.,z),Vector((0,math.cos(tilt),math.sin(tilt))).normalized(),66.
    if shot=='slit':
        y=lerp(-1.5,43.,t); t=max(0.,t); z=lerp(2.2,1.9,ss(0,.3,t)); x=lerp(.35,.0,ss(.7,1,t)); up=.10*math.sin(math.pi*min(1,t*1.15))+.03; return (x,y,z),Vector((-.13*math.sin(math.pi*min(1,t*1.1)),1,up)).normalized(),66.
    if shot=='wellx': return (0.,0.,31.5),Vector((0.,-.001,1.)).normalized(),98.   # straight up on the axis: the whole edge of the middle opening
    if shot=='well':
        W=[(.33+.105*k,5.2,4.92+4.872*k,.24-.13*k,.085) for k in range(6)]
        r,z,yaw,tilt=path([(0,8.2,1.75,0,.05),(.065,4.6,1.75,0,.30),(.135,.9,1.8,.0,1.36),(.19,.3,2.3,.05,1.50),(.265,3.2,3.9,.19,.62)]+W+[(.905,4.2,31.3,-.47,.50),(.955,1.2,33.7,-.5,1.28),(1.,0,35.9,-.5,1.50)],t); a=yaw*2*math.pi
        return (-r*math.sin(a),-r*math.cos(a),z),Vector((math.sin(a)*math.cos(tilt),math.cos(a)*math.cos(tilt),math.sin(tilt))),66.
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
    import fl; fl._im.clear(); _M2.clear(); _P.clear()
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
    if k=='bulb': m=M('bulb'); e=m.n('ShaderNodeEmission'); e.inputs[0].default_value=(1,.62,.30,1); e.inputs[1].default_value=BULB[0]; m.l(e.outputs[0],m.o.inputs['Surface']); r=m.m
    else: r=dict(oak=lambda: p((1.05,1.,.95),.55,.4,tex='oak_wood_planks_diff.jpg',sc=1.1,bump=.0006),steel=lambda: p((.62,.61,.60),.28,.5,1.),alu=lambda: p((.70,.70,.69),.42,.5,1.),rubber=lambda: p((.022,.021,.020),.75),paint=lambda: p((.055,.115,.105),.30,.5),leather=lambda: p((.16,.075,.035),.5),glaze=lambda: p((.80,.78,.72),.16,.5),red=lambda: p((.52,.045,.022),.42),linen=lambda: p((.80,.77,.71),.9,.2,trans=.42),canvas=lambda: p((.62,.50,.33),.9,.2,trans=.25),rope=lambda: p((.46,.36,.23),.9,.2),yellow=lambda: p((.86,.50,.035),.6,.3,trans=.35),black=lambda: p((.018,.017,.016),.42),enamel=lambda: p((.70,.68,.62),.28),paper=lambda: p((.74,.71,.64),.85,.2))[k]()
    _M2[k]=r; return r
BULB=[60.]; LAN=(-1.15,1.2,1.0,10.); _mt={}
def put(k,loc,turn=0.,sc=1.,tilt=0.,cam=True,shadow=True):
    d=_P.setdefault('q',np.load(GEO+'props.npz')); out=[]
    for i,q in enumerate(d['names']):
        n,m,sm=str(q).split('|')
        if n!=k: continue
        o=obj('q_%s_%s'%(k,m),mesh('q_'+k,d['V%d'%i],d['F%d'%i],d['U%d'%i],sm=='1'),pm(m)); o.location=loc; o.rotation_euler=(tilt,0,math.radians(turn)); o.scale=(sc,)*3; o.visible_camera=cam; o.visible_shadow=shadow; out.append(o)
    return out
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
def room(i,h,kind='full'):
    # the side walls of the court stay out of the way of a low sun; what lives in the room
    x,z=bay(i)
    for n in ('cleft','cright','cnear','wing'):
        o=bpy.data.objects.get(n)
        if o: bpy.data.objects.remove(o,do_unlink=True)
    P=lambda k,dx,y,turn=0.,**q: person(k,(x+dx,y,z),turn,**(dict(cut=.26,**q) if y<0 else q)); T=lambda k,dx,y,dz=0.,turn=0.,**q: put(k,(x+dx,y,z+dz),turn,**q)
    if h==6: block(x,z,3.35)
    if h==7: P('w_stretch',1.7,-.75,-170); T('chair',-2.1,3.6,0,-35)
    if h==8: T('table',-1.3,3.1,0,4); T('chair',-1.9,2.35,0,172); T('chair',-.4,4.0,0,12); T('cup',-1.55,3.0,.742,40); T('cup',-.85,3.25,.742,-60); P('m_cup',2.2,-.8,75); P('w_stand',2.9,-.5,120)
    if h==9: T('bike',-1.5,5.42,0,2,tilt=-.12); P('g_run',1.6,-.5,-80); P('k_run',2.6,-.9,-80)
    if h==10:
        for k,dx in (('sheetA',-2.35),('sheetB',-.05),('sheetC',1.85)): T(k,dx,2.6,2.35)
        a,b=(x-OW/2,2.6,z+2.43),(x+OW/2,2.6,z+2.43); obj('line',mesh('line',np.array([(a[0],a[1]-.004,a[2]),(b[0],b[1]-.004,b[2]),(b[0],b[1]+.004,b[2]),(a[0],a[1]+.004,a[2]),(a[0],a[1],a[2]+.007),(b[0],b[1],b[2]+.007)]),[(0,1,2),(0,2,3),(0,5,1),(0,4,5)]),pm('rope'))
    if h==11: T('ladder',-1.7,5.0,0,0,tilt=-.20); P('w_reach',1.2,-.14,-160)
    if h==12: T('ball',-1.2,1.75,0)
    if h==13:
        T('table',-1.2,2.9,0,0,sc=1.); T('table',1.1,2.9,0,0)
        for j,(dx,y,t) in enumerate(((-1.9,2.1,176),(-.7,2.05,188),(.6,2.1,172),(1.7,2.15,184),(-1.8,3.75,-4),(-.6,3.7,9),(.7,3.8,-12),(1.9,3.7,3))): T('chair',dx,y,0,t)
        T('cup',-1.7,2.8,.742); T('cup',.4,3.05,.742,120); T('cup',1.3,2.7,.742,60); T('books',-.4,3.0,.742,20)
    if h==14: T('hammock',-.9,3.2,1.75,14)
    if h==15: T('umb',-1.1,2.6,.30,30,tilt=1.15)
    if h==16: T('swing2',-1.5,3.1,0,8)
    if h==17: P('w_walk',-2.9,-.8,95); P('g_run',-1.9,-.5,100); P('m_walk',-4.1,-1.0,95); T('bike',2.0,2.2,0,-24,tilt=-.10)
    if h==18: P('w_dance',-2.45,-.75,-95); P('m_dance',-1.78,-.75,95)
    if h==19: block(x,z,2.35); T('deck',-1.2,2.9,0,-150)
    if h==20: BULB[0]=160.; T('pend',-1.0,3.0,OH); T('table',-1.0,3.0,0,3); T('chair',-1.6,2.25,0,170); T('chair',-.3,3.75,0,6); T('books',-.5,3.05,.742,30); T('cup',-1.4,2.9,.742); lamp((x-1.0,3.0,z+OH-2.3-.20),620.,r=.03)
    if h==21: globe((x-.55,1.7,z+.19),.19,250.,(1.,.62,.32)); T('stool',1.35,2.3,0); T('books',1.35,2.3,.617,25)
    if h==22:
        o=load('lantern.npz',dict(plate=_mt['plate'],stand=_mt['stand']))
        for k,q in o.items(): q.location=(x+LAN[0],LAN[1],z+LAN[2]); q.rotation_euler=(0,0,0 if k in('stand',) else math.radians(-LAN[3])); q.visible_camera=k in('stand',)
        if kind=='lamp':
            dark(); l=lamp((x+LAN[0],LAN[1],z+LAN[2]+.13),900.,(1.,.70,.42),.006); l.data.use_nodes=True; t=l.data.node_tree; e=[n for n in t.nodes if n.type=='EMISSION'][0]; p=t.nodes.new('ShaderNodeLightPath'); m=t.nodes.new('ShaderNodeMath'); m.operation='GREATER_THAN'; m.inputs[1].default_value=1.5; t.links.new(p.outputs['Ray Depth'],m.inputs[0]); t.links.new(m.outputs[0],e.inputs['Strength'])
    if h==23: BULB[0]=200.; T('flamp',-2.6,3.6,0,20); T('deck',-1.5,3.0,0,-115); T('books',-2.05,3.9,0); lamp((x-2.42,3.66,z+1.44),420.,(1.,.56,.26),.028); P('m_sit',-1.42,2.9,-115)
    if h==0: sun(27,180+24,1.5,(.62,.78,1.),.009); T('chair',.9,2.6,0,150)
    if h==1: T('tv',-2.6,2.2,.0,150); T('deck',-1.2,3.7,0,60); lamp((x-2.45,2.5,z+.24),110.,(.45,.66,1.),.12)
    if h==2: sun(5.5,180-30,1.7,(1.,.80,.52),.004); T('chair',-2.,3.5,0,-30); T('ball',.2,3.2,0)
    if h==3: T('tub',-1.3,3.0,0,18); sun(36,180-14,1.5,(.62,.78,1.),.009)
    if h==4: strip((x-OW/2+.02,3.9,z+1.06),260.,(1.,.72,.45),.16,2.1); T('stool',-.55,3.3,0,20); T('cup',-.55,3.3,.617,-50)
    if h==5: T('plane',-.5,2.4,2.0,-60,sc=1.5,tilt=.2); T('chair',-2.0,3.7,0,30)
def eyesky(fn,rot,k,flip=False):
    """a photographed sky for the lens; the light on the concrete stays the computed one"""
    w=bpy.context.scene.world; t=w.node_tree; o=[n for n in t.nodes if n.type=='OUTPUT_WORLD'][0]; old=o.inputs[0].links[0].from_socket; e=t.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(SCAN+fn); m=t.nodes.new('ShaderNodeMapping'); c=t.nodes.new('ShaderNodeTexCoord'); t.links.new(c.outputs['Generated'],m.inputs[0]); m.inputs['Rotation'].default_value=(0,0,math.radians(rot)); t.links.new(m.outputs[0],e.inputs[0]); b=t.nodes.new('ShaderNodeBackground'); t.links.new(e.outputs[0],b.inputs[0]); b.inputs[1].default_value=k; l=t.nodes.new('ShaderNodeLightPath'); x=t.nodes.new('ShaderNodeMixShader'); t.links.new(l.outputs['Is Camera Ray'],x.inputs[0]); t.links.new(old,x.inputs[1]); t.links.new(b.outputs[0],x.inputs[2]); t.links.new(x.outputs[0],o.inputs[0])
def indirect_only():
    """the sun lights nothing directly: only what has bounced once is seen"""
    for l in bpy.data.lights:
        if l.type=='SUN':
            l.use_nodes=True; t=l.node_tree; e=[n for n in t.nodes if n.type=='EMISSION'][0]; p=t.nodes.new('ShaderNodeLightPath'); m=t.nodes.new('ShaderNodeMath'); m.operation='GREATER_THAN'; m.inputs[1].default_value=1.5; t.links.new(p.outputs['Ray Depth'],m.inputs[0]); t.links.new(m.outputs[0],e.inputs['Strength'])
def dark():
    w=bpy.context.scene.world or bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; w.node_tree.nodes.clear(); o=w.node_tree.nodes.new('ShaderNodeOutputWorld'); b=w.node_tree.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value=(0,0,0,1); w.node_tree.links.new(b.outputs[0],o.inputs[0])
HSKY=.42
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
    if shot[:4]=='well': letters(load('well.npz',m),m); sun(el,az,21.); sky(el,az,1.0,sat=.7); eyesky('EveningSkyHDRI022B_2K_HDR.exr',0,1.9)
    if shot=='court': load('court.npz',m); sun(el,az,10.,(1.,.70,.43)); sky(el,az,.40); eyesky('EveningSkyHDRI022B_2K_HDR.exr',0,1.5); kind=='old' and grown()
def letters(o,m):
    """dark inlay at the bottom of the letters; the floor of the ramp stops at the back of the parapet they are cut into"""
    m['ribd']=concrete('ribd2','rib',26,1.8,off=(3.,0.),tint=(.25,.23,.21))
    for k,q in o.items():
        if k.startswith('ribbon_in'): q.data.materials[0]=m['ribd']
        if k=='ramp': V=np.empty(len(q.data.vertices)*3,np.float32); q.data.vertices.foreach_get('co',V); V=V.reshape(-1,3); d=np.hypot(V[:,0],V[:,1]); V[:,:2]*=np.where(d<7.6,7.711/d,1.)[:,None]; q.data.vertices.foreach_set('co',V.ravel()); q.data.update()
def grown():
    """the same front ten years on: paler, streaked under the edges, and the creeper has come"""
    d=np.load(GEO+'ivy.npz'); m=M('leaf'); u=m.n('ShaderNodeUVMap',uv_map='UV'); x=m.n('ShaderNodeSeparateXYZ'); m.l(u.outputs[0],x.inputs[0]); r=m.n('ShaderNodeValToRGB'); e=r.color_ramp; m.l(x.outputs[0],r.inputs[0])
    for i,(p,c) in enumerate(((.0,(.085,.170,.045)),(.42,(.150,.260,.060)),(.60,(.36,.31,.065)),(.74,(.52,.180,.035)),(1.,(.46,.048,.022)))):
        q=e.elements[i] if i<2 else e.elements.new(p); q.position=p; q.color=(*c,1)
    b=m.n('ShaderNodeBsdfPrincipled'); m.l(r.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.48; b.inputs['Specular IOR Level'].default_value=.4; t=m.n('ShaderNodeBsdfTranslucent'); h=m.n('ShaderNodeHueSaturation'); h.inputs['Value'].default_value=1.7; m.l(r.outputs[0],h.inputs['Color']); m.l(h.outputs[0],t.inputs[0]); k=m.n('ShaderNodeMixShader'); k.inputs[0].default_value=.38; m.l(b.outputs[0],k.inputs[1]); m.l(t.outputs[0],k.inputs[2]); m.l(k.outputs[0],m.o.inputs['Surface'])
    one=m.n('ShaderNodeValue'); one.outputs[0].default_value=1.
    for nm,src in (('tau',x.outputs[1]),('cov',one.outputs[0])):
        aov(nm,'VALUE'); aout(m,nm,src)
    obj('ivy',mesh('ivy',d['V'],d['F'],d['U']),m.m)
    for n in ('fa','fas'):
        w=_mt[n]; T=w.node_tree; p=[q for q in T.nodes if q.type=='BSDF_PRINCIPLED'][0]; L=p.inputs['Base Color'].links[0].from_socket; g=T.nodes.new('ShaderNodeNewGeometry'); mp=T.nodes.new('ShaderNodeMapping'); T.links.new(g.outputs['Position'],mp.inputs[0]); mp.inputs['Scale'].default_value=(3.1,3.1,.16); z=T.nodes.new('ShaderNodeTexNoise'); T.links.new(mp.outputs[0],z.inputs['Vector']); z.inputs['Scale'].default_value=1.; z.inputs['Detail'].default_value=5.; c=T.nodes.new('ShaderNodeValToRGB'); T.links.new(z.outputs[0],c.inputs[0]); c.color_ramp.elements[0].position=.40; c.color_ramp.elements[0].color=(1.25,1.24,1.21,1); c.color_ramp.elements[1].position=.66; c.color_ramp.elements[1].color=(.72,.71,.67,1); y=T.nodes.new('ShaderNodeMix'); y.data_type='RGBA'; y.blend_type='MULTIPLY'; y.inputs[0].default_value=1.; T.links.new(L,y.inputs[6]); T.links.new(c.outputs[0],y.inputs[7]); T.links.new(y.outputs[2],p.inputs['Base Color'])
def shmap(fn,el,az,c,ext,n=1024):
    """depth seen from the sun, for the air"""
    sc=bpy.context.scene; S=sundir(el,az); cd=bpy.data.cameras.new('s'); o=bpy.data.objects.new('s',cd); sc.collection.objects.link(o); cd.type='ORTHO'; cd.ortho_scale=ext; cd.clip_end=400; q=S.to_track_quat('Z','Y'); o.matrix_world=Matrix.Translation(Vector(c)+S*150)@q.to_matrix().to_4x4(); old=(sc.camera,sc.render.resolution_x,sc.render.resolution_y,sc.cycles.samples,sc.cycles.use_denoising,sc.cycles.max_bounces); sc.camera=o; sc.render.resolution_x=sc.render.resolution_y=n; sc.cycles.samples=1; sc.cycles.use_denoising=False; sc.cycles.max_bounces=0; render(fn,False); sc.camera,sc.render.resolution_x,sc.render.resolution_y,sc.cycles.samples,sc.cycles.use_denoising,sc.cycles.max_bounces=old; return np.array(o.matrix_world)
if __name__=='__main__' and not MAC:
    a=dict(x.split('=') for x in sys.argv[sys.argv.index('--')+1:]); sh=a['shot']; W=int(a.get('w',640)); sc=setup(W,round(W*827/1512),int(a.get('spp',32)),float(a.get('thr',.04))); build(sh,'live' in a,a.get('kind','full')); passes('position','normal','diffuse_color'); el,az=SUN.get(sh,(9,214))
    if 'sm' in a: M_=shmap('/home/claude/og/film/out/sm_%s.exr'%sh,el,az,{'slit':(0,22,8),'well':(0,0,17),'court':(0,-30,14)}[sh],{'slit':56,'well':46,'court':150}[sh]); np.save('/home/claude/og/film/out/sm_%s.npy'%sh,M_)
    for t in a.get('t','0.3').split(','):
        p,d,f,*sv=cams(sh,float(t)); o=cam(p,Vector(p)+d,f,0.,(0,sv[0] if sv else 0)); n='%s_%s'%(sh,t.replace('.','')); render('/home/claude/og/film/out/%s.exr'%n,False); np.save('/home/claude/og/film/out/%s_cam.npy'%n,np.array(o.matrix_world)); bpy.data.objects.remove(o)
