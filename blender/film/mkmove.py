"""The movement for the film: same calibre as movement.py; recesses split so every turned floor has its own centre, solid rubies, crystal."""
import sys,os,time,math,numpy as np
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import geo,movement,parts
from collections import defaultdict
from export import fix_winding
from paths import font
T=time.time(); Z={}; PV={}
def add(name,g,piv=(0,0,0)):
    v,f,n=fix_winding(g); Z[name]=(v.astype(np.float32),f.astype(np.int32),n.astype(np.float32)); PV[name]=piv
_sp=parts.spokes; movement.spokes=lambda rim,hub,n,w,r=.006,tw=0.: (parts.circle((9,9),.001) if n==4 else _sp(rim,hub,n,w,r,tw))
P=movement.build(font()); print('built',round(time.time()-T,1),flush=True)
for p in P:
    for k,g in p.M.items():
        if not g.f: continue
        if p.name=='mv' and k in('turnp','ruby'): continue
        add(f'{p.name}.{k}',g,p.pivot)
# day ring for the film: words run inwards and read level at nine o'clock, where a polished window frames the day
from shapely import affinity
from shapely.geometry import box
for k in ('days.print','mv.redix'): Z.pop(k); PV.pop(k)
zi,zo=.080,.094; slope=lambda r: zi+(zo-zi)*(r-.768)/(.872-.768)+.0007; g=geo.Mesh(); H=.0252
for k,d in enumerate(('MON','TUE','WED','THU','FRI','SAT','SUN')):
    th=math.pi-k*2*math.pi/7; G,L=movement.text_poly(font(),d,H,.0034); ex=np.array([-math.cos(th),-math.sin(th)]); ey=np.array([math.sin(th),-math.cos(th)]); r0=.8236
    for p,x,w in G:
        for gg,Rg in parts.rings(affinity.translate(p,-L/2,-H/2)):
            m=geo.Mesh(); parts.cap(m,[parts.orient(parts.clean(parts.dens(q,.004),1e-5),i==0) for i,q in enumerate(Rg)],0,2e-6); v,f,n=m.get(); o=np.array([math.cos(th),math.sin(th)])*r0; q=o+v[:,:1]*ex+v[:,1:2]*ey; g.add(np.concatenate([q,slope(np.hypot(q[:,0],q[:,1]))[:,None]],1),f,np.tile([0,0,1.],(len(v),1)))
for k in range(364):
    a=math.pi-(k+.5)*2*math.pi/364; d=min(abs((a-math.pi+j*2*math.pi/7+math.pi)%(2*math.pi)-math.pi) for j in range(7)); big=k%52==25
    if d<.034: continue
    r0,r1=(.846,.866) if not big else (.800,.866); w=.0011 if not big else .0024; c,s_=math.cos(a),math.sin(a); t=np.array([-s_,c])*w; o=np.array([c,s_]); R=np.linspace(r0,r1,4)
    for ra,rb in zip(R[:-1],R[1:]): q4=np.array([o*ra-t,o*rb-t,o*rb+t,o*ra+t]); g.add(np.concatenate([q4,slope(np.hypot(q4[:,0],q4[:,1]))[:,None]],1),[[0,1,2],[0,2,3]],np.tile([0,0,1.],(4,1)))
add('days.print',g)
F=defaultdict(geo.Mesh); o=parts.smooth_poly(box(-.888,-.0400,-.752,.0400),.012); i=parts.smooth_poly(box(-.8765,-.0290,-.7640,.0290),.006); parts.plate(o.difference(i),.0935,.1065,.0042,F['brushs'],F['pol_b'],F['pol_b'],step=.004,area=None)
for k,q in F.items(): add('frame.'+k,q)
# turned floors: one object per centre
mv=P[0]; v,f,n=fix_winding(mv.M['turnp']); C=np.array([movement.B,movement.W,movement.R,movement.E,movement.C,movement.TT,movement.FO,movement.PA]); c=v[f].mean(1)[:,:2]; w=np.argmin(np.linalg.norm(c[:,None]-C[None],axis=2),1)
for i,q in enumerate(C):
    m=w==i
    if m.any(): g=geo.Mesh(); g.add(v-np.array([q[0],q[1],0]),f[m],n[m]); add(f'floor{i}.turnp',g,(q[0],q[1],0))
# rubies as closed glass bodies
def ruby(c,r,z):
    g=geo.Mesh(); pr=[(r*.19,z-.020),(r*1.0,z-.020),(r*1.0,z+.0010),(r*.90,z+.0060),(r*.52,z+.0068),(r*.19,z-.0012)]; geo.revolve(g,pr+[pr[0]],[0,.0015,.003,.004,.004,.0015,0],72,6); return g
zc=movement.TOP+.030
for i,(c,r,z) in enumerate(((movement.C,.0225,movement.TOP),(movement.TT,.0195,movement.TOP),(movement.FO,.0185,movement.TOP),(movement.E,.0165,movement.TOP),(movement.PA,.013,.046),(movement.A,.0225,zc+.002),((.043,.428),.0150,movement.TOP),((.602,-.012),.0165,movement.TOP))):
    add(f'ruby{i}.ruby',ruby((0,0),r,0),(c[0],c[1],z)); q=geo.Mesh(); geo.revolve(q,[(r*1.0,-.0215),(.0002,-.0215)],0,48); add(f'seat{i}.pol_b',q,(c[0],c[1],z)); q=geo.Mesh(); geo.dome(q,(0,0,-.0060),r*.185,.0052,8,32); add(f'pin{i}.pol',q,(c[0],c[1],z))
# crystal: slightly domed sapphire
g=geo.Mesh(); rs=np.linspace(.0004,.8835,46); pr=[(r,.1235+.0050*(1-(r/.8835)**2)) for r in rs]; geo.revolve(g,pr[::-1],0,360); add('glass.glass',g)
np.savez_compressed(sys.argv[1],**{f'{k}|{q}':Z[k][i] for k in Z for i,q in enumerate('vfn')},**{f'{k}|p':np.array(PV[k],np.float32) for k in Z}); print(len(Z),'parts',sum(len(Z[k][1]) for k in Z),'tris',os.path.getsize(sys.argv[1])//1024,'KB',round(time.time()-T,1)); print(sorted(Z))
