# shot 3. The slabs go down one after another and the camera flies over them
exec(compile(open(os.path.expanduser('~/claude-blend/assets/re_causa/film/lib.py')).read(),'lib','exec')) if 'Mt' not in globals() else None
exec(compile(open(AS+'world.py').read().replace('from lib import *',''),'world','exec')); exec(compile(open(AS+'splash.py').read(),'splash','exec')); exec(compile(open(AS+'journey.py').read(),'journey','exec')); exec(compile(open(AS+'pj.py').read(),'pj','exec'))
SPP,GPU,FR=CFG.get('spp',34),CFG.get('gpu',True),CFG.get('frames',list(range(55)))
sc=reset(GPU,SPP,CFG.get('thr',.025)); sc.cycles.transparent_max_bounces=20; sky(SUN['el'],SUN['az'])
def yc_(X): return np.where(X<95.5,24.,24.-9.4*ss(0,1,(X-95.5)/29.))
def rut(X,Y,Z): e=np.abs(Y-yc_(X))-.46; m=(e<.7)&(X>26); Z[m]+=-.11*ss(.05,-.04,e[m])+.055*np.exp(-((e[m]-.12)/.10)**2)*(1+.6*noise(X[m]*3,Y[m]*3,5)); return Z
c_=CFG.get('coarse'); corridor(98.,200.,8.,34.,.08 if c_ else .04,extra=rut,mid=((-60,120),(-30,120))); water(); surf(); dunes(); headland(-1); headland(1,1500.,9); far_figures(); log('place')
ink=concrete('ink','#2a2825','#57534c','#141312',5.,k=.5,wear=.35,pores=.5,rough=.7); wall_auto(ink); SL=slabs_p(ink)
V,F=load('disc',2.); disc=obj('disc',mesh('disc',V,F),concrete('blue','#8fb4e4','#c8daf0','#5a80b6',3.,k=1.,wear=.95,board=.24,cloud=.40)); disc.pass_index=11
cam=pcam((98.2,24,1.9),yaw=90,focus=13,fstop=4.5); log('scene')
def cr(P,k):
    P=np.array(P,float); x=P[:,0]; m=np.gradient(P[:,1:],x,axis=0); i=int(np.clip(np.searchsorted(x,k)-1,0,len(x)-2)); h=x[i+1]-x[i]; t=(k-x[i])/h; t2,t3=t*t,t*t*t; return (2*t3-3*t2+1)*P[i,1:]+(t3-2*t2+t)*h*m[i]+(-2*t3+3*t2)*P[i+1,1:]+(t3-t2)*h*m[i+1]
KN=55; VV=np.interp(np.arange(KN),[0,4,8,14,20,23,26,32,38,42,43,44,45,46,47,48,49,50,51,52,53,54],[0,.42,1.3,3.1,5.0,6.28,6.42,8.4,10.05,11.0]+[11+a_/90. for a_ in (5.,11.,18.,26.,35.,45.,55.,63.5,70.,75.5,80.5,86.)]) # how far the wave is
CX=SX[-1]+SD/2+WIN; KEY=[(0,98.2,24.,1.9,113,24.,1.9),(5,98.8,21.6,3.6,116,24.,3.6),(11,106.5,12.2,4.6,130,22.6,4.7),(16,118.,9.4,4.2,143,19.6,4.8),(20,128.5,8.6,3.6,151,18.4,4.9),(24,139.6,8.7,2.9,159,19.6,5.0),(28,152.,9.4,2.4,167.,23.,5.2),(34,170.,12.4,1.7,171.,23.8,5.4),(39,CX-1.6,21.,1.6,171.6,24.,6.0),(42,CX,24.,1.6,172.6,24.,8.3),(54,CX,24.,1.6,172.6,24.,8.3)]
def pose(k):
    a=fall_angles(VV[k]); [lean(p,i,float(a[i])) for i,p in enumerate(SL)]
    s=99.+k*5.6; x=95.5+(s-66)*.965; y=14.6-10.*float(ss(126,149,x)); disc.location=(x,y,2.5); disc.rotation_euler=(0,s/2.6+.6,0)
    v=cr(KEY,min(k,42)); lo=Vector(v[:3]); lk=Vector(v[3:6]); an=float(a[-1]); win=Vector((SX[-1]+SD/2+WIN*math.sin(an),24.,WIN*math.cos(an))); q_=float(ss(37.,43.,k)); lk=lk.lerp(win,q_); d=lk-lo; d=Vector((-1.,0,math.tan(math.radians(66.)))) if k>=52 else d; cam.location=lo; cam.rotation_euler=(math.pi/2+math.atan2(d.z,math.hypot(d.x,d.y)),0,-math.atan2(d.x,d.y)); cam.rotation_euler.rotate_axis('Z',math.radians(-3.*math.sin(min(k,43)/43*2*math.pi)+5.*math.sin(float(ss(42,54,k))*math.pi))); e=float(ss(0,9,k))*float(ss(42,35,k)); cam.data.shift_y=(.655-.5)*H/W*(1-e)+.02*e; cam.data.dof.focus_distance=13. if k<3 else max(1.2,d.length*.95) if k<52 else 30.; cam.data.dof.aperture_fstop=float(np.interp(k,[0,8,16,40,48],[4.5,3.2,2.4,3.2,5.6])); return dict(v=float(VV[k]),ui=mat4(SL[0][1][0]))
film(CFG.get('name','pt_domino'),FR,pose,W,H,CFG.get('budget',520.))
