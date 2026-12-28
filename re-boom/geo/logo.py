import sys;sys.path.insert(0,'.')
from lib import *
import re
from svgelements import Path
def shape():
    d=re.search(r' d="([^"]+)"',open('../logo.svg').read()).group(1)
    loops=[]
    for sp in Path(d).as_subpaths():
        sp=Path(sp);pts=[]
        for seg in sp:
            n=type(seg).__name__
            if n=='Move': continue
            k=14 if n in('CubicBezier','QuadraticBezier','Arc') else 1
            if not pts: pts.append(seg.start)
            pts+= [seg.point(i/k) for i in range(1,k+1)]
        loops.append([(p.x,-p.y) for p in pts])
    return loops
def full():
    """logo centred on 0, width 1"""
    sh=loops_to_shape(shape()).simplify(.01);x0,y0,x1,y1=sh.bounds
    from shapely import affinity as af
    w=x1-x0;return af.scale(af.translate(sh,-(x0+x1)/2,-(y0+y1)/2),1/w,1/w,origin=(0,0))
def loop():
    """the infinity loop with the arrow, centred, width 1"""
    from shapely import affinity as af
    sh=loops_to_shape(shape()).simplify(.01)
    keep=[p for p in polys(sh) if 25<p.centroid.x<89 and p.centroid.y>-31.5 and p.bounds[2]<92]
    u=unary_union(keep);x0,y0,x1,y1=u.bounds;w=x1-x0
    return af.scale(af.translate(u,-(x0+x1)/2,-(y0+y1)/2),1/w,1/w,origin=(0,0))
if __name__=='__main__':
    import matplotlib
