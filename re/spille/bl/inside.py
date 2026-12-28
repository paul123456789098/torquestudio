# what is behind the glass: board, transformer, plugs, lamps, looms. Same coordinates as machine.py
import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_spille'))
import importlib,sp; importlib.reload(sp); from sp import *
RES=int(os.environ.get('SP_RES','2048')); SPP=int(os.environ.get('SP_S','12'))
reset(); newmats(); gpu(SPP,False); rnd=random.Random(11)
hammer=M('hammer'); pcb=M('pcb'); chip=M('chip'); pin=M('pin'); capb=M('capb'); capk=M('capk'); alu=M('alu'); relay=M('relay'); led=M('led'); nylon=M('nylon'); brass=M('brass'); copper=M('copper'); steel=M('steel'); black=M('black'); grey=M('grey'); globe=M('globe'); tape=M('tape'); res=M('res'); gold=M('gold')
W_=[M('w%d'%i) for i in range(7)]
P={k:[] for k in ('st','leds','conb','rj','bulbs','netled','lb')}
S=P['st']
S.append(slab('back',rr(71.5,39.6,2.0,8),.3,.05,y=-2.4,mat=hammer)); S[-1].location.z=7.0
def bx(w,h,d,x,z,y,mat,bev=.08,seg=2): o=box('b',(w,d,h),(x,y-d/2,z),bev,seg,mat); S.append(o); return o
def cy(r,h,x,z,y,mat,bev=.06,v=32): o=lathe('c',[(0,0),(r-bev,0),(r,bev),(r,h-bev),(r-bev,h),(0,h)],v,(0,0,0),'Y',mat,40); o.location=(x,y,z); S.append(o); return o
# --- 1972: the board. centre (-26.9, z 9.6), 15.4 x 29
bxc,bzc,BY=-26.9,8.6,-5.2
o=slab('pcb',rr(15.4,29.4,.35,5),.17,.02,y=0,mat=pcb); o.location=(bxc,BY,bzc); S.append(o); T=BY-.17
for sx in (-1,1):
    for sz in (-1,0,1): cy(.34,2.6,bxc+sx*7.1,bzc+sz*14.0,-2.7,brass,.04,6); cy(.42,.2,bxc+sx*7.1,bzc+sz*14.0,T,steel,.06,20)
def dip(x,z,n,w=1.5,vert=True,label=True):
    L=n*.508+.3
    a,b=(w,L) if vert else (L,w)
    bx(a,b,.62,x,z,T-.12,chip,.07,2); cy(.12,.02,x+(-a/2+.3 if vert else -a/2+.3),z+(b/2-.3),T-.735,black,.005,12)
    for i in range(n):
        for s in (-1,1):
            q=(i-(n-1)/2)*.508; px,pz=(x+s*(w/2+.10),z+q) if vert else (x+q,z+s*(w/2+.10)); g=box('l',(.26,.42,.16) if vert else (.16,.42,.26),(px,T-.24,pz),0,1,pin); S.append(g)
for x,z,n in ((-31.6,19.6,8),(-28.6,19.6,8),(-31.6,14.2,7),(-28.6,14.2,7),(-25.7,14.2,7),(-22.6,14.2,7)): dip(x,z,n,1.35)
dip(-28.4,7.4,20,3.0,False)
for x,z,r,h,m in ((-24.4,20.4,1.35,4.6,capb),(-21.3,20.4,1.35,4.6,capb),(-21.6,9.2,.75,2.6,capk),(-21.6,7.2,.75,2.6,capk),(-33.0,2.6,.62,2.0,capb)):
    cy(r,h,x,z,T,m,.14,40); cy(r*.80,.05,x,z,T-h,alu,.02,32)
for x,z in ((-31.2,-1.6),(-28.0,-1.6),(-24.8,-1.6)): bx(2.6,3.4,2.3,x,z,T,relay,.16,3)
bx(5.2,.8,1.1,-25.0,2.7,T,nylon,.06,2); bx(8.2,.9,1.2,-28.6,-5.3,T,nylon,.06,2); bx(1.0,6.2,1.2,-20.2,1.0,T,nylon,.06,2)
for i in range(7): bx(.12,.12,.9,-27.1+i*.7,2.7,T-1.1,gold,.02,1)
def resistor(x,z,vert,k):
    o=lathe('r',[(0,-.62),(.16,-.60),(.24,-.5),(.24,-.32),(.19,-.26),(.19,.26),(.24,.32),(.24,.5),(.16,.60),(0,.62)],20,(0,0,0),'Y',res,50); o.rotation_euler=(0,0,math.radians(90)) if not vert else (math.radians(90),0,0); o.location=(x,T-.30,z); S.append(o)
    for s in (-1,1): S.append(tube('t',[(x+(0 if vert else s*.55),T-.3,z+(s*.55 if vert else 0)),(x+(0 if vert else s*.86),T-.3,z+(s*.86 if vert else 0)),(x+(0 if vert else s*.92),T-.24,z+(s*.92 if vert else 0)),(x+(0 if vert else s*.92),T+.05,z+(s*.92 if vert else 0))],.05,pin,3))
for i in range(9): resistor(-33.3+i*.78,10.9,True,i)
for i in range(6): resistor(-26.2+i*.78,10.9,True,i)
for i in range(4): resistor(-33.0+ (i%2)*2.4,4.5-(i//2)*.8+.2,False,i)
for i in range(3): cy(.5,.55,-22.9+i*0,17.9-i*1.15+.4,T,relay,.08,24)
for i in range(8): o=lathe('ld',[(0,0),(.30,0),(.30,.5),(.24,.66),(.12,.74),(0,.76)],20,(0,0,0),'Y',led,50); o.location=(-32.6+i*1.02,T,23.0-.55); P['leds'].append(o)
# --- transformer, right bay top
tx,tz=27.6,19.3
for i in range(15): bx(10.6,8.8,.30,tx,tz,-3.0-i*.32,steel,.02,1)
o=box('win',(5.8,6.6,5.0),(tx,-6.2,tz),.7,4,tape); S.append(o)
for i in range(13): S.append(tube('cu',[(tx+math.cos(a)*(3.05+(.24 if i%2 else 0)),-5.5-math.sin(a)*(3.1+(.24 if i%2 else 0)),tz-2.05+i*.34) for a in [math.pi*(-.12+1.24*k/22) for k in range(23)]],.17,copper,4))
for sx in (-1,1):
    for sz in (-1,1): cy(.55,5.6,tx+sx*4.6,tz+sz*3.75,-2.9,steel,.08,6); cy(.32,6.3,tx+sx*4.6,tz+sz*3.75,-2.9,brass,.06,20)
# --- 2010: two plugs that meet
def plug(cx,cz,cy_,d,male,store):
    h=5.2; o=box('p',(4.4,3.2,h),(cx,cy_,cz),.28,3,nylon); store.append(o)
    for i in range(6): r=box('rb',(.16,3.36,h-.8),(cx-d*(.4+i*.32),cy_,cz),.05,1,nylon); store.append(r)
    f=box('fl',(.7,3.9,h+.8),(cx+d*1.55,cy_,cz),.2,3,nylon); store.append(f)
    for r in range(2):
        for i in range(6):
            z=cz-2.0+i*.8; y=cy_-.62+r*1.24
            if male: a=lathe('pn',[(0,0),(.17,0),(.17,1.5),(.10,1.7),(0,1.72)],14,(0,0,0),'Y',gold,40); a.rotation_euler=(0,0,math.radians(90 if d>0 else -90)); a.location=(cx+d*2.1,y,z); store.append(a)
            else: a=box('hl',(.05,.42,.42),(cx+d*2.21,y,z),0,1,black); store.append(a)
    c=box('clip',(3.6,.35,1.3),(cx+d*1.2,cy_-1.85,cz),.12,2,nylon); store.append(c)
CZ=8.4; plug(22.4,CZ,-8.0,1,False,S); plug(30.4,CZ,-8.0,-1,True,P['conb'])
bx(2.4,6.6,4.6,20.6,CZ,-2.6,steel,.1,2)
# --- 2012: network box and its plug
nx,nz=25.6,-3.4; bx(13.4,8.2,4.4,nx,nz,-2.7,grey,.35,3)
for i in range(9): bx(.34,3.6,.1,nx+0.6+i*.62,nz+1.4,-7.08,black,.03,1)
bx(2.1,1.9,.3,nx-4.3,nz-1.2,-7.0,steel,.06,2); bx(1.5,1.25,.12,nx-4.3,nz-1.15,-7.28,black,.03,1)
for i in range(3): o=lathe('nl',[(0,0),(.2,0),(.2,.12),(.12,.2),(0,.22)],16,(0,0,0),'Y',led,50); o.location=(nx-5.2+i*.9,-7.1,nz+2.6); P['netled'].append(o)
rj=[]; q=box('rjb',(1.36,2.6,1.05),(nx-4.3,-8.6,nz-1.15),.1,2,relay); rj.append(q); q=box('rjc',(.5,1.6,.2),(nx-4.3,-8.9,nz-.55),.06,2,relay); q.rotation_euler=(math.radians(-9),0,0); rj.append(q); q=lathe('rjs',[(0,0),(.78,0),(.82,.1),(.7,1.2),(.62,2.6),(.5,3.0),(0,3.0)],28,(0,0,0),'Y',W_[1],40); q.location=(nx-4.3,-9.8,nz-1.15); rj.append(q)
pth=[(nx-4.3,-12.4,nz-1.15),(nx-3.6,-14.8,nz-1.9),(nx-.6,-16.0,nz-2.7),(nx+4.2,-15.6,nz-1.6),(nx+8.4,-13.6,nz+1.6),(nx+9.9,-10.4,nz+5.4),(nx+10.2,-7.0,nz+7.4)]; rj.append(tube('rjk',pth,.42,W_[1],6,True)); P['rj']+=rj
# --- lamps over the reels
for i in range(6):
    x=-13.5+i*5.4; z=20.4; cy(1.35,.5,x,z,-2.7,black,.1,28); cy(.95,1.7,x,z,-3.1,brass,.08,28); g=lathe('gb',[(0,.0),(.62,.0),(.7,.5),(1.05,1.2),(1.42,2.0),(1.5,2.7),(1.36,3.4),(.95,3.95),(.45,4.2),(0,4.25)],28,(0,0,0),'Y',globe,80); g.location=(x,-4.7,z); P['bulbs'].append(g)
# --- looms
def spl(p,n=10):
    o=[]
    for i in range(len(p)-1):
        a=Vector(p[max(0,i-1)]);b=Vector(p[i]);c=Vector(p[i+1]);d=Vector(p[min(len(p)-1,i+2)])
        for k in range(n): t=k/n; o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    o.append(Vector(p[-1])); return o
def loom(p,cols,r=.17,spread=.40,ties=True,store=None):
    store=S if store is None else store; C=spl(p,9); n=len(cols)
    for i,c in enumerate(cols):
        ph=i*2.399; rr_=spread*math.sqrt((i+.4)/n); pts=[]
        for k,v in enumerate(C):
            t=(C[min(k+1,len(C)-1)]-C[max(k-1,0)]).normalized(); u=t.cross(Vector((0,1,0))); u=u.normalized() if u.length>.05 else Vector((1,0,0)); w=t.cross(u); e=min(1,min(k,len(C)-1-k)/5+ .55); a=ph+k*.045; pts.append(v+(u*math.cos(a)+w*math.sin(a))*rr_*(1+ (1-e)*2.2))
        store.append(tube('w',[tuple(q) for q in pts],r,W_[c],3))
    if ties:
        for k in range(10,len(C)-8,13):
            t=(C[k+1]-C[k-1]).normalized(); g=lathe('tie',[(spread+r+.02,-.16),(spread+r+.10,-.14),(spread+r+.10,.14),(spread+r+.02,.16)],22,(0,0,0),'Y',black,40,close=True); g.rotation_mode='QUATERNION'; g.rotation_quaternion=t.to_track_quat('Y','Z'); g.location=C[k]; store.append(g)
loom([(-25.0,-7.2,-5.3),(-25.2,-10.2,-7.4),(-20,-11.2,-9.4),(-8,-10.6,-8.4),(4,-10.9,-8.9),(13,-10.6,-8.2),(18.4,-9.8,-4.6),(18.9,-8.8,2.6),(19.6,-8.2,7.4),(20.4,-8,8.4)],[0,1,2,3,4,5,6,0,2,1,3],.17,.52)
loom([(-20.2,-6.6,3.2),(-18.9,-9.4,6.8),(-18.8,-9.8,13.2),(-16.6,-8.4,16.4),(-8,-7.6,17.2),(2,-7.8,16.8),(11,-7.6,17.3),(17.6,-8.4,16.4),(20.2,-7.6,18.0),(22.4,-6.4,18.6)],[5,5,0,3,6,1,4,2],.17,.46)
loom([(32.7,-8.0,8.4),(34.0,-9.2,9.6),(34.6,-9.6,13.4),(33.8,-9.0,15.2),(32.6,-8.2,16.4),(31.4,-7.6,17.6)],[0,1,2,3,4,5,6,0],.17,.44,False,P['lb'])
loom([(-30.6,-6.8,-5.3),(-31.6,-9.6,-8.0),(-33.8,-9.4,-10.4),(-35.2,-7.0,-11.6)],[4,5,0,1],.17,.3,False)
finish('inside',P,RES,SPP,9,extra=dict(pcb=[bxc,bzc,15.4,29.4],con=[22.4,CZ,8.0],net=[nx,nz]))
