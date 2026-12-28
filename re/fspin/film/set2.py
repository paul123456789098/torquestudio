"""things and places shared by the later shots"""
RED=(1.,.022,.010); WARM=(1.,.80,.55); COOL=(.80,.90,1.)
def carbon():
    """carbon-ceramic: grey felt of short fibres under a ground face, tracks of the pads round it"""
    m=M('cc'); g=m.n('ShaderNodeTexCoord').outputs['Object']; s=m.n('ShaderNodeSeparateXYZ',i={0:g}); x,y,z=s.outputs; r=m.math('SQRT',m.math('ADD',m.math('MULTIPLY',y,y),m.math('MULTIPLY',z,z)))
    def fib(rot,sc,seed): v=m.n('ShaderNodeMapping',i={0:g,1:(seed,seed*1.7,0),2:(rot,0,0),3:(sc,sc*.09,sc)}).outputs[0]; return m.n('ShaderNodeTexVoronoi',i={'Vector':v,'Scale':1.}).outputs[1]
    f1=m.n('ShaderNodeSeparateColor',i={0:fib(.4,520,1.)}).outputs[0]; f2=m.n('ShaderNodeSeparateColor',i={0:fib(1.9,430,3.)}).outputs[0]; f=m.math('MULTIPLY',f1,f2)
    rr=m.n('ShaderNodeCombineXYZ',i={0:m.math('MULTIPLY',r,900.)}).outputs[0]; tr=m.noise(rr,1.,3,.7); tr2=m.noise(m.n('ShaderNodeCombineXYZ',i={0:m.math('MULTIPLY',r,120.)}).outputs[0],1.,2,.5); big=m.noise(g,14,4,.6)
    col=m.mix(m.ss(f,.05,.6),(.016,.016,.018),(.070,.069,.072)); col=m.mix(m.math('MULTIPLY',m.ss(tr2,.45,.7),.5),col,(.045,.043,.042)); col=m.mix(m.math('MULTIPLY',m.ss(big,.5,.75),.35),col,(.028,.022,.018))
    ro=m.math('ADD',.25,m.math('ADD',m.math('MULTIPLY',tr,.20),m.math('MULTIPLY',f,.16))); h=m.math('ADD',m.math('MULTIPLY',tr,.6),m.math('MULTIPLY',f,.5)); b=m.n('ShaderNodeBump',i={'Strength':.35,'Distance':.00006,'Height':h}).outputs[0]
    m.set(Base_Color=col,Roughness=ro,Normal=b,Specular_IOR_Level=.8,Metallic=.25); t=m.n('ShaderNodeTangent',direction_type='RADIAL',axis='X').outputs[0]; m.L.new(t,m.b.inputs['Tangent']); m.b.inputs['Anisotropic'].default_value=.72; return m
def water():
    m=M('water'); m.set(Base_Color=(1.,1.,1.),Roughness=.0,IOR=1.33,Transmission_Weight=1.); return m
def world(o): bpy.context.view_layer.update(); me=o.data; n=len(me.vertices); v=np.empty(n*3,np.float32); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); Mx=np.array(o.matrix_world); return v@Mx[:3,:3].T+Mx[:3,3]
def drops(objs,n,r0,r1,seed,mat,keep=None,name='drops'):
    """beads of rain that sit on a surface: flattened towards it, larger ones hang a little"""
    rg=np.random.default_rng(seed); P=[];N=[];Q=[]
    for o in objs:
        me=o.data; me.calc_loop_triangles(); k=len(me.loop_triangles); ix=np.empty(k*3,np.int32); me.loop_triangles.foreach_get('vertices',ix); v=world(o)[ix.reshape(-1,3)]; e=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]); a=np.linalg.norm(e,axis=1)+1e-12; P.append(v); N.append(e/a[:,None]); Q.append(a)
    P=np.concatenate(P);N=np.concatenate(N);Q=np.concatenate(Q); w=Q*np.clip(N[:,2]*.75+.42,0.02,1); 
    if keep is not None: w=w*keep(P.mean(1),N)
    t=rg.choice(len(Q),n,p=w/w.sum()); u=rg.random((n,2)); u=np.where(u.sum(1,keepdims=True)>1,1-u,u); c=P[t,0]+(P[t,1]-P[t,0])*u[:,:1]+(P[t,2]-P[t,0])*u[:,1:]; nn=N[t]; r=np.clip(np.exp(rg.normal(math.log(r0),.62,n)),r0*.35,r1)
    o=np.argsort(-r); kept=[]; 
    for i in o:
        if all(np.dot(c[i]-c[j],c[i]-c[j])>((r[i]+r[j])*.92)**2 for j in kept[-400:]): kept.append(i)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1.); s=bpy.context.object; sv=np.array([q.co for q in s.data.vertices],np.float32); sf=np.array([q.vertices for q in s.data.polygons],np.int32); bpy.data.objects.remove(s); V=[];FF=[];NN=[]
    for q,i in enumerate(kept):
        z=nn[i]; a=np.array([0,0,1.]) if abs(z[2])<.9 else np.array([1.,0,0]); x=np.cross(a,z); x/=np.linalg.norm(x); y=np.cross(z,x); j=1+.16*rg.normal(size=2); h=.50+.12*rg.random(); p=sv*np.array([j[0],j[1],h]); p=p+np.array([0,0,1])*0; vv=(p[:,:1]*x+p[:,1:2]*y+p[:,2:]*z)*r[i]+c[i]+z*r[i]*h*.18; V.append(vv); FF.append(sf+q*len(sv)); nr=sv/np.array([j[0],j[1],h]); nr=nr[:,:1]*x+nr[:,1:2]*y+nr[:,2:]*z; NN.append(nr/np.linalg.norm(nr,axis=1,keepdims=True))
    o=mesh(name,np.concatenate(V),np.concatenate(FF),np.concatenate(NN),mat); print(name,len(kept),flush=True); return o
def lathe(name,pr,mat,loc,seg=256):
    pr=np.array(pr,float); a=np.linspace(0,2*np.pi,seg,endpoint=False); k=len(pr); v=np.stack([np.outer(pr[:,0],np.cos(a)),np.outer(pr[:,0],np.sin(a)),np.repeat(pr[:,1:],seg,1)],-1).reshape(-1,3); i,j=np.meshgrid(np.arange(k-1),np.arange(seg),indexing='ij'); f=np.stack([i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j],-1).reshape(-1,4)
    o=mesh(name,v,f,None,mat,loc); return o
def smooth(pts,n=14):
    """points with weights of roundness: Catmull-Rom through all of them"""
    p=np.array(pts,float); q=np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]); o=[]
    for i in range(1,len(q)-2):
        t=np.linspace(0,1,n,endpoint=False)[:,None]; a,b,c,d=q[i-1:i+3]; o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.vstack(o+[p[-1:]])
cs=lambda q:(math.cos(q),math.sin(q))
def rx(a): c,s=cs(a); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def rz(a): c,s=cs(a); return np.array([[c,-s,0],[s,c,0],[0,0,1]])
DY0=70.
def lane():
    """the pit lane down to its end: open garages on the right, the wall on the left, a gantry with five lamps"""
    wl=M('wall'); g=wl.n('ShaderNodeTexCoord').outputs['Object']; n=wl.noise(g,3,5,.65); wl.set(Base_Color=wl.mix(n,(.030,.030,.032),(.065,.063,.061)),Roughness=.6); st=M('dark'); global plainr_; plainr_=plainrub(); st.set(Base_Color=(.02,.02,.022),Roughness=.5)
    X=3.3; rg=np.random.default_rng(12); y=6.0; box('header',(X,y-2,2.85),(X+.5,DY0,4.6),wl); k=0
    TON=[(1.,.93,.84),(.86,.93,1.),(1.,.88,.72),(1.,.05,.03),(.92,.96,1.)]; E=[1.1,.10,.75,.30,1.0,.55,.12,.9,.6,1.0,.4,.8]; C=[0,1,2,3,4,0,1,2,4,0,3,1]
    while y<DY0-5:
        box('pier',(X,y,0),(X+.5,y+.95,2.86),wl); q=emis(f'bay{k}',TON[C[k%12]],E[k%12]*3.4); o=mesh(f'bay{k}',[(X+2.6,y+.6,0),(X+2.6,y+5.6,0),(X+2.6,y+5.6,2.9),(X+2.6,y+.6,2.9)],[(0,1,2,3)],None,q); grp(o,'B'); box('side',(X+.4,y+.90,0),(X+2.7,y+.98,2.9),wl)
        if k%3!=1: stack(X+.95+rg.uniform(-.2,.3),y+1.9+rg.uniform(0,.8),int(rg.integers(2,5)),plainr_,k)
        if k%2==0: person(X-.25+rg.uniform(-.3,.1),y+3.6+rg.uniform(-.5,.6),rg.uniform(0,3),st,k)
        y+=5.6; k+=1
    ln=emis('line',(1.,.96,.90),5.); o=mesh('line',[(X-.02,4.,2.95),(X-.02,DY0,2.95),(X-.02,DY0,3.01),(X-.02,4.,3.01)],[(0,1,2,3)],None,ln); grp(o,'B')
    box('pwall',(-4.0,3.,0),(-3.7,DY0,1.12),wl); box('rail',(-3.86,3.,1.9),(-3.82,DY0,1.95),st)
    for i in range(26): box('post',(-3.86,3.+i*2.6,1.1),(-3.82,3.05+i*2.6,2.6),st)
    box('end',(-14,DY0,0),(14,DY0+.4,5.),wl); box('gantry',(-3.9,30.3,2.72),(3.3,30.5,3.3),st)
def spot(name,at,to,e,col,ang,blend=.55,r=.05):
    l=bpy.data.lights.new(name,'SPOT'); l.energy=e; l.color=col; l.spot_size=math.radians(ang); l.spot_blend=blend; l.shadow_soft_size=r; o=bpy.data.objects.new(name,l); bpy.context.scene.collection.objects.link(o); o.location=at; o.rotation_euler=(Vector(to)-Vector(at)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False; return o
LAMPS=[(-3.84,6.2+i*5.2,2.02+.02*i,(RED if i%3==1 else WARM),(.5 if i%3==1 else .8)) for i in range(9)]+[(3.22,9.+i*5.6,3.32,(COOL if i%2 else WARM),1.5) for i in range(9)]+[(-.55,24.,.52,RED,1.),(.42,24.,.52,RED,1.),(1.9,38.,.7,(1.,.55,.12),1.6),(-1.6,46.,.6,COOL,2.2),(-1.05,46.,.6,COOL,2.2)]
def farlamps(L=None,g='P'):
    for i,(x,y,z,c,k) in enumerate(L or LAMPS):
        m=emis(f'far{i}',c,900*k*max(1.,(y/9.)**1.2)); bpy.ops.mesh.primitive_uv_sphere_add(radius=.022,location=(x,y,z),segments=16,ring_count=8); o=bpy.context.object; o.name=f'far{i}'; o.data.materials.append(m.m); o.visible_camera=False; grp(o,g)
def lanefloor(lvl,gx,gy,lines=((3.35,.11,-13,13),)):
    bpy.ops.mesh.primitive_plane_add(size=1,location=(0,38,0)); f=bpy.context.object; f.scale=(30,86,1); bpy.ops.object.transform_apply(scale=True); f.name='floor'; gm=wetground(list(lines),lvl,0.,[]); f.data.materials.append(gm.m); f.location.x=gx; f.location.y=gy; return f,gm
def place_cam(h,lens,hor,OV,DW=1512,DH=827,at=(0,0),fst=None,fd=None):
    sc=bpy.context.scene; c=bpy.data.cameras.new('cam'); cam=bpy.data.objects.new('cam',c); sc.collection.objects.link(cam); sc.camera=cam; cam.location=(at[0],at[1],h); cam.rotation_euler=(math.pi/2,0,0); c.lens=lens; c.sensor_width=36.*(DW+2*OV[0])/DW; c.shift_y=-(DH/2-hor)/(DW+2*OV[0]); c.clip_end=90; c.clip_start=.02
    if fst: c.dof.use_dof=True; c.dof.focus_distance=fd; c.dof.aperture_fstop=fst
    return cam
def boxof(PV,W,H,objs,pad=10):
    xs=[];ys=[]
    for o in objs:
        for q in o.bound_box:
            v=PV@(o.matrix_world@Vector(q)).to_4d(); xs.append((v.x/v.w*.5+.5)*W); ys.append((.5-v.y/v.w*.5)*H)
    return [max(0,int(min(xs))-pad),max(0,int(min(ys))-pad),min(W,int(max(xs))+pad),min(H,int(max(ys))+pad)]
def maskpass(path,W,H,on,crop=None,spp=48):
    """white where the camera sees one of these, black where something else stands in front"""
    keep=[]; em=bpy.data.materials.new('mk1'); em.use_nodes=True; em0=bpy.data.materials.new('mk0'); em0.use_nodes=True
    for m,v in((em,1.),(em0,0.)): t=m.node_tree; [t.nodes.remove(n) for n in list(t.nodes) if n.type=='BSDF_PRINCIPLED']; e=t.nodes.new('ShaderNodeEmission'); e.inputs[1].default_value=v; t.links.new(e.outputs[0],[n for n in t.nodes if n.type=='OUTPUT_MATERIAL'][0].inputs[0])
    for o in bpy.data.objects:
        if o.type in('MESH','CURVE') and o.data.materials:
            keep.append((o,[q for q in o.data.materials])); 
    done=set()
    for o,ms in keep:
        if o.data.name in done: continue
        done.add(o.data.name)
        for i in range(len(ms)): o.data.materials[i]=em if o in on else em0
    b=bpy.context.scene.world.node_tree.nodes['Background'].inputs[1]; w=b.default_value; b.default_value=0.; passes(path,W,H,spp,crop,False); b.default_value=w
    for o,ms in keep:
        for i,q in enumerate(ms): o.data.materials[i]=q
