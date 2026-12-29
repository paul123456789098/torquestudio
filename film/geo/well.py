import sys; sys.path[:0]=['/home/claude/og/src','/home/claude/og/film/geo']
from kit import *; import letters as L, pickle
R=9.; HT=35.; OC=3.7; P=5.6; RW=1.55; PH=1.08; TH=.26; Z0=1.1; N=6
WORDS=['GROUND','FORMWORK','STRUCTURE','ENVELOPE','FINISH','HANDOVER']
s=Set(); T=2*math.pi
def ring(name,mat,r,z0f,z1f,a0,a1,inward=True,du=.12,dv=.5,uvr=None,cut=None,smooth=True):
    """a piece of cylinder between two height functions of the angle; faces the axis when inward"""
    n=int(math.ceil((a1-a0)*r/du)); A=np.linspace(a0,a1,n+1); z0=np.array([z0f(a) for a in A]); z1=np.array([z1f(a) for a in A]); m=max(1,int(math.ceil((z1-z0).max()/dv))); t=np.linspace(0,1,m+1); Z=z0[:,None]*(1-t)+z1[:,None]*t; X_=r*np.sin(A)[:,None]*np.ones_like(t); Y_=r*np.cos(A)[:,None]*np.ones_like(t); V=np.stack([X_,Y_,Z],-1).reshape(-1,3); rr=uvr or r; U=np.stack([(A*rr)[:,None]*np.ones_like(t),Z],-1).reshape(-1,2); i=np.arange((n+1)*(m+1)).reshape(n+1,m+1); q=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4)
    if not inward: q=q[:,::-1]
    # outward normal of this winding looks away from the axis when a grows clockwise from +y: check and flip
    v=V[q[len(q)//2]]; nn=np.cross(v[1]-v[0],v[2]-v[0]); c=v.mean(0); 
    if (nn[0]*c[0]+nn[1]*c[1]<0)!=inward: q=q[:,::-1]
    F=np.concatenate([q[:,[0,1,2]],q[:,[0,2,3]]]); s.add(name,mat,V,F,U,smooth=smooth)
def flat(name,mat,r0,r1,zf,a0,a1,up=True,du=.12):
    n=int(math.ceil((a1-a0)*r1/du)); A=np.linspace(a0,a1,n+1); z=np.array([zf(a) for a in A]); V=[];U=[]
    for r in (r0,r1): V.append(np.stack([r*np.sin(A),r*np.cos(A),z],-1)); U.append(np.stack([A*r1,np.full(n+1,r)],-1))
    V=np.concatenate(V); U=np.concatenate(U); i=np.arange(n); q=np.stack([i,i+1,i+n+2,i+n+1],-1); v=V[q[0]]; nn=np.cross(v[1]-v[0],v[2]-v[0])
    if (nn[2]>0)!=up: q=q[:,::-1]
    s.add(name,mat,V,np.concatenate([q[:,[0,1,2]],q[:,[0,2,3]]]),U,smooth=True)
A1=N*T; h=lambda a: Z0+P*a/T
# the drum
ring('drum','drum',R,lambda a:0.,lambda a:HT,0,T,True,.15,1.)
# door in the drum: a frame in front of it, the drum keeps going behind (dark)
# ramp: a ribbon that climbs, its parapet to the void. angle a runs clockwise from +y seen from above, starts where the door is not
A0=.62*T; hh=lambda a: Z0+P*(a-A0)/T; e=A0+N*T-.12*T
r0=R-RW
ring('ribbon','rib',r0,lambda a:hh(a)-.42,lambda a:hh(a)+PH,A0,e,True,.07,.38,uvr=r0) if False else None
np.savez('/home/claude/og/film/geo/well_par.npz',R=R,HT=HT,OC=OC,P=P,RW=RW,PH=PH,TH=TH,Z0=Z0,N=N,A0=A0,E=e)
# words are pressed 4 cm into the ribbon: cut in the flat, then bent round
def ribbon():
    lo=-.62; hi=PH; w=(e-A0)*r0; sl=P/(T*r0)   # height rises sl per metre of run
    band=box(0,lo,w,hi); cut=[]
    for k,t in enumerate(WORDS):
        g,gw=L.line(t,'sgc',1.26,.06,.05); az=ANG[k]*T; c=(az-A0)*r0; g=translate(g,c-gw/2,lo+.22); cut.append(g)
    cut=unary_union(cut); return band,cut,w,sl
ANG=[A0/T+.62+k*(1-.13) for k in range(6)]   # turn at which the lens passes each word, in turns
band,cut,w,sl=ribbon()
def bend(name,mat,shape,r,flip,uvoff=0.):
    # split into narrow strips so that it can follow the curve
    n=int(w/.16)+1; X_=np.linspace(0,w,n+1)
    for i in range(n):
        c=shape.intersection(box(X_[i],-9,X_[i+1],9))
        for p in polys(c):
            q,t=tri(p); a=A0+q[:,0]/r0; z=hh(a)+q[:,1]; V=np.stack([r*np.sin(a),r*np.cos(a),z],-1); F=t if flip else t[:,::-1]; v=V[F[0]]; nn=np.cross(v[1]-v[0],v[2]-v[0]); m=v.mean(0)
            if nn[0]*m[0]+nn[1]*m[1]>0: F=F[:,::-1]   # look at the axis
            s.add(name,mat,V,F,np.stack([q[:,0],q[:,1]+.62],-1),smooth=False)
bend('ribbon','rib',band.difference(cut),r0,True); bend('ribbon_in','rib',cut,r0+.11,True)
for p in polys(cut):
    for k,rg in enumerate([p.exterior]+list(p.interiors)):
        c=np.array(rg.coords); V=[];F=[];U=[]
        for a,b in zip(c[:-1],c[1:]):
            j=len(V); 
            for q,r in ((a,r0),(b,r0),(b,r0+.11),(a,r0+.11)): an=A0+q[0]/r0; V.append((r*math.sin(an),r*math.cos(an),hh(an)+q[1])); U.append((q[0],q[1]+.62))
            F+=[(j,j+1,j+2),(j,j+2,j+3)]
        s.add('ribbon_side','rib',V,F,U)
flat('rib_top','cap',r0,r0+TH,lambda a:hh(a)+PH,A0,e,True); ring('rib_back','rib',r0+TH,lambda a:hh(a),lambda a:hh(a)+PH,A0,e,False,.12,.6); flat('ramp','sf',r0+TH,R,lambda a:hh(a),A0,e,True); flat('soffit','ceilw',r0,R,lambda a:hh(a)-.62,A0,e,False)
for a in (A0,e):   # ends of the ribbon
    c=np.array([(r0*math.sin(a),r0*math.cos(a),hh(a)-.62),(R*math.sin(a),R*math.cos(a),hh(a)-.62),(R*math.sin(a),R*math.cos(a),hh(a)),(r0*math.sin(a),r0*math.cos(a),hh(a))]); s.add('ends','rib',np.concatenate([c,c]),[(0,1,2),(0,2,3),(6,5,4),(7,6,4)],[(0,0),(1.5,0),(1.5,.6),(0,.6)]*2)
# the lid is a film reel: one hole on the axis and six round it
disc=lambda x,y,r,n=96: Polygon([(x+r*math.cos(2*math.pi*k/n),y+r*math.sin(2*math.pi*k/n)) for k in range(n)])
holes=unary_union([disc(0,0,1.95)]+[disc(5.6*math.cos(math.pi*k/3+.26),5.6*math.sin(math.pi*k/3+.26),2.2) for k in range(6)])
slab(s,'lid','ceilw',disc(0,0,R+.3,180).difference(holes),(0,0,HT),(1,0,0),(0,-1,0),.75,side='rib',back=False)
slab(s,'lidtop','cap',box(-60,-60,60,60).difference(scale(holes,1,-1,origin=(0,0))),(0,0,HT+.75),(1,0,0),(0,1,0),.1,back=False)
# floor and basin
flat('floor','sfw',4.6,R,lambda a:0.,0,T,True); ring('lip','rib',4.6,lambda a:-.5,lambda a:0.,0,T,True,.12,.5); flat('basin','reveal',.0,4.7,lambda a:-.48,0,T,True,.3); flat('water','water',.0,4.6,lambda a:-.06,0,T,True,.3)
s.save('/home/claude/og/film/geo/well.npz'); print('words at turns',[round(a,3) for a in ANG],'heights',[round(hh(a*T),2) for a in ANG])
