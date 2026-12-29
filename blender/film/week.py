"""Shot 2, one take: from the face in daylight, along the lettered edge, round to the running movement"""
from hero import *; from hero_move import movement as mount, pose as beat; import argparse
def spline1(K,t):
    """monotone-ish cubic through keys [(t,v)], v scalar or tuple"""
    T=np.array([k[0] for k in K],float); V=np.array([np.atleast_1d(k[1]) for k in K],float); n=len(T); m=np.zeros_like(V)
    for i in range(1,n-1): d0=(V[i]-V[i-1])/(T[i]-T[i-1]); d1=(V[i+1]-V[i])/(T[i+1]-T[i]); w=np.where(d0*d1>0,2*d0*d1/np.where(d0+d1==0,1,d0+d1),0.); m[i]=.55*w+.45*(d0*(T[i+1]-T[i])+d1*(T[i]-T[i-1]))/(T[i+1]-T[i-1])
    i=int(np.clip(np.searchsorted(T,t)-1,0,n-2)); h=T[i+1]-T[i]; s=np.clip((t-T[i])/h,0,1); r=(2*s**3-3*s**2+1)*V[i]+(s**3-2*s**2+s)*h*m[i]+(-2*s**3+3*s**2)*V[i+1]+(s**3-s**2)*h*m[i+1]; return r if len(r)>1 else float(r[0])
ROLL=75.; YAW=48.; SPIN=4.; DIR=Vector((math.cos(math.radians(YAW-0)),math.sin(math.radians(YAW)),0)); 
# the coin rolls away from the lens, five words pass, the lens overtakes it and looks at the back
ROLLK=[(0,0.),(.10,0.),(.34,27.),(.52,62.),(.64,75.),(1,75.)]
PATH=dict(az=[(0,-90),(.16,-112),(.32,-130),(.52,-134),(.70,-186),(.84,-226),(1,-254)],d=[(0,3.9),(.16,2.75),(.32,1.78),(.52,1.72),(.70,2.28),(.84,2.2),(1,1.98)],z=[(0,.44),(.16,.72),(.32,1.0),(.52,1.02),(.70,1.10),(1,1.12)],
 tgt=[(0,(0,0,.94)),(.16,(-.32,-.30,.97)),(.32,(-.60,-.66,1.0)),(.52,(-.60,-.66,1.0)),(.70,(-.30,-.10,1.02)),(.84,(-.02,.02,1.0)),(1,(.16,.20,1.0))],shift=[(0,(-.155,.02)),(.32,(-.10,0)),(.52,(-.10,0)),(.70,(-.13,0)),(1,(-.15,0))],
 foc=[(0,(-.42,-.58,.95)),(.16,(-.56,-.66,1.0)),(.32,(-.669,-.743,1.0)),(.52,(-.669,-.743,1.0)),(.70,(-.42,-.28,.9)),(.84,(0,.12,.85)),(1,(.36,.52,.92))],f=[(0,.24),(.32,.36),(1,.32)],lens=[(0,29),(1,30)],ev=[(0,-1.0),(.32,-1.1),(.60,-1.5),(.78,-2.0),(1,-1.9)])
def at(t): return spline1(ROLLK,t)
def cam_at(cam,t):
    o=DIR*math.radians(at(t)); az=math.radians(spline1(PATH['az'],t)); d=spline1(PATH['d'],t); loc=Vector((d*math.cos(az),d*math.sin(az),spline1(PATH['z'],t)))+o; m=look_matrix(loc,Vector(spline1(PATH['tgt'],t))+o); cam.matrix_basis=m; cam.data.lens=spline1(PATH['lens'],t); cam.data.shift_x,cam.data.shift_y=spline1(PATH['shift'],t)
    f=Vector(spline1(PATH['foc'],t))+o; cam.data.dof.focus_distance=(f-m.translation).dot(m.to_3x3()@Vector((0,0,-1))); cam.data.dof.aperture_fstop=spline1(PATH['f'],t)
def coin_at(rig,t,G=None):
    r=at(t)
    if G: G['rotor'].rotation_euler[2]=math.radians(ROLL-r)          # the heavy half always hangs down
    rig.matrix_basis=Matrix.Translation(Vector((0,0,1))+DIR*math.radians(r))@Matrix.Rotation(math.radians(YAW),4,'Z')@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Rotation(math.radians(SPIN-r),4,'Z')
def coin2(M,MM,geo,yaw=48.,spin=4.):
    rig=empty('coin'); rig.matrix_basis=Matrix.Translation((0,0,1))@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Rotation(math.radians(spin),4,'Z'); words(load(geo+'coin.npz',M,rig),M); G=mount(MM,rig,geo+'move.npz'); G['glass'].parent.matrix_basis=Matrix.Rotation(math.radians(ROLL-SPIN),4,'Z')@Matrix.Rotation(math.pi,4,'Y')
    r=np.random.default_rng(1); dm=M['dust']; P,N=dust.disc(r,150,0,.89,.0985); dust.dust('d1',P,N,.0011,dm,1,rig); P,N=dust.rimpts(r,130,.9995,-.10,.10); dust.dust('d2',P,N,.0011,dm,2,rig); P,N=dust.disc(r,4,.2,.86,.0985); dust.lint('l1',P,N,.075,.00042,dm,3,rig); P,N=dust.rimpts(r,7,1.0,-.10,.10); dust.lint('l2',P,N,.06,.0004,dm,4,rig)
    P,N=dust.disc(r,90,0,.87,.1285); dust.dust('d3',P,N,.0010,dm,7,G['glass']); return rig,G
if __name__=='__main__':
    p=argparse.ArgumentParser(); A=p.add_argument; A('--w',type=int,default=480); A('--spp',type=int,default=32); A('--out',default='/home/claude/film/week/%04d.exr'); A('--geo',default='/home/claude/film/geo/'); A('--t',default='0,.36,.68,1'); A('--k',default=''); A('--crop',default=''); A('--film',default=''); A('--limit',type=int,default=0); A('--gpu',type=int,default=0); A('--thresh',type=float,default=.03); a=p.parse_args(sys.argv[1:])
    reset(); M=materials(); MM=mats.movement(); rig,G=coin2(M,MM,a.geo); beat(G,.3); stage(M,mix=json.loads(a.k) if a.k else None); cam=camera((0,-3.9,.44),(0,0,.94),lens=29,focus=(-.42,-.58,.95),fstop=.24); sc=setup(a.w,int(a.w*827/1512),a.spp,thresh=a.thresh,gpu=bool(a.gpu)); os.makedirs(os.path.dirname(a.out),exist_ok=True)
    if a.film:
        n,f0,f1,st=[int(x) for x in a.film.split(',')]; F=list(range(f0,f1,st))
        def ps(f): coin_at(rig,f/n); cam_at(cam,f/n)
        bake([rig,cam],range(f0-1,f1+2),ps); film(F,a.out,limit=a.limit); raise SystemExit
    import post
    if a.crop: r=sc.render; r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=[float(x) for x in a.crop.split(',')]
    for i,t in enumerate(float(x) for x in a.t.split(',')): coin_at(rig,t); cam_at(cam,t); x=shoot(a.out%i); np.save((a.out%i)[:-4]+'.npy',x.astype(np.float16)); post.save((a.out%i)[:-4]+'.png',post.develop(x,ev=spline1(PATH['ev'],t),grain=.010,contrast=1.10,tint=(.94,.985,1.07)))
