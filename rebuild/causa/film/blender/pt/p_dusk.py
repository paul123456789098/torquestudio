# shot 8. After sunset, along the water: the film on a big screen, the people behind it, what the papers say, questions
exec(compile(open(os.path.expanduser('~/claude-blend/assets/re_causa/film/lib.py')).read(),'lib','exec')) if 'Mt' not in globals() else None
exec(compile(open(AS+'world.py').read().replace('from lib import *',''),'world','exec')); exec(compile(open(AS+'journey.py').read(),'journey','exec')); exec(compile(open(AS+'pj.py').read(),'pj','exec'))
SPP,GPU,FR=CFG.get('spp',44),CFG.get('gpu',True),CFG.get('frames',list(range(106)))
sc=reset(GPU,SPP,CFG.get('thr',.022)); dusk_sky(); D=25.
def flats(x,y): return land(x,y)-.115+.05*ss(13.,5.,y)+.03*ss(.2,.6,fbm(x/24.,y/8.,47,3))-.24*ss(6.2,5.0,y)*ss(15.,10.,abs(x)) # right at the feet the water is deep enough to be a mirror
c_=CFG.get('coarse'); x0,x1=-26.,124.; s_=.16 if c_ else .05; X_,Y_=np.meshgrid(np.arange(x0,x1,s_),np.arange(.4,30.,s_)); sand(); o=obj('sand5',mesh('sand5',np.stack([X_,Y_,flats(X_,Y_)],-1).reshape(-1,3),grid=X_.shape),bpy.data.materials['sand']); o.pass_index=1
X_,Y_=np.meshgrid(np.arange(-900,1100,3.),np.arange(-60,300,1.)); inn=(X_>x0+3)&(X_<x1-3)&(Y_>4.2)&(Y_<29); o=obj('sand6',mesh('sand6',np.stack([X_,Y_,flats(X_,Y_)-.02-.4*inn-ss(60,120,Y_)],-1).reshape(-1,3),grid=X_.shape),bpy.data.materials['sand']); o.pass_index=1
water(); headland(-1); headland(1,1500.,9); far_figures(); log('place')
ink=concrete('ink','#2a2825','#57534c','#141312',5.,k=.5,wear=.35,pores=.5,rough=.7); lights(3.2); FT=AS+'culture-500.otf'; PC=(PALE['base'],PALE['pale'],PALE['dark'])
def put(txt,x,y,z,E,al='LEFT',ls=.97): q=letters(txt,FT,E,.11,ink,align=al,bevel=.006,res=10,ls=ls); q.location=(x,y,z); q.pass_index=3; return q
def lamp(x,y,z,tx,ty,tz,e,size=1.2,col=(1.,.72,.44),spread=120.):
    L=bpy.data.lights.new('l','AREA'); L.energy=e; L.color=col; L.shape='RECTANGLE'; L.size=size; L.size_y=.12; L.spread=math.radians(spread); o=bpy.data.objects.new('l',L); bpy.context.scene.collection.objects.link(o); o.location=(x,y,z); o.rotation_euler=(Vector((tx,ty,tz))-Vector((x,y,z))).to_track_quat('-Z','Y').to_euler(); o.visible_glossy=False; o.visible_camera=False
def pic(name,file,x,y,z,w_,h_,emit=0.,tone=None):
    me=mesh(name,[(-w_/2,0,0),(w_/2,0,0),(w_/2,0,h_),(-w_/2,0,h_)],[(0,1,2,3)],smooth=False); u=me.uv_layers.new(name='UV'); u.data.foreach_set('uv',np.array([0,0,1,0,1,1,0,1],f32)); M=Mt(name); im=bpy.data.images.load(AS+file); t=M.n('ShaderNodeTexImage',image=im); M.l(M.n('ShaderNodeTexCoord').outputs['UV'],t.inputs[0])
    if emit: e=M.n('ShaderNodeEmission'); M.l(t.outputs[0],e.inputs[0]); e.inputs[1].default_value=emit; g=M.n('ShaderNodeBsdfGlossy'); g.inputs[0].default_value=(.03,.03,.03,1); g.inputs['Roughness'].default_value=.25; a=M.n('ShaderNodeAddShader'); M.l(e.outputs[0],a.inputs[0]); M.l(g.outputs[0],a.inputs[1]); M.l(a.outputs[0],M.o.inputs[0])
    else:
        P=M.scale(M.obj(),(1,1,1),(tone or 0,0,0)); gr=M.noise(P,9.,6,.7); bd=M.math('FRACT',M.math('DIVIDE',M.sep(M.obj())[2],.36)); ln=M.ramp(M.math('MINIMUM',bd,M.math('SUBTRACT',1.,bd)),.045,.012); bw=M.n('ShaderNodeRGBToBW'); M.l(t.outputs[0],bw.inputs[0]); c=M.mix(.86,t.outputs[0],bw.outputs[0]); c=M.mix(1.,c,(.93,.87,.78),'MULTIPLY'); c=M.mix(M.mul(M.ramp(gr,.42,.70),.30),c,M.mix(.5,c,lin(PALE['pale']))); c=M.mix(M.mul(ln,.35),c,(.05,.045,.04)); b=M.n('ShaderNodeBsdfPrincipled'); M.put(b.inputs['Base Color'],c); b.inputs['Roughness'].default_value=.85; M.l(M.bump(M.add(gr,M.mul(ln,-1.)),.012,.6),b.inputs['Normal']); M.l(b.outputs[0],M.o.inputs[0])
    o=obj(name,me,M.m,(x,y,z)); o.pass_index=3; return o
# the screen
block('frame',0.,13.7,8.6,91.,t=1.2); pic('screen','poster.jpg',0.,D-.62,1.28,12.8,7.0,emit=1.9); put('End the chase.',-6.7,D-.35,8.78,1.5); r=rods([(-6.6,2.6,[8.78+.15,8.78+.63],8.78+.95)],z0=8.5); r.location=(0,D-.35,0); lamp(0.,D-3.,4.6,0.,D-9.,.0,160.,size=9.,col=(.86,.88,1.),spread=170.)
people([('manC',-4.6,13.6,.0,178.),('manA',-2.9,14.4,.0,190.),('manB',3.9,12.8,.0,176.),('dog',2.6,13.1,.0,150.)])
# the three
for i,(n,x) in enumerate((('maex',25.),('henrik',33.),('philip',41.))): block('st%d'%i,x,5.0,7.2,95.+i*3.1); pic('ph%d'%i,n+'.jpg',x,D-.565,2.30,4.0,4.7,tone=3.1*i); lamp(x,D-2.6,.15,x,D,4.6,70.,size=3.); lamp(x,D-9.,5.4,x,D,3.4,270.,size=4.,spread=70.,col=(1.,.80,.58))
V,F=load('beam',2.); b=obj('beam3',mesh('beam3',V*np.array([.86,.8,.95]),F),paint('orange3','#d9561a',4.)); b.location=(33.,D,8.02); b.pass_index=3; put('25 years of moving money between companies.',33.,D-.42,8.02+.33,1.0,al='CENTER'); r=rods([(22.4,43.6,[8.02+.43,8.02+.76],8.02+.95)],z0=8.02); r.location=(0,D-.42,0)
# the papers
put('Press',55.1,D-.35,6.3,1.5); Q=[(58.,6.2,6.1,PC),(64.9,6.2,5.2,('#8fb4e4','#c8daf0','#5a80b6')),(71.8,6.2,6.9,PC),(78.7,6.2,5.6,('#b9892c','#d8b468','#80591c')),(85.6,6.2,6.5,PC)]
for i,(x,w_,h_,c) in enumerate(Q): block('pr%d'%i,x,w_,h_,111.+i*2.3,c,y=D-(.0 if i%2==0 else .5)); lamp(x,D-3.2,.15,x,D,3.4,45.,size=3.2); lamp(x,D-9.,5.6,x,D,3.0,430.,size=5.,spread=75.,col=(1.,.80,.58))
# questions
block('faq',99.6,8.6,13.4,131.); dk=concrete('dark','#2a2825','#57534c','#141312',5.,k=.5,wear=.35,pores=.5,rough=.7); q=letters('FAQ',FT,1.5,.11,dk,bevel=.006,res=10,on=.07); q.location=(95.75,D-.62,11.45); q.pass_index=3; [lamp(x,D-3.6,.15,x,D,5.2,70.,size=4.) for x in (97.5,101.7)]; [lamp(99.6,D-10.,z,99.6,D,z2,620.,size=6.,spread=80.,col=(1.,.80,.58)) for z,z2 in ((6.6,3.9),(11.,9.6))]
# a slab close by: behind it the night ends
block('near',113.4,7.,11.,141.,y=10.75,t=.8)
cam=pcam((0,0,1.5),focus=D-.6,fstop=3.2); log('scene')
IN=7 # first the film stands on its head in the dark water, then the camera lifts its eyes; then it walks from stone to stone and stands in front of each
XK=np.array([(0,-.35,.05),(7,-.35,.13),(27,25.,13.4),(35,33.,13.4),(43,41.,13.4),(57,58.,13.1),(63,64.9,13.1),(69,71.8,13.1),(75,78.7,13.1),(81,85.6,13.1),(91,99.6,8.6),(95,106.2,8.4),(96,108.2,8.4),(97,109.3,8.4),(98,109.7,8.4),(99,110.1,8.4),(100,110.6,8.4),(101,111.15,8.4),(102,111.7,8.4),(103,112.25,8.4),(104,112.75,8.4),(105,113.2,8.4)])
def pch(k,c): # through every place, never past it
    X,Y=XK[:,0],XK[:,c]; h=np.diff(X); d=np.diff(Y)/h; m=np.zeros(len(X)); g=d[:-1]*d[1:]>0; w1,w2=2*h[1:]+h[:-1],h[1:]+2*h[:-1]; m[1:-1][g]=((w1+w2)/(w1/np.where(d[:-1]==0,1,d[:-1])+w2/np.where(d[1:]==0,1,d[1:])))[g]; m[0]=0; m[-1]=d[-1]
    i=int(np.clip(np.searchsorted(X,k,side='right')-1,0,len(X)-2)); t=(k-X[i])/h[i]; t2,t3=t*t,t*t*t; return float((2*t3-3*t2+1)*Y[i]+(t3-2*t2+t)*h[i]*m[i]+(-2*t3+3*t2)*Y[i+1]+(t3-t2)*h[i]*m[i+1])
def pose(k):
    e=1-float(ss(0,IN,min(k,IN))); x,y=pch(k,1),pch(k,2); cam.location=(x,y,1.5+.055*y-.75*e+.048*max(0,k-98)/7.); cam.data.dof.focus_distance=D-.6-y; cam.rotation_euler=(math.pi/2-math.radians(27.)*e,0,0); cam.data.shift_y=(.655-.5)*H/W*(1-e); return dict(ev=-.35,x=x)
film(CFG.get('name','pt_dusk'),FR,pose,W,H,CFG.get('budget',520.))
