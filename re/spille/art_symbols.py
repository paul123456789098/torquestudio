# reel symbols, flat poster shapes; each fits a 7.4 x 3.9 cm cell centred at 0,0
from artlib import *
def leaf(x,y,l,w,a,fill=LEAF): return group(path(f'M0 0C{n(w)} {n(-l*.3)} {n(w)} {n(-l*.75)} 0 {n(-l)}C{n(-w)} {n(-l*.75)} {n(-w)} {n(-l*.3)} 0 0Z',fill),f'translate({n(x)} {n(y)}) rotate({n(a)})')
def cherry():
    s=path('M-1.05 .55C-.8 -.7 .1 -1.45 1.15 -1.75M1.05 .75C1.25 -.3 1.3 -1 1.15 -1.75','none','stroke="#0b6b3a" stroke-width=".2" stroke-linecap="round"')
    s+=leaf(1.1,-1.68,1.9,.62,72)
    for x,y in ((-1.1,.85),(1.05,1.0)): s+=circ(x,y,.98,RED)+path(f'M{n(x-.55)} {n(y-.05)}A.58 .58 0 0 1 {n(x+.0)} {n(y-.6)}','none','stroke="#fff" stroke-width=".17" stroke-linecap="round"')
    return s
def lemon(): 
    s=path('M-2.05 .0C-1.55 -.25 -1.35 -1.35 .0 -1.4C1.35 -1.35 1.55 -.25 2.05 .0C1.55 .25 1.35 1.35 0 1.4C-1.35 1.35 -1.55 .25 -2.05 0Z',YEL)
    return group(s+path('M-.95 -.55C-.6 -.85 -.25 -.95 .1 -.97','none','stroke="#fff" stroke-width=".17" stroke-linecap="round"'),'rotate(-18)')+leaf(1.35,-.95,1.15,.38,38)
def orange(): 
    s=circ(0,0,1.62,ORG)+circ(0,0,1.36,'#ffd9a0')
    for i in range(9): s+=path('M0 -.12L-.34 -1.0A1.12 1.12 0 0 1 .34 -1.0Z',ORG,f'transform="rotate({i*40})"')
    return s
def plum():
    s=path('M0 -1.45C1.35 -1.75 2.1 -.5 1.75 .55C1.45 1.4 .6 1.7 0 1.62C-.6 1.7 -1.45 1.4 -1.75 .55C-2.1 -.5 -1.35 -1.75 0 -1.45Z','#5b2bd1')
    return s+path('M.02 -1.4C-.35 -.4 -.35 .7 .02 1.55','none','stroke="#3a1596" stroke-width=".14"')+path('M-1.2 -.25A1.1 1.1 0 0 1 -.55 -.95','none','stroke="#fff" stroke-width=".17" stroke-linecap="round"')+leaf(.05,-1.4,1.0,.34,48)
def melon():
    s=path('M-2.15 -.75A2.15 2.15 0 0 0 2.15 -.75Z',LEAF)+path('M-1.86 -.75A1.86 1.86 0 0 0 1.86 -.75Z','#d6ffd9')+path('M-1.62 -.75A1.62 1.62 0 0 0 1.62 -.75Z',RED)
    for x,y in ((-.9,-.25),(-.3,-.15),(.3,-.15),(.9,-.25),(-.55,.3),(.0,.38),(.55,.3)): s+=f'<ellipse cx="{x}" cy="{y}" rx=".09" ry=".17" fill="{BLK}"/>'
    return s
def bell():
    s=path('M0 -1.6C1.05 -1.6 1.2 -.6 1.3 .1C1.38 .6 1.65 .75 1.72 1.0L-1.72 1.0C-1.65 .75 -1.38 .6 -1.3 .1C-1.2 -.6 -1.05 -1.6 0 -1.6Z',YEL)+rect(-1.85,.86,3.7,.36,.18,ORG)+circ(0,1.4,.34,ORG)+circ(0,-1.62,.2,ORG)
    return s+path('M-.72 .1C-.72 -.5 -.62 -.85 -.35 -1.1','none','stroke="#fff" stroke-width=".17" stroke-linecap="round"')
def bar(col=BLUE):
    return rect(-2.55,-1.12,5.1,2.24,.42,BLK)+rect(-2.36,-.93,4.72,1.86,.3,col)+text('BAR',0,.53,1.06,WHT,track=.05)
def seven(): return path('M-1.35 -1.6L1.4 -1.6L1.4 -.95C.55 .1 .2 .85 .12 1.65L-.98 1.65C-.88 .7 -.45 -.1 .28 -.78L-.78 -.78L-.78 -.35L-1.35 -.35Z',RED)
def starsym(): return star(0,.12,1.75,.80,5,SKY)+star(0,.12,1.12,.5,5,BLUE)
SYM=dict(cherry=cherry,lemon=lemon,orange=orange,plum=plum,melon=melon,bell=bell,bar=bar,seven=seven,star=starsym)
STR=[['cherry','lemon','seven','plum','orange','bar','lemon','melon','star','plum','cherry','bell','orange','lemon','seven','melon'],
     ['lemon','seven','orange','cherry','plum','melon','bar','orange','cherry','star','lemon','plum','bell','cherry','orange','bar'],
     ['orange','plum','cherry','seven','lemon','bell','plum','star','orange','melon','lemon','bar','cherry','seven','plum','orange']]
def strips(px=1536):
    """three reel strips side by side: 3 x 9.2 cm wide, 16 x 4.3 cm long"""
    W,P=9.2,4.3; s=rect(0,0,3*W,16*P,0,'#fbf6ea')
    for r in range(3):
        for i,k in enumerate(STR[r]): s+=group(SYM[k](),f'translate({n(r*W+W/2)} {n(i*P+P/2)})')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{px}" height="{round(px*16*P/(3*W))}" viewBox="0 0 {n(3*W)} {n(16*P)}">{s}</svg>'
if __name__=='__main__':
    o=''.join(group(f(),f'translate({4+(i%5)*7} {3+(i//5)*5})') for i,f in enumerate(SYM.values()))
    png(f'<svg xmlns="http://www.w3.org/2000/svg" width="1500" height="430" viewBox="0 0 36 10.5"><rect width="36" height="10.5" fill="#fbf6ea"/>{o}</svg>','/tmp/sym.png')
    open('gen/reels.svg','w').write(strips()); print(len(strips()))
