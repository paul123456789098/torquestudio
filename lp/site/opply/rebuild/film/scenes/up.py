# the same film shot upright, for the phone. Every scene stays as it is, only the camera, and here and there the set, is another
from fl import *; import numpy as np, importlib
cl=lambda x,a=0.,b=1.:max(a,min(b,x)); ss=lambda t:(lambda q:q*q*(3-2*q))(cl(t)); s5=lambda t:(lambda q:q*q*q*(q*(q*6-15)+10))(cl(t)); L=lambda a,b,t:a+(b-a)*t
RX,RY=720,1560; HV=RY/RX
def look(S,l,t,w,A,fp,x=.5,y=.5,ratio=1.0):
    """from l at t, t lies at x,y of the frame, the frame is w wide there. A: opening of the lens in mm, fp: sharp point"""
    c=S.cam; l,t=V3(l),V3(t); c.location=l; c.rotation_mode='QUATERNION'; c.rotation_quaternion=(t-l).to_track_quat('-Z','Y'); mm=36*(t-l).length/w; lens(c,mm,mm/A,(l-V3(fp)).length,ratio=ratio,shift=(.5-x,(y-.5)*HV)); c.data.sensor_fit='HORIZONTAL'
def herm(ks,x):
    F=np.array([k[0] for k in ks],float); P=np.stack([k[1] for k in ks]); x=min(max(x,F[0]),F[-1]); d=np.diff(P,axis=0)/np.diff(F)[:,None]; m=np.zeros_like(P)
    for i in range(1,len(F)-1): h0,h1=F[i]-F[i-1],F[i+1]-F[i]; m[i]=(d[i-1]*h1+d[i]*h0)/(h0+h1); lim=3*np.minimum(abs(d[i-1]),abs(d[i])); same=np.sign(d[i-1])==np.sign(d[i]); m[i]=np.where(same,np.sign(m[i])*np.minimum(abs(m[i]),lim),m[i]*.25)
    i=min(int(np.searchsorted(F,x,'right'))-1,len(F)-2); h=F[i+1]-F[i]; u=(x-F[i])/h; return (2*u**3-3*u*u+1)*P[i]+(u**3-2*u*u+u)*h*m[i]+(-2*u**3+3*u*u)*P[i+1]+(u**3-u*u)*h*m[i+1]
def K(f,l,t,w,A,fp,y,x=.5): return (f,np.array([*l,*t,math.log(w),math.log(A),*fp,x,y],float))
def fly(S,ks,f): k=herm(ks,f); look(S,k[0:3],k[3:6],math.exp(k[6]),math.exp(k[7]),k[8:11],k[11],k[12])
JAR0=dict(t=(0,0,.48),w=1.36,y=.62)
CK=[K(0,(0,-7.6,.92),(0,0,.48),1.36,50,(0,-.42,.64),.62), K(5,(0,-7.35,.95),(0,0,.52),1.36,50,(0,-.42,.70),.62), K(14,(-.25,-10.6,1.35),(0,0,1.15),2.6,53,(0,-.5,1.1),.56), K(26,(-.35,-17.8,1.85),(0,0,1.95),4.9,60,(0,-.55,1.9),.50), K(36,(-.2,-21.6,1.95),(0,0,2.05),5.5,65,(0,-.6,2.0),.47), K(44,(.6,-21.9,2.05),(0,0,2.05),5.5,65,(0,-.6,2.0),.47),
 K(62,(-1.75,-5.9,1.02),(-.02,-.35,.64),.98,45,(-.10,-.40,.64),.29), K(72,(-.95,-5.75,1.10),(-.0,-.35,.64),.98,45,(-.04,-.42,.66),.29),
 K(86,(-3.45,-5.35,2.46),(-1.86,-.55,2.42),1.55,43,(-1.92,-.80,2.36),.27), K(98,(-2.45,-5.75,2.66),(-1.84,-.55,2.44),1.55,43,(-1.90,-.78,2.38),.27),
 K(118,(2.35,-6.55,1.92),(1.60,-.98,2.12),1.45,43,(1.60,-1.16,2.04),.27), K(130,(3.35,-6.05,1.70),(1.62,-.98,2.12),1.45,43,(1.66,-1.14,2.06),.27),
 K(146,(1.05,-6.15,2.80),(1.09,-1.22,2.38),1.12,42,(1.084,-1.33,2.29),.27), K(158,(-.15,-5.95,2.52),(1.08,-1.22,2.38),1.12,42,(1.080,-1.33,2.28),.27),
 K(172,(-2.2,-20.4,4.5),(0,0,2.0),5.6,62,(0,-.5,1.9),.70), K(184,(-1.9,-16.0,3.3),(0,0,1.50),4.4,58,(0,-.5,1.4),.70), K(196,(-1.1,-11.6,2.1),(0,0,.95),2.7,52,(0,-.45,1.0),.70), K(208,(0,-9.4,.95),(0,0,.48),1.36,50,(0,-.42,.62),.62)]
def cam_b(S,f): fly(S,CK,f)
def cam_sh(S,f):
    if not S.fin: W=importlib.import_module('sh').W; S.tag.location=W(-.62,-.118,-.165)
    if f>=60:
        k=(f-60)/25; u=s5(k*.98+.02); W=importlib.import_module('sh').W; l=W(L(-1.7,-3.6,u),L(-2.0,-3.2,u),L(.62,1.2,u)); t=W(L(3.2,1.4,u),.55,L(.40,.45,u)); look(S,l,t,(V3(t)-V3(l)).length*L(.50,.56,u),17,W(L(0,-1.1,u),0,.4),L(.5,.55,u),L(.60,.66,u),1.2); return
    if f<20: u=0; yaw=math.radians((f-6)*1.35)
    else: u=s5((f-22)/30); yaw=0
    lift=.25*ss((f-34)/18) if f>=20 else 0; l0=V3((math.sin(yaw)*5.2,-math.cos(yaw)*5.2,.64)); l=l0.lerp(V3((0,-7.6,.92)),u); look(S,l,(0,0,.48),L(1.50,1.36,u),math.exp(L(math.log(32),math.log(50),u)),(0,-.42,.40+lift),.53+(-.03*u),L(.560,.62,u),L(1.35,1.0,u))
def cam_ln(S,f):
    M,O1=16,46; u=s5(f/M) if f<=M else s5((min(f,O1)-M)/(O1-M)); E0=((0,-9.4,.95),(0,0,.48),1.36,50,.62,.5); E1=((0,-3.2,.395),(0,0,.392),.671,11,.50,.5); E2=((-2.3,-6.2,1.45),(.9,0,.62),2.7,25,.735,.47); A,B=(E0,E1) if f<=M else (E1,E2)
    l=V3([L(a,b,u) for a,b in zip(A[0],B[0])]); t=V3([L(a,b,u) for a,b in zip(A[1],B[1])])
    if f>M: l+=V3((-.7,-.9,.25))*math.sin(math.pi*u)*.5
    look(S,l,t,math.exp(L(math.log(A[2]),math.log(B[2]),u)),math.exp(L(math.log(A[3]),math.log(B[3]),u)),(0,-.41,.39),L(A[5],B[5],u),L(A[4],B[4],u))
    for h,w,at in S.lit:
        if w==16: h.default_value*=.22   # the tubes hang behind the words here
def cam_sun(S,f):
    k=min(1,f/39)+max(0,(f-39)/13)*.25; l=V3((L(-.30,.38,k),-8.1,1.85+.10*math.sin(k*math.pi))); look(S,l,(0,YWALL,2.02),3.42,13.5,(.46,-.38,.45),.5,.46)
YWALL=2.6
def cam_rc(S,f): look(S,(-.30,-4.85,1.05),(0,0,.40),.955,27,(0,-.02,.42),.5,.62)
ZK=1.0   # the stills of the zoom are looked at from close by, so they are larger
def cam_zm(S,f):
    r=S.sc.render; k=ZK
    if f==4: r.resolution_x,r.resolution_y=int(1248*k),int(1560*k); S.cam.data.ortho_scale=1.10*81*HV; S.cam.data.sensor_fit='VERTICAL'
    else: r.resolution_x,r.resolution_y=int(720*k),int(1560*k); S.cam.data.ortho_scale=1.10*3**f; S.cam.data.sensor_fit='HORIZONTAL'
AI=dict(y=-31.0,z=11.5,w=16.2,yaw=7.0,dx=-3.55,A=11.0,cz=14.0,cy=.42)
def cam_ai(S,f):
    m=importlib.import_module('ai'); c=S.cam; zb=m.BZ+m.BH/2; a=math.radians(AI['yaw'])
    if f>=100: u=(f-100)/15; u=u*u*u*(u*(u*6-15)+10); x0=0
    else: u=1; x0=m.P*f/m.NF
    d1=-AI['y']-1.17; w0=m.BH/HV*.985; d0=w0/AI['w']*d1/ math.cos(a); d=math.exp(L(math.log(d0),math.log(d1),u)); l=V3((x0+L(0,AI['dx'],u),-1.17-d,L(zb,AI['z'],u))); fw=V3((math.sin(a*u),math.cos(a*u),0)); t=l+fw*(d/math.cos(a*u)); t.z=l.z; look(S,l,t,AI['w']*(d/d1),L(4.5,AI['A'],u),t,.5,.5); c.data.shift_y=(L(0,(AI['cz']-AI['z'])/(AI['w']*HV),u)+L(0,AI['cy']-.5,u)*-1*-1*0)*HV*1.0
CAMS=dict(b=cam_b,sh=cam_sh,ln=cam_ln,sun=cam_sun,rc=cam_rc,zm=cam_zm,ai=cam_ai)
def before(mod,on=True):
    """things that have to be known before the set is built"""
    m=importlib.import_module(mod)
    if not hasattr(m,'_w'): m._w={k:getattr(m,k) for k in ('BW','BH','BZ','P','EX','GOBO','PHI','JX','DROP','NXY','LEN') if hasattr(m,k)}
    for k,v in m._w.items(): setattr(m,k,v)
    if on:
        for k,v in dict(ai=dict(BW=13.6,BH=17.0,BZ=11.6,P=24.0,EX=9.0),sun=dict(GOBO='gobo_p.png',PHI=(-25,20.4),JX=.46,DROP=0),zm=dict(NXY=(82,103)),rc=dict(LEN=[.05+(2.05-.05)*(i/19) for i in range(20)])).get(mod,{}).items(): setattr(m,k,v)
def start(mod,t):
    global ZK
    ZK=t.get('zk',1.0); before(mod); m=importlib.import_module(mod); S=m.start(t); return m,S
def frame(mod,m,S,f): r=m.frame(S,f); CAMS[mod](S,f); return r
if __name__=='__main__':
    import time
    a=sys.argv[1:]; mod=a[0]; w=int(a[1]); T=time.time(); t=dict(spp=int(a[2]),rx=w,ry=int(round(w*HV/2)*2),gpu=False,q=float(a[3]),fin='fin' in a); m,S=start(mod,t); print('>> set',round(time.time()-T,1)); DD='/home/claude/work/film/out/'+a[5]+'/'; os.makedirs(DD,exist_ok=True)
    for f in eval(a[4]):
        n='%04d'%(f if f==int(f) else 5000+int(round(f*2)))
        if os.path.exists(DD+n+'.exr'): continue
        frame(mod,m,S,f); S.shot(DD+n+'.exr'); print('>>',f,round(time.time()-T,1),flush=True)
