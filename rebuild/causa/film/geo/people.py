# small figures far off, for scale: a body is a few smooth volumes in clothes. units: cm, y up, facing +z
import numpy as np
from skimage.measure import marching_cubes
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def cap(P,a,b,r0,r1=None):
    r1=r0 if r1 is None else r1; a,b=np.array(a,float),np.array(b,float); pa=P-a; ba=b-a; h=np.clip((pa@ba)/(ba@ba),0,1); return np.linalg.norm(pa-h[...,None]*ba,axis=-1)-(r0+(r1-r0)*h)
def ell(P,c,r): q=(P-np.array(c,float))/np.array(r,float); k=np.linalg.norm(q,axis=-1); return (k-1)*min(r)
def man(P,s=1,coat=1.,arm='pocket',lean=0.,step=0.):
    P=P.copy(); P[...,0]-=lean*(P[...,1]/170.)**2*6
    hip=88; L=[(-9,hip,0),(-10-1.5*step,46,3+6*step),(-11-2*step,7,-1+12*step)]; R=[(9,hip,0),(11,47,2-5*step),(13,7,-3-12*step)]
    legs=np.minimum(smin(cap(P,L[0],L[1],8.8,6.6),cap(P,L[1],L[2],6.6,5.4),3),smin(cap(P,R[0],R[1],8.8,6.6),cap(P,R[1],R[2],6.6,5.4),3))
    shoe=np.minimum(cap(P,(L[2][0],4,L[2][2]-4),(L[2][0]-2,3.6,L[2][2]+13),4.6,3.8),cap(P,(R[2][0],4,R[2][2]-4),(R[2][0]+3,3.6,R[2][2]+13),4.6,3.8))
    tor=smin(ell(P,(0,118,0),(19,31,12.5)),ell(P,(0,139,-1),(21.5,12,11)),9); t=np.clip((P[...,1]-(hip-24*coat))/(150-(hip-24*coat)),0,1); w=22.5-5.*np.sin(t*np.pi*.95)-4*t; d=14.5-3.5*np.sin(t*np.pi)-1.5*t; q=np.sqrt((P[...,0]/w)**2+((P[...,2]+.5)/d)**2)-1; skirt=np.maximum(q*12,np.maximum((hip-24*coat)-P[...,1],P[...,1]-146)); body=smin(tor,skirt,6)
    if arm=='pocket': A=[((-21,141,-1),(-29,116,-5),(-20,97,7)),((21,141,-1),(29.5,117,-5),(20,98,7))]
    elif arm=='point': A=[((-21,141,-1),(-28,115,-4),(-24,92,3)),((21,142,0),(41,133,12),(62,143,22))]
    else: A=[((-21,141,-1),(-26,114,-3),(-26,89,5)),((21,141,-1),(26,114,-3),(27,89,4))]
    arms=1e9
    for a,b,c in A: arms=np.minimum(arms,smin(cap(P,a,b,6.6,5.6),cap(P,b,c,5.6,4.2),2.5))
    cl=smin(body,arms,3.2); neck=cap(P,(0,146,0),(0,158,1),5.6,5.4); head=smin(ell(P,(0,166,1.5),(7.6,10.6,9.4)),ell(P,(0,160,4.5),(5.6,6.,5.8)),3); hair=np.maximum(ell(P,(0,168.5,-1),(8.8,10.6,10.4)),-(P[...,1]-161-.55*P[...,2])*.8); collar=np.maximum(cap(P,(0,147,-1),(0,153,-.5),8.6,7.4),-(P[...,2]*.0+200))
    return dict(coat=np.minimum(cl,collar),legs=np.minimum(legs,shoe),skin=np.minimum(head,neck),hair=hair)
def dog(P):
    b=smin(cap(P,(0,44,-24),(0,46,16),11.5,13),cap(P,(0,48,18),(0,64,30),8.5,6.5),6); h=smin(ell(P,(0,68,34),(6.5,7,8.5)),cap(P,(0,66,38),(0,64,49),4,2.8),3); e=np.minimum(cap(P,(-5,73,31),(-7,66,31),2.4,2.),cap(P,(5,73,31),(7,66,31),2.4,2.)); t=cap(P,(0,48,-32),(0,62,-52),3.2,1.6); l=1e9
    for x,z,k in ((-6,14,2),(6,17,-3),(-6,-24,-4),(6,-21,3)): l=np.minimum(l,smin(cap(P,(x,40,z),(x,20,z+k*.4),4.6,3.),cap(P,(x,20,z+k*.4),(x,2,z+k),3.,2.6),2))
    return dict(coat=np.minimum(smin(smin(b,h,3),l,3),np.minimum(e,t)))
def build(f,lo,hi,h,**k):
    n=[int((b-a)/h)+1 for a,b in zip(lo,hi)]; g=np.stack(np.meshgrid(*[a+h*np.arange(m) for a,m in zip(lo,n)],indexing='ij'),-1).astype(np.float64); V=[];F=[];T=[];m=0
    for i,(name,d) in enumerate(f(g,**k).items()):
        v,q,_,_=marching_cubes(d,0.); V.append(v*h+np.array(lo)); F.append(q[:,::-1]+m); T.append(np.full(len(v),{'coat':0,'legs':1,'skin':2,'hair':3}[name],np.float32)); m+=len(v)
    return np.concatenate(V).astype(np.float32),np.concatenate(F).astype(np.uint32),np.concatenate(T)
if __name__=='__main__':
    out={'manA':build(man,(-45,-3,-32),(45,184,32),1.6,coat=1.,arm='pocket',lean=.3),'manB':build(man,(-45,-3,-32),(78,184,40),1.6,coat=.35,arm='point',lean=-.2),'manC':build(man,(-45,-3,-34),(45,184,38),1.6,coat=.7,arm='down',step=1.),'dog':build(dog,(-16,-3,-60),(16,82,56),1.2)}
    for k,(V,F,T) in out.items(): print(k,len(V),len(F),V.min(0),V.max(0)); np.savez(f'out_film_{k}.npz',V=V,F=F,T=T)
