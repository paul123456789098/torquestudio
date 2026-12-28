"""Coin geometry for the film: same drawing as coin.py, cut finer and with worn, rounded edges. Writes npz (v f n per part)."""
import sys,os,time,math,numpy as np
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import geo,coin,logo
from export import fix_winding
T=time.time(); P={}
def add(name,g):
    v,f,n=fix_winding(g); P[name]=(v.astype(np.float32),f.astype(np.int32),n.astype(np.float32)); print(name,len(v),len(f),round(time.time()-T,1),flush=True)
rng=np.random.default_rng(3)
def wob(t,seed,amp,K=(3,5,9,14,23)):
    r=np.random.default_rng(seed); s=0
    for k in K: s=s+np.sin(k*t+r.uniform(0,6.28))*r.uniform(.4,1)/k**.6
    return s*amp/2
# --- front rim
m=geo.Mesh(); geo.revolve(m,[(.957,.1275),(.9365,.1275),(.9305,.100),(.8995,coin.ZF)],[0,.0065,.006,0],1440,9); add('rimf.pol',m)
m=geo.Mesh()
for i in range(365):
    t=np.pi/2-2*np.pi*i/365; geo.dome(m,(.9155*math.cos(t),.9155*math.sin(t),.0985),.0064,.0072,8,24)
add('beads.pol',m)
# --- blued ring
m=geo.Mesh(); geo.revolve(m,[(.9965,.102),(.9965,.121),(.984,.130),(.957,.130),(.957,.118)],[0,.0055,.0055,.0045,0],1440,9)
geo.revolve(m,[(coin.OPEN,-.112),(coin.OPEN,-.124),(.893,-.130),(.984,-.130),(.9965,-.121),(.9965,-.102)],[0,.003,.004,.0055,.0055,0],1440,8); add('ring.edge',m)
def reeds(m,z0,z1,N=240,R=1.0,d=.0135,k=18,g=.0085):
    n=N*k; t=np.arange(n)/n*2*np.pi; u=(np.arange(n)%k)/k; w=np.abs(u-.5)*2
    x=np.clip((w-.46)/.54,0,1); dep=x*x*(3-2*x)*.92; land=.045*(w**2)          # softly rounded land, rounded shoulder, open groove
    full=R-d*(land+dep); base=np.full(n,R-d*1.0)
    q=np.concatenate([[0],np.linspace(.12,1,9)]); zs=np.concatenate([z0+g*q,(z1-g*q)[::-1]]); pr=np.sqrt(np.clip(1-(1-q)**2,0,1)); pr=np.concatenate([pr,pr[::-1]])
    G=np.array([np.stack([(base+(full-base)*p)*np.cos(t),(base+(full-base)*p)*np.sin(t),np.full(n,z)],1) for z,p in zip(zs,pr)])
    dt=np.roll(G,-1,1)-np.roll(G,1,1); dz=np.empty_like(G); dz[1:-1]=G[2:]-G[:-2]; dz[0]=G[1]-G[0]; dz[-1]=G[-1]-G[-2]
    nn=np.cross(dt,dz); nn/=np.linalg.norm(nn,axis=2,keepdims=True)
    for a in range(len(zs)-1): geo.strip(m,G[a],G[a+1],nn[a],nn[a+1])
m=geo.Mesh()
for z0,z1 in ((.034,.104),(-.104,-.034)): reeds(m,z0,z1)
add('reeds.edge',m)
m=geo.Mesh(); geo.revolve(m,[(.9875,-.040),(.9875,.040)],0,1080); add('band.satin',m); add('caps.blue',coin.caps())
# --- raised lettering on the edge, one word between every two caps
from collections import defaultdict
import parts,movement
from paths import font
from shapely import affinity
D=defaultdict(geo.Mesh); W=['PUT','YOUR','CASH','TO','WORK','SPIKO']; RB=.9875
for i in range(24):
    G,L=movement.text_poly(font(),W[i%6],.0400,.0085); a0=(i+.5)*2*np.pi/24
    for p,x,w in G:
        S=defaultdict(geo.Mesh); parts.plate(affinity.translate(parts.smooth_poly(p,.0006),-L/2,-.0200),-.002,.0062,.0016,S['t'],S['c'],S['s'],step=.0022,area=None)
        for k,mm in S.items():
            v,f,n=mm.get(); r=RB+v[:,2]; t=a0+v[:,0]/RB; q=np.stack([r*np.cos(t),r*np.sin(t),v[:,1]],1); tn=(a0+v[f][:,:,0]/RB); c,s=np.cos(tn),np.sin(tn); n=np.stack([n[:,:,2]*c-n[:,:,0]*s,n[:,:,2]*s+n[:,:,0]*c,n[:,:,1]],2); D['x'].add(q,f,n)
add('letters.blue',D['x'])
# --- face
a=geo.Mesh(); geo.disc_grid(.0005,.9,coin.zfield,60,720,a); add('field.sun',a)
m=geo.Mesh()
for Q,J in logo.porcupine(step=.03): geo.chisel(m,Q,J,coin.ZF-.004,.018,.62,step=.0020,bev=.0034,soft=.16)
add('porc.blue',m)
m=geo.Mesh()
for i in range(12):
    a=np.pi/2-i*np.pi/6; Q,C=geo.star(.745*math.cos(a),.745*math.sin(a),.122); geo.chisel(m,Q,C,coin.ZF-.004,.014,.62,step=.004,bev=.0032,soft=.16)
add('stars.blue',m)
np.savez_compressed(sys.argv[1],**{f'{k}|{q}':P[k][i] for k in P for i,q in enumerate('vfn')}); print(os.path.getsize(sys.argv[1])//1024,'KB')
