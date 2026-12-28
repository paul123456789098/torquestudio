"""Shot 4: a year of interest, 365 coins in a spiral falling one after another"""
from hero import *; import argparse
H=2.;T=.262;S=.74;P=2.34;R0=4.2;N=365
def layout():
    """equal steps along a spiral, from the outer end inwards; returns position, heading"""
    L=N*S; R1=math.sqrt(R0*R0+L*P/math.pi); out=[]; r=R1; a=0.
    for i in range(N): x,y=r*math.cos(a),r*math.sin(a); out.append((x,y,a)); da=S/r; a+=da; r-=P*da/(2*math.pi)
    Q=np.array([(x,y) for x,y,_ in out]); d=np.gradient(Q,axis=0); return Q,np.arctan2(d[:,1],d[:,0])
TS=math.asin((S-T)/H)
def back(t): return t+math.asin(min(1,max(-1,(S*math.cos(t)-T)/H)))
def tilts(w):
    """w: number of coins that have gone (float)"""
    th=np.zeros(N); n=int(math.floor(w)); f=w-n; 
    if n<N: th[n]=TS*(f**1.7)
    t=th[n] if n<N else math.acos(T/S)*.985
    for i in range(min(n,N)-1,-1,-1): t=back(t); th[i]=t
    return th
def scene(M,geo,face='plain'):
    keep={'rimf','beads','ring','reeds','band','caps','letters','field','porc','stars'}; parts=parts_of(geo+'coin.npz',lambda k:k.split('.')[0] in keep)
    a=np.arange(128)*2*np.pi/128; v=np.concatenate([np.stack([.89*np.cos(a),.89*np.sin(a),np.full(128,-.112)],1),[[0,0,-.112]]]); f=np.stack([np.arange(128),np.full(128,128),(np.arange(128)+1)%128],1); parts.append(('pol',v,f,np.tile([0,0,-1.],(len(f),3,1))))
    m=merged('year',parts,M); C=[m]
    for i in range(N-1): o=m.copy(); link(o); C.append(o)
    return C
def pose(C,Q,A,w):
    th=tilts(w); up=Matrix.Translation((T/2,0,0))
    for i,o in enumerate(C):
        # local: x forwards, faces look back along the path, so a fallen coin shows its face
        o.matrix_basis=Matrix.Translation((*Q[i],0))@Matrix.Rotation(A[i],4,'Z')@Matrix.Translation((T/2,0,0))@Matrix.Rotation(th[i],4,'Y')@Matrix.Translation((-T/2,0,1.))@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Rotation(-math.pi/2,4,'Y')
if __name__=='__main__':
    p=argparse.ArgumentParser(); A_=p.add_argument; A_('--w',type=int,default=640); A_('--h',type=int,default=350); A_('--spp',type=int,default=24); A_('--out',default='/home/claude/film/year'); A_('--geo',default='/home/claude/film/geo/'); A_('--n',type=float,default=190.4); A_('--cam',default='-6,-34,24'); A_('--tgt',default='-6,-1,0'); A_('--lens',type=float,default=44); A_('--f',type=float,default=.05); A_('--foc',default='0,-9,1'); A_('--ev',type=float,default=-1.); A_('--crop',default=''); A_('--k',default=''); A_('--rot',type=float,default=0.); a=p.parse_args(sys.argv[1:]); V=lambda s:tuple(float(x) for x in s.split(','))
    reset(); M=materials(); C=scene(M,a.geo); Q,A=layout(); c,s=math.cos(math.radians(a.rot)),math.sin(math.radians(a.rot)); Q=Q@np.array([[c,s],[-s,c]]); A=A+math.radians(a.rot); pose(C,Q,A,a.n)
    sweep(mats.lacquer('table'),y=60,front=-120); world((.03,.07,.25),.28); window('key',(-52,46,40),(70,56),(0,0,0),13,panes=(3,2),bar=.022); silk('right',(52,14,34),(26,14),(0,0,0),k=9,fall=2.4); silk('top',(8,16,64),(64,52),(0,0,0),k=3.4,fall=1.6); fl=mats.flat('dark',(.004,.008,.03),.9); quad('flag',(0,-120,30),(300,160),(0,0,1),fl)
    camera(V(a.cam),V(a.tgt),lens=a.lens,focus=V(a.foc),fstop=a.f); sc=setup(a.w,a.h,a.spp,thresh=.03); import post
    if a.crop: r=sc.render; r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=V(a.crop)
    x=shoot(a.out+'.exr'); np.save(a.out+'.npy',x.astype(np.float16)); print('levels',np.percentile(x,[1,25,50,75,99]).round(3)); post.save(a.out+'.png',post.develop(x,ev=a.ev,grain=.008,contrast=1.1,tint=(.94,.985,1.07)))
