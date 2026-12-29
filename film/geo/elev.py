# six elevations, drawn as what stops the light. every sheet is 1.32 wide and 1.0 high, ground at 0
import sys; sys.path[:0]=['/home/claude/og/film/geo']
from kit import *; import cv2
B=box
def U(L): return unary_union([a if a.is_valid else a.buffer(0) for a in L])
def arch(x,y,w,h): return U([B(x-w/2,y,x+w/2,y+h-w/2),Point(x,y+h-w/2).buffer(w/2,24)])
from shapely.geometry import Point
def tree(x,y,h,r,seed,trunk=.012,flat=1.):
    q=np.random.default_rng(seed); g=[Polygon([(x-trunk,y),(x+trunk,y),(x+trunk*.45,y+h*.8),(x-trunk*.45,y+h*.8)])]
    for i in range(26): a=q.uniform(0,2*math.pi); d=r*math.sqrt(q.random())*.8; g.append(scale(Point(x+d*math.cos(a),y+h-r*flat*.55+d*math.sin(a)*flat).buffer(r*q.uniform(.22,.42),8),1,.8))
    for i in range(5): a=q.uniform(-.9,.9); g.append(LineString([(x,y+h*(.45+.08*i)),(x+math.sin(a)*r*.8,y+h*(.62+.07*i))]).buffer(.004))
    return U(g)
def cypress(x,y,h,w): return Polygon([(x+w*s*math.sin(math.pi*min(1,t*1.04))**.55*(1-.25*t),y+h*t) for s,ts in((-1,np.linspace(0,1,24)),(1,np.linspace(1,0,24))) for t in ts]).buffer(.002)
def man(x,y,h,s=1): q=U([Point(0,.91).buffer(.075,10),Polygon([(-.12,.80),(.12,.80),(.10,.42),(.13,0),(.07,0),(.0,.40),(-.05,0),(-.11,0),(-.10,.42)])]); return translate(scale(q,h*s,h,origin=(0,0)),x,y).buffer(.0012)
G=.045
def pujades():
    g=B(-.27,0,.27,.94); w=[]
    for r in range(7):
        for c in range(4): x=-.195+c*.13; y=.155+r*.112; w.append(B(x-.040,y,x+.040,y+.078))
    g=g.difference(U(w)).difference(U([arch(-.13,.0,.10,.13),B(-.02,0,.23,.115)])); g=U([g]+[B(-.27-.022,.143+r*.112,.27+.022,.153+r*.112) for r in range(7)]+[B(.03,0,.05,.12),B(.13,0,.145,.12)]); g=U([g,B(-.62,0,-.292,.62).difference(U([B(-.58+i*.10,.10+j*.14,-.53+i*.10,.19+j*.14) for i in range(3) for j in range(4)])),B(.292,0,.62,.50).difference(U([B(.33+i*.10,.08+j*.15,.385+i*.10,.18+j*.15) for i in range(3) for j in range(3)])),B(-.10,.94,.02,.985),man(.09,0,.075)]); return g
def marti():
    g=B(-.62,.16,.62,.80); w=[]
    for r in range(5):
        for c in range(12): x=-.565+c*.1027; w.append(B(x-.036,.185+r*.122,x+.036,.185+r*.122+.085))
    g=g.difference(U(w)); g=U([g]+[Polygon([(x-.016,0),(x+.016,0),(x+.024,.17),(x-.024,.17)]) for x in np.linspace(-.56,.56,8)]+[B(-.62,.80,.62,.822)]+[B(x-.045,.82,x+.045,.90) for x in (-.4,.05)]+[B(.30,.82,.306,1.0),B(.27,.955,.336,.961),B(.28,.975,.326,.980),man(-.28,0,.085),man(-.24,0,.08,-1),man(.36,0,.085)]); return U([g,B(-.62,.0,-.60,.17),B(-.63,.78,-.62,.99).buffer(.004)])
def tramuntana():
    g=[]; n=3; w=.40
    for i in range(n):
        x=(i-1)*w; g.append(U([B(x-w/2,0,x+w/2,.46),Point(x,.46).buffer(w/2,40).intersection(B(-9,.45,9,9))]).difference(U([arch(x,.035,w-.07,.565)]))); g.append(B(x-w/2,.285,x+w/2,.305)); g+= [B(x-.004,.03,x+.004,.60),B(x-.17,.455,x+.17,.463),man(x+.09,.305,.10),B(x-w/2,0,x+w/2,.036)]
    g.append(cypress(-.56,.0,1.,.055)); g.append(cypress(.585,.0,.92,.05)); g.append(tree(.42,.60,.36,.10,3)); return U(g)
def olot():
    g=B(-.60,0,.60,.70); w=[]
    for r in range(3):
        for c in range(9): x=-.52+c*.13; w.append((B(x-.042,.27+r*.14,x+.042,.27+r*.14+.10)) if r else arch(x,.0,.104,.235))
    w=[a for a in w if not (a.centroid.x>-.16 and a.centroid.x<.16)]; g=g.difference(U(w)).difference(B(-.185,.0,.185,.70)); return U([g,B(-.62,.70,-.185,.725),B(.185,.70,.62,.725),tree(0,0,.97,.20,8,.016,1.15),B(-.2,.245,.2,.252),B(-.2,.385,.2,.392),B(-.2,.0,.2,.008),man(-.11,0,.085),B(.42,.72,.50,.80)])
def mataro():
    g=[B(-.13,0,.13,.93)]; w=[]
    for r in range(15):
        y=.075+r*.0565; w+=[B(-.105,y,-.02,y+.034),B(.02,y,.105,y+.034)]; s=1 if r%2 else -1; g.append(B(min(.11*s,.215*s),y-.010,max(.11*s,.215*s),y+.002)); g.append(B(.208*s-.003,y-.01,.208*s+.003,y+.022))
    g=U(g).difference(U(w)).difference(B(-.10,0,.10,.055)); return U([g,B(-.02,0,.02,.06),B(-.05,.93,.05,.965),B(.02,.96,.026,1.0),B(-.62,0,-.24,.20).difference(U([B(-.59+i*.085,.05,-.53+i*.085,.15) for i in range(4)])),tree(.36,0,.34,.09,5),tree(.50,0,.42,.10,6),man(.27,0,.05)])
def sitges():
    g=[U([B(-.50,0,-.02,.50),Polygon([(-.55,.50),(.03,.50),(-.09,.66),(-.43,.66)])]).difference(U([B(-.45+i*.135,.07+j*.225,-.385+i*.135,.215+j*.225) for i in range(3) for j in range(2)])),B(-.10,.62,-.06,.75),B(-.02,.0,.62,.03),B(-.02,.20,.64,.232),B(.02,0,.035,.21),B(.22,0,.232,.21),B(.42,0,.432,.21),B(.60,0,.615,.21),man(.31,.03,.115),man(.52,.03,.075)]
    # a pine that leans over the terrace
    g+= [Polygon([(.30,.23),(.34,.23),(.315,.60),(.28,.86),(.262,.86),(.292,.60)]),tree(.27,.52,.46,.23,12,.006,.42),scale(tree(.12,.60,.25,.12,14,.004,.45),1,1).intersection(B(-9,.64,9,9)),LineString([(.285,.62),(.14,.76)]).buffer(.006)]; return U(g)
E6=[pujades,marti,tramuntana,olot,mataro,sitges]; NAMES=['Casa Pujades','Bloc Sant Marti','Cases Tramuntana','Pati Olot','Torre Mataro','Can Sitges']
def sheet(f,px=700,W=1.32,H=1.04):
    g=U([f(),B(-.66,-.04,.66,.012)]); w=int(W*px); h=int((H)*px); m=np.zeros((h*2,w*2),np.uint8)
    for p in polys(g):
        c=lambda r: ((np.array(r.coords)*[1,1]+[W/2,.04])*px*2).round().astype(np.int32); cv2.fillPoly(m,[c(p.exterior)]+[c(i) for i in p.interiors],255)
    return cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA)   # row 0 = 4 cm under the ground
if __name__=='__main__':
    a=[255-sheet(f)[::-1] for f in E6]; cv2.imwrite('/home/claude/og/film/out/elev.png',cv2.resize(np.vstack([np.hstack(a[:3]),np.hstack(a[3:])]),None,fx=.55,fy=.55,interpolation=cv2.INTER_AREA))
