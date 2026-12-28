# vector kit for the printed glass: everything is geometry, text is outlined, units are cm
import math,json,re
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
BLUE='#0a42ab'; DEEP='#05164a'; NAVY='#0a2a78'; SKY='#7de6fe'; YEL='#feb900'; ORG='#ff7a00'; RED='#f0382e'; PINK='#ff8fb8'; VIO='#c98bff'; GRN='#00c99f'; CRM='#fff3d6'; WHT='#ffffff'; BLK='#020306'; MIN='#8ff0d6'; LEAF='#0f9d58'
_f={}
def font(w):
    if w not in _f: t=TTFont(f'fonts/albert-{w}.ttf'); _f[w]=(t,t.getGlyphSet(),t.getBestCmap(),t['hmtx'])
    return _f[w]
def capH(w=900): t,g,c,h=font(w); bp=BoundsPen(g); g[c[ord('H')]].draw(bp); return bp.bounds[3]
def n(v): return ('%.3f'%v).rstrip('0').rstrip('.') if '.' in '%.3f'%v else '%.3f'%v
def text(s,x,y,cap,fill,w=900,al='c',track=0,sx=1.0,rot=0,extra=''):
    """x,y = anchor on the baseline; cap height in cm"""
    t,g,c,h=font(w); k=cap/capH(w); adv=[h[c[ord(ch)]][0]*k*sx+track*cap for ch in s]; W=sum(adv)-track*cap
    x0={'c':x-W/2,'l':x,'r':x-W}[al]; d=[]
    for ch,a in zip(s,adv):
        sp=SVGPathPen(g,ntos=n); tp=TransformPen(sp,(k*sx,0,0,-k,x0,y)); g[c[ord(ch)]].draw(tp); d.append(sp.getCommands()); x0+=a
    tr=f' transform="rotate({n(rot)} {n(x)} {n(y)})"' if rot else ''
    return f'<path d="{"".join(d)}" fill="{fill}"{tr} {extra}/>'
def textw(s,cap,w=900,track=0,sx=1.0):
    t,g,c,h=font(w); k=cap/capH(w); return sum(h[c[ord(ch)]][0]*k*sx+track*cap for ch in s)-track*cap
def arc_text(s,cx,cy,r,a0,cap,fill,w=900,track=.06):
    """text on a circle, a0 = centre angle in degrees (0 = up), baseline radius r"""
    t,g,c,h=font(w); k=cap/capH(w); adv=[h[c[ord(ch)]][0]*k+track*cap for ch in s]; W=sum(adv); ang=-W/2; o=[]
    for ch,a in zip(s,adv):
        th=a0+math.degrees((ang+a/2)/(r+cap*.35)); 
        sp=SVGPathPen(g,ntos=n); tp=TransformPen(sp,(k,0,0,-k,-h[c[ord(ch)]][0]*k/2,0)); g[c[ord(ch)]].draw(tp)
        x=cx+math.sin(math.radians(th))*r; y=cy-math.cos(math.radians(th))*r
        o.append(f'<path d="{sp.getCommands()}" fill="{fill}" transform="translate({n(x)} {n(y)}) rotate({n(th)})"/>'); ang+=a
    return ''.join(o)
def rect(x,y,w,h,r,fill,extra=''): return f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" rx="{n(r)}" fill="{fill}" {extra}/>'
def circ(x,y,r,fill,extra=''): return f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" fill="{fill}" {extra}/>'
def path(d,fill,extra=''): return f'<path d="{d}" fill="{fill}" {extra}/>'
def poly(pts,fill,extra=''): return path('M'+'L'.join(f'{n(x)} {n(y)}' for x,y in pts)+'Z',fill,extra)
def pt(cx,cy,r,a): return (cx+math.sin(math.radians(a))*r,cy-math.cos(math.radians(a))*r)
def ring(cx,cy,r0,r1,a0,a1,fill,extra=''):
    p=[pt(cx,cy,r1,a0),pt(cx,cy,r1,a1),pt(cx,cy,r0,a1),pt(cx,cy,r0,a0)]; L=1 if abs(a1-a0)>180 else 0
    return path(f'M{n(p[0][0])} {n(p[0][1])}A{n(r1)} {n(r1)} 0 {L} 1 {n(p[1][0])} {n(p[1][1])}L{n(p[2][0])} {n(p[2][1])}A{n(r0)} {n(r0)} 0 {L} 0 {n(p[3][0])} {n(p[3][1])}Z',fill,extra)
def star(cx,cy,R,r,k,fill,rot=0,extra=''): return poly([pt(cx,cy,R if i%2==0 else r,rot+i*180/k) for i in range(2*k)],fill,extra)
def group(s,tr): return f'<g transform="{tr}">{s}</g>'
class Glass:
    """art + lamp cells. cell(shape_fn, ...) paints the art and registers a lamp behind it"""
    def __init__(s,w,h): s.w,s.h=w,h; s.art=[]; s.ids=[]; s.lamps=[]; s.defs=[]
    def add(s,*x): s.art.extend(x)
    def cell(s,shape,cx,cy,hw,hh,tag=''):
        """shape: callable(fill)->svg for the light box outline"""
        i=len(s.lamps)+1; s.lamps.append([round(cx,2),round(cy,2),round(hw,2),round(hh,2),tag]); s.ids.append(shape('#%02x%02x%02x'%(i,0,0))); return i
    def svg(s,px,ids=False):
        body=''.join(s.ids) if ids else ''.join(s.art); bg='' if not ids else rect(0,0,s.w,s.h,0,'#000')
        return f'<svg xmlns="http://www.w3.org/2000/svg" width="{px}" height="{round(px*s.h/s.w)}" viewBox="0 0 {n(s.w)} {n(s.h)}"'+(' shape-rendering="crispEdges"' if ids else '')+f'><defs>{"".join(s.defs)}</defs>{bg}{body}</svg>'
def logo(x,y,w,fill=WHT,dots=True,dotfill=None):
    src=open('logo_src.svg').read(); d=re.search(r'fill-rule="evenodd" d="([^"]+)"',src).group(1); k=w/346
    cs=re.findall(r'<circle cx="([\d.]+)" cy="([\d.]+)" r="([\d.]+)" fill="(#[0-9a-f]+)"',src)
    o=f'<g transform="translate({n(x)} {n(y)}) scale({k:.5f}) translate(0 -10)">'+(''.join(f'<circle cx="{a}" cy="{b}" r="{c}" fill="{dotfill or f}"/>' for a,b,c,f in cs) if dots else '')+f'<path fill="{fill}" fill-rule="evenodd" d="{d}"/></g>'
    return o,[(x+float(a)*k,y+(float(b)-10)*k,float(c)*k,f) for a,b,c,f in cs]
def png(svg,out):
    import resvg_py; open(out,'wb').write(bytes(resvg_py.svg_to_bytes(svg_string=svg)))
