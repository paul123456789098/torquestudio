# shot 6. Down to the sand and through ten windows, one name on each, into the last light
exec(compile(open(os.path.expanduser('~/claude-blend/assets/re_causa/film/lib.py')).read(),'lib','exec')) if 'Mt' not in globals() else None
exec(compile(open(AS+'world.py').read().replace('from lib import *',''),'world','exec')); exec(compile(open(AS+'journey.py').read(),'journey','exec'))
W,H,SPP,GPU,FR=CFG.get('w',2112),CFG.get('h',1152),CFG.get('spp',52),CFG.get('gpu',True),CFG.get('frames',list(range(45)))
sc=reset(GPU,SPP,CFG.get('thr',.026)); sky(SUN['el'],SUN['az'],cseed=3.1); X=BO[0]
bowl_ground(CFG.get('coarse'),field=True); s_=.14 if CFG.get('coarse') else .038; X_,Y_=np.meshgrid(np.arange(X+GX-9.5,X+GX+9.5,s_),np.arange(131.,233.,s_)); o=obj('sand5',mesh('sand5',np.stack([X_,Y_,land2(X_,Y_)],-1).reshape(-1,3),grid=X_.shape),bpy.data.materials['sand']); o.pass_index=1
ink=concrete('ink','#2a2825','#57534c','#141312',5.,k=.5,wear=.35,pores=.5,rough=.7); S=bowl_set(ink); swing(S,0.); turn_pages(S,0.); log('place')
cam=camera((X,0,1.6),lens=36*.97/(2*.60),focus=27.,fstop=4.,horizon=.655,W=W,H=H); log('scene')
if min(FR)>=28: exec(compile(open(AS+'lett.py').read(),'lett','exec')); letter_ground('s_sand.py'); log('letters')
def cr(P,k):
    P=np.array(P,float); x=P[:,0]; m=np.gradient(P[:,1:],x,axis=0); i=int(np.clip(np.searchsorted(x,k)-1,0,len(x)-2)); h=x[i+1]-x[i]; t=(k-x[i])/h; t2,t3=t*t,t*t*t; return (2*t3-3*t2+1)*P[i,1:]+(t3-2*t2+t)*h*m[i]+(-2*t3+3*t2)*P[i+1,1:]+(t3-t2)*h*m[i+1]
KEY=[(-1,X+6.4,36.,15.,X+6.4,86.,3.0),(0,X+6.45,36.8,14.95,X+6.5,87.,3.0),(4,X+8.6,52.,12.6,X+10.8,102.,3.3),(8,X+12.6,73.,8.6,X+14.2,124.,3.5),(11,X+14.5,91.,5.7,X+14.7,141.,3.4),(14,X+14.7,107.,3.6,X+14.7,157.,3.3),(16,X+14.7,115.,3.25,X+14.7,165.,3.25),(44,X+14.7,227.,3.25,X+14.7,277.,3.25)]
def pose(k):
    v=cr(KEY,k) if k<16 else np.array([X+14.7,115.+(k-16)*4.,3.25,X+14.7,165.+(k-16)*4.,3.25]); lo=Vector(v[:3]); lk=Vector(v[3:6]); d=lk-lo; cam.data.shift_y=(.655-.5)*H/W*float(ss(-.5,9.,k)); cam.location=lo; cam.rotation_euler=(math.pi/2+math.atan2(d.z,math.hypot(d.x,d.y)),0,-math.atan2(d.x,d.y)); cam.rotation_euler.rotate_axis('Z',math.radians(-2.2*math.sin(min(k,16)/16*math.pi))); y=lo.y
    nx=[GY+i*GS for i in range(GN) if GY+i*GS>y+2.2]; cam.data.dof.focus_distance=float(np.interp(k,[0,10,15],[54,34,14])) if k<15 else (max(3.,nx[0]-y) if nx else 40.); cam.data.dof.aperture_fstop=float(np.interp(k,[0,8,15],[11.,6.,3.2])); r=setsun(1.-.05*float(ss(4,30,k))); r['s_']=1.; return r
film(CFG.get('name','gates'),FR,pose,W,H,CFG.get('budget',520.))
