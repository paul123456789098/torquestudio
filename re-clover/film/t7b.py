import sys,os; BASE=os.environ.get('CLB') or (os.path.expanduser('~/claude-blend/assets/re_clover/film') if sys.platform=='darwin' else '/home/claude/film'); sys.path.insert(0,BASE); from set1 import *; GPU=sys.platform=='darwin'
W,H,SPP=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); out=sys.argv[4]; A=dict(x.split('=') for x in sys.argv[5:]); g=lambda k,d:float(A.get(k,d)); D=BASE+'/data'
sc=reset(W,H,SPP,GPU); sc.cycles.denoising_use_gpu=GPU; w=np.load(D+'/wall2.npz'); z=w['z']; WW,HH=float(w['W']),float(w['H']); st=int(g('step',1)); z=z[::st,::st]; h_,w_=z.shape; X,Y=np.meshgrid(np.linspace(0,WW,w_),np.linspace(HH,0,h_)); i=np.arange(h_*w_).reshape(h_,w_); dp_=w['dep'][::st,::st].astype(np.float32)/255; o=mesh('wall',np.stack([X,Y,z],-1).reshape(-1,3),np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4))
attr(o,'dep',dp_.ravel()); k=NT('stone'); q=k('ShaderNodeOutputMaterial'); P=k('ShaderNodeNewGeometry').outputs['Position']; n0=k('ShaderNodeTexNoise',{'Vector':P,'Scale':.09,'Detail':7,'Roughness':.62}); add=k('ShaderNodeVectorMath',{0:P,1:k('ShaderNodeVectorMath',{0:n0.outputs['Color'],1:(14,14,14)},operation='MULTIPLY').outputs[0]},operation='ADD').outputs[0]; n=k('ShaderNodeTexNoise',{'Vector':add,'Scale':.075,'Detail':5,'Roughness':.55}).outputs[0]; ve=k.ramp(k.m2('ABSOLUTE',k.m2('SUBTRACT',n,.5)),[(0,1),(.008,.6),(.035,.16),(.10,0)]); cl=k('ShaderNodeTexNoise',{'Vector':P,'Scale':.30,'Detail':9,'Roughness':.64}).outputs[0]
base=k.mix(k.ramp(cl,[(.30,0),(.70,1)]),(.72,.728,.74),(.87,.866,.855)); base=k.mix(k.m2('MULTIPLY',ve,g('vein',.55)),base,(.36,.40,.47)); gr=k('ShaderNodeSeparateXYZ',{0:k('ShaderNodeTexVoronoi',{'Vector':P,'Scale':16.}).outputs['Color']}).outputs[0]; base=k.mix(k.m2('MULTIPLY',gr,.13),base,(.60,.62,.66)); dt=k('ShaderNodeAttribute'); dt.attribute_name='dep'; base=k.mix(k.m2('MULTIPLY',k.m2('POWER',dt.outputs['Fac'],g('inkp',.40)),g('ink',.92)),base,(.060,.080,.135)); f=k('ShaderNodeTexNoise',{'Vector':P,'Scale':26.,'Detail':5,'Roughness':.62}).outputs[0]; bm=k('ShaderNodeBump',{'Height':f,'Strength':.32,'Distance':.012}).outputs[0]
b=k('ShaderNodeBsdfPrincipled',{'Base Color':base,'Roughness':.42,'Specular IOR Level':.4,'Subsurface Weight':.30,'Subsurface Radius':(.55,.45,.38),'Subsurface Scale':.30,'Normal':bm}); k.t.links.new(b.outputs[0],q.inputs[0]); o.data.materials.append(k.m)
l=bpy.data.lights.new('sun','SUN'); l.angle=math.radians(g('sz',.53)); l.color=[float(x) for x in A.get('sc','1,.86,.68').split(',')]; so=bpy.data.objects.new('sun',l); sc.collection.objects.link(so)
wd=NT('env',True); sc.world=wd.m; wo=wd('ShaderNodeOutputWorld'); mp=wd('ShaderNodeMapping',{0:wd('ShaderNodeTexCoord').outputs['Generated'],'Rotation':(0,0,math.radians(g('rot',0)))}); e=wd('ShaderNodeTexEnvironment',{0:mp.outputs[0]}); e.image=bpy.data.images.load(BASE+'/hdri/'+A.get('hdri','apartment')+'.exr'); b=wd('ShaderNodeBackground',{0:e.outputs[0],1:g('env',.5)}); wd.t.links.new(b.outputs[0],wo.inputs[0])
co_=bpy.data.cameras.new('cam'); cam=bpy.data.objects.new('cam',co_); sc.collection.objects.link(cam); co_.type='ORTHO'; sc.camera=cam; co_.clip_end=500
A0=dict(A)
def shot(out,over=None):
    A.clear(); A.update(A0); A.update(over or {}); az,el=math.radians(g('az',-62)),math.radians(g('el',9)); d=Vector((math.sin(az)*math.cos(el),math.cos(az)*math.cos(el),math.sin(el))); so.rotation_euler=d.to_track_quat('Z','Y').to_euler(); l.energy=g('sun',1.)/math.sin(el); b.inputs[1].default_value=g('env',.5); sc.cycles.samples=int(g('spp',SPP))
    # the slab is x 0..WW, y 0..HH; y0 and y1 are the part of it that is wanted, in shares from the top
    y0,y1=g('y0',0),g('y1',1); cam.location=(WW/2,HH*(1-(y0+y1)/2),80); cam.rotation_euler=(0,0,0); hh=HH*(y1-y0); co_.ortho_scale=max(WW,hh) if W<H else WW; co_.sensor_fit='HORIZONTAL'; co_.ortho_scale=WW; render(out,out.endswith('.exr'))
FR=globals().get('FRAMES')
if FR is None: shot(out)
else:
    import time as _t
    for o_,ov in FR:
        if os.path.exists(o_): continue
        if _t.time()>DEADLINE: break
        shot(o_,ov)
