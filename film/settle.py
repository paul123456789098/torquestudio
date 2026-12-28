# let every folded frame come to rest in its tray (rigid bodies), leaning on what is there
import mujoco, numpy as np, os, sys
from pose import *
TA,TB,TH=166.,128.,27.   # the tray: half width, half depth, height
def hulls(nm,k=1.,nf=12,nt=8):
    """convex pieces of the frame: the front cut across x, the arms cut along their length"""
    d=np.load(f'{NPZ}/{nm}.npz'); V,F=parts(nm,k); G=[str(g) for g in d['grps']]; out=[]
    for grp,ax,n in(('front',0,nf),('tl',0,nt),('tr',0,nt)):
        P=np.vstack([v for v,g in zip(V,G) if (g if g in('tl','tr') else 'front')==grp]); 
        if grp!='front':
            e=P.max(0)-P.min(0); ax=int(np.argmax(e))
        q=np.quantile(P[:,ax],np.linspace(0,1,n+1)) if grp=='front' else np.linspace(P[:,ax].min(),P[:,ax].max()+1e-3,n+1)
        if grp=='front': q=np.linspace(P[:,ax].min(),P[:,ax].max()+1e-3,n+1)
        for a,b in zip(q[:-1],q[1:]):
            s=P[(P[:,ax]>=a-.3)&(P[:,ax]<=b+.3)]
            if len(s)<8: continue
            h=ConvexHull(s); s=s[h.vertices]; out.append((grp,s))
    return out
def tray_xml(yk=None):
    # floor and four leaning walls, metres
    g=''
    g+='<geom type="box" size=".3 .01 .3" pos="0 %g 0" />'%(2.4e-3*1-.01)
    for ax,ex in(('z',TB-14.),('x',TA-14.)):
        for s in(1,-1):
            # wall inner face passes the floor at inset 17.6 and the rim at inset 11.2/7
            lo=(ex+14-17.6)*1e-3; hi=(ex+14-7.)*1e-3; H=TH*1e-3; a=np.arctan2(hi-lo,H-2.4e-3); mid=(lo+hi)/2; nx,ny=np.cos(a),-np.sin(a)   # outward normal
            c=np.array([mid+nx*.005,(H+2.4e-3)/2+ny*.005]); half=.5*np.hypot(hi-lo,H)
            if ax=='z': g+='<geom type="box" size=".2 %g .005" pos="0 %g %g" euler="%g 0 0"/>'%(half,c[1],s*c[0],s*np.degrees(a))
            else: g+='<geom type="box" size=".005 %g .16" pos="%g %g 0" euler="0 0 %g"/>'%(half,s*c[0],c[1],-s*np.degrees(a))
    return g
def settle(nm,lean=14.,z0=-24.,yaw=0.,k=1.,T=2.5,mu=.45,seed=0):
    H=hulls(nm,k); A=np.vstack([s for _,s in H]); la=np.radians(lean); Rl=np.array([[1,0,0],[0,np.cos(la),np.sin(la)],[0,-np.sin(la),np.cos(la)]]); 
    # lean back: the lens looks up a little
    Rl=np.array([[1,0,0],[0,np.cos(la),np.sin(la)],[0,-np.sin(la),np.cos(la)]]); c,s=np.cos(np.radians(yaw)),np.sin(np.radians(yaw)); Ry=np.array([[c,0,s],[0,1,0],[-s,0,c]]); R=Ry@Rl
    Q=A@R.T; lo=Q[:,1].min(); mz=(Q[:,2].max()+Q[:,2].min())/2; t=np.array([-(Q[:,0].max()+Q[:,0].min())/2,-lo+2.4+.4,z0-mz])
    ms=''.join('<mesh name="m%d" vertex="%s"/>'%(i,' '.join('%.6f'%x for x in (s*1e-3).ravel())) for i,(_,s) in enumerate(H)); gs=''.join('<geom type="mesh" mesh="m%d" density="%g"/>'%(i,900 if g=='front' else 1500) for i,(g,_) in enumerate(H))
    q=np.zeros(4); mujoco.mju_mat2Quat(q,R.ravel()); 
    xml='<mujoco><compiler inertiafromgeom="true" balanceinertia="true"/><option timestep=".0005" gravity="0 -9.81 0" integrator="implicitfast" cone="elliptic"/><default><geom friction="%g .003 .0001" condim="4" solref=".004 1" solimp=".95 .99 .0005"/></default><asset>%s</asset><worldbody>%s<body name="g" pos="%g %g %g" quat="%g %g %g %g"><freejoint/>%s</body></worldbody></mujoco>'%(mu,ms,tray_xml(),*(t*1e-3),*q,gs)
    m=mujoco.MjModel.from_xml_string(xml); d=mujoco.MjData(m); mujoco.mj_forward(m,d)
    for i in range(int(T/m.opt.timestep)): 
        mujoco.mj_step(m,d); 
        if i%20==0: d.qvel[:]*=.995
    b=m.body('g').id; R2=d.xmat[b].reshape(3,3).copy(); p=d.xpos[b]*1e3; v=np.abs(d.qvel).max(); return R2,p.copy(),v
if __name__=='__main__':
    o={}
    for nm in ALL:
        R,p,v=settle(nm,0.,0.,k=0.,T=1.2); V=np.vstack(parts(nm,0.)[0])@R.T+p; fr=R@np.array([0,0,1.]); print(nm,'lens looks up',round(np.degrees(np.arcsin(fr[1])),1),'v',round(v,4),'y',V[:,1].min().round(2),V[:,1].max().round(1),'z',V[:,2].min().round(1),V[:,2].max().round(1),'x',V[:,0].min().round(1),V[:,0].max().round(1)); o[nm+'_R']=R; o[nm+'_t']=p
    np.savez(os.path.join(os.path.dirname(os.path.abspath(__file__)),'pose.npz'),**o)
