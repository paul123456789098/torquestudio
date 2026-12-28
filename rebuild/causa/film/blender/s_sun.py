# shot 5. Through the opening in the disc to the field, and a day goes over it
exec(compile(open(os.path.expanduser('~/claude-blend/assets/re_causa/film/lib.py')).read(),'lib','exec')) if 'Mt' not in globals() else None
exec(compile(open(AS+'world.py').read().replace('from lib import *',''),'world','exec')); exec(compile(open(AS+'journey.py').read(),'journey','exec'))
W,H,SPP,GPU,FR=CFG.get('w',2112),CFG.get('h',1152),CFG.get('spp',56),CFG.get('gpu',True),CFG.get('frames',list(range(16+44)))
sc=reset(GPU,SPP,CFG.get('thr',.022)); sky(SUN['el'],SUN['az'],cseed=3.1); K0=16; KN=44
bowl_ground(CFG.get('coarse'),field=True); ink=concrete('ink','#2a2825','#57534c','#141312',5.,k=.5,wear=.35,pores=.5,rough=.7); S=bowl_set(ink); swing(S,0.); log('place')
cam=camera((BO[0],BO[1],1.6),lens=36*.97/(2*.60),focus=27.,fstop=5.6,horizon=.655,W=W,H=H); log('scene')
def cr(P,k):
    P=np.array(P,float); x=P[:,0]; m=np.gradient(P[:,1:],x,axis=0); i=int(np.clip(np.searchsorted(x,k)-1,0,len(x)-2)); h=x[i+1]-x[i]; t=(k-x[i])/h; t2,t3=t*t,t*t*t; return (2*t3-3*t2+1)*P[i,1:]+(t3-2*t2+t)*h*m[i]+(-2*t3+3*t2)*P[i+1,1:]+(t3-t2)*h*m[i+1]
c=S['c']; HZ=c[2]-(RC-RD); X=BO[0]
KEY=[(-1,X,0.,1.6,X,27.,1.6),(2,X+.9,6.,2.1,X+1.8,34.,2.5),(5,X+3.5,17.,3.5,X+5.2,45.,3.9),(7.4,c[0],27.,HZ,X+6.1,60.,4.5),(10,X+6.,34.5,6.9,X+6.4,78.,4.7),(13,X+6.35,36.6,12.,X+6.4,86.,3.6),(16,X+6.4,36.,15.,X+6.4,86.,3.0),(17,X+6.4,36.,15.,X+6.4,86.,3.0)]
def pose(k):
    q=min(k,K0); v=cr(KEY,q); lo=Vector(v[:3]); lk=Vector(v[3:6]); d=lk-lo; e=float(ss(-1,7,q)); cam.location=lo; cam.rotation_euler=(math.pi/2+math.atan2(d.z,math.hypot(d.x,d.y)),0,-math.atan2(d.x,d.y)); cam.data.shift_y=(.655-.5)*H/W*(1-e); cam.data.dof.focus_distance=float(np.interp(q,[0,5,9,14],[27,14,50,54])); cam.data.dof.aperture_fstop=float(np.interp(q,[0,5,10,16],[5.6,4.,8.,11.])); turn_pages(S,90.*(1-float(ss(7.,15.6,k)))); s=max(0,k-K0+1)/KN; r=setsun(s); r['s_']=s; return r
film(CFG.get('name','sun'),FR,pose,W,H,CFG.get('budget',520.))
