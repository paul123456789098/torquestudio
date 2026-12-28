from artlib import *
import random,io,resvg_py; from PIL import Image
R=random.Random(4); W,H=15.4,29.4; cx,cz=-26.9,8.6
X=lambda x:x-cx+W/2
Z=lambda z:H/2-(z-cz)
s=rect(0,0,W,H,0,'#0a5238'); TR='#157a55'
def L(p,w,c=TR): return f'<path d="M'+'L'.join(f'{n(a)} {n(b)}' for a,b in p)+f'" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def route(a,b):
    (x0,y0),(x1,y1)=a,b; dx,dy=x1-x0,y1-y0; m=min(abs(dx),abs(dy)); sx=1 if dx>0 else -1; sy=1 if dy>0 else -1; t=R.random()*.6+.2
    if abs(dy)>abs(dx): q=(abs(dy)-m)*t; return [(x0,y0),(x0,y0+sy*q),(x1,y0+sy*(q+m)),(x1,y1)]
    q=(abs(dx)-m)*t; return [(x0,y0),(x0+sx*q,y0),(x0+sx*(q+m),y1),(x1,y1)]
pads=[]
dips=[(-31.6,19.6,8,1.35,1),(-28.6,19.6,8,1.35,1),(-31.6,14.2,7,1.35,1),(-28.6,14.2,7,1.35,1),(-25.7,14.2,7,1.35,1),(-22.6,14.2,7,1.35,1),(-28.4,7.4,20,3.0,0)]
for x,z,k,w,v in dips:
    for i in range(k):
        for sd in (-1,1): q=(i-(k-1)/2)*.508; pads.append((X(x+sd*(w/2+.12)),Z(z+q)) if v else (X(x+q),Z(z+sd*(w/2+.12))))
for i in range(120): a=R.choice(pads); b=R.choice(pads); s+=L(route(a,b),R.choice([.10,.10,.13,.18]))
for i in range(26): y=R.uniform(1.2,H-1.2); s+=L([(R.uniform(.5,3),y),(R.uniform(5,9),y),(R.uniform(10,14.8),y+R.uniform(-1.5,1.5))],.13)
for x in (.62,W-.62): s+=L([(x,1.6),(x,H-1.6)],.5)
for i in range(90): x,y=R.uniform(.8,W-.8),R.uniform(.8,H-.8); s+=circ(x,y,.13,'#c9b26a')+circ(x,y,.055,'#06281b')
for x,y in pads: s+=circ(x,y,.17,'#d6d2c2')
SK='#e9efe6'
def O(x,z,w,h): return f'<rect x="{n(X(x)-w/2)}" y="{n(Z(z)-h/2)}" width="{n(w)}" height="{n(h)}" fill="none" stroke="{SK}" stroke-width=".06"/>'
for i,(x,z,k,w,v) in enumerate(dips): L_=k*.508+.5; s+=O(x,z,w+.9,L_+.1) if v else O(x,z,L_+.1,w+.9)
for i,(x,z) in enumerate(((-31.2,-1.6),(-28.0,-1.6),(-24.8,-1.6))): s+=O(x,z,2.9,3.8)+text(f'RE{i+1}',X(x),Z(z)+2.45,.36,SK,w=700)
for i in range(9): s+=text(f'R{i+1}',X(-33.3+i*.78),Z(9.55),.2,SK,w=700)
s+=text('M & S AUTOMATER',X(-29.3),Z(-3.95),.62,SK,w=800,track=.04)+text('1972',X(-22.2),Z(-3.95),.62,'#ffd24a',w=800)
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(W*44)}" height="{int(H*44)}" viewBox="0 0 {W} {H}">{s}</svg>'; Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=svg)))).convert('RGB').save('gen/pcb.png')
