# shot 5. Through the opening in the disc to the field, and a day goes over it
exec(compile(open(os.path.expanduser('~/claude-blend/assets/re_causa/film/lib.py')).read(),'lib','exec')) if 'Mt' not in globals() else None
exec(compile(open(AS+'world.py').read().replace('from lib import *',''),'world','exec')); exec(compile(open(AS+'journey.py').read(),'journey','exec')); exec(compile(open(AS+'pj.py').read(),'pj','exec'))
SPP,GPU,FR=CFG.get('spp',36),CFG.get('gpu',True),CFG.get('frames',list(range(16+44)))
sc=reset(GPU,SPP,CFG.get('thr',.022)); sky(SUN['el'],SUN['az'],cseed=3.1); K0=16; KN=44
bowl_ground_p(CFG.get('coarse'),field=True); ink=concrete('ink','#2a2825','#57534c','#141312',5.,k=.5,wear=.35,pores=.5,rough=.7); S=bowl_set_p(ink); swing(S,0.); log('place')
HO=.55; cam=pcam(BC,focus=35.,fstop=5.6,horizon=HO); log('scene')
def cr(P,k):
    P=np.array(P,float); x=P[:,0]; m=np.gradient(P[:,1:],x,axis=0); i=int(np.clip(np.searchsorted(x,k)-1,0,len(x)-2)); h=x[i+1]-x[i]; t=(k-x[i])/h; t2,t3=t*t,t*t*t; return (2*t3-3*t2+1)*P[i,1:]+(t3-2*t2+t)*h*m[i]+(-2*t3+3*t2)*P[i+1,1:]+(t3-t2)*h*m[i+1]
c=S['c']; HZ=c[2]-(RC-RD); X=BO[0]
KEY=[(-1,*BC,X+CX_,27.,6.4),(2,X+CX_,2.,5.9,X+CX_+.1,34.,5.2),(5,X+CX_,16.,4.8,X+CX_+.4,45.,4.6),(7.4,c[0],27.,HZ,X+5.9,60.,4.6),(10,X+6.,33.,8.2,X+6.4,78.,4.7),(13,X+6.35,35.2,13.8,X+6.4,86.,3.2),(16,X+6.4,34.,17.,X+6.4,86.,2.0),(17,X+6.4,34.,17.,X+6.4,86.,2.0)]
def pose(k):
    q=min(k,K0); v=cr(KEY,q); lo=Vector(v[:3]); lk=Vector(v[3:6]); d=lk-lo; e=float(ss(-1,7,q)); cam.location=lo; cam.rotation_euler=(math.pi/2+math.atan2(d.z,math.hypot(d.x,d.y)),0,-math.atan2(d.x,d.y)); cam.data.shift_y=(HO-.5)*H/W*(1-e); cam.data.dof.focus_distance=float(np.interp(q,[0,5,9,14],[27,14,50,54])); cam.data.dof.aperture_fstop=float(np.interp(q,[0,5,10,16],[5.6,4.,8.,11.])); turn_p(S,180.*float(ss(35.,43.,k)),90.*(1-float(ss(7.,15.6,k)))); s=max(0,k-K0+1)/KN; r=setsun(s); r['s_']=s; return r
film(CFG.get('name','pt_sun'),FR,pose,W,H,CFG.get('budget',520.))
