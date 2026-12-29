# the first take: from the clearing to the crown of the root, down nine slices, through the moss
import os,sys,time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import field as F0, inside as I0
from parts import *
N1=66
# u, camera xyz, target xyz, f-stop, focus point z (on the axis), door, key light
KEYS=np.array([
 (0.00,   0, 46,600,   0,112,0,  3.2, 26, .00, 0.0),
 (0.10,   0, 50,548,   0,112,0,  3.3, 26, .10, .05),
 (0.28,  -4, 78,392,  -3,112,0,  4.6, 24, .58, .55),
 (0.44, -12,113,226, -11,114,0,  8.6, 20, .97, 1.0),
 (0.56, -15,122,156, -14,118,0, 15.0, 15, 1.0, 1.0),
 (0.645, 14,114,150,  13,110,0, 16.0, 14, 1.0, 1.0),
 (0.715, 19, 95,150,  18, 91,0, 16.0, 13, 1.0, 1.0),
 (0.795, 19, 70,151,  18, 66,0, 16.0, 12, 1.0, 1.0),
 (0.875, 19, 43,152,  18, 39,0, 16.0, 12, 1.0, 1.0),
 (0.945,  6, 18,156,   6, 15,0, 13.0, 10, 1.0, .8),
 (1.00, -10,-20,160,  -9,-24,0,  9.0,  6, 1.0, .5)],float)
def track(u):
    """a smooth hand: centripetal spline through the marks"""
    from numpy import interp
    k=KEYS; t=k[:,0]; u=np.atleast_1d(u); m=np.empty_like(k); d=np.diff(k,axis=0)/np.diff(t)[:,None]; m[0]=d[0]*0; m[-1]=d[-1]; m[1:-1]=np.where(d[:-1]*d[1:]>0,2*d[:-1]*d[1:]/(d[:-1]+d[1:]+1e-12),0)
    # positions flow through the marks, switches do not overshoot
    m[1:-1,1:7]=(k[2:,1:7]-k[:-2,1:7])/(t[2:]-t[:-2])[:,None]; i=np.clip(np.searchsorted(t,u,'right')-1,0,len(t)-2); h=t[i+1]-t[i]; s=((u-t[i])/h)[:,None]; h=h[:,None]; return (2*s**3-3*s**2+1)*k[i]+(s**3-2*s**2+s)*h*m[i]+(-2*s**3+3*s**2)*k[i+1]+(s**3-s**2)*h*m[i+1]
def cuts(y):
    """a slice parts from the root as the camera comes level with it"""
    c=[]; top=I0.Y0
    for i in range(9): yc=top-I0.SL[i][0]-I0.SL[i][1]/2-I0.GAP*i*.8; c.append(sm(-20,4,yc-y+10.))
    return np.array(c)
def flow_steps(n,at=None):
    """frames at equal steps of what moves on the screen"""
    u=np.linspace(0,1,1200); k=track(u); P=np.array([(x,y,z) for x in(-27,0,27) for y in(150,120,90,60,30,5) for z in(0,16)]+[(-400,300,-3000),(400,100,-3000)],float); q=[]
    for a in k: o=a[1:4]; f=nz((a[4:7]-o)[None])[0]; r=nz(np.cross(f,[0,1,0])[None])[0]; w=np.cross(r,f); d=P-o; z=d@f; X=(d@r)/z*42/36*1920; Y=(d@w)/z*42/36*1920; q.append(np.stack([np.where((abs(X)<1100)&(abs(Y)<700)&(z>20),X,np.nan),Y],1))
    q=np.array(q); s=np.linalg.norm(np.diff(q,axis=0),axis=2); s=np.nan_to_num(np.nanpercentile(s,85,axis=1)); door=np.abs(np.diff(k[:,9]))*1250; s=np.hypot(s,door)+.02; c=np.r_[0,np.cumsum(s)]; return np.interp(np.linspace(0,c[-1],n) if at is None else np.asarray(at,float)/(n-1)*c[-1],c,u),c[-1]
KP=E('KP',4.3e5)
def build(q=1.,dew=1.):
    F0.SLOPE=.085; g,gr=F0.build(1,0,q,dew,door=True); fr=g['front']; w,R=I0.interior(q,np.zeros(9),float(os.environ['AIR']) if os.environ.get('AIR') else None); I0.below(q); key=area((-170,232,196),(2,88,4),(62,62),KP,(1.,.86,.66)); key.name='key'; return dict(can=g,front=fr,root=R,key=key,card=D.objects['card'],ce=D.objects['card'].data.energy)
def pose(S,f,u,insert=True):
    k=track(u)[0]; sc=bpy.context.scene; c=sc.camera; o=Vector(B(k[1:4])); t=Vector(B(k[4:7])); c.location=o; q=(t-o).to_track_quat('-Z','Y'); c.rotation_quaternion=q; c.data.dof.aperture_fstop=k[7]/1000; fw=nz((k[4:7]-k[1:4])[None])[0]; c.data.dof.focus_distance=float((np.array([0,k[2]*.6+k[5]*.4,k[8]])-k[1:4])@fw)
    S['front'].rotation_euler=(0,0,float(k[9])*math.pi); S['root'].pose(cuts(k[2])); S['key'].data.energy=KP*float(max(k[10],0)); S['card'].data.energy=S['ce']*(1-.62*float(np.clip(k[10],0,1))); y=float(np.clip(k[2],20,130)); S['key'].location=Vector(B([-172,y+104,112])); S['key'].rotation_euler=(Vector(B([4,y-10,6]))-S['key'].location).to_track_quat('-Z','Y').to_euler()
    if insert:
        for ob,ps in((c,('location','rotation_quaternion')),(S['front'],('rotation_euler',)),(S['key'],('location','rotation_euler'))):
            for p_ in ps: ob.keyframe_insert(p_,frame=f)
        S['key'].data.keyframe_insert('energy',frame=f); S['card'].data.keyframe_insert('energy',frame=f); c.data.dof.keyframe_insert('aperture_fstop',frame=f); c.data.dof.keyframe_insert('focus_distance',frame=f)
        for g in S['root'].d+[S['root'].tail]: g.keyframe_insert('location',frame=f); g.keyframe_insert('rotation_euler',frame=f)
def linear():
    for a in D.actions:
        try: fc=a.fcurves
        except Exception: fc=[c for l in a.layers for s in l.strips for b in s.channelbags for c in b.fcurves]
        for c in fc:
            for k in c.keyframe_points: k.interpolation='LINEAR'
def order(n):
    """coarse first, so the move can be judged early"""
    o=[]; 
    for st in(8,4,2,1): o+=[f for f in range(0,n,st) if f not in o]
    return o
def roll(name,n,W,spp,thr,passes=('z','v'),only=None,deadline=None,per=12.):
    sc=bpy.context.scene; r=sc.render; r.resolution_x=W; r.resolution_y=int(round(W*9/16)); done=0; t_=per
    for f in (only if only is not None else order(n)):
        p=f'{OUT}/{name}_{f:03d}.exr'
        if os.path.exists(p): continue
        if deadline and time.time()+t_*1.15>deadline: print('time is up, stopped before',f,flush=True); break
        t=time.time(); sc.frame_set(f); out(p,spp,thr,passes=passes); t_=max(t_*.5+.5*(time.time()-t),time.time()-t); done+=1
    print(name,'frames done',done,flush=True)
if __name__=='__main__':
    sc=reset(); q=E('Q',1.); S=build(q,E('DEW',1.)); camera((0,46,600),(0,112,0),42,3.2,(0,95,26),1920,1080); us,L=flow_steps(N1); print('path',L,'px, step',L/(N1-1)); [pose(S,f,us[f]) for f in range(N1)]; linear(); fr=os.environ.get('FR'); roll(E('NAME','t1'),N1,E('W',1920),E('SPP',48),E('THR',.03),only=[int(x) for x in fr.split(',')] if fr else None,deadline=float(os.environ['DEADLINE']) if 'DEADLINE' in os.environ else None)
