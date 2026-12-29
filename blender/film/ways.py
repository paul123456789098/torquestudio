"""Shot 3: four currencies on one table"""
from hero import *; import argparse
FACES=('usd','eur','gbp','chf')
def coins(M,F,geo,X,yaw=16.):
    R={}
    for i,w in enumerate(FACES):
        rig=empty('c_'+w); mm=dict(M); 
        if w=='chf': mm.update(edge=F['red'],blue=F['red'],word=F['red'],ring=F['red'])
        words(load(geo+'coin.npz',mm,rig,only=(None if w=='eur' else (lambda k:k.split('.')[0] in('rimf','beads','ring','reeds','band','caps','letters'))),prefix=w+'_'),mm)
        if w!='eur': load(geo+'faces.npz',F,rig,only=lambda k,w=w:k.startswith(w+'_'))
        a=np.arange(256)*2*np.pi/256; v=np.concatenate([np.stack([.89*np.cos(a),.89*np.sin(a),np.full(256,-.112)],1),[[0,0,-.112]]]); f=np.stack([np.arange(256),np.full(256,256),(np.arange(256)+1)%256],1); mesh('back'+w,v,f,None,M['pol'],rig)
        r=np.random.default_rng(40+i); P,N=dust.disc(r,90,0,.89,.0985); dust.dust('d'+w,P,N,.0011,M['dust'],i,rig); R[w]=rig
    return R
def place(rig,x,y,yaw,roll=0.,lean=0.): rig.matrix_basis=Matrix.Translation((x,y,0))@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Rotation(math.radians(lean),4,'X')@Matrix.Translation((0,0,1))@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Rotation(math.radians(roll),4,'Z')
if __name__=='__main__':
    p=argparse.ArgumentParser(); A=p.add_argument; A('--w',type=int,default=640); A('--h',type=int,default=250); A('--spp',type=int,default=28); A('--out',default='/home/claude/film/ways'); A('--geo',default='/home/claude/film/geo/'); A('--k',default=''); A('--cam',default='0,-15,1.9'); A('--tgt',default='0,0,.86'); A('--lens',type=float,default=46); A('--f',type=float,default=.16); A('--foc',default='0,-.4,1'); A('--yaw',type=float,default=22); A('--ev',type=float,default=-1.); A('--crop',default=''); a=p.parse_args(sys.argv[1:]); V=lambda s:tuple(float(x) for x in s.split(','))
    reset(); M=materials(); F=mats.faces(); R=coins(M,F,a.geo,None)
    for i,w in enumerate(FACES): place(R[w],(i-1.5)*2.75,0,a.yaw,[-3,4,-5,2][i])
    stage(M,mix=json.loads(a.k) if a.k else None,cut=False,front=-90); camera(V(a.cam),V(a.tgt),lens=a.lens,focus=V(a.foc),fstop=a.f); sc=setup(a.w,a.h,a.spp,thresh=.03); import post
    if a.crop: r=sc.render; r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=V(a.crop)
    x=shoot(a.out+'.exr'); np.save(a.out+'.npy',x.astype(np.float16)); print('levels',np.percentile(x,[1,25,50,75,99]).round(3)); post.save(a.out+'.png',post.develop(x,ev=a.ev,grain=.008,contrast=1.1,tint=(.94,.985,1.07)))
