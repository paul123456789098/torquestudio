# a large phone, 28 x 58.6 cm: titanium band, flat glass, even black border. x right, z up, screen faces -y, back at y=0
import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_spille'))
import importlib,sp; importlib.reload(sp); from sp import *
RES=int(os.environ.get('SP_RES','1536')); SPP=int(os.environ.get('SP_S','14'))
reset(); newmats(); gpu(SPP,False)
ti=M('ti'); glassb=M('gb'); front=M('front'); screen=M('screen'); black=M('black'); lensm=M('lensg'); chrome=M('chrome'); line=M('line')
W,H,R,T=28.,58.6,5.3,3.1; P={'body':[]}
def sq(w,h,r,n=22,e=2.35):
    """rounded outline with a softened curvature, like real phones"""
    o=[]; r2=r*1.16
    for (sx,sz) in ((1,1),(-1,1),(-1,-1),(1,-1)):
        q=[]
        for i in range(n+1):
            a=math.pi/2*i/n; x=math.cos(a)**(2/e); z=math.sin(a)**(2/e); q.append((sx*(w/2-r2+r2*x),sz*(h/2-r2+r2*z)))
        if sx*sz<0: q=q[::-1]
        o+=q
    m=len(o); out=[]
    for i,(x,z) in enumerate(o):
        ax,az=o[i-1]; bx,bz=o[(i+1)%m]; dx,dz=bx-ax,bz-az; l=math.hypot(dx,dz) or 1; out.append((x,z,dz/l,-dx/l))
    return out
def loft(name,path,rings,mat,capf=False,capb=False,ang=40):
    bm=bmesh.new(); V=[[bm.verts.new((x-nx*n_,y,z-nz*n_)) for x,z,nx,nz in path] for n_,y in rings]; m=len(path)
    for a,b in zip(V,V[1:]):
        for q in range(m): t=(q+1)%m; bm.faces.new((a[q],a[t],b[t],b[q]))
    if capf: bm.faces.new(V[-1])
    if capb: bm.faces.new(V[0][::-1])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=D.meshes.new(name); bm.to_mesh(me); bm.free(); o=link(D.objects.new(name,me)); me.materials.append(mat); return smooth(o,ang)
pth=sq(W,H,R)
# band: slightly bulged
band=[(.52,-.02),(.30,-.06),(.12,-.17),(.03,-.36),(0,-.62)]+[(0,-T+.62),(.03,-T+.36),(.12,-T+.17),(.30,-T+.06),(.50,-T+.03)]
P['body'].append(loft('band',pth,band,ti,ang=50))
P['body'].append(loft('back',pth,[(.52,-.12),(.52,-.03),(.60,.0),(.9,.02)],glassb,capf=True,ang=40)); P['body'][-1].scale=(1,1,1)
P['body'].append(loft('front',pth,[(.50,-T+.14),(.50,-T-.02),(.56,-T-.07),(.70,-T-.09)],front,capf=True,ang=40))
sc=sq(W-2*1.02,H-2*1.02,R-.62); P['body'].append(loft('scr',sc,[(0,-T-.093),(0.01,-T-.097)],screen,capf=True))
# island
P['body'].append(loft('isl',[(x,z+24.9,a,b) for x,z,a,b in sq(8.6,2.45,1.22,14,2.0)],[(0,-T-.10),(0,-T-.13)],black,capf=True)); 
# buttons and the port
for x,z,h in ((-W/2,16.8,2.0),(-W/2,11.6,4.2),(-W/2,6.4,4.2),(W/2,9.4,6.8)): 
    o=box('bt',(.50,1.12,h),(x+(-.05 if x<0 else .05),-T/2,z),.18,4,ti); P['body'].append(o)
o=box('port',(3.4,1.05,.3),(0,-T/2,-H/2+.05),.12,3,black); P['body'].append(o)
for i in range(5):
    for s in (-1,1): c=cyl('h',.24,.3,(s*(4.0+i*.95),-T/2,-H/2+.06),v=16,mat=black); P['body'].append(c)
for x,z in ((-W/2,21.6),(W/2,21.6),(-W/2,-21.6),(W/2,-21.6)): P['body'].append(box('an',(.10,T-1.2,.42),(x*1.0,-T/2,z),0,1,line))
# camera plate and three lenses on the back
P['body'].append(loft('plate',[(x-0,z+20.6,a,b) for x,z,a,b in sq(W-3.2,12.6,4.2)],[(0,0.0),(0,.62),(.08,.80),(.26,.88),(.5,.9)],ti,capf=True,ang=40))
for x,z in ((7.4,23.6),(7.4,17.6),(1.8,20.6)):
    P['body'].append(lathe('lr',[(2.75,-.85),(2.75,-1.45),(2.66,-1.6),(2.4,-1.62),(2.28,-1.5),(2.28,-1.1),(0,-1.1)],56,(x,0,z),'Y',ti,35)); P['body'].append(lathe('lg',[(2.3,-1.42),(0,-1.44)],56,(x,0,z),'Y',lensm)); P['body'].append(lathe('li',[(1.3,-1.445),(1.2,-1.45),(.8,-1.45)],40,(x,0,z),'Y',black))
P['body'].append(lathe('fl',[(1.05,-.9),(1.05,-1.0),(.9,-1.05),(0,-1.05)],40,(-8.4,0,22.4),'Y',lensm))
finish('phone',P,RES,SPP,8,extra=dict(w=W,h=H,t=T,sw=W-2*1.02,sh=H-2*1.02))
