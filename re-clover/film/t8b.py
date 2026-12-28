# the long table: four surfaces of four industries, the same glass clover on each; one tracking shot
import sys,os; BASE=os.environ.get('CLB') or (os.path.expanduser('~/claude-blend/assets/re_clover/film') if sys.platform=='darwin' else '/home/claude/film'); sys.path.insert(0,BASE); from set1 import *; GPU=sys.platform=='darwin'
W,H,SPP=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); out=sys.argv[4]; A=dict(x.split('=') for x in sys.argv[5:]); g=lambda k,d:float(A.get(k,d)); D=BASE+'/data'
sc=reset(W,H,SPP,GPU); sc.cycles.denoising_use_gpu=GPU; S=g('scale',6.4); ONLY=A.get('only','paper,wool,card,bis').split(','); PITCH=79*.28; X00=66*.28; U=.28; LEN=366*U; KIND=['paper','wool','card','bis']; TOPS={'paper':.058,'card':.180,'bis':.150,'wool':.125}; TURN={'paper':-7,'wool':9,'card':-11,'bis':8}; CL={'paper':(1.6,.6,-18),'wool':(-.9,1.1,24),'card':(1.0,.7,-34),'bis':(.4,.5,12)}
SC=np.array([float(x) for x in A.get('sc','1,.87,.70').split(',')]); SUN=g('sun',6.5); LX=np.load(D+'/'+A.get('F','F8')+'.npz') if A.get('F','F8')!='0' else None
def add_light(k,sh,col,geo,P,i):
    if LX is None: return sh
    F=LX[f'F{i}'].astype(np.float32); im=bpy.data.images.new(f'F{i}',F.shape[1],F.shape[0],float_buffer=True,alpha=False); im.colorspace_settings.name='Non-Color'; b=np.ones((*F.shape[:2],4),np.float32); b[...,:3]=F; im.pixels.foreach_set(b.ravel()); im.pack(); BX=(X00+i*PITCH-16.,X00+i*PITCH+16.,-16.,16.)
    sx=k('ShaderNodeSeparateXYZ',{0:P}); uv=k('ShaderNodeCombineXYZ',{0:k.m2('DIVIDE',k.m2('SUBTRACT',sx.outputs[0],BX[0]),32.),1:k.m2('DIVIDE',k.m2('SUBTRACT',sx.outputs[1],BX[2]),32.)}).outputs[0]; tx=k('ShaderNodeTexImage',{0:uv},image=im,extension='CLIP',interpolation='Cubic'); nz=k.m2('ABSOLUTE',k('ShaderNodeSeparateXYZ',{0:geo.outputs['Normal']}).outputs[2]); e=k.mix(1.,tx.outputs[0],col,bl='MULTIPLY'); e=k.mix(1.,e,(SC*SUN/math.pi).tolist(),bl='MULTIPLY'); em=k('ShaderNodeEmission',{'Color':e,'Strength':nz}); return k('ShaderNodeAddShader',{0:sh,1:em.outputs[0]}).outputs[0]
def surf(which,i):
    k=NT(which); o=k('ShaderNodeOutputMaterial'); geo=k('ShaderNodeNewGeometry'); P=geo.outputs['Position']; c=k('ShaderNodeAttribute'); c.attribute_name='C'; col=c.outputs['Color']; f1=k('ShaderNodeTexNoise',{'Vector':P,'Scale':{'paper':22,'card':16,'bis':20,'wool':40}[which],'Detail':6,'Roughness':.65}).outputs[0]; bm=k('ShaderNodeBump',{'Height':f1,'Strength':{'paper':.12,'card':.22,'bis':.45,'wool':.2}[which],'Distance':.012}).outputs[0]
    b=k('ShaderNodeBsdfPrincipled',{'Base Color':col,'Roughness':{'paper':.62,'card':.74,'bis':.52,'wool':.85}[which],'Specular IOR Level':{'paper':.35,'card':.25,'bis':.45,'wool':.2}[which],'Normal':bm,'Sheen Weight':.5 if which=='wool' else 0.,'Sheen Roughness':.4,'Subsurface Weight':.18 if which in('bis','paper') else 0.,'Subsurface Radius':(.5,.3,.18),'Subsurface Scale':.25}); k.t.links.new(add_light(k,b.outputs[0],col,geo,P,i),o.inputs[0]); return k.m
def unpack(w):
    q=np.load(D+'/'+A.get('fab','fab')+f'_{w}.npz')
    for i in range(int(q['n'])): yield q[f'v{i}'].astype(np.float32)*float(q[f's{i}']),np.cumsum(q[f'd{i}'].astype(np.int64)).astype(np.int32).reshape(-1,int(q[f'k{i}'])),((q[f'c{i}'].astype(np.float32)/255)**2.2).astype(np.float32)
h=np.load(D+'/flatc.npz'); GM=glass((g('sr',1.15),g('sg',.44),g('sb',.04)),1.512,disp=.010)
for i,which in enumerate(KIND):
    if which not in ONLY: continue
    M=surf(which,i)
    for v,f,c in unpack(which):
        o=mesh(which,v*S,f); at=o.data.attributes.new('C','FLOAT_COLOR','POINT'); at.data.foreach_set('color',np.concatenate([c,np.ones((len(c),1),np.float32)],1).ravel()); o.data.materials.append(M); o.rotation_euler=(0,0,math.radians(TURN[which])); o.location=(X00+i*PITCH,0,0)
    gx,gy,gr=CL[which]; o=mesh('gl',h['v'],h['f'],h['n']); o.location=(X00+i*PITCH+gx,gy,TOPS[which]*S+.01); o.rotation_euler=(0,0,math.radians(gr)); o.data.materials.append(GM)
k=NT('m'); q=k('ShaderNodeOutputMaterial'); geo=k('ShaderNodeNewGeometry'); P=geo.outputs['Position']; w=k('ShaderNodeTexNoise',{'Vector':P,'Scale':.11,'Detail':7,'Roughness':.62}); add=k('ShaderNodeVectorMath',{0:P,1:k('ShaderNodeVectorMath',{0:w.outputs['Color'],1:(10,10,10)},operation='MULTIPLY').outputs[0]},operation='ADD').outputs[0]; n=k('ShaderNodeTexNoise',{'Vector':add,'Scale':.085,'Detail':4}).outputs[0]; ve=k.ramp(k.m2('ABSOLUTE',k.m2('SUBTRACT',n,.5)),[(0,1),(.009,.6),(.04,.15),(.11,0)]); cl=k('ShaderNodeTexNoise',{'Vector':P,'Scale':.34,'Detail':9,'Roughness':.64}).outputs[0]; base=k.mix(k.ramp(cl,[(.30,0),(.70,1)]),(.74,.748,.76),(.87,.866,.855)); base=k.mix(k.m2('MULTIPLY',ve,.75),base,(.36,.40,.47)); fn=k('ShaderNodeTexNoise',{'Vector':P,'Scale':9.,'Detail':8,'Roughness':.6}).outputs[0]; bm=k('ShaderNodeBump',{'Height':fn,'Strength':.10,'Distance':.02}).outputs[0]; b=k('ShaderNodeBsdfPrincipled',{'Base Color':base,'Roughness':.27,'Specular IOR Level':.5,'Subsurface Weight':.3,'Subsurface Radius':(.9,.72,.6),'Subsurface Scale':.4,'Normal':bm}); sh_=b.outputs[0]
for i_ in range(4):
    if KIND[i_] in ONLY: sh_=add_light(k,sh_,base,geo,P,i_)
k.t.links.new(sh_,q.inputs[0]); pl=mesh('pl',np.array([[-90,-120,0],[LEN+90,-120,0],[LEN+90,160,0],[-90,160,0]],float),np.array([[0,1,2,3]]),smooth=False); pl.data.materials.append(k.m)
az,el=math.radians(g('az',36)),math.radians(g('el',25)); d=Vector((math.sin(az)*math.cos(el),math.cos(az)*math.cos(el),math.sin(el))); l=bpy.data.lights.new('sun','SUN'); l.energy=SUN; l.angle=math.radians(.53); l.color=SC; so=bpy.data.objects.new('sun',l); sc.collection.objects.link(so); so.rotation_euler=d.to_track_quat('Z','Y').to_euler()
w=NT('env',True); sc.world=w.m; wo=w('ShaderNodeOutputWorld'); mp=w('ShaderNodeMapping',{0:w('ShaderNodeTexCoord').outputs['Generated'],'Rotation':(0,0,math.radians(g('rot',0)))}); e=w('ShaderNodeTexEnvironment',{0:mp.outputs[0]}); e.image=bpy.data.images.load(BASE+'/hdri/'+A.get('hdri','apartment')+'.exr'); e.interpolation='Cubic'; b=w('ShaderNodeBackground',{0:e.outputs[0],1:g('env',.6)}); w.t.links.new(b.outputs[0],wo.inputs[0])
# a very long lens, so the picture can be tracked past like the real thing
A0=dict(A)
def shot(out,over=None):
    A.clear(); A.update(A0); A.update(over or {})
    if sc.camera: bpy.data.objects.remove(sc.camera,do_unlink=True)
    ce=math.radians(g('ce',44)); L=Vector((g('lx',LEN/2),g('ly',0.6),1.0)); V=Vector((0,-math.cos(ce),math.sin(ce))); c=bpy.data.cameras.new('cam'); o=bpy.data.objects.new('cam',c); sc.collection.objects.link(o); o.location=L+V*200; o.rotation_euler=V.to_track_quat('Z','Y').to_euler(); c.type='ORTHO'; c.sensor_fit='HORIZONTAL'; c.ortho_scale=g('span',LEN); c.clip_end=3000; c.dof.use_dof=g('f',0)>0; c.dof.focus_distance=200+g('fo',0); c.dof.aperture_fstop=g('f',1)/100; c.dof.aperture_blades=9; sc.camera=o; render(out,out.endswith('.exr'))
FR=globals().get('FRAMES')
if FR is None: shot(out)
else:
    import time as _t
    for o_,ov in FR:
        if os.path.exists(o_): continue
        if _t.time()>DEADLINE: break
        shot(o_,ov)
