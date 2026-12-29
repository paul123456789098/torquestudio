"""look at finished keys: python3 lab/see.py out.jpg cols width name[/key][:ev] ..."""
import sys,glob,os; sys.path[:0]=['/home/claude/og/film/lab']
import exr,film,numpy as np,cv2
R='/home/claude/og/film/'
def one(a,w):
    a,_,e=a.partition(':'); n,_,k=a.partition('/'); D=[R+d+'/'+n for d in (*os.environ.get('SEE','').split(),'final','mid','draft') if os.path.isdir(R+d+'/'+n)][0]; F=sorted(glob.glob(D+'/*.exr')); F=[f for f in F if not k or k in os.path.basename(f)]; o=[]
    for f in F:
        d=exr.read(f); c=exr.rgb(d,'Combined').astype(np.float32); ev=float(e) if e else np.log2(.20/np.exp(np.mean(np.log(np.maximum(film.lum(c),1e-3))))); x=film.develop(film.lens(c*2**ev)); h=int(w*c.shape[0]/c.shape[1]); x=cv2.resize(x,(w,h),interpolation=cv2.INTER_AREA); x=(x*255).astype(np.uint8)[...,::-1].copy(); cv2.putText(x,n+'/'+os.path.basename(f)[:-4]+' %.1f'%ev,(8,18),0,.45,(255,255,255),1,cv2.LINE_AA); o.append(x)
    return o
if __name__=='__main__':
    out,cols,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); I=[x for a in sys.argv[4:] for x in one(a,w)]; h=max(i.shape[0] for i in I); I=[cv2.copyMakeBorder(i,0,h-i.shape[0],0,0,cv2.BORDER_CONSTANT) for i in I]
    while len(I)%cols: I.append(np.zeros_like(I[0]))
    cv2.imwrite(out,np.vstack([np.hstack(I[i:i+cols]) for i in range(0,len(I),cols)]),[1,88])
