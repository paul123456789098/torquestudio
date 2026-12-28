import sys,os; BASE=os.environ.get('CLB') or (os.path.expanduser('~/claude-blend/assets/re_clover/film') if sys.platform=='darwin' else '/home/claude/film'); sys.path.insert(0,BASE); from set1 import *; GPU=sys.platform=='darwin'
W,H,SPP=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); out=sys.argv[4]; A=dict(x.split('=') for x in sys.argv[5:]); g=lambda k,d:float(A.get(k,d))
sc=reset(W,H,SPP,GPU); sc.cycles.denoising_use_gpu=GPU; SIG=(g('sr',2.2),g('sg',1.0),g('sb',.10)); az,el=math.radians(g('az',24)),math.radians(g('el',24)); d=Vector((math.sin(az)*math.cos(el),math.cos(az)*math.cos(el),math.sin(el)))
D=A.get('data',BASE+'/data'); pl=np.load(D+'/place.npz'); P=pl['P']; hz=float(pl['hz']); GM=glass(tuple(x*g('vs',1) for x in SIG),1.512,disp=.010); h=np.load(D+'/hero.npz'); o=mesh('hero',h['v'],h['f'],h['n']); o.location=(6,0,hz); attr(o,'leaf',h['a'][:,:3]); attr(o,'side',h['a'][:,3]); HG=glass(SIG,1.512,name='hero',disp=.010); o.data.materials.append(HG)
def detail(m):
    # engraved veins on the upper side, a breath of smudges, everything a lens finds on real glass
    t=m.node_tree; k=NT.__new__(NT); k.m=m; k.t=t; a=k('ShaderNodeAttribute'); a.attribute_name='leaf'; q=k('ShaderNodeSeparateXYZ',{0:a.outputs['Vector']}); si=k('ShaderNodeAttribute'); si.attribute_name='side'; u=k.m2('DIVIDE',k.m2('SUBTRACT',q.outputs[1],VB[0]),VB[1]-VB[0]); v_=k.m2('DIVIDE',k.m2('SUBTRACT',q.outputs[2],VB[2]),VB[3]-VB[2]); im=bpy.data.images.load(D+'/veins.png'); im.colorspace_settings.name='Non-Color'; tx=k('ShaderNodeTexImage',{0:k('ShaderNodeCombineXYZ',{0:u,1:v_}).outputs[0]},image=im,extension='CLIP',interpolation='Cubic'); on=k.m2('MULTIPLY',k.m2('GREATER_THAN',si.outputs['Fac'],.25),k.m2('GREATER_THAN',q.outputs[0],.5)); hgt=k.m2('MULTIPLY',tx.outputs[0],on); P=k('ShaderNodeNewGeometry').outputs['Position']; wv=k('ShaderNodeTexNoise',{'Vector':P,'Scale':1.1,'Detail':2}).outputs[0]; b0=k('ShaderNodeBump',{'Height':wv,'Strength':.10,'Distance':.10}).outputs[0]; b1=k('ShaderNodeBump',{'Height':hgt,'Strength':g('vein',.55),'Distance':-.018,'Normal':b0}).outputs[0]
    sm=k.ramp(k('ShaderNodeTexNoise',{'Vector':P,'Scale':1.7,'Detail':7,'Roughness':.68}).outputs[0],[(.50,0),(.74,1)]); ro=k.m2('MULTIPLY',sm,g('smudge',.045))
    for n in t.nodes:
        if n.type=='BSDF_GLASS': t.links.new(b1,n.inputs['Normal']); t.links.new(ro,n.inputs['Roughness'])
VB=(-.04,1.08,-.62,.62); detail(HG)
rb=np.random.default_rng(77); hv,hn,ha=h['v'],h['n'],h['a']; top=np.nonzero((ha[:,0]>0)&(ha[:,3]>.55)&(ha[:,1]>.2)&(ha[:,1]<.85))[0]; bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1); b_=bpy.context.object; b_.data.polygons.foreach_set('use_smooth',np.ones(len(b_.data.polygons),bool)); bm_=NT('bubble'); bo=bm_('ShaderNodeOutputMaterial'); bg=bm_('ShaderNodeBsdfGlass',{'Roughness':0.,'IOR':1/1.512}); bm_.t.links.new(bg.outputs[0],bo.inputs[0]); b_.data.materials.append(bm_.m); b_.hide_render=True
for i in rb.choice(top,int(g('bub',46))):
    q=bpy.data.objects.new('bub',b_.data); sc.collection.objects.link(q); q.location=Vector(hv[i]-hn[i]*rb.uniform(.10,.42))+Vector((6,0,hz)); r_=.010+.026*rb.random()**3; q.scale=(r_,r_,r_*rb.uniform(1.,1.6))
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=1); u_=bpy.context.object; dm=NT('dust'); do=dm('ShaderNodeOutputMaterial'); dd=dm('ShaderNodeBsdfDiffuse',{'Color':(.86,.84,.80,1)}); dm.t.links.new(dd.outputs[0],do.inputs[0]); u_.data.materials.append(dm.m); u_.hide_render=True
for i in rb.choice(len(hv),int(g('dust',90))):
    q=bpy.data.objects.new('du',u_.data); sc.collection.objects.link(q); q.location=Vector(hv[i])+Vector((6,0,hz)); r_=.004+.009*rb.random()**2; q.scale=(r_*rb.uniform(.6,2.6),r_,r_*.6); q.rotation_euler=tuple(rb.uniform(0,6,3))
vz=np.load(D+'/var.npz'); VM=[]
for i in range(6):
    b=mesh(f'v{i}',vz[f'v{i}'],vz[f'f{i}'],vz[f'n{i}']); b.data.materials.append(GM); b.hide_render=True; VM.append(b.data)
if A.get('field','1')=='1':
    for k,p in enumerate(P):
        q=bpy.data.objects.new(f'c{k}',VM[int(p[5])]); sc.collection.objects.link(q); q.location=p[:3]; q.rotation_euler=(Matrix.Rotation(p[3],3,'Z')@Matrix.Rotation(p[6],3,'X')@Matrix.Rotation(p[7],3,'Y')).to_euler(); q.scale=(p[4],)*3
tv,tf=terr(D+'/'+A.get('terr','terrH5')+'.npz'); T=mesh('terr',tv,tf)
def img(name,a):
    h,w=a.shape[:2]; im=bpy.data.images.new(name,w,h,float_buffer=True,alpha=False); im.colorspace_settings.name='Non-Color'; b=np.ones((h,w,4),np.float32); b[...,:3]=a; im.pixels.foreach_set(b.ravel()); im.pack(); return im
SUN=g('sun',5.); SC=np.array([float(x) for x in A.get('sc','1,.90,.76').split(',')])
def marble(F):
    k=NT('marble'); o_=k('ShaderNodeOutputMaterial'); geo=k('ShaderNodeNewGeometry'); P=geo.outputs['Position']; tc=P
    # veins: warped thin sheets
    w=k('ShaderNodeTexNoise',{'Vector':tc,'Scale':.13,'Detail':6,'Roughness':.6}); add=k('ShaderNodeVectorMath',{0:tc,1:k('ShaderNodeVectorMath',{0:w.outputs['Color'],1:(9,9,9)},operation='MULTIPLY').outputs[0]},operation='ADD').outputs[0]
    n=k('ShaderNodeTexNoise',{'Vector':add,'Scale':.10,'Detail':3,'Roughness':.5}).outputs[0]; v=k.m2('ABSOLUTE',k.m2('SUBTRACT',n,.5)); vein=k.ramp(v,[(0,1),(.012,.55),(.05,.12),(.13,0)]); cl=k('ShaderNodeTexNoise',{'Vector':tc,'Scale':.35,'Detail':8,'Roughness':.62}).outputs[0]
    base=k.mix(k.ramp(cl,[(.30,0),(.70,1)]),(.70,.71,.72),(.86,.855,.84)); base=k.mix(vein,base,(.36,.39,.45)); dirt=k.ramp(k('ShaderNodeTexNoise',{'Vector':tc,'Scale':2.2,'Detail':10,'Roughness':.7}).outputs[0],[(.36,1),(.52,0)]); base=k.mix(k.m2('MULTIPLY',dirt,.22),base,(.55,.49,.41))
    # sugar of crystals: every grain is a facet with its own tilt
    vo=k('ShaderNodeTexVoronoi',{'Vector':tc,'Scale':11.}); vo.feature='F1'; rnd=vo.outputs['Color']; tilt=k('ShaderNodeVectorMath',{0:rnd,1:(.5,.5,.5)},operation='SUBTRACT').outputs[0]; sc_=k('ShaderNodeVectorMath',{0:tilt,'Scale':g('tilt',.55)},operation='SCALE').outputs[0]
    fine=k('ShaderNodeTexNoise',{'Vector':tc,'Scale':34.,'Detail':5,'Roughness':.6}).outputs[0]; bm=k('ShaderNodeBump',{'Height':fine,'Strength':.55,'Distance':.012}).outputs[0]
    nn=k('ShaderNodeVectorMath',{0:k('ShaderNodeVectorMath',{0:bm,1:sc_},operation='ADD').outputs[0]},operation='NORMALIZE').outputs[0]
    ro=k.m2('MULTIPLY_ADD',vo.outputs['Color'],.35,.22) if 0 else .34
    b=k('ShaderNodeBsdfPrincipled',{'Base Color':base,'Roughness':ro,'Specular IOR Level':.55,'Subsurface Weight':g('sss',.35),'Subsurface Radius':(.9,.75,.62),'Subsurface Scale':.5,'Normal':bm}); gl=k('ShaderNodeBsdfGlossy',{'Color':(1,1,1,1),'Roughness':.13,'Normal':nn}); spark=k('ShaderNodeMixShader',{0:g('spark',.035),1:b.outputs[0],2:gl.outputs[0]})
    im=img('F',F); sx=k('ShaderNodeSeparateXYZ',{0:P}); u=k.m2('DIVIDE',k.m2('ADD',sx.outputs[0],60),130); vv=k.m2('DIVIDE',k.m2('ADD',sx.outputs[1],34),100); uv=k('ShaderNodeCombineXYZ',{0:u,1:vv}).outputs[0]; tx=k('ShaderNodeTexImage',{0:uv},image=im,extension='CLIP',interpolation='Cubic')
    nz=k.m2('ABSOLUTE',k('ShaderNodeSeparateXYZ',{0:geo.outputs['Normal']}).outputs[2]); e=k.mix(1.,tx.outputs[0],base,bl='MULTIPLY'); e=k.mix(1.,e,(SC*SUN/math.pi).tolist(),bl='MULTIPLY'); em=k('ShaderNodeEmission',{'Color':e,'Strength':nz}); s=k('ShaderNodeAddShader',{0:spark.outputs[0],1:em.outputs[0]}); k.t.links.new(s.outputs[0],o_.inputs[0]); return k.m
F=np.load(D+'/'+A.get('F','F')+'.npz')['F'].astype(np.float32); T.data.materials.append(marble(F))
# quarry behind: sawn terraces, far out of focus
qm=NT('q'); qo=qm('ShaderNodeOutputMaterial'); qg=qm('ShaderNodeNewGeometry').outputs['Position']; qn=qm('ShaderNodeTexNoise',{'Vector':qg,'Scale':.03,'Detail':6}).outputs[0]; qb=qm('ShaderNodeBsdfDiffuse',{'Color':qm.mix(qm.ramp(qn,[(.35,0),(.65,1)]),(.62,.64,.67),(.86,.86,.85))}); qm.t.links.new(qb.outputs[0],qo.inputs[0])
def box(x0,x1,y0,y1,z0,z1):
    p=np.array([(x,y,z) for z in(z0,z1) for y in(y0,y1) for x in(x0,x1)],float); f=np.array([[0,2,3,1],[4,5,7,6],[0,1,5,4],[2,6,7,3],[0,4,6,2],[1,3,7,5]]); b=mesh('b',p,f,smooth=False); b.data.materials.append(qm.m); return b
r=np.random.default_rng(4)
if A.get('quarry','1')=='1':
    box(-900,900,62,2500,-60,-14)
    for i,(y,z) in enumerate([(150,-4),(230,6),(330,19),(460,34),(640,56)]):
        x=-900
        while x<900:
            w=r.uniform(60,190)*(1+i*.4); 
            if r.random()<.90: box(x,x+w,y+r.uniform(-14,14),y+260,-60,z+r.choice([-9,0,0,0,7])*(1+i*.25))
            x+=w+r.uniform(0,3)
EI=bpy.data.images.load(BASE+'/hdri/'+A.get('hdri','sky')+'.exr'); ew,eh=EI.size; ea=np.empty(ew*eh*4,np.float32); EI.pixels.foreach_get(ea); ea=ea.reshape(eh,ew,4)[...,:3].mean(2); ea=np.minimum(ea,np.percentile(ea,99.9)); th=np.percentile(ea,99.2); yy,xx=np.nonzero(ea>=th); ph=(xx+.5)/ew*2*math.pi; u0=math.atan2(np.sin(ph).mean(),np.cos(ph).mean())/(2*math.pi)%1; hang=(u0-.5)*2*math.pi; thH=math.atan2(math.sin(hang),-math.cos(hang)); autorot=math.degrees(thH-(math.pi/2-math.radians(g('gaz',g('az',24))))); print('glow at',round(u0,3),'elev',round(((yy.mean()+.5)/eh-.5)*180,1),'rot',round(autorot,1)); ROT=autorot if A.get('rot','auto')=='auto' else float(A['rot'])
w=NT('env',True); sc.world=w.m; wo=w('ShaderNodeOutputWorld'); mp=w('ShaderNodeMapping',{0:w('ShaderNodeTexCoord').outputs['Generated'],'Rotation':(0,0,math.radians(ROT))}); e=w('ShaderNodeTexEnvironment',{0:mp.outputs[0]}); e.image=EI; e.interpolation='Cubic'; cla=w('ShaderNodeMix',{6:e.outputs[0],7:(g('cl',6),)*3+(1,)},data_type='RGBA',blend_type='DARKEN',clamp_factor=True); cla.inputs[0].default_value=1; b=w('ShaderNodeBackground',{0:cla.outputs[2],1:g('env',.6)}); dt=w('ShaderNodeVectorMath',{0:w('ShaderNodeTexCoord').outputs['Generated'],1:tuple(d)},operation='DOT_PRODUCT').outputs['Value']; disc=w.m2('GREATER_THAN',dt,math.cos(math.radians(g('disc',.30)))); cam_=w('ShaderNodeLightPath').outputs['Is Camera Ray']; halo=w.m2('POWER',w.m2('MAXIMUM',dt,0.),g('hpow',900)); b2=w('ShaderNodeBackground',{0:(*SC,1),1:w.m2('MULTIPLY',cam_,w.m2('ADD',w.m2('MULTIPLY',disc,g('sund',900)),w.m2('MULTIPLY',halo,g('halo',1.2))))}); sm=w('ShaderNodeAddShader',{0:b.outputs[0],1:b2.outputs[0]}); w.t.links.new(sm.outputs[0],wo.inputs[0])
l=bpy.data.lights.new('sun','SUN'); l.energy=SUN; l.angle=math.radians(.53); l.color=SC; so=bpy.data.objects.new('sun',l); sc.collection.objects.link(so); so.rotation_euler=d.to_track_quat('Z','Y').to_euler()
A0=dict(A)
def shot(out,over=None):
    A.clear(); A.update(A0); A.update(over or {}); 
    if sc.camera: bpy.data.objects.remove(sc.camera,do_unlink=True)
    camera((g('cx',0),g('cy',-40),g('ch',3.4)),(g('lx',.6),g('ly',0),g('lz',5.2)),g('mm',55),g('f',5.6),g('fd',0) or (g('fx',6),g('fy',-.8),g('fz',5))); sc.view_settings.exposure=g('ex',0); sc.view_settings.look=A.get('look','None').replace('_',' '); 
    if 'spp' in A: sc.cycles.samples=int(A['spp'])
    render(out,out.endswith('.exr'))
FR=globals().get('FRAMES')
if FR is None: shot(out)
else:
    import time as _t
    for o_,ov in FR:
        if os.path.exists(o_): continue
        if _t.time()>DEADLINE: break
        shot(o_,ov)
