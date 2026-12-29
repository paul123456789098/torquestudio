# the slot machine: scanned painted steel, chrome, three reels behind glass, lamps all round, a sign on top and an arm to pull
from sign import *
from shapely.geometry import box
from shapely.ops import unary_union
def rrect(cx,cz,w,h,r,q=16): return box(cx-w/2+r,cz-h/2+r,cx+w/2-r,cz+h/2-r).buffer(r,quad_segs=q)
def scanpaint(name,img,scale=.36,coat=1.,wet=.5):
    """painted steel from a scan, rained on"""
    m=M(name);o=m.coord('Object');v=m.scale(o,scale,rot=(0,0,0));c=m.img(TEX+img,v,color=True,proj='BOX',blend=.1);k=m.bw(m.img(TEX+'paint_mask.jpg',v,proj='BOX',blend=.1));r=m.bw(m.img(TEX+'paint_rough.jpg',v,proj='BOX',blend=.1))
    sm=m.bw(m.img(DL+'finger2_rough.jpg',m.scale(o,.30,rot=(.3,.2,.4)),proj='BOX'));cav=m.ao(.07);d=(1.-cav).step(.10,.75)*m.noise(o,5,6).step(.25,.7);c=m.mix(d*.8,c,(.012,.009,.012,1));big=m.noise(o,.9,4);c=m.mulc(c,m.mix(big.step(.3,.7),(.72,.72,.74,1),(1.,1.,1.,1)))
    bv=m.n('ShaderNodeBevel',samples=4);bv.inputs['Radius'].default_value=.012;g=m.n('ShaderNodeNewGeometry');dt=m.n('ShaderNodeVectorMath',operation='DOT_PRODUCT');m.t.links.new(bv.outputs[0],dt.inputs[0]);m.t.links.new(g.outputs['Normal'],dt.inputs[1]);edge=((1.-E(m.t,dt.outputs['Value']))*6.+m.noise(o,30,6,.68)*.6).step(.84,.92);c=m.mix(edge*.9,c,(.23,.205,.20,1))
    h=m.bump(m.noise(o,42,2),.05,.004,m.bump(k,.6,.004));p=m.principled(Base_Color=c,Metallic=(edge*.85),Roughness=(r-.5)*1.5+.42+(1.-k)*.3,Coat_Weight=(k*(1.-edge)).clamp()*coat,Coat_Roughness=((sm-.40)*.24+.035+d*.3).max(.02),Coat_IOR=1.5,Normal=h);return m.done(p)
def chrome(name='chrome',rough=.07):
    m=M(name);o=m.coord('Object');sm=m.bw(m.img(DL+'finger2_rough.jpg',m.scale(o,.45,rot=(.6,.1,.9)),proj='BOX'));scr=m.bw(m.img(DL+'scratch3_1.jpg',m.scale(o,.7,rot=(.1,.8,.3)),proj='BOX'));pit=m.noise(o,38,6,.7).step(.64,.70);cav=m.ao(.05);d=(1.-cav).step(.2,.9)
    c=m.mix(pit*.6+0.,(.72,.70,.73,1),(.14,.08,.05,1));c=m.mix(d*.45,c,(.07,.055,.06,1));return m.done(m.principled(Base_Color=c,Metallic=1.,Roughness=((sm-.42)*.30+rough+scr*.14+pit*.4+d*.2).max(.03),Normal=m.bump(m.noise(o,7,2),.03,.02,m.bump(scr,.15,.002))))
def paneglass(name='pane'):
    m=M(name);o=m.coord('Object');du=m.bw(m.img(DL+'finger2_rough.jpg',m.scale(o,.33,rot=(1.57,0,.2)),proj='BOX'));sc_=m.bw(m.img(DL+'scratch3_1.jpg',m.scale(o,.4),proj='BOX'));fr=m.n('ShaderNodeFresnel');fr.inputs['IOR'].default_value=1.52;gl=m.n('ShaderNodeBsdfGlossy');m.set(gl.inputs['Roughness'],((du-.42)*.35+.01).max(.004));tr=m.n('ShaderNodeBsdfTransparent');tr.inputs['Color'].default_value=(.96,.97,.97,1);df=m.n('ShaderNodeBsdfDiffuse');df.inputs['Color'].default_value=(.55,.5,.55,1);a=m.n('ShaderNodeMixShader');m.set(a.inputs[0],(du-.42).clamp()*.05+sc_*.04);m.t.links.new(tr.outputs[0],a.inputs[1]);m.t.links.new(df.outputs[0],a.inputs[2]);x=m.n('ShaderNodeMixShader');gb=m.n('ShaderNodeNewGeometry');m.set(x.inputs[0],E(m.t,fr.outputs[0])*(1.-E(m.t,gb.outputs['Backfacing'])));m.t.links.new(a.outputs[0],x.inputs[1]);m.t.links.new(gl.outputs[0],x.inputs[2]);return m.done(x)
def tube(name,pts,r,mat,cyc=True):
    cu=bpy.data.curves.new(name,'CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=5;s=cu.splines.new('POLY');s.points.add(len(pts)-1);s.points.foreach_set('co',np.c_[np.array(pts,float),np.ones(len(pts))].astype(np.float32).ravel());s.use_cyclic_u=cyc;cu.materials.append(mat);o=link(bpy.data.objects.new(name,cu));return o
def even(poly,gap,off=0.):
    L=poly.exterior;n=max(3,round(L.length/gap));return [np.array(L.interpolate((i+off)/n,normalized=True).coords[0]) for i in range(n)]
def reel(name,w,h,R,cell,cx,cz,y,mat,over=.10,seg=60):
    """piece of a drum seen through a window; uv: u across, v in cells from the middle"""
    an=math.asin(min(.98,(h/2+over)/R));t=np.linspace(-an,an,seg+1);nx=8;xs=np.linspace(-w/2-over*.6,w/2+over*.6,nx+1);P=[];UV=[]
    for a in t:
        for x in xs: P.append((cx+x,y+R-R*math.cos(a),cz+R*math.sin(a)));UV.append((x/w+.5,R*a/cell+.5))
    P=np.array(P);UV=np.array(UV);I=[]
    for i in range(seg):
        for j in range(nx): A=i*(nx+1)+j;I+=[[A,A+1,A+nx+2],[A,A+nx+2,A+nx+1]]
    I=np.array(I);me=raw_mesh(name,P,I);u=me.uv_layers.new(name='UVMap');u.data.foreach_set('uv',UV[I.ravel()].astype(np.float32).ravel());me.materials.append(mat);return link(bpy.data.objects.new(name,me))
def reelmat(name,cover=None,k=1.,mode='light'):
    """light: even back light; uv: coordinates as colour; art: a stand-in cover for look tests"""
    m=M(name);e=m.n('ShaderNodeEmission');uv=m.coord('UV')
    if mode=='uv': m.t.links.new(uv,e.inputs[0]);e.inputs[1].default_value=1.;return m.done(e)
    if cover:
        x=m.n('ShaderNodeSeparateXYZ');m.t.links.new(uv,x.inputs[0]);v=E(m.t,x.outputs[1]);im=m.img(cover,uv,color=True);inn=(v-.5)._m('ABSOLUTE');fr=v._m('FRACT');n=m.n('ShaderNodeCombineXYZ');m.t.links.new(x.outputs[0],n.inputs[0]);cc=(fr-.5)*1.045+.5;m.t.links.new(cc.s,n.inputs[1]);im=m.img(cover,n.outputs[0],color=True);edge=((fr-.5)._m('ABSOLUTE')-.478).step(-.004,.004);c=m.mix(edge,im,(.9,.72,.42,1));m.t.links.new(c if not isinstance(c,E) else c.s,e.inputs[0])
    else: e.inputs[0].default_value=(1,1,1,1)
    # tubes behind the strip: brightest in the middle, dying towards the rims
    x=m.n('ShaderNodeSeparateXYZ');m.t.links.new(uv,x.inputs[0]);v=(E(m.t,x.outputs[1])-.5)*2.;f=(1.-(v*v)*.62).max(.12)*(1.+(v*9.)._m('COSINE')*.05);m.set(e.inputs[1],f*k);return m.done(e)
W0,H0,D0=5.9,2.42,1.15;Z0=.10
WIN=[(0.,1.43,2.5,1.80,1.7,1.75),(-2.06,1.43,1.15,1.02,1.05,.812),(2.06,1.43,1.15,1.02,1.05,.812)]   # cx,cz,w,h,drum radius,cell
def machine(mt,at=(0,0,0),lamps=1.,reels=('art',None),groups=True,sign=True,seed=5,detail=True,body='paint_violet.jpg',covers=None,rk=2.2):
    """mt: dict of shared materials"""
    ax,ay,az=at;P0=lambda x,y,z:(ax+x,ay+y,az+z);B=rrect(0,Z0+H0/2,W0,H0,.26);wins=[rrect(cx,cz,w,h,.10) for cx,cz,w,h,_,_ in WIN];O=[];T=lambda me:(lambda o:(setattr(o,'location',(ax,ay,az)),O.append(o),o)[-1])(link(bpy.data.objects.new(me.name,me)))
    front=B.buffer(-.02).difference(unary_union([w.buffer(.035) for w in wins]));T(extr('front',[front],.05,.008,mt['body'],-.0,1,.02));T(extr('shell',[B,B.buffer(-.05)],D0,.02,mt['side'],-.01,2,.02));T(extr('rear',[B.buffer(-.03)],.02,.002,mt['side'],D0-.05,1,.04))
    # chrome lip round the front and round every window
    r=B.buffer(-.015);tube('lip',[P0(x,-.012,z) for x,z in rings(r,.03)[0]],.036,mt['chrome'])
    for w in wins:
        T(extr('bez',[w.buffer(.095),w.buffer(-.004)],.13,.030,mt['chrome'],-.085,5,.012));T(extr('bez2',[w.buffer(.02),w.buffer(-.035)],.10,.012,mt['black'],-.02,3,.012));T(extr('pane',[w.buffer(.0)],.006,.001,mt['pane'],-.028,1,.03))
        T(extr('box',[w.buffer(.10),w.buffer(.075)],.62,.004,mt['black'],.03,1,.03))
    for i,(cx,cz,w,h,R,cell) in enumerate(WIN):
        g='reel'+'CLR'[i];mode,cv=reels;m=reelmat(f'reel{i}_{ax}',(covers[i] if covers else cv) if mode=='art' else None,rk,mode if mode!='art' else 'light');o=reel('reel',w,h,R,cell,cx,cz,.075,m);o.location=(ax,ay,az)
        if groups: o.lightgroup=g
    wire=mt['wire'];n=0
    # chase lamps in three phases
    path_=rrect(0,Z0+H0/2,W0-.30,H0-.30,.17);pts=even(path_,.158);pts=pts[:len(pts)//3*3];rg=np.random.default_rng(seed)
    for i,p in enumerate(pts): bulb(P0(p[0],-.004,p[1]),wire,f'run{i%3}' if groups else None,.85+.3*rg.random(),lamps*1.25,r=.031,rot=rg.random()*6.28)
    for sx in(-1,1):
        for i in range(9): bulb(P0(sx*1.365,-.004,.72+i*.178),wire,f'run{i%3}' if groups else None,.85+.3*rg.random(),lamps*1.0,r=.027,rot=rg.random()*6.28)
    if detail: # rivets and screws
        s=lathe('rivet',[(.020,0),(.019,.006),(.013,.012),(.0,.014)],12,mt['chrome'])
        for p in even(rrect(0,Z0+H0/2,W0-.13,H0-.13,.21),.30,.5): o=link(bpy.data.objects.new('rv',s));o.location=P0(p[0],-.003,p[1])
        T(extr('plate',[rrect(0,.30,2.3,.25,.05)],.03,.010,mt['black'],-.022,2,.02));T(extr('plate2',[rrect(0,.30,2.36,.31,.07),rrect(0,.30,2.28,.23,.045)],.05,.012,mt['chrome'],-.045,3,.02))
        for x in(-2.45,2.45): T(extr('foot',[rrect(x,.06,.5,.12,.03)],D0-.1,.01,mt['black'],.05,1,.03))
    if sign:
        word='TOP GAMES';cap=.50;x=0.;gl=[]
        for ch in word:
            if ch==' ': x+=.30*cap*1.5;continue
            g=glyph(ch);gl.append((ch,x));x+=(g.bounds[2]+.115)*cap
        x-=.115*cap;off=-x/2;y0=.30;zb=Z0+H0+.075
        for ch,xx in gl: sign_small(ch,mt,P0(off+xx,y0,zb),cap,lamps,'sign' if groups else None,seed+ord(ch))
        for z in(zb+.10,zb+cap-.10): tube('rail',[P0(off-.08,y0+.13,z),P0(off+x+.08,y0+.13,z)],.016,mt['steel'],False)
        for xx in np.linspace(off+.15,off+x-.15,5): tube('post',[P0(xx,y0+.13,zb-.12),P0(xx,y0+.13,zb+cap-.08)],.016,mt['steel'],False)
    return O
def sign_small(ch,mt,at,cap,lamp,group,seed):
    g=soft(glyph(ch),.014);w=.030;dep=.42;tray=.17;inn=g.buffer(-w,join_style='round',quad_segs=6);Mw=Matrix.Translation(at)@Matrix.Scale(cap,4);me=extr('sw_'+ch,[g,inn],dep,.008,[mt['side'],mt['red']],-dep/2,1,.02);mid=g.buffer(-w*.5);prepare(mid);c=np.empty(len(me.polygons)*3,np.float32);me.polygons.foreach_get('center',c);c=c.reshape(-1,3);me.polygons.foreach_set('material_index',(contains_xy(mid,c[:,0],c[:,2])&(c[:,1]<-dep/2+tray+.02)).astype(np.int32))
    for q in(me,extr('sf_'+ch,[g.buffer(-w*.7)],.02,.002,[mt['red']],-dep/2+tray,1,.03),extr('sb_'+ch,[g.buffer(-w*.6)],.02,.002,[mt['side']],dep/2-.05,1,.03)): o=link(bpy.data.objects.new(q.name,q));o.matrix_world=Mw
    p,h=midline(g.buffer(-w),.150);rg=np.random.default_rng(seed)
    for x,z in p: bulb(Mw@Vector((x,-dep/2+tray,z)),mt['wire'],group,.82+.3*rg.random(),lamp*.55,r=.0215,rot=rg.random()*6.28)
def arm(mt,at=(0,0,0),ang=0.):
    """the lever; ang 0 up .. 1 pulled"""
    ax,ay,az=at;x=W0/2+.20;z0=1.02;yh=.16;s=lathe('hub',[(.0,.16),(.10,.16),(.15,.13),(.17,.05),(.17,0)],36,mt['chrome']);o=link(bpy.data.objects.new('hub',s));o.matrix_world=Matrix.Translation((ax+x-.17,ay+yh,az+z0))@Matrix.Rotation(math.pi/2,4,'Z')
    t=.10-ang*1.75;L=1.12;d=Vector((0,-math.sin(-t)*1.,math.cos(t)));p0=Vector((ax+x+.02,ay+yh,az+z0));p1=p0+Vector((.0,-math.sin(ang*1.75-.10)*L,math.cos(ang*1.75-.10)*L));tube('shaft',[p0,p0.lerp(p1,.5),p1],.032,mt['chrome'],False);bpy.ops.mesh.primitive_uv_sphere_add(radius=.135,segments=64,ring_count=32,location=p1);b=bpy.context.object;b.data.materials.append(mt['red']);b.data.polygons.foreach_set('use_smooth',np.ones(len(b.data.polygons),bool));return p1
def kit(lampK=2500,wirek=150):
    bl=M('black');o=bl.coord('Object');sm=bl.bw(bl.img(DL+'finger2_rough.jpg',bl.scale(o,.5),proj='BOX'));black=bl.done(bl.principled(Base_Color=(.010,.009,.013,1),Roughness=((sm-.4)*.35+.10).max(.05)))
    return {'body':scanpaint('body','paint_violet.jpg'),'side':scanpaint('side_','paint_violet.jpg',.5),'red':paint('mred'),'chrome':chrome(),'steel':steel(),'black':black,'pane':paneglass(),'wire':filament('wire',lampK,wirek)}
