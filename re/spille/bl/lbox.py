import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_spille'))
import importlib,sp; importlib.reload(sp); from sp import *
RES=int(os.environ.get('SP_RES','1024')); SPP=int(os.environ.get('SP_S','16'))
reset(); newmats(); gpu(SPP,False)
teak=M('teak'); white=M('white'); black=M('black'); chrome=M('chrome'); globe=M('globe'); brass=M('brass')
W,H=69.,53.
P={'box':[],'bulbs':[]}
def rprof(n0,n1,y0,y1,rf,rb,s=5):
    o=[]
    for (cn,cy,r,a0) in ((n0+rf[0],y1+rf[0],rf[0],180),(n1-rf[1],y1+rf[1],rf[1],270),(n1-rb,y0-rb,rb,0),(n0+rb,y0-rb,rb,90)):
        for i in range(s+1): a=math.radians(a0+90*i/s); o.append((cn+math.cos(a)*r,cy+math.sin(a)*r))
    return o
P['box'].append(sweep('frame',rrpath(W,H,4.4,18),rprof(0,3.05,-.5,-7.4,(.7,.4),.12),teak,50))
P['box'].append(sweep('liner',rrpath(W-6.0,H-6.0,1.4,12),[(0,-1.0),(0,-6.7),(.08,-6.8),(.22,-6.8),(.28,-6.7),(.28,-1.0)],white,40))
P['box'].append(slab('back',rr(W-6.1,H-6.1,1.35,10),.6,0,y=-1.0,mat=white))
gx,gy=12.4,15.2
for i in range(-2,3):
    for j in range(-1,2):
        for o in (lathe('s',[(0,0),(2.1,0),(2.16,.06),(2.16,.5),(2.0,.62),(1.55,.68),(1.5,1.5),(1.42,1.6),(0,1.6)],40,(0,0,0),'Y',black,35),lathe('r',[(1.3,1.5),(1.62,1.5),(1.68,1.58),(1.68,1.95),(1.6,2.02),(1.3,2.02)],40,(0,0,0),'Y',brass,35)): o.location=(i*gx,-1.6,j*gy); P['box'].append(o)
        g=sphere('g',2.55,(0,0,0),globe,40,24); g.location=(i*gx,-1.6-3.9,j*gy); P['bulbs'].append(g)
for x in (-32.9,32.9):
    for z in (-22,22): s=lathe('scr',[(0,.10),(.22,.105),(.34,.07),(.38,0),(.38,-.12)],24,(0,0,0),'Y',brass,40); s.location=(x,-7.4,z); c=box('c',(.62,.22,.075),(0,0,0)); c.location=(x,-7.52,z); boolean(s,c); P['box'].append(s)
finish('lbox',P,RES,SPP,18,extra=dict(grid=[gx,gy],z=5.5),wall=(30,192))
