# casting: raw marble, ground flat, a clover carved in it, molten glass, cooling, the finished leaf. p is the time of the whole story
import sys,os; BASE=os.environ.get('CLB') or (os.path.expanduser('~/claude-blend/assets/re_clover/film') if sys.platform=='darwin' else '/home/claude/film'); sys.path.insert(0,BASE); from set1 import *; from vein import cavity,wave; GPU=sys.platform=='darwin'
W,H,SPP=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); out=sys.argv[4]; A=dict(x.split('=') for x in sys.argv[5:]); g=lambda k,d:float(A.get(k,d))
def ss_(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
sc=reset(W,H,SPP,GPU); sc.cycles.denoising_use_gpu=GPU
Q=np.load(BASE+'/data/'+A.get('mould','mould')+'.npz'); n=int(Q['n']); f_=lambda k,s:Q[k].astype(np.float32)/s; raw,phi,gg,n1,n2,n3=f_('raw',8000),f_('phi',16000),f_('g',1000),f_('n1',16000),f_('n2',30000),f_('n3',16000); HWm=11.; D_=.62
u=np.linspace(-1,1,n,dtype=np.float32)*HWm; X,Y=np.meshgrid(u,u,indexing='xy'); R_=np.hypot(X,Y); cav=cavity(X,Y,phi); DM_=float(cav.max()); WV_=wave(X,Y,phi); i=np.arange(n*n).reshape(n,n); QF=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4)
def ground(p):
    cut=1.9-1.95*ss_(.04,.27,p); flat=np.clip((raw-cut)/.04,0,1); fin=.0011*n1+.0006*n2*(1-ss_(.27,.36,p)*.8); z=np.where(raw>cut,cut+fin,raw); c=ss_(.30,.47,p)
    if c>0:
        dep=np.minimum(cav,c*DM_*1.02); rough=.010*(1-.75*ss_(.45,.49,p))*n3+.006*(1-ss_(.44,.49,p))*np.sin(R_*22); z=z-np.where(phi>0,dep+rough*np.clip(phi*6,0,1),0)
    return z.astype(np.float32),flat.astype(np.float32)
GM_=gg[gg<29].max(); POUR=(.49,.74); FRONT=np.load(BASE+'/data/'+A['front']+'.npz')['g'].astype(np.float32)/1000 if 'front' in A else gg   # how far the melt has run
def melt(p,z,eps=.006):
    t=(p-POUR[0])/(POUR[1]-POUR[0])
    if t<=0: return None
    R=GM_*1.12*min(1,t)**.82; bot=z+eps; arr=np.clip(gg/(GM_*1.12),0,1)**(1/.82); nose=.36*np.sqrt(np.clip(R-FRONT,0,None)); lvl=-.035; bulge=.10*np.exp(-(R_/1.6)**2)*(1-ss_(.85,1.15,t)); top=np.minimum(lvl+bulge+WV_*ss_(.66,.76,p),bot+nose); men=.055*np.exp(-np.clip(phi,0,1)/.035)*(top>lvl-.02); top=np.minimum(top+men,-.004+bulge); mask=(FRONT<R)&(phi>.004)&(top>bot+.002); return bot,np.where(mask,top,bot),mask,arr
def stone():
    k=NT('marble'); o_=k('ShaderNodeOutputMaterial'); geo=k('ShaderNodeNewGeometry'); P=geo.outputs['Position']; fl=k('ShaderNodeAttribute'); fl.attribute_name='flat'
    w=k('ShaderNodeTexNoise',{'Vector':P,'Scale':.16,'Detail':7,'Roughness':.62}); add=k('ShaderNodeVectorMath',{0:P,1:k('ShaderNodeVectorMath',{0:w.outputs['Color'],1:(8,8,8)},operation='MULTIPLY').outputs[0]},operation='ADD').outputs[0]
    nn_=k('ShaderNodeTexNoise',{'Vector':add,'Scale':.13,'Detail':4,'Roughness':.55}).outputs[0]; v=k.m2('ABSOLUTE',k.m2('SUBTRACT',nn_,.5)); vein=k.ramp(v,[(0,1),(.010,.6),(.045,.16),(.12,0)]); cl=k('ShaderNodeTexNoise',{'Vector':P,'Scale':.42,'Detail':9,'Roughness':.64}).outputs[0]
    b0=k.mix(k.ramp(cl,[(.30,0),(.70,1)]),(.70,.712,.73),(.875,.87,.86)); b0=k.mix(vein,b0,(.33,.37,.44)); gv=k('ShaderNodeSeparateXYZ',{0:k('ShaderNodeTexVoronoi',{'Vector':P,'Scale':14.}).outputs['Color']}).outputs[0]; b0=k.mix(k.m2('MULTIPLY',gv,.16),b0,(.62,.64,.67))
    fine=k('ShaderNodeTexNoise',{'Vector':P,'Scale':30.,'Detail':6,'Roughness':.62}).outputs[0]; st=k.m2('MULTIPLY_ADD',fl.outputs['Fac'],-.52,.62); bm=k('ShaderNodeBump',{'Height':fine,'Strength':st,'Distance':.014}).outputs[0]; vo=k('ShaderNodeTexVoronoi',{'Vector':P,'Scale':12.}); tilt=k('ShaderNodeVectorMath',{0:k('ShaderNodeVectorMath',{0:vo.outputs['Color'],1:(.5,.5,.5)},operation='SUBTRACT').outputs[0],'Scale':.5},operation='SCALE').outputs[0]; nn=k('ShaderNodeVectorMath',{0:k('ShaderNodeVectorMath',{0:bm,1:tilt},operation='ADD').outputs[0]},operation='NORMALIZE').outputs[0]
    b=k('ShaderNodeBsdfPrincipled',{'Base Color':b0,'Roughness':k.m2('MULTIPLY_ADD',fl.outputs['Fac'],-.12,.42),'Specular IOR Level':.5,'Subsurface Weight':.35,'Subsurface Radius':(.9,.72,.6),'Subsurface Scale':.45,'Normal':bm}); gz=k('ShaderNodeBsdfGlossy',{'Color':(1,1,1,1),'Roughness':.12,'Normal':nn}); sp=k('ShaderNodeMixShader',{0:k.m2('MULTIPLY_ADD',fl.outputs['Fac'],-.022,.032),1:b.outputs[0],2:gz.outputs[0]}); CI=bpy.data.images.new('F',880,880,float_buffer=True,alpha=False); CI.colorspace_settings.name='Non-Color'; stone.ci=CI; sx=k('ShaderNodeSeparateXYZ',{0:P}); uv=k('ShaderNodeCombineXYZ',{0:k.m2('DIVIDE',k.m2('ADD',sx.outputs[0],11.),22.),1:k.m2('DIVIDE',k.m2('ADD',sx.outputs[1],11.),22.)}).outputs[0]; tx=k('ShaderNodeTexImage',{0:uv},image=CI,extension='CLIP',interpolation='Cubic'); e_=k.mix(1.,tx.outputs[0],b0,bl='MULTIPLY'); nz_=k.m2('ABSOLUTE',k('ShaderNodeSeparateXYZ',{0:geo.outputs['Normal']}).outputs[2]); CE=k('ShaderNodeEmission',{'Color':e_,'Strength':nz_}); stone.gain=k('ShaderNodeValue'); stone.gain.outputs[0].default_value=0.; CE.inputs[1].default_value=0; k.t.links.new(k.m2('MULTIPLY',nz_,stone.gain.outputs[0]),CE.inputs[1]); fs=k('ShaderNodeAddShader',{0:sp.outputs[0],1:CE.outputs[0]}); k.t.links.new(fs.outputs[0],o_.inputs[0]); return k.m
def meltmat():
    s=NT('melt'); o2=s('ShaderNodeOutputMaterial'); t=s('ShaderNodeAttribute'); t.attribute_name='T'; T=t.outputs['Fac']; P=s('ShaderNodeNewGeometry').outputs['Position']; nz=s('ShaderNodeTexNoise',{'Vector':P,'Scale':.8,'Detail':4}).outputs[0]; rad=s('ShaderNodeVectorMath',{0:P,1:(1,1,0)},operation='MULTIPLY').outputs[0]; ln=s('ShaderNodeVectorMath',{0:rad},operation='LENGTH').outputs['Value']; ws=s('ShaderNodeTexNoise',{'Vector':s('ShaderNodeVectorMath',{0:s('ShaderNodeVectorMath',{0:rad},operation='NORMALIZE').outputs[0],1:s('ShaderNodeCombineXYZ',{2:s.m2('MULTIPLY',ln,.16)}).outputs[0]},operation='ADD').outputs[0],'Scale':4.2,'Detail':5,'Roughness':.6,'Distortion':.6}).outputs[0]
    T=s.m2('ADD',T,s.m2('ADD',s.m2('MULTIPLY',s.m2('SUBTRACT',nz,.5),.22),s.m2('MULTIPLY',s.m2('SUBTRACT',ws,.55),.62))); col=s.ramp(T,[(.34,(.0,.0,.0)),(.48,(.30,.008,.0)),(.62,(1,.055,.004)),(.78,(1,.17,.016)),(.92,(1,.33,.050)),(1.,(1,.46,.10))]); stg=s.ramp(T,[(.34,0),(.48,.03),(.62,.13),(.78,.36),(.92,.72),(1.,1)]); e=s('ShaderNodeEmission',{'Color':col,'Strength':s.m2('MULTIPLY',stg,g('glow',2.6))}); sg=np.array((g('sr',1.0),g('sg',.36),g('sb',.03))); mx=sg.max(); sh=None
    for c_,dd in (((1,0,0,1),-.01),((0,1,0,1),0),((0,0,1,1),.0125)): gb=s('ShaderNodeBsdfGlass',{'Color':c_,'Roughness':s.m2('MULTIPLY',s.ramp(s('ShaderNodeTexNoise',{'Vector':s('ShaderNodeTexCoord').outputs['Object'],'Scale':1.7,'Detail':7,'Roughness':.68}).outputs[0],[(.52,0),(.76,1)]),g('smudge',.05)) if g('smudge',.05)>0 else 0.,'IOR':1.51+dd}); sh=gb.outputs[0] if sh is None else s('ShaderNodeAddShader',{0:sh,1:gb.outputs[0]}).outputs[0]
    ad=s('ShaderNodeAddShader',{0:sh,1:e.outputs[0]}); tr=s('ShaderNodeBsdfTransparent',{'Color':(.93,.95,.97,1)}); lp=s('ShaderNodeLightPath'); SHW=s('ShaderNodeValue'); SHW.outputs[0].default_value=1.; mxs=s('ShaderNodeMixShader',{0:s.m2('MULTIPLY',lp.outputs['Is Shadow Ray'],SHW.outputs[0]),1:ad.outputs[0],2:tr.outputs[0]}); meltmat.shw=SHW; s.t.links.new(mxs.outputs[0],o2.inputs[0]); va=s('ShaderNodeVolumeAbsorption',{'Color':(*(1-sg/mx),1),'Density':mx}); s.t.links.new(va.outputs[0],o2.inputs[1]); return s.m
MS,MM=stone(),meltmat(); LIVE=[]
l=bpy.data.lights.new('sun','SUN'); so=bpy.data.objects.new('sun',l); sc.collection.objects.link(so); l.angle=math.radians(g('sz',1.2)); l.color=[float(x) for x in A.get('sc','1,.86,.70').split(',')]
w=NT('env',True); sc.world=w.m; wo=w('ShaderNodeOutputWorld'); mp=w('ShaderNodeMapping',{0:w('ShaderNodeTexCoord').outputs['Generated'],'Rotation':(0,0,math.radians(g('rot',40)))}); e=w('ShaderNodeTexEnvironment',{0:mp.outputs[0]}); e.image=bpy.data.images.load(BASE+'/hdri/'+A.get('hdri','dawn')+'.exr'); e.interpolation='Cubic'; bg=w('ShaderNodeBackground',{0:e.outputs[0],1:.5}); w.t.links.new(bg.outputs[0],wo.inputs[0])
def drop(o): m=o.data; bpy.data.objects.remove(o,do_unlink=True); bpy.data.meshes.remove(m)
last=[None]
L2=np.load(BASE+'/data/leaf2.npz'); l_h=float(L2['h']); l_phi=L2['phi'].astype(np.float32)/16000; l_g=L2['g'].astype(np.float32)/1000; l_X,l_Y=np.meshgrid(float(L2['x0'])+l_h*np.arange(l_phi.shape[1]),float(L2['y0'])+l_h*np.arange(l_phi.shape[0])); l_gy,l_gx=np.gradient(l_phi,l_h)
def leaf(p,t_,cool):
    """the leaf out of the stone: its own grid, the rim drawn along the outline"""
    ph=l_phi; ins=ph>.0; m=ins.copy(); m[1:-1,1:-1]|=ins[:-2,1:-1]|ins[2:,1:-1]|ins[1:-1,:-2]|ins[1:-1,2:]|ins[:-2,:-2]|ins[2:,2:]|ins[:-2,2:]|ins[2:,:-2]; ring=m&~ins; q2=np.maximum(l_gx**2+l_gy**2,1e-3); mv=np.clip(ph/q2,-1.6*l_h/np.sqrt(q2),1.6*l_h/np.sqrt(q2)); XX=np.where(ring,l_X-mv*l_gx,l_X); YY=np.where(ring,l_Y-mv*l_gy,l_Y); q=np.clip(ph,0,1); bot=.006-cavity(l_X,l_Y,ph); top=np.minimum(-.035+wave(l_X,l_Y,ph)+.055*np.exp(-q/.035),-.004); bot=np.minimum(bot,top-.004); zr=-.016; bot=np.where(ring,zr-.001,np.minimum(bot,zr-.002)); top=np.where(ring,zr,np.maximum(top,zr+.002)); N0=int(m.sum()); idx=-np.ones(m.shape,np.int32); idx[m]=np.arange(N0); k=m[:-1,:-1]&m[:-1,1:]&m[1:,1:]&m[1:,:-1]; a,b_=np.nonzero(k); qt=np.stack([idx[a,b_],idx[a,b_+1],idx[a+1,b_+1],idx[a+1,b_]],-1); V=np.concatenate([np.stack([XX[m],YY[m],top[m]],-1),np.stack([XX[m],YY[m],bot[m]],-1)]); arr=np.clip(l_g/(GM_*1.12),0,1)**(1/.82); age=np.clip(t_-arr,0,None); th=1-.20*np.clip(age,0,1); ed=np.clip(ph,0,1)**.5; th=th*(1-.10*(1-ed)); th=th-cool*(.62+.25*(1-ed)); return V,np.concatenate([qt,qt[:,::-1]+N0]),np.concatenate([th[m],th[m]])
def bubbles(M,k):
    # air caught in the glass: the surface looks inwards
    if not hasattr(bubbles,'m'):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1); o=bpy.context.object; o.data.flip_normals(); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); bubbles.m=o.data; bpy.data.objects.remove(o,do_unlink=True); bm_=NT('air'); q=bm_('ShaderNodeOutputMaterial'); gl_=bm_('ShaderNodeBsdfGlass',{'Color':(1,1,1,1),'Roughness':0.,'IOR':1.51}); bm_.t.links.new(gl_.outputs[0],q.inputs[0]); bubbles.m.materials.append(bm_.m)
        r=np.random.default_rng(12); a,b=np.nonzero(l_phi>.42); j=r.choice(len(a),int(g('bub',64)),replace=False); x,y,ph=l_X[a[j],b[j]],l_Y[a[j],b[j]],l_phi[a[j],b[j]]; d=cavity(x,y,ph); rr=.010+.034*r.random(len(j))**3.2; z=-.05-rr-(d-.16-2*rr)*r.random(len(j))**.7; bubbles.p=np.stack([x,y,z],-1); bubbles.r=rr
    for i,(q,r_) in enumerate(zip(bubbles.p,bubbles.r)):
        o=bpy.data.objects.new('air',bubbles.m); sc.collection.objects.link(o); o.matrix_world=M@Matrix.Translation(Vector(q))@Matrix.Scale(float(r_*max(k,.02)),4); AIR.append(o)
AIR=[]
def build(p):
    key=min(p,.49) if p>.49 else p
    if last[0]!=key:
        for o in [o for o in LIVE if o.name.startswith('ground')]: LIVE.remove(o); drop(o)
        z,flat=ground(p); G=mesh('ground',np.stack([X,Y,z],-1).reshape(-1,3),QF); attr(G,'flat',flat.ravel()); G.data.materials.append(MS); LIVE.append(G); last[0]=key; build.z=z
    for o in [o for o in LIVE if not o.name.startswith('ground')]: LIVE.remove(o); drop(o)
    while AIR: bpy.data.objects.remove(AIR.pop(),do_unlink=True)
    M=melt(p,build.z)
    if M is None or not M[2].any(): return
    bot,top,mask,arr=M; m=mask.copy(); m[1:-1,1:-1]|=mask[:-2,1:-1]|mask[2:,1:-1]|mask[1:-1,:-2]|mask[1:-1,2:]; idx=-np.ones((n,n),np.int32); N0=int(m.sum()); idx[m]=np.arange(N0); q=m[:-1,:-1]&m[:-1,1:]&m[1:,1:]&m[1:,:-1]; a,b_=np.nonzero(q); qt=np.stack([idx[a,b_],idx[a,b_+1],idx[a+1,b_+1],idx[a+1,b_]],-1); V=np.concatenate([np.stack([X[m],Y[m],np.where(mask,top,bot)[m]],-1),np.stack([X[m],Y[m],bot[m]-.0005],-1)]); t_=(p-POUR[0])/(POUR[1]-POUR[0]); FQ=np.concatenate([qt,qt[:,::-1]+N0]); TH=None
    if g('lift',0)>0: V,FQ,TH=leaf(p,t_,ss_(.745,.93,p))
    O=mesh('melt',V,FQ); LIVE.append(O); age=np.clip(t_-arr,0,None); th=1-.20*np.clip(age,0,1); cool=ss_(.745,.93,p); ed=np.clip(phi,0,1)**.5; th=th*(1-.10*(1-ed)); th=th-cool*(.62+.25*(1-ed)); attr(O,'T',np.concatenate([th[m],th[m]]) if TH is None else TH); O.data.materials.append(MM); lf=g('lift',0)
    if lf>0:
        PV=Vector((.55,-1.2,-.3)); r_=Matrix.Rotation(math.radians(g('spin',14)*lf),4,'Z')@Matrix.Rotation(math.radians(g('tilt',58)*lf),4,'X'); O.matrix_world=Matrix.Translation(PV+Vector((g('mx',.9)*lf,g('my',-.4)*lf,g('up',4.6)*lf)))@r_@Matrix.Translation(-PV)
    if p>.752: bubbles(O.matrix_world.copy(),ss_(.752,.79,p))
    if t_<1.0:
        # the thread of glass thins out before it breaks
        thin=1-.72*ss_(.86,1.0,t_); zz=np.linspace(-.1,18,110); r=(.17+.05*np.exp(-zz/.6)*1.6+.012*np.sin(zz*1.7+p*60))*thin; wob=np.exp(-zz/3.)*.05; cx=wob*np.sin(zz*3+p*90)+.012*zz; cy=wob*np.cos(zz*3+p*90); an=np.linspace(0,2*np.pi,28,endpoint=False); V=np.stack([(cx[:,None]+r[:,None]*np.cos(an)).ravel(),(cy[:,None]+r[:,None]*np.sin(an)).ravel(),np.repeat(zz,28)],-1); I=np.arange(110*28).reshape(110,28); J=np.roll(I,-1,1); S=mesh('stream',V,np.stack([I[:-1],J[:-1],J[1:],I[1:]],-1).reshape(-1,4)); attr(S,'T',np.full(len(V),1.0)); S.data.materials.append(MM); LIVE.append(S)
A0=dict(A)
def shot(out,over=None):
    A.clear(); A.update(A0); A.update(over or {}); p=g('p',.6); build(p); az,el=math.radians(g('az',-48)),math.radians(g('el',13)); d=Vector((math.sin(az)*math.cos(el),math.cos(az)*math.cos(el),math.sin(el))); so.rotation_euler=d.to_track_quat('Z','Y').to_euler(); l.energy=g('sun',2.6); fz=A.get('cz','0')
    if fz!='0':
        F=np.load(BASE+'/data/'+fz+'.npz')['F'].astype(np.float32)*np.array(l.color)*l.energy/math.pi; b_=np.ones((*F.shape[:2],4),np.float32); b_[...,:3]=F; stone.ci.pixels.foreach_set(b_.ravel()); stone.ci.update(); stone.gain.outputs[0].default_value=g('cw',1); meltmat.shw.outputs[0].default_value=1-g('cw',1)
    else: stone.gain.outputs[0].default_value=0; meltmat.shw.outputs[0].default_value=1.
    bg.inputs[1].default_value=g('env',.10)
    if sc.camera: bpy.data.objects.remove(sc.camera,do_unlink=True)
    ds=g('dist',30); ce=math.radians(g('ce',27)); ca=math.radians(g('ca',-10)); L=Vector((g('lx',-2.2),g('ly',-.2),g('lz',0))); loc=L+ds*Vector((math.sin(ca)*math.cos(ce),-math.cos(ca)*math.cos(ce),math.sin(ce))); camera(loc,L,g('mm',62),g('f',3.2),(g('fx',0),g('fy',-1.4),g('fz',0)))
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
