# lay the rendered things over the light of the page, the way the browser will do it
import sys; sys.path.insert(0,'/home/claude/work/film'); from look import *
def loada(p):
    import OpenEXR
    with OpenEXR.File(p) as f:
        c=f.channels(); a=np.asarray(c['RGBA'].pixels).astype(np.float32) if 'RGBA' in c else np.dstack([np.asarray(c[k].pixels) for k in 'RGBA']).astype(np.float32)
    return a[...,:3],np.clip(a[...,3],0,1)
def back(h,w,lv=.55,cx=.5,cy=.5):
    x=np.linspace(0,1,w,dtype=np.float32)[None,:]; y=np.linspace(0,1,h,dtype=np.float32)[:,None]; a=np.array([.10,.012,.42],np.float32); m=np.array([.030,.012,.16],np.float32); b=np.array([.0,.16,.26],np.float32); t=np.broadcast_to(x,(h,w))[...,None]; c=np.where(t<.52,a+(m-a)*(t/.52),m+(b-m)*((t-.52)/.48)); d=np.sqrt(((x-cx)*1.15)**2+((y-cy)*.75)**2); k=np.clip(1-d/1.0,0,1); k=k*k*(3-2*k); return (c*(.03+.97*k[...,None])*lv).astype(np.float32)
if __name__=='__main__':
    for p in sys.argv[2:]:
        a,al=loada(p); h,w=al.shape; q=a+back(h,w)*(1-al)[...,None]; o=film(q,ev=.35); save(sys.argv[1]+'/'+p.split('/')[-1][:-4]+'.jpg',grain(o,1,.022),92); print(p[-8:],'alpha',al.min(),al.max(),al.mean())
