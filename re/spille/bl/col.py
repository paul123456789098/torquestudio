# one lamp column: teak case, black panel, ten lenses, a star on top, a dome button below. x right, z up, wall y=0
import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_spille'))
import importlib,sp; importlib.reload(sp); from sp import *
RES=int(os.environ.get('SP_RES','1024')); SPP=int(os.environ.get('SP_S','20'))
reset(); newmats(); gpu(SPP,False)
teak=M('teak'); alu=M('alu'); chrome=M('chrome'); black=M('black'); lens=M('lens'); brass=M('brass')
W,H=21.,62.; P={'body':[],'top':[],'btn':[]}
for i in range(10): P[f'l{i}']=[]
def rprof(n0,n1,y0,y1,rf,rb,s=5):
    o=[]
    for (cn,cy,r,a0) in ((n0+rf[0],y1+rf[0],rf[0],180),(n1-rf[1],y1+rf[1],rf[1],270),(n1-rb,y0-rb,rb,0),(n0+rb,y0-rb,rb,90)):
        for i in range(s+1): a=math.radians(a0+90*i/s); o.append((cn+math.cos(a)*r,cy+math.sin(a)*r))
    return o
P['body'].append(sweep('case',rrpath(W,H,(10.4,10.4,3.4,3.4),22),rprof(0,1.7,0,-12.5,(.55,.32),.12),teak,50))
P['body'].append(sweep('trim',rrpath(W-3.44,H-3.44,(8.7,8.7,1.7,1.7),22),[(0,-10.6),(0,-11.7),(.06,-11.78),(.14,-11.8),(.42,-11.8),(.50,-11.74),(.56,-11.55),(.56,-10.6)],alu,40))
P['body'].append(slab('panel',rr(W-4.4,H-4.4,(8.2,8.2,1.3,1.3),16),.6,.08,y=-9.8,mat=black))
def lensblock(w,h,r,z,part,mat=lens,d=1.5):
    pts=rrpath(w,h,r,10); rings=[(0,.4),(0,-d*.55),(.06,-d*.72),(.2,-d*.88),(.42,-d*.97),(.8,-d),(1.4,-d-.02)]
    bm=bmesh.new(); V=[[bm.verts.new((px-nx*n,y,pz-nz*n)) for px,pz,nx,nz in pts] for n,y in rings]
    for a,b in zip(V,V[1:]):
        for q in range(len(pts)): t=(q+1)%len(pts); bm.faces.new((a[q],a[t],b[t],b[q]))
    cv=bm.verts.new((0,-d-.03,0)); 
    for q in range(len(pts)): bm.faces.new((V[-1][q],V[-1][(q+1)%len(pts)],cv))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=D.meshes.new('ln'); bm.to_mesh(me); bm.free(); o=link(D.objects.new('ln',me)); me.materials.append(mat); smooth(o,60); o.location=(0,-10.4,z); P[part].append(o)
zs=[]
for i in range(10): z=-12.3+i*3.42; zs.append(z); lensblock(15.2,2.95,.62,z,f'l{i}')
# star lamp on top: round lens in a chrome collar
def lat(prof,z,mat,seg=72,part='body',ang=40): o=lathe('l',prof,seg,(0,0,0),'Y',mat,ang); o.location=(0,-10.4,z); P[part].append(o); return o
ZT=24.6; lat([(4.35,-.2),(4.35,.5),(4.42,.66),(4.58,.72),(4.9,.72),(5.1,.62),(5.2,.42),(5.24,0),(5.24,-.2)],ZT,chrome); lat([(4.3,-.3),(4.3,.6),(4.2,.95),(3.9,1.25),(3.2,1.5),(2.2,1.7),(1.1,1.8),(0,1.83)],ZT,lens,72,'top',60)
# the button
ZB=-21.6; lat([(5.6,-.2),(5.6,.5),(5.7,.7),(5.9,.8),(6.5,.8),(6.75,.68),(6.88,.4),(6.92,0),(6.92,-.2)],ZB,chrome,96); lat([(0,-.3),(5.6,-.3)],ZB,black); lat([(5.42,-.3),(5.42,1.2),(5.34,1.65),(5.1,2.05),(4.6,2.5),(3.8,2.95),(2.7,3.3),(1.4,3.5),(0,3.56)],ZB,lens,96,'btn',60)
for x in (-7.6,7.6): o=lathe('scr',[(0,.10),(.26,.105),(.4,.07),(.45,0),(.45,-.12)],24,(0,0,0),'Y',brass,40); o.location=(x,-10.4,-27.6); c=box('c',(.72,.22,.08),(x,-10.52,-27.6)); boolean(o,c); P['body'].append(o)
finish('col',P,RES,SPP,16,extra=dict(z=zs,top=ZT,btn=ZB,y=12.2),wall=(26,160))
