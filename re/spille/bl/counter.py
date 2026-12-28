# the bonus counter: a cobalt enamel case with three rows of number drums, chrome windows, a knurled wheel. x right, z up
import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_spille'))
import importlib,sp; importlib.reload(sp); from sp import *
RES=int(os.environ.get('SP_RES','1536')); SPP=int(os.environ.get('SP_S','14'))
reset(); newmats(); gpu(SPP,False)
enam=M('enam'); chrome=M('chrome'); black=M('black'); steel=M('steel'); brass=M('brass'); white=M('white')
W,H=84.,62.; P={'body':[],'wheel':[]}
YF=-15.0
body=slab('body',rr(W,H,6.0,16),15.0,1.3,y=0,mat=enam,seg=6)
wins=[]; ROW=[17.0,-.5,-18.0]; ND=[4,5,4]; PIT=6.7; CX=-1.4
cut=[]
for r,(z,nd) in enumerate(zip(ROW,ND)):
    w=nd*PIT+1.0; x=CX+ (5*PIT-nd*PIT)/2; wins.append((x,z,w,9.6)); cut.append(box('c',(w,26,9.6),(x,-10,z),1.0,3))
boolean(body,cut); sel(body); md=body.modifiers.new('wn','WEIGHTED_NORMAL'); md.keep_sharp=True; md.weight=100; apply(body); P['body'].append(body)
for (x,z,w,h) in wins:
    o=sweep('fr',rrpath(w+.02,h+.02,1.0,10),[(-1.15,YF+.02),(-1.15,YF-.35),(-1.02,YF-.55),(-.75,YF-.62),(-.25,YF-.55),(-.02,YF-.25),(0,YF+.3),(0,YF+3.2),(-.05,YF+3.2),(-.4,YF+.02)],chrome,40); o.location=(x,0,z); P['body'].append(o)
    o=box('in',(w+1.4,.3,h+4),(x,YF+14.2,z),mat=black); P['body'].append(o)
    for s in (-1,1): P['body'].append(box('sd',(.3,11,h+4),(x+s*(w/2+.35),YF+8.8,z),mat=black)); P['body'].append(box('tb',(w+1.4,11,.3),(x,YF+8.8,z+s*(h/2+1.6)),mat=black))
# wheel on the right side of the front
wx,wz=31.6,ROW[0]
P['body'].append(lathe('esc',[(0,0),(8.2,0),(8.2,.28),(8.0,.5),(7.6,.58),(0,.58)],96,(0,0,0),'Y',chrome,30)); P['body'][-1].location=(wx,YF,wz)
def knurl(R,y0,y1,n,d):
    bm=bmesh.new(); prof=[(R-1.0,y0),(R,y0-.5),(R,y1+.8),(R-.5,y1+.25),(R-1.3,y1)]; K=n*4; rg=[]
    for i in range(K):
        a=2*math.pi*i/K; k=[0,1,1,0][i%4]; rg.append([bm.verts.new((math.cos(a)*(q-(d*(1-k) if 0<j<4 else 0)),y,math.sin(a)*(q-(d*(1-k) if 0<j<4 else 0)))) for j,(q,y) in enumerate(prof)])
    for i in range(K):
        a,b=rg[i],rg[(i+1)%K]
        for j in range(4): bm.faces.new((a[j],b[j],b[j+1],a[j+1]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=D.meshes.new('kn'); bm.to_mesh(me); bm.free(); o=link(D.objects.new('kn',me)); me.materials.append(steel); return smooth(o,30)
w_=[knurl(6.9,-.6,-5.4,64,.26),lathe('cap',[(0,5.1),(4.6,5.1),(4.75,5.2),(4.8,5.38),(5.6,5.4),(5.62,5.2)],72,(0,0,0),'Y',chrome,30),lathe('cp2',[(0,5.72),(3.6,5.66),(4.3,5.45),(4.5,5.1)],72,(0,0,0),'Y',enam,50)]
ptr=box('ptr',(.55,.3,1.9),(0,-5.55,5.9),.08,2,white); w_.append(ptr)
for o in w_: o.location=(o.location.x+wx,o.location.y+YF-.58,o.location.z+wz); P['wheel'].append(o)
for x in (-38.4,38.4):
    for z in (-27.4,27.4): s=lathe('scr',[(0,.14),(.42,.15),(.62,.10),(.7,0),(.7,-.12)],28,(0,0,0),'Y',chrome,40); s.location=(x,YF,z); c=box('c',(1.1,.26,.11),(x,YF-.15,z)); boolean(s,c); P['body'].append(s)
finish('counter',P,RES,SPP,20,extra=dict(rows=[[x,z,w,h] for x,z,w,h in wins],nd=ND,pit=PIT,cx=CX,wheel=[wx,wz,15.6]),wall=(30,192))
