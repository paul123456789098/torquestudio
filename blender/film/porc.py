"""Shot 6: the mascot as a steel sculpture, seven blades that bristle"""
from hero import *; import argparse
def blades():
    sys.path.insert(0,os.path.dirname(HERE)); import props; return props.porc_frame()[2]
def sculpture(PM,geo,parent):
    z=np.load(geo+'props.npz'); v,f,n,w=(z['porc.porc|'+k] for k in 'vfnw'); o=mesh('porc',v,f,n,PM['porc'],parent); return o,v.astype(float),w
def bristle(v,w,A,R):
    """A: 7 values, how far every blade is up; blades swing out of the plane, neighbours to opposite sides, and open like a fan"""
    out=v.copy(); b=np.round(w[:,1]*8).astype(int); g=w[:,0]
    for i,r in enumerate(R):
        m=(b==i)&(g>0)
        if not m.any(): continue
        s=g[m]*r['len']; e=g[m]**1.25; side=(1,-1,1,-1,1,-1,1)[i]; lift=side*A[i]*.42*e*r['len']; k=np.array([-r['ax'][1],r['ax'][0]]); fan=(i-3)*-.030*A[i]*e*r['len']; out[m,0]+=k[0]*fan-r['ax'][0]*lift**2*.35/r['len']; out[m,1]+=k[1]*fan-r['ax'][1]*lift**2*.35/r['len']; out[m,2]+=lift
    return out
if __name__=='__main__':
    p=argparse.ArgumentParser(); A=p.add_argument; A('--w',type=int,default=640); A('--h',type=int,default=350); A('--spp',type=int,default=28); A('--out',default='/home/claude/film/porc'); A('--geo',default='/home/claude/film/geo/'); A('--a',type=float,default=1.); A('--yaw',type=float,default=-28); A('--cam',default='-.5,-4.6,.62'); A('--tgt',default='0,0,.72'); A('--lens',type=float,default=38); A('--f',type=float,default=.22); A('--foc',default='-.55,-.3,.8'); A('--ev',type=float,default=-1.); A('--crop',default=''); A('--shift',default='0,0'); A('--k',default=''); a=p.parse_args(sys.argv[1:]); V=lambda s:tuple(float(x) for x in s.split(','))
    reset(); M=materials(); PM=mats.props(); R=blades(); root=empty('p'); o,v,w=sculpture(PM,a.geo,root); u=bristle(v,w,[a.a]*7,R); o.data.vertices.foreach_set('co',u.astype(np.float32).ravel()); o.data.update()
    lo=v[:,1].min(); root.matrix_basis=Matrix.Rotation(math.radians(a.yaw),4,'Z')@Matrix.Translation((0,0,-lo+.002))@Matrix.Rotation(math.pi/2,4,'X'); print('box',v.min(0).round(2),v.max(0).round(2))
    # mirror half behind, so the figure has a back
    q=mesh('porcb',(u*np.array([1,1,-1])),np.load(a.geo+'props.npz')['porc.porc|f'][:,::-1],None,PM['porc'],root)
    stage(M,mix=json.loads(a.k) if a.k else None,cut=False,front=-90,bokeh=False); camera(V(a.cam),V(a.tgt),lens=a.lens,focus=V(a.foc),fstop=a.f,shift=V(a.shift)); sc=setup(a.w,a.h,a.spp,thresh=.03); import post
    if a.crop: r=sc.render; r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=V(a.crop)
    x=shoot(a.out+'.exr'); np.save(a.out+'.npy',x.astype(np.float16)); print('levels',np.percentile(x,[1,25,50,75,99]).round(3)); post.save(a.out+'.png',post.develop(x,ev=a.ev,grain=.008,contrast=1.1,tint=(.94,.985,1.07)))
