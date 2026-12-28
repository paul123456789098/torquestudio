# coast: sand, golden grass, six figures; or a plain reference stage
def fbm(x,y,oct_,sc_,seed):
    r=np.random.default_rng(seed); n=256; g=r.random((n,n)).astype(np.float32); out=np.zeros_like(x); a=1.; t=0.
    for k in range(oct_):
        u=x*sc_*2**k+k*17.3; v=y*sc_*2**k+k*5.1; i=np.floor(u).astype(int); j=np.floor(v).astype(int); fu=u-i; fv=v-j; fu=fu*fu*(3-2*fu); fv=fv*fv*(3-2*fv); G=lambda a_,b_:g[b_%n,a_%n]
        out+=a*((G(i,j)*(1-fu)+G(i+1,j)*fu)*(1-fv)+(G(i,j+1)*(1-fu)+G(i+1,j+1)*fu)*fv-.5)*2; t+=a; a*=.5
    return out/t
def sst(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
LAND=dict(dict(y0=60.,slant=.56,near=33.,far=128.,wob=8.,rise=1.9,dip=.50),**(CFG.get('land') or ({} if MODE!='final' else dict(y0=62.,slant=-.62,near=26.,far=125.,wob=9.,rise=1.9,dip=.45,dx=-3.))))
def coastline(x): return np.clip(LAND['y0']+LAND['slant']*x,LAND['near'],LAND['far'])+LAND['wob']*fbm(x,x*0+3.,3,.026,11)+2.4*fbm(x,x*0+9.,3,.12,12)
def height(x,y):
    d=y-coastline(x); beach=np.where(d<0,d*.10,np.minimum(d*.060,.50)); dune=sst(4,19,d)*(LAND['rise']+1.9*fbm(x,y*1.3,4,.032,13)+.60*fbm(x,y,3,.15,14)); dune=dune*(1-LAND['dip']*np.exp(-((x-LAND.get('dx',4.))/17.)**2)); blow=sst(.10,.42,fbm(x,y,3,.055,24))*sst(6,14,d) # blowouts, bare sand
    return beach+np.maximum(dune-blow*.55,-.1)+.05*fbm(x,y,3,.7,15)*sst(1,5,d)-sst(210,300,y)*9.,d,blow
def build_land():
    X0=CFG.get('half',88.); xs=np.arange(-X0,X0+.01,.30); ys=np.concatenate([np.arange(LAND['near']-14,LAND['near']+70,.27),np.geomspace(LAND['near']+70.3,310,230)]); x,y=np.meshgrid(xs,ys); z,d,_=height(x,y); ny,nx=x.shape
    v=np.stack([x,y,z],-1).reshape(-1,3).astype(np.float32); i=np.arange(nx*ny).reshape(ny,nx); f=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4)
    me=bpy.data.meshes.new('land'); me.vertices.add(len(v)); me.vertices.foreach_set('co',v.ravel()); me.loops.add(f.size); me.loops.foreach_set('vertex_index',f.ravel().astype(np.int32)); me.polygons.add(len(f)); me.polygons.foreach_set('loop_start',np.arange(len(f),dtype=np.int32)*4); me.polygons.foreach_set('use_smooth',np.ones(len(f),bool)); me.update(calc_edges=True)
    o=bpy.data.objects.new('land',me); sc.collection.objects.link(o)
    M=Mt('sand'); g=M.n('ShaderNodeNewGeometry'); P=g.outputs['Position']; sx=M.n('ShaderNodeSeparateXYZ'); M.l(P,sx.inputs[0]); n1=M.noise(P,.35,8,.62); n2=M.noise(P,6.,6,.7); c=M.mix(M.ramp(n1,.3,.7),lin('#cdb893'),lin('#e3d3b2')); c=M.mix(M.ramp(n2,.45,.8,0,.35),c,lin('#a98f68'))
    soil=M.ramp(M.math('ADD',sx.outputs[2],M.math('MULTIPLY',n1,.5)),.85,1.5); c=M.mix(soil,c,M.mix(M.ramp(n2,.3,.7),lin('#8f7a4e'),lin('#6d6038'))); wet=M.ramp(M.math('ADD',sx.outputs[2],M.math('MULTIPLY',n1,.10)),.07,.19,1,0); c=M.mix(wet,c,lin('#7d6a50'))
    p=M.n('ShaderNodeBsdfPrincipled'); M.l(c,p.inputs['Base Color']); M.l(M.ramp(wet,0,1,.95,.30),p.inputs['Roughness']); M.l(M.ramp(sx.outputs[2],-.16,.015),p.inputs['Alpha']); w=M.n('ShaderNodeTexWave',wave_type='BANDS',bands_direction='DIAGONAL'); M.l(P,w.inputs[0]); w.inputs['Scale'].default_value=1.6; w.inputs['Distortion'].default_value=9; w.inputs['Detail'].default_value=3; w.inputs['Detail Scale'].default_value=.6
    b=M.n('ShaderNodeBump'); b.inputs['Strength'].default_value=.55; b.inputs['Distance'].default_value=.05; M.l(M.math('ADD',w.outputs[1],M.math('MULTIPLY',n2,1.2)),b.inputs['Height']); M.l(b.outputs[0],p.inputs['Normal']); M.l(p.outputs[0],M.o.inputs[0]); me.materials.append(M.m); return o
def grass_mat():
    M=Mt('grass'); oi=M.n('ShaderNodeObjectInfo'); g=M.n('ShaderNodeNewGeometry'); at=M.n('ShaderNodeAttribute',attribute_name='tip'); pp=M.noise(g.outputs['Position'],.05,4,.6)
    a=M.mix(oi.outputs['Random'],lin('#b8925a'),lin('#e6cd98')); b=M.mix(oi.outputs['Random'],lin('#8d8450'),lin('#b9a968')); c=M.mix(M.ramp(pp,.47,.72,0,.85),a,b); c=M.mix(at.outputs['Fac'],M.mix(.55,c,lin('#4a4428')),c)
    d=M.n('ShaderNodeBsdfDiffuse'); t=M.n('ShaderNodeBsdfTranslucent'); M.l(c,d.inputs[0]); M.l(c,t.inputs[0]); mx=M.n('ShaderNodeMixShader'); mx.inputs[0].default_value=.38; M.l(d.outputs[0],mx.inputs[1]); M.l(t.outputs[0],mx.inputs[2]); M.l(mx.outputs[0],M.o.inputs[0]); return M.m
def tuft(k,mat,nb,h0,h1,sp,wd,seedhead):
    r=np.random.default_rng(100+k); V=[];F=[];T=[]
    for q in range(nb):
        a=r.uniform(0,2*np.pi); ro=sp*np.sqrt(r.random()); bx,by=ro*np.cos(a),ro*np.sin(a); h=r.uniform(h0,h1); lean=r.uniform(.12,.55)*h; la=a+r.normal(0,.7); wx=.30*h; dirv=np.array([np.cos(la),np.sin(la)]); sid=np.array([-dirv[1],dirv[0]]); n=4; base=len(V)
        for i in range(n+1):
            t=i/n; w=wd*(1-t**2.2)*.5+.0012; cx=bx+dirv[0]*lean*t**1.9+wx*.35*t**2; cy=by+dirv[1]*lean*t**1.9; z=h*(t-.16*t**3); V+= [(cx-sid[0]*w,cy-sid[1]*w,z),(cx+sid[0]*w,cy+sid[1]*w,z)]; T+=[t,t]
            if i: F.append((base+2*i-2,base+2*i-1,base+2*i+1,base+2*i))
        if r.random()<seedhead:
            z0=h*.84; tip=np.array([bx+dirv[0]*lean+wx*.35,by+dirv[1]*lean]); b=len(V); hw=.016; V+=[(tip[0]-hw,tip[1],z0),(tip[0]+hw,tip[1],z0),(tip[0]+hw*.4,tip[1]+.01,z0+.16),(tip[0]-hw*.4,tip[1]+.01,z0+.16)]; T+=[1,1,1,1]; F.append((b,b+1,b+2,b+3))
    me=bpy.data.meshes.new('tuft%d'%k); me.from_pydata(V,[],F); q=me.attributes.new('tip','FLOAT','POINT'); q.data.foreach_set('value',np.array(T,np.float32)); me.materials.append(mat); return bpy.data.objects.new('tuft%d'%k,me)
def scatter(clear):
    col=bpy.data.collections.new('tufts'); mat=grass_mat()
    for k in range(7): col.objects.link(tuft(k,mat,int(CFG.get('blades',44)),.34 if k<5 else .7,.80 if k<5 else 1.25,.30,.020,.0 if k<3 else .5))
    n=int(CFG.get('tufts',90000)); X0=CFG.get('half',88.); x=rng.uniform(-X0,X0,n*3); dd=4+(170*rng.random(n*3)**1.75); y=coastline(x)+dd; z,d,bl=height(x,y); dens=sst(6.,11.,d+5*fbm(x,y,3,.13,21))*np.clip(.80+.8*fbm(x,y,4,.075,22),.05,1.)*(1-.93*bl); k=(rng.random(n*3)<dens)&(z>.35)
    for (cx,cy,cr) in clear: k&=(((x-cx)/cr)**2+((y-cy)/(cr*.55))**2)>1
    x,y,z=x[k][:n],y[k][:n],z[k][:n]; me=bpy.data.meshes.new('pts'); me.vertices.add(len(x)); me.vertices.foreach_set('co',np.stack([x,y,z-.02],-1).astype(np.float32).ravel()); me.update(); o=bpy.data.objects.new('pts',me); sc.collection.objects.link(o)
    g=bpy.data.node_groups.new('sc','GeometryNodeTree'); g.interface.new_socket('Geometry',in_out='INPUT',socket_type='NodeSocketGeometry'); g.interface.new_socket('Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry'); N=g.nodes.new; gi=N('NodeGroupInput'); go=N('NodeGroupOutput'); ip=N('GeometryNodeInstanceOnPoints'); ci=N('GeometryNodeCollectionInfo'); ci.inputs[0].default_value=col; ci.inputs['Separate Children'].default_value=True; ci.inputs['Reset Children'].default_value=True; ip.inputs['Pick Instance'].default_value=True
    def rnd(tp,a,b):
        q=N('FunctionNodeRandomValue'); q.data_type=tp
        for nm,v in (('Min',a),('Max',b)):
            for s_ in q.inputs:
                if s_.name==nm and s_.enabled: s_.default_value=v
        return q,[o_ for o_ in q.outputs if o_.enabled][0]
    rv,rvo=rnd('FLOAT_VECTOR',(-.10,-.10,0),(.16,.10,6.283)); rs,rso=rnd('FLOAT',.7,1.35); ri,rio=rnd('INT',0,6)
    l=g.links.new; l(gi.outputs[0],ip.inputs['Points']); l(ci.outputs[0],ip.inputs['Instance']); l(rvo,ip.inputs['Rotation']); l(rso,ip.inputs['Scale']); l(rio,ip.inputs['Instance Index']); l(ip.outputs[0],go.inputs[0]); m=o.modifiers.new('s','NODES'); m.node_group=g; print('tufts',len(x),flush=True)
def at(sx,dist): return (sx-756)*.01*(dist)/20., dist-20. # design px -> world x, y at a distance from the camera
FIGM={}
def ground(x,y): return float(min(height(np.array([x+a]),np.array([y+b]))[0][0] for a in (-1.2,0,1.2) for b in (-.8,.8)))-.12
def figure(kind,sx,dist,k,rz=0.):
    x,y=at(sx,dist); g=ground(x,y); z=-y; mt=FIGM.get('s') or FIGM.setdefault('s',stone('fig',3.2,False,.62,(.94,.92,.88),.3)); P=lambda n,dx,h,dz=0.,r=0.,q=1.: put(n,x+dx*k,g+h*k,z+dz*k,mt,k*q,rz+r)
    if kind=='bow': P('f_bow',0,3.98); P('f_neck',0,4.40); P('f_bowl',0,5.72)
    if kind=='ball': P('f_post',0,3.30); P('f_ball',0,4.20)
    if kind=='dia':
        for i in range(7): P('diaA' if i%2 else 'diaB',0,.35+i*.46*1.35+.31,0,.1*i,1.35)
    if kind=='horse': P('f_horse',0,3.92)
    if kind=='two': P('f_talA',-1.37,4.24); P('f_talB',1.37,4.24); P('f_ball',0,2.35)
    if kind=='disks':
        h=0.
        for i in range(6): 
            big=i%2==1; h+=.46 if big else .62; P('f_dskA' if big else 'f_dskB',.06*((i*7)%3-1),h,0,i*1.1)
    return (x,y,2.3*k)
clear=[]
if MODE in('hero','final'):
    build_land()
    FG=CFG.get('figs',{'hero':[('bow',168,80,.70),('ball',330,82,.70),('dia',462,104,.98),('horse',1078,121,1.26),('two',1236,132,1.26),('disks',1388,146,1.60)],'final':[('horse',146,118,1.22),('two',322,108,1.05),('disks',470,98,1.0),('dia',1082,90,.80),('ball',1222,88,.70),('bow',1376,84,.70)]}[MODE])
    for f in FG: clear.append(figure(f[0],f[1],f[2],f[3],f[4] if len(f)>4 else 0.))
    scatter(clear)
    # boulders along the water
    rk=stone('rk',3.,'only',0,(.93,.92,.90),.7); r=np.random.default_rng(77)
    for q in range(CFG.get('rocks',34)):
        x=float(r.uniform(-34,62)); y=float(coastline(np.array([x]))[0]+r.normal(.6,1.3)); s_=float(np.exp(r.normal(-.75,.5))); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5,radius=1,location=(x,y,float(height(np.array([x]),np.array([y]))[0][0])+s_*.10)); o=bpy.context.object; o.scale=(s_*r.uniform(.9,1.6),s_*r.uniform(.7,1.2),s_*r.uniform(.45,.85)); o.rotation_euler=(r.uniform(-.3,.3),r.uniform(-.3,.3),r.uniform(0,6.28)); bpy.ops.object.shade_smooth()
        for tp,sz,st in (('VORONOI',1.1,.55),('CLOUDS',.42,.16)):
            tx=bpy.data.textures.new('t%d%s'%(q,tp),tp); tx.noise_scale=sz; m=o.modifiers.new(tp,'DISPLACE'); m.texture=tx; m.strength=st; m.mid_level=.5; m.texture_coords='GLOBAL'
        o.data.materials.append(rk)
    # far headland
    xs=np.linspace(-1500,1500,900); hd=np.stack([np.maximum(0,(34*sst(-150,-520,xs)+46*sst(520,1150,xs))*(1+.35*fbm(xs,xs*0,5,.006,31))+2*fbm(xs,xs*0,4,.03,32)) for _ in range(1)])[0]
    V=[];F=[]
    for i,x in enumerate(xs): V+=[(x,1400,-1),(x,1430,hd[i]*.55),(x,1500,hd[i])]
    for i in range(len(xs)-1):
        for j in range(2): a=i*3+j; F.append((a,a+3,a+4,a+1))
    me=bpy.data.meshes.new('head'); me.from_pydata(V,[],F); M=Mt('head'); p=M.n('ShaderNodeBsdfDiffuse'); p.inputs[0].default_value=lin('#8a8465')+[1]; M.l(p.outputs[0],M.o.inputs[0]); me.materials.append(M.m); o=bpy.data.objects.new('head',me); sc.collection.objects.link(o)
if MODE=='ref': # the hero bodies exactly where the page puts them, for a side by side check
    def simple(name,img_,tile,metal,rough,off=(0,0,0),bump=.5,norm=None):
        M=Mt(name); t=M.n('ShaderNodeTexCoord'); m=M.n('ShaderNodeMapping'); M.l(t.outputs['Object'],m.inputs[0]); m.inputs[3].default_value=(1/tile,)*3; m.inputs[1].default_value=off; x=M.n('ShaderNodeTexImage',image=img(img_),projection='BOX',projection_blend=.1); M.l(m.outputs[0],x.inputs[0]); p=M.n('ShaderNodeBsdfPrincipled'); M.l(x.outputs[0],p.inputs['Base Color']); p.inputs['Metallic'].default_value=metal; p.inputs['Roughness'].default_value=rough
        b=M.n('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=.01; w=M.n('ShaderNodeRGBToBW'); M.l(x.outputs[0],w.inputs[0]); M.l(w.outputs[0],b.inputs['Height']); M.l(b.outputs[0],p.inputs['Normal']); M.l(p.outputs[0],M.o.inputs[0]); return M.m
    hz=529.; Yp=lambda sy:2.4+(hz-sy)*.01; by=hz-86; st=stone('s',4.,True)
    put('plinth',0,Yp(by+170),0,st); put('ful',0,Yp(by),0,simple('g','gilt_c.jpg',2.,.9,.38)); put('beam',0,Yp(by-44),0,simple('w','wood_c.jpg',4.,0,.45)); put('disc',0,Yp(by-44-130),0,simple('d','azul_c.jpg',2.8,0,.42,(.5,.5,.5),.3))
    bpy.ops.mesh.primitive_plane_add(size=1,location=(0,400,0)); o=bpy.context.object; o.scale=(3000,900,1); M=Mt('sea'); p=M.n('ShaderNodeBsdfPrincipled'); p.inputs['Base Color'].default_value=lin('#4d6c74')+[1]; p.inputs['Roughness'].default_value=.03; p.inputs['IOR'].default_value=1.33; t=M.n('ShaderNodeTexCoord'); mp=M.n('ShaderNodeMapping'); M.l(t.outputs['Object'],mp.inputs[0]); gg=M.n('ShaderNodeNewGeometry'); nz=M.noise(gg.outputs['Position'],1.1,5,.55); b=M.n('ShaderNodeBump'); b.inputs['Strength'].default_value=.10; b.inputs['Distance'].default_value=.12; M.l(nz,b.inputs['Height']); M.l(b.outputs[0],p.inputs['Normal']); M.l(p.outputs[0],M.o.inputs[0]); o.data.materials.append(M.m)
    sc.render.film_transparent=False
