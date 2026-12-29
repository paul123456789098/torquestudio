"""Shot 5: the coin sits in the wall and locks itself with its own quills"""
from hero import *; import argparse
def group(path,mats_,name,parent,prefix=''):
    g=empty(prefix+name,(0,0,0),parent); load(path,mats_,g,only=lambda k:k.split('.')[0]==name,prefix=prefix); return g
NQ=24
def scene(M,PM,geo,wallm):
    root=empty('wall'); root.rotation_euler=(math.pi/2,0,0); sl=group(geo+'props.npz',PM,'sleeve',root)
    # the wall itself, one sheet with a round opening
    a=np.arange(361)*2*np.pi/360; R=1.660; B=60.; ang=a[:-1]; inn=np.stack([R*np.cos(ang),R*np.sin(ang),np.zeros(360)],1); k=np.maximum(np.abs(np.cos(ang)),np.abs(np.sin(ang))); mid=inn*3.; mid[:,2]=0; out=np.stack([B*np.cos(ang)/k,B*np.sin(ang)/k,np.zeros(360)],1); v=np.concatenate([inn,mid,out]); i=np.arange(360); j=(i+1)%360; f=np.concatenate([np.stack([i,i+360,j+360],1),np.stack([i,j+360,j],1),np.stack([i+360,i+720,j+720],1),np.stack([i+360,j+720,j+360],1)]); mesh('sheet',v,f,np.tile([0,0,1.],(len(f),3,1)),wallm,root)
    rig=empty('coin',(0,0,0),root); words(load(geo+'coin.npz',M,rig,only=lambda k:k.split('.')[0]!='caps'),M); Q=[]
    z=np.load(geo+'props.npz')
    for n in range(NQ):
        e=empty(f'q{n}',(0,0,0),root); 
        for k in ('quill.quills','quill.blue'):
            if n==0: o=mesh(k,z[k+'|v'],z[k+'|f'],z[k+'|n'],PM[k.split('.')[1]],e)
            else: o=bpy.data.objects.new(k+str(n),bpy.data.objects[k].data); link(o); o.parent=e
        Q.append(e)
    r=np.random.default_rng(3); P,N=dust.disc(r,120,0,.89,.0985); dust.dust('ld',P,N,.0011,M['dust'],3,rig); return root,rig,Q
def fire(Q,b):
    for n,e in enumerate(Q): e.matrix_basis=Matrix.Rotation(math.radians(165-15*n),4,'Z')@Matrix.Translation((.425+.475*b[n],0,0))
if __name__=='__main__':
    p=argparse.ArgumentParser(); A=p.add_argument; A('--w',type=int,default=640); A('--h',type=int,default=350); A('--spp',type=int,default=28); A('--out',default='/home/claude/film/lock'); A('--geo',default='/home/claude/film/geo/'); A('--n',type=int,default=12); A('--cam',default='1.6,-8.4,-.9'); A('--tgt',default='0,0,0'); A('--lens',type=float,default=62); A('--f',type=float,default=.22); A('--foc',default='-.4,-.1,-.3'); A('--ev',type=float,default=-1.); A('--crop',default=''); A('--wall',default='navy'); a=p.parse_args(sys.argv[1:]); V=lambda s:tuple(float(x) for x in s.split(','))
    reset(); M=materials(); PM=mats.props(); wm=mats.brushed('wallm',(.030,.050,.115),.34,300.,'x',.5,.7) if a.wall=='navy' else mats.lacquer('wallw'); root,rig,Q=scene(M,PM,a.geo,wm); fire(Q,[1. if n<a.n else 0. for n in range(NQ)]); world((.03,.07,.25),.20)
    silk('key',(-9,-9,11),(12,9),(0,0,0),k=16,fall=2.2,hot=(.55,.45)); silk('strip',(12,-7,1),(2.2,14),(0,0,0),k=13,fall=2.2); silk('low',(-3,-12,-9),(14,4),(0,0,0),k=2.4,fall=1.6); silk('graze',(-14,-1.6,2),(3,12),(0,0,0),k=16,fall=1.5)
    camera(V(a.cam),V(a.tgt),lens=a.lens,focus=V(a.foc),fstop=a.f); sc=setup(a.w,a.h,a.spp,thresh=.03); import post
    if a.crop: r=sc.render; r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=V(a.crop)
    x=shoot(a.out+'.exr'); np.save(a.out+'.npy',x.astype(np.float16)); print('levels',np.percentile(x,[1,25,50,75,99]).round(3)); post.save(a.out+'.png',post.develop(x,ev=a.ev,grain=.008,contrast=1.1,tint=(.94,.985,1.07)))
