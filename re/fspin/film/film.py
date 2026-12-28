"""Formula Spin, the shoot: one night set, several camera set-ups. Same helpers as hero.py (materials, meshes)."""
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(SRC)),'hero.py')).read(),'hero.py','exec'))
GROUPS=[]
def grp(o,g):
    vl=bpy.context.view_layer
    if g not in GROUPS: vl.lightgroups.add(name=g); GROUPS.append(g)
    o.lightgroup=g; return o
def vol(name,dens,an,lo,hi,noise=None):
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; [t.nodes.remove(n) for n in list(t.nodes) if n.type=='BSDF_PRINCIPLED']; s=t.nodes.new('ShaderNodeVolumeScatter'); s.inputs['Density'].default_value=dens; s.inputs['Anisotropy'].default_value=an; t.links.new(s.outputs[0],[n for n in t.nodes if n.type=='OUTPUT_MATERIAL'][0].inputs['Volume'])
    if noise:
        q=NT.__new__(NT); q.m=m; q.t=t; q.N=t.nodes; q.L=t.links; q.b=None; g=q.n('ShaderNodeNewGeometry').outputs['Position']; z=q.n('ShaderNodeSeparateXYZ',i={0:g}).outputs; sc=q.n('ShaderNodeVectorMath',operation='MULTIPLY',i={0:g,1:(1.,1.,1.7)}).outputs[0]
        n=q.noise(sc,noise.get('f',1.5),5,.58); k=q.ss(n,noise.get('a',.42),noise.get('b',.72)); fall=q.math('SUBTRACT',1.,q.ss(z[2],noise.get('z0',.05),noise.get('z1',.9))); q.L.new(q.math('MULTIPLY',q.math('MULTIPLY',k,q.math('ADD',fall,noise.get('top',.05))),dens),s.inputs['Density'])
    bpy.ops.mesh.primitive_cube_add(size=1,location=[(a+b)/2 for a,b in zip(lo,hi)]); o=bpy.context.object; o.scale=[b-a for a,b in zip(lo,hi)]; bpy.ops.object.transform_apply(scale=True); o.name=name; o.data.materials.append(m); return o
def corr(name,z0,z1,x0,x1,y,mat,p=.095):
    pr=[]; n=max(1,int(round((z1-z0)/p*9)))
    for k in range(n+1):
        z=z0+(z1-z0)*k/n; t=(z/p)%1.; pr.append((y-.020*math.sin(min(t/.88,1.)*math.pi)**.7 if t<.88 else y+.006*math.sin((t-.88)/.12*math.pi),z))
    pr=np.array(pr); X=np.array([x0,x1]); k=len(pr); v=np.array([(xx,a,b) for xx in X for a,b in pr]); j=np.arange(k-1); return mesh(name,v,np.stack([j,j+k,j+k+1,j+1],1),None,mat)
STR=[0,.09,.19,.31,.45,.62,.83,1.10]                     # heights of the door light, each strip is a light of its own
def door(y=3.4,x0=-1.,w=5.2,H=3.3,e=30.):
    m=M('shut'); g=m.n('ShaderNodeTexCoord').outputs['Object']; n=m.noise(g,5,5,.65); m.set(Base_Color=m.mix(n,(.030,.030,.032),(.075,.072,.070)),Roughness=m.math('ADD',.34,m.math('MULTIPLY',n,.22)))
    corr('shutter',STR[-1],H,x0-w/2,x0+w/2,y,m)
    for i in range(len(STR)-1):
        q=emis(f'str{i}',(.93,.965,1.),e); o=mesh(f'strip{i}',[(x0-w/2,y,STR[i]),(x0+w/2,y,STR[i]),(x0+w/2,y,STR[i+1]),(x0-w/2,y,STR[i+1])],[(0,1,2,3)],None,q); grp(o,f'D{i}')
    wl=M('wall'); g=wl.n('ShaderNodeTexCoord').outputs['Object']; n=wl.noise(g,3,6,.65); n2=wl.noise(g,60,4,.6); wl.set(Base_Color=wl.mix(n,(.035,.035,.037),(.075,.072,.070)),Roughness=.72,Normal=wl.n('ShaderNodeBump',i={'Strength':.4,'Distance':.003,'Height':n2}).outputs[0])
    for a,b in((-12,x0-w/2),(x0+w/2,12)): box('pier',(a,y-.14,0),(b,y+.3,5.2),wl)
    box('lintel',(x0-w/2,y-.14,H),(x0+w/2,y+.3,5.2),wl)
    st=M('frame'); st.set(Base_Color=(.05,.05,.052),Metallic=.0,Roughness=.45)
    for a in(x0-w/2,x0+w/2): box('jamb',(a-.05,y-.20,0),(a+.05,y-.02,H),st)
def passes(path,w,h,spp,crop=None,aux=True):
    sc=bpy.context.scene; vl=bpy.context.view_layer; sc.cycles.samples=spp; sc.cycles.use_denoising=False; sc.render.resolution_x=w; sc.render.resolution_y=h; sc.render.use_border=bool(crop); sc.render.use_crop_to_border=bool(crop)
    if crop: sc.render.border_min_x,sc.render.border_max_x,sc.render.border_min_y,sc.render.border_max_y=crop[0]/w,crop[2]/w,1-crop[3]/h,1-crop[1]/h
    if aux: vl.cycles.denoising_store_passes=True; vl.use_pass_z=True
    f=sc.render.image_settings
    try: f.media_type='MULTI_LAYER_IMAGE'
    except Exception: pass
    f.file_format='OPEN_EXR_MULTILAYER'; f.color_depth='16'; f.exr_codec='ZIP'; sc.render.filepath=path; t=time.time(); bpy.ops.render.render(write_still=True); print("EXR",path,w,h,spp,round(time.time()-t,1),flush=True)
# ------------------------------------------------------------------ second pass over the set: wet ground, damp rubber, things that live in a pit lane
def wetground(lines=(),lvl=0.,paint=0.,dry=()):
    """asphalt with real undulation: water stands where the ground is lower than its level. paint=1: the same lane under road paint"""
    m=M('asphalt'); g=m.n('ShaderNodeTexCoord').outputs['Object']; s=m.n('ShaderNodeSeparateXYZ',i={0:g}); x,y,_=s.outputs
    uv=m.n('ShaderNodeVectorMath',operation='SCALE',i={0:g,'Scale':2.}).outputs[0]
    c=m.tex(img('asphalt_c.png'),uv).outputs[0]; o=m.n('ShaderNodeSeparateColor',i={0:m.tex(img('asphalt_orh.png',True),uv).outputs[0]}); ao,ro,h=o.outputs[:3]; nt=m.tex(img('asphalt_n.png',True),uv).outputs[0]
    c=m.n('ShaderNodeHueSaturation',i={'Saturation':.30,'Color':c}).outputs[0]
    m.pv=m.n('ShaderNodeValue'); m.pv.outputs[0].default_value=paint; w=m.pv.outputs[0]
    n1=m.noise(g,3.1,5,.62); n2=m.noise(g,26,5,.68); use=m.math('ADD',m.math('MULTIPLY',h,.60),m.math('ADD',m.math('MULTIPLY',n1,.50),m.math('MULTIPLY',n2,.50))); worn=m.ss(use,.86,1.02); L=None
    for(y0,t,x0,x1)in lines:
        k=m.math('MULTIPLY',m.math('LESS_THAN',m.math('ABSOLUTE',m.math('SUBTRACT',y,y0)),t/2),m.math('MULTIPLY',m.math('GREATER_THAN',x,x0),m.math('LESS_THAN',x,x1))); L=k if L is None else m.math('MAXIMUM',L,k)
    p=w if L is None else m.math('MAXIMUM',w,m.math('MULTIPLY',m.math('MULTIPLY',L,.92),m.math('SUBTRACT',1.,worn)))
    # millimetres: undulation of the lane, stones on top of it, water level
    big=m.math('MULTIPLY',m.math('SUBTRACT',m.noise(g,.55,3,.5),.5),15.); mid=m.math('MULTIPLY',m.math('SUBTRACT',m.noise(g,1.9,3,.55),.5),4.5); hmm=m.math('ADD',m.math('ADD',big,mid),m.math('ADD',m.math('MULTIPLY',h,1.8),m.math('MULTIPLY',p,.9)))
    L0=.55+lvl
    for(cx,cy,rr,k)in dry:       # places that have dried: less mirror under the words
        q=m.math('SQRT',m.math('ADD',m.math('POWER',m.math('SUBTRACT',x,cx),2.),m.math('POWER',m.math('SUBTRACT',y,cy),2.))); q=m.math('ADD',q,m.math('MULTIPLY',m.math('SUBTRACT',n1,.5),.7*rr)); L0=m.math('SUBTRACT',L0,m.math('MULTIPLY',m.math('SUBTRACT',1.,m.ss(q,.45*rr,1.15*rr)),k))
    depth=m.math('SUBTRACT',L0,hmm); water=m.ss(depth,-.15,.45); damp=m.ss(depth,-3.2,.1)
    dirt=m.ss(m.noise(g,.9,5,.62),.46,.66); c=m.mix(m.math('MULTIPLY',dirt,.45),c,(.035,.031,.028)); col=m.mix(p,c,m.mix(m.math('MULTIPLY',n1,.35),(.72,.71,.68),(.44,.43,.41))); col=m.mix(m.math('ADD',m.math('MULTIPLY',damp,.42),m.math('MULTIPLY',water,.35)),col,(.004,.004,.0045))
    r=m.mixf(p,m.math('MULTIPLY',ro,.80),.46); r=m.mixf(damp,r,m.math('MULTIPLY',r,.46)); r=m.mixf(water,r,.030)
    nm=m.n('ShaderNodeNormalMap',i={'Strength':m.mixf(p,1.15,.75),'Color':nt}).outputs[0]
    rip=m.n('ShaderNodeBump',i={'Strength':.06,'Distance':.01,'Height':m.noise(g,16,2,.4)}).outputs[0]
    N=m.n('ShaderNodeMix',data_type='VECTOR',i={0:water,4:nm,5:rip}).outputs[1]
    m.set(Base_Color=col,Roughness=r,Normal=N,Specular_IOR_Level=m.mixf(water,.5,.36)); m.use=use; return m
def quad(cam,W,H,x0,x1,yb,yt):
    a=ground(cam,W,H,x0*W,yb*H); b=ground(cam,W,H,x1*W,yb*H); c=ground(cam,W,H,x0*W,yt*H); d=b-a; L=math.hypot(d.x,d.y); an=math.atan2(d.y,d.x); dep=(c.x-a.x)*-math.sin(an)+(c.y-a.y)*math.cos(an); return(a.x,a.y,an,L,dep)
def stack(x,y,n,mat,seed=0,z0=0.):
    T=np.load(os.path.join(HERE,'tyre.npz')); v=T['ov']*.001; nn=T['on']; R=np.array([[0,0,1],[0,1,0],[-1,0,0]],np.float32); rg=np.random.default_rng(seed)
    for i in range(n):
        o=mesh(f'stk{x:.1f}{i}',v@R.T,T['of'],nn@R.T,mat,(x+rg.normal(0,.012),y+rg.normal(0,.012),z0+.205+i*.412)); o.rotation_euler=(0,0,rg.uniform(0,6.28))
def plainrub():
    m=M('rubp'); g=m.n('ShaderNodeTexCoord').outputs['Object']; n=m.noise(g,8,5,.65); m.set(Base_Color=m.mix(n,(.010,.0098,.0095),(.034,.032,.031)),Roughness=m.math('ADD',.42,m.math('MULTIPLY',n,.3))); return m
def person(x,y,yaw,mat,k=0,sp=.13):
    """two legs of the set, feet turned out a little"""
    L=np.load(os.path.join(HERE,'legs.npz'))
    for i,q in enumerate((-1,1)):
        j=(k*2+i)%4; v=L[f'v{j}']*.001*np.array([q,1,1],np.float32); f=L[f'f{j}']; f=f[:,::-1] if q<0 else f; n=L[f'n{j}']*np.array([q,1,1],np.float32); a=yaw+q*.22; c,s_=math.cos(yaw),math.sin(yaw)
        o=mesh('leg',v,f,n,mat,(x+q*sp*c,y+q*sp*s_+(.04 if i==k%2 else 0),0)); o.rotation_euler=(0,0,a)
def hose(pts,r,mat):
    c=bpy.data.curves.new('hose','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=6; c.resolution_u=24; sp=c.splines.new('NURBS'); sp.points.add(len(pts)-1); sp.order_u=4; sp.use_endpoint_u=True
    for p,q in zip(sp.points,pts): p.co=(*q,1)
    o=bpy.data.objects.new('hose',c); bpy.context.scene.collection.objects.link(o); c.materials.append(mat.m); return o
# ------------------------------------------------------------------ layers for the page: what turns is black to the camera in the first pass and comes back as light on white, light on gloss
class Sw:
    """a material that is itself for every ray but the camera's; the camera sees what we ask for"""
    def __init__(s,m):
        s.m=m; t=m.node_tree; s.t=t; out=[n for n in t.nodes if n.type=='OUTPUT_MATERIAL'][0]; src=out.inputs[0].links[0].from_socket; s.src=src; lp=t.nodes.new('ShaderNodeLightPath'); s.mx=t.nodes.new('ShaderNodeMixShader'); s.mx.name='SW'; t.links.new(lp.outputs['Is Camera Ray'],s.mx.inputs[0]); t.links.new(src,s.mx.inputs[1]); s.p=t.nodes.new('ShaderNodeBsdfPrincipled'); t.links.new(s.p.outputs[0],s.mx.inputs[2]); t.links.new(s.mx.outputs[0],out.inputs[0]); s.black()
    def put(s,col,ro,spec):
        s.t.links.new(s.p.outputs[0],s.mx.inputs[2]); s.p.inputs['Base Color'].default_value=(*col,1); s.p.inputs['Roughness'].default_value=ro; s.p.inputs['Specular IOR Level'].default_value=spec
    def black(s): s.put((0,0,0),1.,0.)
    def white(s): s.put((1,1,1),1.,0.)
    def gloss(s,r): s.put((0,0,0),r,.5)
    def real(s): s.t.links.new(s.src,s.mx.inputs[2])
def blackall():
    """only the air is left: every surface is black to the camera and still lights the others"""
    r=[]
    for m in bpy.data.materials:
        if not m.node_tree: continue
        o=[n for n in m.node_tree.nodes if n.type=='OUTPUT_MATERIAL']
        if o and o[0].inputs[0].links and not any(n.type=='MIX_SHADER' and n.name.startswith('SW') for n in m.node_tree.nodes): r.append(Sw(m))
    return r
def campv(cam,W,H):
    """world to clip, the way the page wants it (row major)"""
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); P=cam.calc_matrix_camera(dg,x=W,y=H); return P@cam.matrix_world.inverted()
