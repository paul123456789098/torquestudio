# Sonde rebuild: the control panel and the pull-out console. mm, front to -Y, z up from the bottom of the unit.
from lib import *
import rack
UU=44.45
def mats():
    mat('enamel',(.80,.115,.018),0,.34); mat('cream',(.80,.775,.70),0,.38); mat('ink',(.02,.021,.022),0,.35); mat('chrome',(.86,.86,.86),1,.12); mat('key',(.78,.77,.74),1,.26); mat('tag',(.78,.75,.68),0,.7)
    mat('lcd',(.01,.011,.012),0,.18); mat('keycap',(.115,.12,.125),0,.55); mat('keylight',(.62,.62,.60),0,.55); mat('keyacc',(.80,.12,.02),0,.5); mat('tray',(.10,.105,.11),0,.5)
RING=(-138,133,70)                                            # centre x, z, mid radius of the 24-hour slot
TOG=[(-20+i*27.6,196) for i in range(9)]; FADER=(-12,142,62); KEY=(196,64)
def panel():
    """6U enamel faceplate with a 24-hour slot, nine switch seats, a fader slot and a key switch"""
    G=Group('panel'); h=6*UU-.85; zc=3*UU; cx,cz,R=RING
    slot=[circ(R+7.2,cx,cz,120)]
    fz=FADER[2]; fcut=rr(FADER[1]-FADER[0]+12,5.2,2.6,(FADER[0]+FADER[1])/2,fz,8)
    G.add(plate([rr(482.6,h,1.6,0,zc,4)]+slot+[circ(6.1,x,z,32) for x,z in TOG]+[circ(2.3,x,z+20,20) for x,z in TOG]+[fcut,circ(13.4,KEY[0],KEY[1],48)],3.4,.7,3,'XZ',(0,0,0)),'enamel')
    # the island inside the slot, floor of the slot is the light arc
    G.add(plate([circ(R-7.2,cx,cz,120)],3.4,.7,3,'XZ',(0,0,0)),'enamel')
    G.add(box(2*R+30,1,2*R+30,0,1,(cx,3.6,cz)),'dark')
    G.add(plate([circ(R+7.6,cx,cz,120),circ(R-7.6,cx,cz,120)],1.2,.0,1,'XZ',(0,1.9,0)),'led')
    for k in range(24):
        a=math.radians(k*15); rr_=R+13.4; L=5.4 if k%6 else 8.6
        G.add(box(1.1 if k%6 else 1.7,.35,L,.15,1,(0,0,0)),'cream',tr(cx+math.sin(a)*(rr_+L/2-2.7),-.1,cz+math.cos(a)*(rr_+L/2-2.7))@Matrix.Rotation(a,4,'Y'))
    # switches: washer, hex nut, threaded neck
    for x,z in TOG:
        G.add(lathe([(9.6,0),(9.6,-.9),(9.2,-1.1),(6.2,-1.1)],40,'Y',(x,0,z),caps=False),'chrome')
        nut=lathe([(8.0,-1.1),(8.0,-3.9),(7.5,-4.4),(5.9,-4.4)],6,'Y',(0,0,0),caps=False); G.add(nut,'chrome',tr(x,0,z)@Matrix.Rotation(.26,4,'Y'))
        G.add(lathe([(5.9,-4.2)]+[(5.7+(.22 if i%2 else 0),-4.2-.42*i) for i in range(10)]+[(5.2,-8.4),(3.9,-8.4),(3.3,-6.2),(0,-6.2)],36,'Y',(x,0,z),caps=False),'chrome')
        G.add(lathe([(2.2,1.2),(2.2,-.5),(1.6,-1.1),(0,-1.25)],20,'Y',(x,0,z+20),caps=False),'led')
    # fader: dark slot, ticks
    G.add(box(FADER[1]-FADER[0]+18,1,10,0,1,((FADER[0]+FADER[1])/2,6,fz)),'dark')
    for k in range(10):
        x=FADER[0]+(FADER[1]-FADER[0])*k/9
        for s in(1,-1): G.add(box(1.0,.35,4.6 if k not in(0,9) else 7,.15,1,(x,-.1,fz+s*(18+(0 if k not in(0,9) else 1.2)))),'cream')
    # key switch barrel
    G.add(lathe([(17.5,0),(17.5,-1.0),(16.6,-2.4),(13.6,-3.0),(12.9,-2.6),(12.9,1.0),(0,1.0)],64,'Y',(KEY[0],0,KEY[1]),caps=False),'chrome')
    rack.ears(G,h); return G.build()
def ringhandle(name,m):
    G=Group(name); G.add(rack.knurl(9.8,9.6,(0,-1.2,0),44),'key'); G.add(lathe([(8.2,-10.7),(8.2,-11.3),(7.6,-11.8),(0,-12.0)],48,'Y',caps=False),m); G.add(cyl(4,6,.3,24,'Y',(0,1,0)),'chrome'); return G.build()
def toggle():
    G=Group('toggle'); G.add(lathe([(2.5,0),(2.6,-4),(2.9,-13),(3.7,-20),(4.2,-23.5),(4.1,-25.6),(3.2,-27.2),(1.6,-27.9),(0,-28)],32,'Y',caps=False),'chrome'); return G.build()
def fcap():
    G=Group('fcap'); G.add(box(17,11,31,1.6,4,(0,-7.6,0)),'cream')
    for i in range(6): 
        for s in(1,-1): G.add(box(15.4,.9,1.1,.3,1,(0,-13.2,s*(4.4+i*1.95))),'cream')
    G.add(box(17.3,.6,1.8,.2,1,(0,-13.05,0)),'ink'); G.add(box(3,14,3,.3,1,(0,2,0)),'dark'); return G.build()
def key():
    """key pushed into the barrel, with a ring and a paper tag"""
    G=Group('key'); G.add(cyl(11.2,2.6,.6,48,'Y',(0,-.4,0)),'chrome'); G.add(box(2.0,20,8.4,.4,2,(0,-8,0)),'key')
    out=[(-math.cos(t)*13.5*(1 if abs(math.cos(t))>.2 else 1),math.sin(t)*12.2) for t in [2*math.pi*i/48 for i in range(48)]]
    bm=plate([out,circ(3.6,7.4,0,28)],2.3,.55,3,'XZ',(0,0,0)); G.add(bm,'key',tr(1.15,-28,0)@Matrix.Rotation(-math.pi/2,4,'Z')@tr(0,0,0))
    return G.build()
def keytag():
    G=Group('keytag'); G.add(tube([(math.cos(t)*9.5,0,math.sin(t)*9.5) for t in [2*math.pi*i/40 for i in range(40)]],.75,10,True),'chrome',tr(0,0,-7)); G.add(plate([rr(23,42,4,0,-38,6),circ(2.6,0,-21.5,20)],1.3,.3,2,'XZ',(0,-.6,0)),'tag'); return G.build()
CW,CD=436,330
def drawer():
    """console drawer: 1U front with a bar handle, tray, keyboard. Slides along -Y"""
    G=Group('drawer'); h=UU-.85; zc=UU/2
    G.add(plate([rr(482.6,h,1.6,0,zc,4)],3.2,.6,3,'XZ',(0,0,0)),'blade'); rack.ears(G,h)
    G.add(tube([(-74,0,zc),(-74,-11,zc),(-71,-15.5,zc),(-66,-17,zc),(66,-17,zc),(71,-15.5,zc),(74,-11,zc),(74,0,zc)],3.6,20),'steel')
    for s in(1,-1): G.add(lathe([(6.8,0),(6.8,-1.6),(6.0,-2.4),(3.6,-2.4)],32,'Y',(s*74,0,zc),caps=False),'steel')
    G.add(box(CW,CD,2,.5,1,(0,CD/2+3,6)),'tray'); 
    for s in(1,-1): G.add(box(2.4,CD,30,.5,1,(s*CW/2,CD/2+3,20)),'tray'); G.add(box(5,CD+150,9,.6,1,(s*(CW/2+3.4),CD/2+70,18)),'steel')
    # deck
    G.add(plate([rr(CW-6,CD-10,3,0,CD/2+3,4),rr(286,96,2.5,-30,72,4),rr(92,62,4,156,72,6)],3,.4,2,'XY',(0,0,24)),'tray')
    G.add(box(290,100,1,0,1,(-30,72,18)),'ink'); G.add(plate([rr(91,61,3.6,156,72,6)],2,.4,2,'XY',(0,0,23.2)),'ink')
    p=18.6; x0=-30-286/2+2.4+p/2; rows=[(116-5.5,11,[1]*15),(98,p,[1]*13+[2]),(98-p,p,[1.5]+[1]*12+[1.5]),(98-2*p,p,[1.75]+[1]*11+[2.25]),(98-3*p,p,[2.25]+[1]*10+[2.75]),(98-4*p,p,[1.25,1.25,1.25,6.25,1.25,1.25,1.25,1.25])]
    for r,(y,d,ws) in enumerate(rows):
        x=x0-p/2; k=(286-4.8)/sum(ws)
        for i,w in enumerate(ws):
            W=w*k-1.7; D_=(d if d!=p else p)-1.7; bm=box(W,D_,6.4,1.5,3,(x+w*k/2,y,24.6)); 
            for v in bm.verts:
                if v.co.z>25.5*U: dx=(v.co.x/U-(x+w*k/2)); v.co.x-=dx*.07*U; v.co.y-=(v.co.y/U-y)*.07*U
            m='keyacc' if (r==1 and i==len(ws)-1) else ('keylight' if (w>1.2 and not(r==5 and i==3)) else 'keycap'); G.add(bm,m); x+=w*k
    return G.build()
def lid():
    """the screen, hinged at the back edge of the tray: origin on the hinge, lies towards -Y when closed, stands along +Z when open"""
    G=Group('lid'); w,hh=430,266
    G.add(plate([rr(w,hh,7,0,hh/2+6,8),rr(w-26,hh-30,3,0,hh/2+9,6)],9,1.0,3,'XZ',(0,-4.5,0)),'tray'); G.add(box(w-22,1.2,hh-26,.2,1,(0,-.6,hh/2+9)),'lcd'); G.add(box(w-2,3,hh-2,.8,2,(0,3.6,hh/2+6)),'tray')
    for s in(1,-1): G.add(cyl(5,60,.6,28,'X',(s*140,0,2)),'steel')
    G.add(box(16,.4,1.6,.1,1,(0,-4.7,10.5)),'steel'); return G.build()
def bay(nu=9):
    """an empty bay: posts with holes and U marks, back wall, side rails"""
    G=Group('bay'); H=nu*UU
    for s in(1,-1):
        G.add(plate([[(s*p[0],p[1]) for p in rr(30,H,.6,240,H/2,2)]]+[circ(2.7,s*250.2,11.1+k*22.225,18) for k in range(nu*2)]+[rr(9.3,9.3,1,s*232.6,z,3) for k in range(nu) for z in(k*UU+6.35,k*UU+22.225,k*UU+38.1)],2.4,.3,1,'XZ',(0,3.4,0)),'steel')
        for k in range(nu): G.add(box(16,300,2.2,.5,1,(s*214,160,k*UU+3)),'steel'); G.add(box(2,300,16,.5,1,(s*221.5,160,k*UU+11)),'steel')
        G.add(box(2,330,H,0,1,(s*224,168,H/2)),'dark')
    G.add(box(460,2,H,0,1,(0,334,H/2)),'dark')
    for k in range(nu):
        for x in range(-8,9): G.add(lathe([(5.2,0),(5.2,-1.2),(4.2,-1.8),(3.4,-1.8),(3.4,3)],20,'Y',(x*23,332,k*UU+22),caps=False),'port')
    return G.build()
if __name__=='__main__':
    import sys
def blank(n,name,screws=True):
    """blanking panel, n units high"""
    G=Group(name); h=n*UU-.85; G.add(plate([rr(482.6,h,1.6,0,n*UU/2,4)],3.2,.55,3,'XZ',(0,0,0)),'blade'); rack.ears(G,h) if n!=2 else rack.ears(G,h)
    G.add(box(440,26,h-8,.4,1,(0,17,n*UU/2)),'dark'); return G.build()
def spans():
    """2U unit with a long fader for the pricing section"""
    G=Group('spans'); n=2; h=n*UU-.85; zc=n*UU/2; a,b,fz=-70,210,34
    G.add(plate([rr(482.6,h,1.6,0,zc,4),rr(b-a+12,5.2,2.6,(a+b)/2,fz,8)],3.2,.55,3,'XZ',(0,0,0)),'blade'); G.add(box(b-a+18,1,10,0,1,((a+b)/2,6,fz)),'dark')
    for k in range(29):
        x=a+(b-a)*k/28; G.add(box(.9,.35,4.4 if k%7 else 8.5,.12,1,(x,-.1,fz+(20 if k%7 else 22))),'ink')
    rack.ears(G,h); return G.build()
def plan(n,name):
    """a plan is a unit of its own height: faceplate, deep body for the slide-out, status lamp, latch"""
    G=Group(name); h=n*UU-.85; zc=n*UU/2
    G.add(plate([rr(482.6,h,1.6,0,zc,4),rr(7.4,30,1.6,-214.5,zc,5)],3.2,.55,3,'XZ',(0,0,0)),'blade'); G.add(box(7.2,1.4,29.6,.5,2,(-214.5,1.0,zc)),'led')
    rack.ears(G,h); G.add(box(439,220,h-3,.8,2,(0,113,zc)),'blade')
    for s in(1,-1): G.add(box(2.6,218,8.6,.5,2,(s*220.4,113,7.6)),'steel')
    return G.build()
def rail1():
    """one unit of both posts, tiled down the page"""
    G=Group('rail1')
    for s in(1,-1):
        G.add(plate([[(s*p[0],p[1]) for p in rr(24,UU+.02,.02,246,UU/2,1)]]+[circ(2.7,s*250.2,11.1+k*22.225,18) for k in range(2)],2.4,.0,1,'XZ',(0,3.4,0)),'steel'); G.add(box(2,60,UU,0,1,(s*259.5,34,UU/2)),'dark')
    return G.build()

def slot():
    """1U with a wide paper slot: rolled lip, felt inside"""
    G=Group('slot'); h=UU-.85; zc=UU/2
    G.add(plate([rr(482.6,h,1.6,0,zc,4),rr(446,9,4.4,0,15,8)],3.2,.55,3,'XZ',(0,0,0)),'blade'); rack.ears(G,h)
    G.add(plate([rr(452,15,7.4,0,15,10),rr(445,8.2,4.0,0,15,10)],3.4,1.4,4,'XZ',(0,-3.0,0)),'chrome'); G.add(box(450,40,16,0,1,(0,24,15)),'ink')
    return G.build()
