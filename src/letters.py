# text -> stencil polygons (every counter is tied to the plate by a bridge)
import math, io
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
import uharfbuzz as hb
from shapely.geometry import Polygon, MultiPolygon, box
from shapely.ops import unary_union
from shapely.affinity import translate, scale
ROOT='/home/claude/work/fonts/node_modules/'
FONTS={'sge':ROOT+'@fontsource/special-gothic-expanded-one/files/special-gothic-expanded-one-latin-400-normal.woff2',
       'sgc':ROOT+'@fontsource/special-gothic-condensed-one/files/special-gothic-condensed-one-latin-400-normal.woff2'}
_c={}
def font(k):
    if k not in _c:
        f=TTFont(FONTS[k]); f.flavor=None; b=io.BytesIO(); f.save(b); face=hb.Face(b.getvalue()); _c[k]=(f,f.getGlyphSet(),hb.Font(face),f['head'].unitsPerEm,f['OS/2'].sCapHeight)
    return _c[k]
def _flat(glyphset,name,n=10):
    pen=DecomposingRecordingPen(glyphset); glyphset[name].draw(pen); cs=[]; cur=[]
    for op,a in pen.value:
        if op=='moveTo': cur=[a[0]]
        elif op=='lineTo': cur.append(a[0])
        elif op=='curveTo':
            p0=cur[-1]; p1,p2,p3=a
            for i in range(1,n+1):
                t=i/n; u=1-t; cur.append((u**3*p0[0]+3*u*u*t*p1[0]+3*u*t*t*p2[0]+t**3*p3[0],u**3*p0[1]+3*u*u*t*p1[1]+3*u*t*t*p2[1]+t**3*p3[1]))
        elif op=='qCurveTo':
            pts=list(a); p0=cur[-1]
            for j in range(len(pts)-1):
                c=pts[j]; e=pts[j+1] if j==len(pts)-2 else ((pts[j][0]+pts[j+1][0])/2,(pts[j][1]+pts[j+1][1])/2)
                for i in range(1,n+1):
                    t=i/n; u=1-t; cur.append((u*u*p0[0]+2*u*t*c[0]+t*t*e[0],u*u*p0[1]+2*u*t*c[1]+t*t*e[1]))
                p0=e
        elif op in('closePath','endPath'):
            if len(cur)>2: cs.append(cur)
            cur=[]
    return cs
def _area(c): return sum(c[i][0]*c[(i+1)%len(c)][1]-c[(i+1)%len(c)][0]*c[i][1] for i in range(len(c)))/2
def glyph(k,name,bridge):
    f,gs,_,upm,cap=font(k); cs=_flat(gs,name)
    if not cs: return None
    polys=[Polygon(c).buffer(0) for c in cs]; signs=[_area(c) for c in cs]; big=max(range(len(cs)),key=lambda i:abs(signs[i])); s0=1 if signs[big]>0 else -1
    solid=unary_union([p for p,s in zip(polys,signs) if s*s0>0]); holes=unary_union([p for p,s in zip(polys,signs) if s*s0<0]) if any(s*s0<0 for s in signs) else None
    g=solid.difference(holes) if holes is not None else solid
    if bridge and holes is not None:
        hs=list(holes.geoms) if isinstance(holes,MultiPolygon) else [holes]; w=bridge*cap; x0,y0,x1,y1=g.bounds
        xs=[h.centroid.x for h in hs]; mx=sum(xs)/len(xs)
        for h in hs:
            cx=mx if len(hs)>1 and max(xs)-min(xs)<.12*cap else h.centroid.x
            r=box(cx-w/2,y0-5,cx+w/2,y1+5).intersection(g); rs=list(r.geoms) if isinstance(r,MultiPolygon) else [r]
            for c in rs:
                if c.distance(h)<.5: g=g.difference(c.buffer(.2))
    return g
def line(text,k='sge',cap=1.0,bridge=.075,track=0.0):
    """returns shapely geometry with baseline at y=0, x from 0, cap height = cap; and the width"""
    f,gs,hf,upm,ch=font(k); b=hb.Buffer(); b.add_str(text); b.guess_segment_properties(); hb.shape(hf,b,{'kern':True,'liga':False})
    x=0; out=[]; order=f.getGlyphOrder(); s=cap/ch
    for i,p in zip(b.glyph_infos,b.glyph_positions):
        g=glyph(k,order[i.codepoint],bridge)
        if g is not None: out.append(translate(g,x+p.x_offset,p.y_offset))
        x+=p.x_advance+track*ch
    g=unary_union(out); g=scale(g,s,s,origin=(0,0)); x0=g.bounds[0]; return translate(g,-x0,0),g.bounds[2]-x0
def polys(g): return list(g.geoms) if hasattr(g,'geoms') else [g]
