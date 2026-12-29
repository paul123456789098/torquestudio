# tall. shot 1. The fall and the moment that stands still, then the wheel rolls over the camera
exec(compile(open(os.path.expanduser('~/claude-blend/assets/re_causa/film/lib.py')).read(),'lib','exec')) if 'Mt' not in globals() else None
exec(compile(open(AS+'world.py').read().replace('from lib import *',''),'world','exec')); exec(compile(open(AS+'splash.py').read(),'splash','exec')); exec(compile(open(AS+'pj.py').read(),'pj','exec'))
SPP,GPU,FR=CFG.get('spp',40),CFG.get('gpu',True),CFG.get('frames',list(range(48)))
sc=reset(GPU,SPP,CFG.get('thr',.028)); sc.cycles.transparent_max_bounces=24; sky(SUN['el'],SUN['az'])
D=24.; LX=16.6; VX=4.84
# moments, seconds from the blow
TT=np.interp(np.arange(48),[0,10,11,12,13,14,15,16,17,37,38,39,40,41,42,43,44,45,46,47],[-.84,0,.02,.06,.11,.17,.24,.32,.40,.47,.58,.78,1.04,1.34,1.66,1.98,2.30,2.62,2.94,3.24])
def wheel(t): # centre x, z, turn
    tl=-.585; x0,z0=13.78,4.69
    if t<tl: u=13.4+(t-tl)*4.9; a=math.radians(9.); return u*math.cos(a)+3.48*math.sin(a),3.35-u*math.sin(a)+3.48*math.cos(a),u/2.6
    if t<0: q=t-tl; return x0+VX*q,z0-.77*q-4.9*q*q,13.4/2.6+q*1.88
    s=VX*.62*t+VX*.38*.35*(1-math.exp(-t/.35)); r0=13.4/2.6+.585*1.88; return LX+s,2.6-.20*(1-math.exp(-t/.05))*(.55+.45*math.exp(-t/.9))+.05*math.sin(min(t,1.)*9)*math.exp(-t*5),r0+s/2.6
S=Splash((LX,D,0.)); M1,M2=m_sheet(),m_drop(); live=[]
gm=Mt('grit'); d_=gm.n('ShaderNodeBsdfPrincipled'); d_.inputs['Base Color'].default_value=lin('#5f4b37')+[1]; d_.inputs['Roughness'].default_value=.5; gm.l(d_.outputs[0],gm.o.inputs[0])
def spray(t):
    for o in live: da=o.data; bpy.data.objects.remove(o); (bpy.data.meshes if isinstance(da,bpy.types.Mesh) else bpy.data.pointclouds).remove(da)
    live.clear()
    if t<=.012: return
    for i,(X,hole,g) in enumerate(S.sheets(t)): live.append(obj('sheet%d'%i,mesh('sheet%d'%i,X,grid=g,attrs={'hole':hole}),M1))
    k=CFG.get('dens',1.); X,r_,air=S.drops(t,int(620000*k)); live.append(cloud('drops',X,r_,M2,{'air':air})); X,r_,air=S.mist(t,int(1000000*k)); live.append(cloud('mist',X,r_,M2,{'air':air})); X,r_=S.grit(t); live.append(cloud('grit',X,r_,gm.m))
def rut(X,Y,Z): # the wheel has pressed its way in, up to where it stands
    xe=wheel(.47)[0]; m=(np.abs(Y-D)<1.6)&(X>LX-1.5)&(X<xe+.4)
    if m.any(): e=np.abs(Y[m]-D)-.46; on=ss(LX-.9,LX-.1,X[m])*ss(xe+.35,xe-.35,X[m]); n=noise(X[m]*3,Y[m]*3,5); Z[m]+=on*(-.16*ss(.05,-.04,e)+.075*np.exp(-((e-.13)/.11)**2)*(1+.6*n))
    return Z
G2='main' if CFG.get('coarse') is None else 'coarse'; st=.022 if G2=='main' else .06
corridor(0.,36.,6.,31.,st,extra=rut); water(); surf(); dunes(); headland(-1); headland(1,1500.,9); far_figures(); people([('manA',4.6,41.,-.035,14.),('manB',5.7,41.5,-.035,-8.),('dog',3.6,40.6,-.02,-60.),('manC',-7.2,52.,-.035,30.)]); log('place')
B=Balance(D,rows=1,text=(),rails=((-60.,-59.),)); B.rods.hide_render=True; disc=B.disc; ink=concrete('ink','#2a2825','#57534c','#141312',5.,k=.5,wear=.35,pores=.5,rough=.7); SG=mast(('Stop managing','your invoices,','start controlling','your cash.'),-6.35,30.5,20.1,1.86,ink)
cam=pcam((0,3.4,1.15),focus=D); log('scene')
def cr(P,k): # smooth curve through keys (frame, values...)
    P=np.array(P,float); x=P[:,0]; m=np.gradient(P[:,1:],x,axis=0); i=int(np.clip(np.searchsorted(x,k)-1,0,len(x)-2)); h=x[i+1]-x[i]; t=(k-x[i])/h; t2,t3=t*t,t*t*t; return (2*t3-3*t2+1)*P[i,1:]+(t3-2*t2+t)*h*m[i]+(-2*t3+3*t2)*P[i+1,1:]+(t3-t2)*h*m[i+1]
# frame, camera x y z, look x y z, focal length, horizon
KEY=[(-1,5.2,3.4,1.15,5.2,24,1.15,0),(2,7.2,4.3,1.15,9.6,24,1.25,0),(5,9.6,5.6,1.15,13.2,24,1.6,0),(8,11.8,7.2,1.14,15.4,24,1.9,0),(11,13.8,8.6,1.10,16.6,24,2.1,0),(14,15.6,9.4,1.05,17.4,24,2.2,0),(18,19.4,10.2,1.0,18.1,24,2.3,0),(24,26.0,12.9,.92,18.6,24,2.3,0),(30,30.2,18.0,.80,18.8,24,2.2,0),(36,30.2,23.1,.66,19.0,24,1.9,0),(40,29.4,23.9,.62,19.5,24.,1.6,0),(47,29.0,24.0,.62,19.5,24.,1.30,0)]
SG+=[bpy.data.objects['mast']]
def pose(k):
    for o in SG: o.hide_render=k>=13 # out of sight here, and later the words of the page need that sky
    t=float(TT[k]); x,z,a=wheel(t); disc.location=(x,D,z); disc.rotation_euler=(0,a,0); tl=-.585
    if t<tl: th=math.radians(-9.)
    else: q=t-tl; th=math.radians(-9.)*math.exp(-q*.75)*math.cos(q*1.45)
    B.tip(th)
    spray(t); v=cr(KEY,k); lo=Vector(v[:3]); lk=Vector(v[3:6]); cam.location=lo; d=lk-lo; yaw=math.degrees(math.atan2(d.x,d.y)); e=float(ss(-1,9,k)); pitch=math.degrees(math.atan2(d.z,math.hypot(d.x,d.y)))*e; roll=-2.2*math.sin(min(1,max(0,k/18))*math.pi)
    cam.rotation_euler=(math.pi/2+math.radians(pitch),0,-math.radians(yaw)); cam.rotation_euler.rotate_axis('Z',math.radians(roll)); cam.data.shift_y=(.655-.5)*H/W*(1-e)+.05*e; f=(Vector((x,D,z))-lo).length; cam.data.dof.focus_distance=max(1.2,f-1.) if k>36 else (1-e)*24+e*(f-1.2 if k>12 else f); cam.data.dof.aperture_fstop=4.-1.6*float(ss(8,18,k)); return dict(t=t)
film(CFG.get('name','fall'),FR,pose,W,H,CFG.get('budget',520.))
