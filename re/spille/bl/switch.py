# the main switch: grey box, yellow plate, red handle that turns from 1 to 0. x right, z up
import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_spille'))
import importlib,sp; importlib.reload(sp); from sp import *
RES=int(os.environ.get('SP_RES','1536')); SPP=int(os.environ.get('SP_S','14'))
reset(); newmats(); gpu(SPP,False)
grey=M('grey'); yel=M('yel'); red=M('red'); black=M('black'); steel=M('steel'); P={'body':[],'handle':[]}
W,H=52.,60.
b=slab('box',rr(W,H,4.2,14),13.0,.9,y=0,mat=grey,seg=6); P['body'].append(b)
P['body'].append(sweep('lip',rrpath(W-2.2,H-2.2,3.4,12),[(0,-12.6),(0,-13.35),(.10,-13.5),(.30,-13.55),(1.2,-13.55),(1.4,-13.5),(1.5,-13.35),(1.5,-12.6)],grey,40))
P['body'].append(slab('plate',rr(39,39,2.4,12),1.1,.28,y=-13.0,mat=yel,seg=4)); P['body'][-1].location.z=2.0; 
for x in (-16.6,16.6):
    for z in (-14.6,18.6): s=lathe('scr',[(0,.22),(.72,.24),(1.05,.16),(1.18,0),(1.18,-.12)],32,(0,0,0),'Y',steel,40); s.location=(x,-14.1,z); c=box('c',(1.9,.34,.16),(0,0,0)); c.rotation_euler=(0,.6,0); c.location=(x,-14.34,z); boolean(s,c); P['body'].append(s)
for x in (-22.6,22.6):
    for z in (-26.4,26.4): s=lathe('scr',[(0,.22),(.62,.24),(.95,.16),(1.05,0),(1.05,-.12)],32,(0,0,0),'Y',steel,40); s.location=(x,-13.5,z); P['body'].append(s)
CZ=2.0
o=lathe('col',[(12.6,0),(12.6,1.2),(12.3,1.6),(11.7,1.75),(10.9,1.75),(10.7,1.6),(10.7,.6),(0,.6)],120,(0,0,0),'Y',black,35); o.location=(0,-14.1,CZ); P['body'].append(o)
# cable gland on top
o=lathe('gl',[(0,-4),(2.4,-4),(2.4,.2),(3.3,.2),(3.3,1.6),(2.7,1.7),(2.7,3.4),(2.4,3.7),(1.5,3.75),(1.5,2.2),(0,2.2)],6,(0,0,0),'Z',steel,25); o.location=(-14,-6.4,H/2-.1); P['body'].append(o)
# the handle: a disc and a deep grip with a hole for a padlock
h=lathe('disc',[(0,3.2),(9.2,3.2),(9.9,3.0),(10.2,2.5),(10.3,1.9),(10.3,-.2),(0,-.2)],120,(0,0,0),'Y',red,35); h.location=(0,-14.9,CZ); P['handle'].append(h)
pts=[]; 
for (x,z) in rr(7.2,29.0,3.4,14): pts.append((x*(1.0-.10*(z/14.5)),z))
g=slab('grip',pts,7.6,1.1,y=-17.2,mat=red,seg=6); g.location.z=CZ; P['handle'].append(g)
# steel eyelet for a padlock
e=lathe('eye',[(1.42,.03),(1.44,.40),(1.52,.52),(1.66,.58),(1.92,.58),(2.08,.52),(2.18,.38),(2.2,0),(2.2,-.1)],64,(0,0,0),'Y',steel,50); e.location=(0,-24.8,CZ-9.8); P['handle'].append(e)
e=lathe('eyeb',[(0,.04),(1.43,.04),(1.43,-.02)],64,(0,0,0),'Y',black,40); e.location=(0,-24.8,CZ-9.8); P['handle'].append(e)
o=box('mark',(1.1,.5,5.2),(0,-24.75,CZ+9.8),.2,3,M('white')); P['handle'].append(o)
finish('switch',P,RES,SPP,20,extra=dict(cz=CZ,plate=[39,39,2.0],gland=[-14,H/2+3.6,6.4]),wall=(30,192))
