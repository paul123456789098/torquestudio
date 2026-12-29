# the people of the house. on the page they are only seen as shadows and dark figures; bodies are smooth volumes over a jointed skeleton. metres, z up, facing -y
import numpy as np, sys
from skimage.measure import marching_cubes
f32=np.float32
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def cap(P,a,b,r0,r1=None,sq=1.):
    r1=r0 if r1 is None else r1; a,b=np.array(a,f32),np.array(b,f32); q=P-a; d=b-a; h=np.clip((q@d)/max(1e-9,d@d),0,1); v=q-h[...,None]*d; return np.linalg.norm(v,axis=-1)-(r0+(r1-r0)*h)
def ell(P,c,r): q=(P-np.array(c,f32))/np.array(r,f32); k=np.linalg.norm(q,axis=-1); return (k-1)*min(r)
def R(ax,d):
    a=np.radians(d); c,s=np.cos(a),np.sin(a); return np.array({'x':[[1,0,0],[0,c,-s],[0,s,c]],'y':[[c,0,s],[0,1,0],[-s,0,c]],'z':[[c,-s,0],[s,c,0],[0,0,1]]}[ax])
def body(P,pose,h=1.72,sex='w',dress=.62,hair='bun',lean=0.,twist=0.,child=False,bag=False):
    """pose: angles in degrees. arm: (forward, out, elbow, elbow turn), leg: (forward, out, knee)"""
    s=h/1.72; Q=P/s; hip=np.array([0,0,.90 if not child else .84]); Rt=R('x',-lean)@R('z',twist); up=lambda v: hip+Rt@(np.array(v)-hip); m=1. if sex=='m' else 0.
    sh=.158+.026*m if not child else .128; zs=1.395 if not child else 1.275; ch=up((0,.0,1.26 if not child else 1.17)); nk=up((0,.012,zs+.06)); hd=up((0,-.012,1.605 if not child else 1.52)); 
    d=ell((Q-hip)@Rt+0,(0,.0,.36 if not child else .33),(.150+.022*m,.098+.012*m,.225)); d=smin(d,ell((Q-hip)@Rt,(0,.012,.50 if not child else .44),(.140+.026*m,.080+.01*m,.085)),.06); d=smin(d,ell((Q-hip)@Rt,(0,.005,.18),(.118+.022*m,.090+.012*m,.16)),.06); d=smin(d,ell((Q-hip)@Rt,(0,.012,.0),(.168-.008*m,.118,.135)),.07)
    if not child and sex=='w': d=smin(d,ell((Q-hip)@Rt,(0,-.075,.385),(.125,.062,.070)),.04)
    d=smin(d,cap(Q,nk-Rt@np.array([0,0,.07]),nk+Rt@np.array([0,-.012,.07]),.050+.008*m,.047+.008*m),.03)
    d=smin(d,ell((Q-nk)@Rt,(0,.012,-.060),(.128+.02*m if not child else .10,.058,.062)),.05); hz=1. if not child else 1.02; head=smin(ell(Q,hd+(0,0,.02),(.074*hz,.094*hz,.108*hz)),ell(Q,hd+(0,-.028,-.055),(.055*hz,.062*hz,.062*hz)),.03); head=np.minimum(head,ell(Q,hd+(0,-.098,-.012),(.012,.018,.020))); d=smin(d,head,.012)
    if hair=='bun': d=np.minimum(d,smin(ell(Q,hd+(0,.018,.038),(.083,.096,.098)),ell(Q,hd+(0,.105,.085),(.048,.048,.045)),.02))
    elif hair=='long': d=np.minimum(d,smin(ell(Q,hd+(0,.018,.036),(.086,.098,.102)),cap(Q,hd+(0,.055,0),hd+(0,.075,-.24),.075,.055),.05))
    elif hair=='tail': d=np.minimum(d,smin(ell(Q,hd+(0,.016,.036),(.082,.096,.098)),cap(Q,hd+(0,.10,.05),hd+(0,.17,-.13),.030,.014),.02))
    else: d=np.minimum(d,ell(Q,hd+(0,.012,.036),(.081,.099,.098)))
    J={}
    for i,sg in enumerate((-1,1)):
        fw,out,el,et=pose['arm'][i]; S=up((sg*sh,.010,zs)); Ra=R('y',-sg*out)@R('x',-fw); u=S+Rt@(Ra@np.array([0,0,-.275])); f=u+Rt@(Ra@R('z',sg*et)@R('x',-el)@np.array([0,0,-.245])); hn=f+(f-u)/np.linalg.norm(f-u)*.085
        a=smin(cap(Q,S,u,.050+.007*m,.040+.005*m),cap(Q,u,f,.040+.005*m,.027+.003*m),.02); a=smin(a,ell(Q,S+np.array([-sg*.006,0,-.030]),(.053+.008*m,.054,.062)),.04); hh=cap(Q,f,hn,.027,.024); a=smin(a,hh,.012); a=np.minimum(a,cap(Q,f+(hn-f)*.25,f+(hn-f)*.9+Rt@np.array([-sg*.028,-.022,0]),.013,.010)); d=smin(d,a,.030); J['h%d'%i]=hn*s
    for i,sg in enumerate((-1,1)):
        fw,out,kn=pose['leg'][i]; H=hip+np.array([sg*.088,.0,-.02]); Rl=R('y',-sg*out)@R('x',-fw); L1=.425 if not child else .39; L2=.415 if not child else .37; k=H+Rl@np.array([0,0,-L1]); ft=pose.get('foot',(0,0))[i]; an=k+Rl@R('x',kn)@np.array([0,0,-L2]); l=smin(cap(Q,H,k,.078+.004*m,.053),cap(Q,k,an,.050,.034),.03); l=smin(l,cap(Q,k+(an-k)*.18+(0,.012,0),k+(an-k)*.5+(0,.010,0),.050,.040),.03); Rf=Rl@R('x',kn)@R('x',ft); heel=an+Rf@np.array([0,.035,-.030]); toe=an+Rf@np.array([sg*.02,-.150,-.042]); l=smin(l,cap(Q,heel,toe,.033,.028),.02); d=smin(d,l,.028); J['f%d'%i]=an*s
    if dress:
        # cloth from the waist: a bell that follows the legs
        t=np.clip((1.08-Q[...,2])/(1.08-dress),0,1); ks=[]
        cx=0.; cy=0.; 
        for i,sg in enumerate((-1,1)): fw,out,kn=pose['leg'][i]; cy=cy-np.sin(np.radians(fw))*.5; 
        w=.128+.095*t**.9; dp=.098+.105*t**.9; ph=np.arctan2(Q[...,1]-cy*.20*t,Q[...,0]); fold=1+.045*t*np.sin(ph*9+1.)+.03*t*np.sin(ph*5); q=np.sqrt((Q[...,0]/w)**2+((Q[...,1]-cy*.20*t-.012)/dp)**2)/fold-1; b=np.maximum(q*.13,np.maximum(dress-Q[...,2],Q[...,2]-1.10)); d=smin(d,b,.02)
    elif sex=='m' or child:
        d=smin(d,np.maximum((np.sqrt((Q[...,0]/(.178 if not child else .165))**2+((Q[...,1]-.008)/.128)**2)-1)*.13,np.maximum(.80-Q[...,2],Q[...,2]-1.16)),.03)
    return d*s,J
A0=(4,6,8,0)
POSES=dict(
 stand=dict(arm=[(3,5,10,0),(-2,6,12,0)],leg=[(2,3,2),(-3,4,4)]),
 stretch=dict(arm=[(172,-16,38,60),(168,-22,46,-50)],leg=[(0,5,0),(-2,6,3)],foot=(18,18)),
 cup=dict(arm=[(18,8,112,28),(6,7,34,0)],leg=[(3,4,3),(-6,5,12)]),
 lean=dict(arm=[(8,4,20,0),(22,30,95,40)],leg=[(4,4,4),(-10,2,22)]),
 run=dict(arm=[(52,12,80,10),(-48,12,70,0)],leg=[(52,3,62),(-34,3,48)],foot=(-6,26)),
 walk=dict(arm=[(22,6,16,0),(-24,6,20,0)],leg=[(-22,2,14),(24,2,6)],foot=(20,-10)),
 reach=dict(arm=[(150,10,10,0),(6,8,14,0)],leg=[(4,5,2),(-4,5,4)],foot=(12,12)),
 wave=dict(arm=[(6,7,14,0),(20,128,42,-90)],leg=[(2,5,2),(-2,6,3)]),
 danceA=dict(arm=[(62,46,34,20),(48,18,72,30)],leg=[(12,3,10),(-12,6,8)]),
 danceB=dict(arm=[(38,20,82,30),(66,44,36,20)],leg=[(-10,4,8),(14,6,14)]),
 sit=dict(arm=[(38,8,72,30),(38,8,72,30)],leg=[(88,6,84),(84,8,80)]))
def make(pose,res=.0125,**k):
    h=k.get('h',1.72); lo=np.array([-.95,-.75,-.04])*h/1.72; hi=np.array([.95,.75,2.28])*h/1.72; n=((hi-lo)/res).astype(int)+1; g=np.stack(np.meshgrid(*[np.arange(m)*res+l for m,l in zip(n,lo)],indexing='ij'),-1).astype(f32); d,J=body(g,POSES[pose] if isinstance(pose,str) else pose,**k); v,f,_,_=marching_cubes(d.astype(f32),0.); V=v*res+lo; V[:,2]-=V[:,2].min(); a=V[f]; nn=np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]); c=a.mean(1); return V.astype(f32),f[:,::-1].astype(np.int32),J
if __name__=='__main__':
    W=dict(sex='w',dress=.52); Mn=dict(sex='m',dress=0,hair='short',h=1.82); K=dict(child=True,h=1.12,dress=0,hair='short'); G=dict(child=True,h=1.28,dress=.60,hair='tail')
    S={'w_stand':('stand',dict(W,dress=.40)),'w_stretch':('stretch',W),'m_cup':('cup',Mn),'w_cup':('cup',W),'k_run':('run',K),'g_run':('run',G),'m_walk':('walk',Mn),'w_walk':('walk',dict(W,hair='long')),'w_reach':('reach',W),'g_wave':('wave',G),'w_dance':('danceA',dict(W,twist=8)),'m_dance':('danceB',dict(Mn,twist=-6)),'m_sit':('sit',Mn),'w_sit':('sit',W),'m_lean':('lean',Mn),'m_stand':('stand',Mn),'g_stand':('stand',G)}
    out={}
    for k,(p,q) in S.items(): V,F,J=make(p,**q); out['V_'+k]=V; out['F_'+k]=F; print(k,len(V),V[:,2].max().round(2),end='; ')
    np.savez_compressed('/home/claude/og/film/geo/people.npz',**out)
    import cv2; ims=[]
    for k in S:
        V=out['V_'+k]; F=out['F_'+k]
        for ax in (0,1): im=np.full((470,330),235,np.uint8); P=np.stack([165+V[:,ax]*195,455-V[:,2]*195],-1); cv2.fillPoly(im,[t for t in (P[F]*8).astype(np.int32)],20,shift=3) if False else [cv2.fillConvexPoly(im,(t*8).astype(np.int32),20,shift=3) for t in P[F[::1]]]; cv2.putText(im,k,(6,16),0,.45,90,1); ims.append(im)
    while len(ims)%12: ims.append(np.full((470,330),235,np.uint8))
    a=np.vstack([np.hstack(ims[i:i+12]) for i in range(0,len(ims),12)]); cv2.imwrite('/home/claude/og/film/out/people.png',cv2.resize(a,None,fx=.42,fy=.42,interpolation=cv2.INTER_AREA))
