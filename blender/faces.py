"""The four official faces. EUR lives in coin.py (stars); here the enamelled ones, cut as real cloisons."""
import numpy as np, math, geo, coin, logo
from parts import *
from collections import defaultdict
RI,RO=.636,.8935; GAP=.0052      # enamel ring, half wall between cells
def annulus(a,b): return circle((0,0),b,360).difference(circle((0,0),a,360))
def usd():
    w=.1500; reds=[];sil=[]
    for k in range(-6,7):
        s=box(-2,k*w-w/2,2,k*w+w/2); (reds if k%2==0 else sil).append(s)
    ring=annulus(RI,RO); return {'red':unary_union(reds).intersection(ring),'silver':unary_union(sil).intersection(ring)}
def gbp():
    u=.0657; H=15*u; L=30*u; ring=annulus(RI,RO)
    cross=lambda h: unary_union([box(-h*u,-9,h*u,9),box(-9,-h*u,9,h*u)])
    d=np.array([L,H])/math.hypot(L,H); n=np.array([-d[1],d[0]])
    def band(s,lo,hi):  # diagonal strip, s mirrors
        D=np.array([d[0],d[1]*s]); N=np.array([-D[1],D[0]]); a=N*lo*u; b=N*hi*u; return Polygon([-D*5+a,D*5+a,D*5+b,-D*5+b])
    white=unary_union([cross(5),band(1,-3,3),band(-1,-3,3)])
    right,left=box(0,-9,9,9),box(-9,-9,0,9); r=[cross(3)]
    diag=[band(1,-2,0).intersection(right),band(1,0,2).intersection(left),band(-1,0,2).intersection(left) if False else band(-1,-2,0).intersection(left),band(-1,0,2).intersection(right)]
    r+= [x.difference(cross(5)) for x in diag]; red=unary_union(r); return {'red':red.intersection(ring),'silver':white.difference(red).intersection(ring),'navy':ring.difference(white)}
def chf():
    disc=circle((0,0),RO,360); q=[]
    for sx in (1,-1):
        for sy in (1,-1): q.append(Polygon([(sx*.336,sy*.421),(sx*.292,sy*1.2),(sx*1.4,sy*1.2),(sx*1.4,sy*.190),(sx*.336,sy*.421)]))
    red=unary_union(q).intersection(disc); return {'red':red,'silver':disc.difference(red)}
def build(which):
    M=defaultdict(geo.Mesh); z=coin.ZF
    cells={'usd':usd,'gbp':gbp,'chf':chf}[which]()
    for name,p in cells.items():
        p=smooth_poly(p.buffer(-GAP,16),.004)
        if name=='silver': 
            if which!='chf': plate(p,z-.004,z+.0035,.0022,M['flag'],M['pol'],M['pol'],step=.012,area=3e-4)
            continue
        plate(p,z-.004,z+.0032,.0026,M['en_'+name],M['en_'+name],M['en_'+name],step=.010,area=2.2e-4)
    if which!='chf': # blue ring round the silver medallion
        q=geo.Mesh(); geo.revolve(q,[(.6345,z-.004),(.6345,z+.0085),(.6125,z+.0085),(.6125,z-.004)],[0,.003,.003,0],720); M['blue']=q
    return M,cells
def face_shapes(which):
    dx=-.092 if which=='chf' else 0.; S=[P+np.array([dx,0]) for P,J in logo.porcupine()]; return S
