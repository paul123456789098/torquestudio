"""vector shapes for reliefs: brand loop + nine benefit pictograms, all inside a unit circle"""
import sys;sys.path.insert(0,'.')
from lib import *
from shapely.geometry import LineString,Point,box
from shapely import affinity as af
def pol(c,r,a): a=math.radians(a);return (c[0]+r*math.cos(a),c[1]+r*math.sin(a))
def arcp(c,r,a0,a1,n=90): return [pol(c,r,a0+(a1-a0)*i/n) for i in range(n+1)]
def stroke(pts,w,cap='flat'): return LineString(pts).buffer(w/2,cap_style=cap,join_style='round',quad_segs=32)
def loop():
    CL=(-.2657,.0029);CR=(.2657,.0029);r=.1943;w=.0886
    T=pol(CL,r,43);a=(T[0]+.083*math.sin(math.radians(43)),T[1]-.083*math.cos(math.radians(43)))
    p1=[a]+arcp(CL,r,43,317,200)+arcp(CR,r,137,46,90)
    B=pol(CR,r,223);b=(B[0]-.057*math.sin(math.radians(43)),B[1]+.057*math.cos(math.radians(43)))
    p2=[b]+arcp(CR,r,223,346,110)
    ar=Polygon([(CR[0]+x,CR[1]+y) for x,y in [(.2286,.0143),(.0571,.09),(.0957,.1157),(.12,.15),(.1714,.1714),(.21,.197)]])
    return soften(unary_union([stroke(p1,w),ar]),.004,.004).union(soften(stroke(p2,w),.004))
def rr(cx,cy,w,h,r): return af.translate(rrect(w,h,r),cx,cy)
def ring(sh,t): return sh.difference(sh.buffer(-t))
def text(s,h,font=None):
    from fontTools.ttLib import TTFont
    f=font or TTFont('../assets/fonts/Lato-900.ttf');x=0;out=[]
    for ch in s:
        L,w=glyph(f,ch);k=h/1451
        if L: out.append(af.translate(loops_to_shape([[(px*k,py*k) for px,py in l] for l in L]),x,0))
        x+=w*k
    u=unary_union(out);b=u.bounds;return af.translate(u,-(b[0]+b[2])/2,-(b[1]+b[3])/2)
def star(cx,cy,R,r,n=4,a0=90): return Polygon([pol((cx,cy),R if i%2==0 else r,a0+i*180/n) for i in range(2*n)])
def bomb(cx=0,cy=0,s=1):
    b=Point(0,-.08).buffer(.36,quad_segs=64);n=af.rotate(rr(0,.0,.2,.12,.02),-24,origin=(0,0));n=af.translate(n,.165,.275)
    f=stroke([(.19,.33)]+[(.19+.05*math.sin(t*2.4)+.16*t,.33+.17*math.sin(t*1.9)) for t in np.linspace(.05,1,24)],.05,'round')
    st=unary_union([stroke([pol((.42,.47),.07,a),pol((.42,.47),.135,a)],.035,'round') for a in range(0,360,60)])
    return af.translate(af.scale(unary_union([b,n,f,st]),s,s,origin=(0,0)),cx,cy)
def icons():
    d={}
    # 1 weekly releases: calendar page with a burst
    body=rr(0,-.04,.92,.86,.1);head=rr(0,.27,.92,.24,.1).union(box(-.46,.15,.46,.27))
    cal=ring(body,.075).union(head).difference(box(-.46,.115,.46,.15))
    pins=unary_union([rr(x,.40,.1,.24,.045) for x in(-.22,.22)])
    d['weekly']=cal.difference(pins.buffer(.035)).union(pins).union(star(0,-.17,.21,.085,8))
    # 2 mobile first
    ph=rr(0,0,.6,1.06,.12)
    d['mobile']=ring(ph,.07).union(rr(0,.38,.18,.05,.025)).union(Polygon([(-.11,-.2),(-.11,.14),(.18,-.03)]).buffer(.02))
    # 3 licensed and certified: shield + tick
    sh=[(0,.54)]+[(.2,.46),(.44,.4)]+[(.44*math.cos(t*1.45)**.62,.02-.56*math.sin(t*1.57)**1.15+.0) for t in np.linspace(.02,.985,30)]+[(0,-.56)]
    S=Polygon(sh+[(-x,y) for x,y in sh[::-1]]).buffer(0);S=soften(S,.03,.03)
    d['licensed']=ring(S,.075).union(stroke([(-.19,-.01),(-.05,-.16),(.22,.17)],.1,'round'))
    # 4 languages and currencies: globe
    G=Point(0,0).buffer(.5,quad_segs=96);g=ring(G,.07)
    for y in(-.24,0,.24): g=g.union(box(-.5,y-.0275,.5,y+.0275).intersection(G))
    for k in(.24,): 
        e=af.scale(Point(0,0).buffer(.5,quad_segs=96),k/.5,1);g=g.union(ring(e,.052))
    d['global']=g.union(box(-.0275,-.5,.0275,.5)).intersection(G)
    # 5 in-house RGS: server
    u=[]
    for y in(.33,0,-.33):
        b=rr(0,y,1.0,.26,.07);b=b.difference(Point(-.35,y).buffer(.055)).difference(Point(-.2,y).buffer(.055)).difference(rr(.2,y,.42,.06,.03));u.append(b)
    d['rgs']=unary_union(u)
    # 6 promotional tools: their own bomb
    d['promo']=bomb(0,-.06,1.12)
    # 7 wallet API: wallet + bolt
    w=rr(-.02,-.06,.98,.7,.1);fl=rr(.33,-.06,.4,.26,.09)
    w=ring(w,.075).union(box(-.44,.17,.4,.235));w=w.difference(fl.buffer(.04)).union(fl.difference(Point(.26,-.06).buffer(.055)))
    top=stroke([(-.36,.33),(.18,.47),(.24,.33)],.07,'round')
    d['wallet']=w.union(top).union(Polygon([(-.13,.09),(-.27,-.1),(-.18,-.1),(-.24,-.29),(-.04,-.04),(-.13,-.04),(-.05,.09)]).buffer(.006))
    # 8 branded and custom: palette
    P=af.scale(Point(0,0).buffer(.5,quad_segs=96),1.08,.94);P=P.difference(af.translate(af.scale(Point(0,0).buffer(.17,quad_segs=48),1.15,1),.3,-.2)).difference(Polygon([(.3,-.36),(.62,-.6),(.75,-.1),(.47,-.13)]))
    for x,y,r in((-.3,-.05,.085),(-.2,.21,.085),(.06,.29,.085),(.3,.14,.075)): P=P.difference(Point(x,y).buffer(r,quad_segs=32))
    d['custom']=soften(P,.02,.02)
    # 9 support
    d['support']=text('24/7',.5)
    for k in d: d[k]=soften(d[k].buffer(0),.012,.008)
    return d
if __name__=='__main__':
    from PIL import Image,ImageDraw
    im=Image.new('L',(1500,900),0);dr=ImageDraw.Draw(im)
    def draw(sh,ox,oy,k):
        for p in polys(sh):
            q=Image.new('L',im.size,0);e=ImageDraw.Draw(q);e.polygon([(ox+x*k,oy-y*k) for x,y in p.exterior.coords],fill=255)
            for h in p.interiors: e.polygon([(ox+x*k,oy-y*k) for x,y in h.coords],fill=0)
            im.paste(255,(0,0),q)
    I=icons();
    for i,(k,s) in enumerate(I.items()): draw(s,170+(i%5)*290,170+(i//5)*290,220);print(k,[round(v,3) for v in s.bounds],len(polys(s)))
    draw(loop(),400,740,600);im.save('icons.png')
