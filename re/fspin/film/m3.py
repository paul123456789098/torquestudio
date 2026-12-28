import sys; f=sys.argv[1] if len(sys.argv)>1 else '/tmp/a3.exr'; sys.argv=['',f]; exec(open('mix.py').read())
ui=cv2.imread('ui_d.png',cv2.IMREAD_UNCHANGED).astype(np.float32); lam=lambda v:{f'L{j}':v for j in range(5)}
def comp(o):
    h,w=o.shape[:2]; u=cv2.resize(ui,(w,h),interpolation=cv2.INTER_AREA); a=u[:,:,3:]/255; return (o*(1-a)+u[:,:,:3][:,:,::-1]*a).astype(np.uint8)
S=[dict(**lam(1.),D0=.25,D1=.12,K=1.6),dict(**lam(.7),D0=.10,D1=.10,D2=.10,D3=.05,K=1.2),dict(**lam(0),D0=.2,D1=.1,K=.25),dict(**lam(.7),D0=.05,D1=.05,D2=.05,D3=.05,D4=.05,D5=.05,D6=.05,K=2.2)]
o=[mix(s,1.,2,.5) for s in S]; o[0]=comp(o[0]); h=np.vstack([np.hstack(o[:2]),np.hstack(o[2:])]); cv2.imwrite('/tmp/m3.jpg',h[:,:,::-1],[1,90])
