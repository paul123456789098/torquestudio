import bpy, numpy as np, math, os, sys
from wheelgeo import *
from mathutils.geometry import tessellate_polygon
from mathutils import Vector
def gmesh(ch,G):
    if ch=='9':      # the nine is the six turned over; turning the finished triangles avoids re-cutting a self-touching outline
        P,T,w=gmesh('6',G); c=(P.min(0)+P.max(0))/2; return 2*c-P,T,w
    L,w=G[ch]; L=[l[:-1] if np.linalg.norm(l[0]-l[-1])<1e-6 else l for l in L]
    ar=[abs(.5*np.sum(l[:,0]*np.roll(l[:,1],-1)-np.roll(l[:,0],-1)*l[:,1])) for l in L]; L=[L[i] for i in np.argsort(ar)[::-1]]
    t=tessellate_polygon([[Vector((p[0],p[1],0)) for p in l] for l in L]); return np.concatenate(L),[tuple(q) for q in t],w
def text_mesh(s,G,track=0.0):
    x=0; V=[];T=[];o=0
    for ch in s:
        P,t,w=gmesh(ch,G); V.append(P+np.array([x,0])); T+= [tuple(i+o for i in q) for q in t]; o+=len(P); x+=w+track
    P=np.concatenate(V); x0,x1=P[:,0].min(),P[:,0].max(); y0,y1=P[:,1].min(),P[:,1].max()
    return P-np.array([(x0+x1)/2,(y0+y1)/2]),np.array(T),x1-x0
def build(font):
    P=profiles(); M={}
    M['body']=lathe('body',P['body'],384,'lacquer')
    M['rimwood']=lathe('rimwood',P['rimwood'],512,'wood')
    M['track']=lathe('track',P['track'],512,'lacquer')
    M['apron']=lathe('apron',P['apron'],512,'wood')
    M['stops']=stops()
    M['ring']=lathe('ring',P['ring'],512,'brassring'); M['num']=lathe('num',P['num'],444,'enamel')
    M['ring2']=lathe('ring2',P['ring2'],444,'brassring'); M['ring3']=lathe('ring3',P['ring3'],384,'brass')
    M['cone']=lathe('cone',P['cone'],384,'wood')
    M['turret']=lathe('turret',P['turret'],288,'brass',mod=flutes(P['tz0']))
    fr,fl=pockets(); M['frets']=join('frets',fr,'brass')
    fj=join('floors',fl,'enamel'); fj.sec=np.concatenate([np.full(len(f.v),f.idx) for f in fl]); M['floors']=fj
    G=glyphs(font,27.5); ms=[]
    A=np.array(NUM_A);B=np.array(NUM_B); rm=(A[0]+B[0])/2+.2; sl=(A[1]-B[1])/(A[0]-B[0]); k=math.hypot(1,sl)
    for i,n in enumerate(ORDER):
        Q,T,w=text_mesh(str(n),G,.4); sx=min(1,33.0/w); r=rm+Q[:,1]/k; a=-i*PITCH-Q[:,0]*sx/rm   # clockwise order from above, tops point to the rim
        z=B[1]+(r-B[0])*sl+.06; V=np.stack([r*np.cos(a),r*np.sin(a),z],1); Nn=np.stack([-sl/k*np.cos(a),-sl/k*np.sin(a),np.full(len(a),1/k)],1)
        m=Mesh('n',V,Nn,np.stack([Q[:,0]/40+.5,Q[:,1]/40+.5],1),T,'goldleaf'); fixwind(m); ms.append(m)
    M['numerals']=join('numerals',ms,'goldleaf')
    # ball
    nu,nv=128,64; th=np.linspace(0,TAU,nu+1); ph=np.linspace(0,PI,nv+1); TT,PP=np.meshgrid(th,ph); N=np.stack([np.sin(PP)*np.cos(TT),np.sin(PP)*np.sin(TT),np.cos(PP)],-1)
    b=Mesh('ball',(N*10.5).reshape(-1,3),N.reshape(-1,3),np.stack([TT/TAU,PP/PI],-1).reshape(-1,2),grid(nu+1,nv+1),'ball'); fixwind(b); M['ball']=b
    return M,P
if __name__=='__main__':
    M,P=build(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../fonts/bodoni600.ttf')); out={}; tot=0
    for k,m in M.items():
        out[k+'_v']=m.v.astype(np.float32); out[k+'_n']=m.n.astype(np.float32); out[k+'_uv']=m.uv.astype(np.float32); out[k+'_f']=m.f.astype(np.int32); out[k+'_m']=np.array(m.mat)
        if hasattr(m,'sec'): out[k+'_sec']=m.sec.astype(np.int32)
        print(f'{k:10s} v {len(m.v):7d}  tris {len(m.f):7d}  z {m.v[:,2].min():.1f}..{m.v[:,2].max():.1f}  r ..{np.hypot(m.v[:,0],m.v[:,1]).max():.1f}  nan {np.isnan(m.v).any() or np.isnan(m.n).any()}'); tot+=len(m.f)
    print('total tris',tot,'turret base z',P['tz0']); np.savez_compressed('wheel.npz',**out); print(os.path.getsize('wheel.npz')/1e6)
