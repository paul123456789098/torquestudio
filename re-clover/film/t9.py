# the studio table from above: prints of the team, a bag, a contract with its key, a parcel
import sys,os,json; BASE=os.environ.get('CLB') or (os.path.expanduser('~/claude-blend/assets/re_clover/film') if sys.platform=='darwin' else '/home/claude/film'); sys.path.insert(0,BASE); from set1 import *; GPU=sys.platform=='darwin'
W,H,SPP=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); out=sys.argv[4]; A=dict(x.split('=') for x in sys.argv[5:]); g=lambda k,d:float(A.get(k,d)); D=BASE+'/data'
sc=reset(W,H,SPP,GPU); sc.cycles.denoising_use_gpu=GPU; J=json.load(open(D+'/table.json')); U,WR,HR=J['U'],J['WR'],J['HR']; M=J['meta']; T=np.load(D+'/table_p.npz'); BARE=A.get('bare','0')=='1'; HR=float(A.get('hr',HR)); WW,HH=WR*U,HR*U; SC=[float(x) for x in A.get('sc','1,.87,.70').split(',')]
def place(o,k): m=M[k]; o.location=(m['x']*U,HH-m['y']*U,m.get('z',0)); o.rotation_euler=(0,0,math.radians(m['r']))
def noise(k,P,s,d=6,r=.62): return k('ShaderNodeTexNoise',{'Vector':P,'Scale':s,'Detail':d,'Roughness':r}).outputs[0]
def bump(k,h,st,d,n=None): return k('ShaderNodeBump',{'Height':h,'Strength':st,'Distance':d,**({'Normal':n} if n is not None else {})}).outputs[0]
def fin(k,b): o=k('ShaderNodeOutputMaterial'); k.t.links.new(b.outputs[0],o.inputs[0]); return k.m
def at(k,n,o='Fac'): a=k('ShaderNodeAttribute'); a.attribute_name=n; return a.outputs[o]
def obj(k): return k('ShaderNodeTexCoord').outputs['Object']
def m_print(i):
    k=NT(f'print{i}'); uv=at(k,'puv','Vector'); top=at(k,'top'); s=k('ShaderNodeSeparateXYZ',{0:uv}); bx,by=.034,.029; u=k.m2('DIVIDE',k.m2('SUBTRACT',s.outputs[0],bx),1-2*bx); v=k.m2('DIVIDE',k.m2('SUBTRACT',s.outputs[1],by),1-2*by); im=bpy.data.images.load(D+f'/img/p{i}.png'); tx=k('ShaderNodeTexImage',{0:k('ShaderNodeCombineXYZ',{0:u,1:v}).outputs[0]},image=im,extension='CLIP',interpolation='Cubic'); inn=k.m2('MULTIPLY',k.m2('MULTIPLY',k.m2('GREATER_THAN',u,0),k.m2('LESS_THAN',u,1)),k.m2('MULTIPLY',k.m2('GREATER_THAN',v,0),k.m2('LESS_THAN',v,1))); inn=k.m2('MULTIPLY',inn,k.m2('GREATER_THAN',top,.5)); col=k.mix(inn,(.86,.86,.85),tx.outputs[0]); P=obj(k)
    return fin(k,k('ShaderNodeBsdfPrincipled',{'Base Color':col,'Roughness':.46,'Specular IOR Level':.16,'Normal':bump(k,noise(k,P,26.,3),.05,.01)}))
def m_paper(name,col,r=.68,fib=(3.,60.),f2=.08,st=.22,sss=.12):
    k=NT(name); P=obj(k); sP=k('ShaderNodeMapping',{0:P,'Scale':(fib[1],fib[0],1)}).outputs[0]; n=noise(k,sP,1.,4); n2=noise(k,P,1.3,7); c=k.mix(k.m2('MULTIPLY',k.ramp(n,[(.35,0),(.72,1)]),f2),col,tuple(min(1,x*1.5+.05) for x in col)); c=k.mix(k.m2('MULTIPLY',k.ramp(n2,[(.35,0),(.75,1)]),.10),c,tuple(x*.62 for x in col)); b=bump(k,noise(k,P,34.,5),st,.010); b=bump(k,n,st*.5,.008,b)
    return fin(k,k('ShaderNodeBsdfPrincipled',{'Base Color':c,'Roughness':r,'Specular IOR Level':.35,'Normal':b,'Subsurface Weight':sss,'Subsurface Radius':(.4,.3,.25),'Subsurface Scale':.15}))
def m_board():
    k=NT('board'); P=obj(k); uv=k('ShaderNodeSeparateXYZ',{0:at(k,'puv','Vector')}); sP=k('ShaderNodeMapping',{0:P,'Scale':(2.2,34,1)}).outputs[0]; n=noise(k,sP,1.,6); sp=noise(k,P,22.,3,.5); c=k.mix(k.ramp(n,[(.30,0),(.72,1)]),(.40,.262,.142),(.555,.385,.225)); c=k.mix(k.m2('MULTIPLY',k.ramp(sp,[(.60,0),(.70,1)]),.45),c,(.27,.165,.085)); c=k.mix(k.m2('MULTIPLY',k.ramp(noise(k,P,.5,6),[(.3,0),(.8,1)]),.22),c,(.30,.19,.10)); a=k.m2('ABSOLUTE',k.m2('SUBTRACT',uv.outputs[0],.5)); tape=k.m2('LESS_THAN',k.m2('ADD',a,k.m2('MULTIPLY',noise(k,P,9.,2),.004)),.152); c=k.mix(k.m2('MULTIPLY',tape,.55),c,(.33,.205,.105)); wr=noise(k,k('ShaderNodeMapping',{0:P,'Scale':(1.6,.34,1)}).outputs[0],1.5,4,.55); b=bump(k,noise(k,P,30.,5),.30,.010); bt=bump(k,wr,.35,.05); rf=k.m2('MULTIPLY_ADD',tape,-.52,.72)
    p1=k('ShaderNodeBsdfPrincipled',{'Base Color':c,'Roughness':rf,'Specular IOR Level':.4,'Normal':b,'Coat Weight':k.m2('MULTIPLY',tape,1.),'Coat Roughness':.10,'Coat Normal':bt}); return fin(k,p1)
def m_metal():
    k=NT('metal'); P=obj(k); sP=k('ShaderNodeMapping',{0:P,'Scale':(2,46,1)}).outputs[0]; sc_=noise(k,sP,2.,5); r=k.m2('ADD',.20,k.m2('MULTIPLY',k.ramp(noise(k,P,2.6,6),[(.4,0),(.75,1)]),.20)); c=k.mix(k.ramp(noise(k,P,1.1,6),[(.35,0),(.75,1)]),(.86,.70,.42),(.62,.44,.20)); return fin(k,k('ShaderNodeBsdfPrincipled',{'Base Color':c,'Metallic':1.,'Roughness':r,'Normal':bump(k,sc_,.10,.006)}))
def add(name,mat,uv=True):
    v=T[name+'_v'].astype(np.float32)*T[name+'_vs']; f=np.cumsum(T[name+'_f'].astype(np.int64)).astype(np.int32).reshape(-1,int(T[name+'_fk'])); o=mesh(name,v,f); 
    if name+'_uv' in T.files: q=T[name+'_uv'].astype(np.float32)/65000; attr(o,'puv',np.concatenate([q,np.zeros((len(q),1),np.float32)],1)); attr(o,'top',T[name+'_top'].astype(np.float32))
    o.data.materials.append(mat); place(o,name); return o
if not BARE:
  for i in range(5): add(f'print{i}',m_print(i))
  add('bag',m_paper('blue',(.020,.085,.56),.62,(2.2,70.),.10,.25,0.)); cm=m_paper('cord',(.80,.79,.76),.7,(2.,30.),.2,.3,.1); add('cord0',cm); add('cord1',cm); add('deed',m_paper('deed',(.80,.79,.755),.60,(6.,6.),.05,.16,.15)); kx=M['deed']; add('key',m_metal()).location.z=.035; add('parcel',m_board())
# the table: honed marble
k=NT('m'); q=k('ShaderNodeOutputMaterial'); geo=k('ShaderNodeNewGeometry'); P0=geo.outputs['Position']; P=k('ShaderNodeVectorMath',{0:P0,1:(g('sx',0),g('sy',0),g('szz',0))},operation='ADD').outputs[0]; w=k('ShaderNodeTexNoise',{'Vector':P,'Scale':.052,'Detail':7,'Roughness':.62}); ad=k('ShaderNodeVectorMath',{0:P,1:k('ShaderNodeVectorMath',{0:w.outputs['Color'],1:(22,22,22)},operation='MULTIPLY').outputs[0]},operation='ADD').outputs[0]; n=k('ShaderNodeTexNoise',{'Vector':ad,'Scale':.042,'Detail':4}).outputs[0]; ve=k.ramp(k.m2('ABSOLUTE',k.m2('SUBTRACT',n,.5)),[(0,1),(.008,.6),(.036,.15),(.10,0)]); cl=noise(k,P,.16,9,.64); base=k.mix(k.ramp(cl,[(.30,0),(.70,1)]),(.76,.768,.78),(.875,.872,.862)); base=k.mix(k.m2('MULTIPLY',ve,.62),base,(.36,.40,.47)); base=k.mix(k.m2('MULTIPLY',k('ShaderNodeSeparateXYZ',{0:k('ShaderNodeTexVoronoi',{'Vector':P,'Scale':12.}).outputs['Color']}).outputs[0],.07),base,(.60,.62,.66)); b=k('ShaderNodeBsdfPrincipled',{'Base Color':base,'Roughness':.34,'Specular IOR Level':.45,'Subsurface Weight':.3,'Subsurface Radius':(.9,.72,.6),'Subsurface Scale':.4,'Normal':bump(k,noise(k,P,7.,8,.6),.10,.02)})
G='0' if BARE else A.get('F','F9t'); sh=b.outputs[0]; GX,GY,GR=83.*U,HH-73.5*U,-28.
if G!='0':
    F=np.load(D+'/'+G+'.npz')['F'].astype(np.float32); im=bpy.data.images.new('F',F.shape[1],F.shape[0],float_buffer=True,alpha=False); im.colorspace_settings.name='Non-Color'; a_=np.ones((*F.shape[:2],4),np.float32); a_[...,:3]=F; im.pixels.foreach_set(a_.ravel()); im.pack(); sx=k('ShaderNodeSeparateXYZ',{0:P0}); uv=k('ShaderNodeCombineXYZ',{0:k.m2('DIVIDE',k.m2('SUBTRACT',sx.outputs[0],GX-13.),26.),1:k.m2('DIVIDE',k.m2('SUBTRACT',sx.outputs[1],GY-13.),26.)}).outputs[0]; tx=k('ShaderNodeTexImage',{0:uv},image=im,extension='CLIP',interpolation='Cubic'); e=k.mix(1.,tx.outputs[0],base,bl='MULTIPLY'); e=k.mix(1.,e,[x/math.pi for x in SC],bl='MULTIPLY'); SUNV=k('ShaderNodeValue'); em=k('ShaderNodeEmission',{'Color':e,'Strength':SUNV.outputs[0]}); sh=k('ShaderNodeAddShader',{0:sh,1:em.outputs[0]}).outputs[0]
k.t.links.new(sh,q.inputs[0]); pl=mesh('pl',np.array([[-40,-40,0],[WW+40,-40,0],[WW+40,HH+40,0],[-40,HH+40,0]],float),np.array([[0,1,2,3]]),smooth=False); pl.data.materials.append(k.m)
if not BARE: h=np.load(D+'/flatc.npz'); gl=mesh('gl',h['v'],h['f'],h['n']); gl.location=(GX,GY,.01); gl.rotation_euler=(0,0,math.radians(GR)); gl.data.materials.append(glass((1.15,.44,.04),1.512,disp=.010))
az,el=math.radians(g('az',-52)),math.radians(g('el',36)); d=Vector((math.sin(az)*math.cos(el),math.cos(az)*math.cos(el),math.sin(el))); l=bpy.data.lights.new('sun','SUN'); l.angle=math.radians(g('sz',.53)); l.color=SC; so=bpy.data.objects.new('sun',l); sc.collection.objects.link(so); so.rotation_euler=d.to_track_quat('Z','Y').to_euler()
wd=NT('env',True); sc.world=wd.m; wo=wd('ShaderNodeOutputWorld'); mp=wd('ShaderNodeMapping',{0:wd('ShaderNodeTexCoord').outputs['Generated'],'Rotation':(0,0,math.radians(g('rot',40)))}); e=wd('ShaderNodeTexEnvironment',{0:mp.outputs[0]}); e.image=bpy.data.images.load(BASE+'/hdri/'+A.get('hdri','apartment')+'.exr'); e.interpolation='Cubic'; bg=wd('ShaderNodeBackground',{0:e.outputs[0],1:.5}); wd.t.links.new(bg.outputs[0],wo.inputs[0])
co_=bpy.data.cameras.new('cam'); cam=bpy.data.objects.new('cam',co_); sc.collection.objects.link(cam); co_.type='ORTHO'; sc.camera=cam; co_.clip_end=500; co_.sensor_fit='HORIZONTAL'
A0=dict(A)
def shot(out,over=None):
    A.clear(); A.update(A0); A.update(over or {}); l.energy=g('sun',4)/math.sin(math.radians(g('el',36))); bg.inputs[1].default_value=g('env',.5); sc.cycles.samples=int(g('spp',SPP))
    if G!='0': SUNV.outputs[0].default_value=l.energy
    x0,x1,y0,y1=g('x0',0),g('x1',1),g('y0',0),g('y1',1); cam.location=(WW*(x0+x1)/2,HH*(1-(y0+y1)/2),90); co_.ortho_scale=WW*(x1-x0); render(out,out.endswith('.exr'))
FR=globals().get('FRAMES')
if FR is None: shot(out)
else:
    import time as _t
    for o_,ov in FR:
        if os.path.exists(o_): continue
        if _t.time()>DEADLINE: break
        shot(o_,ov)
