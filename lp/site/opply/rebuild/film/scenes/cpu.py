# wide pictures on this machine, half moments too: cpu.py MOD WIDTH SPP Q FRAMES DIR
import sys,os,time; sys.path.insert(0,'/home/claude/work/film'); os.environ['FJOB']='1'; a=sys.argv[1:]; sys.argv=['x']; import importlib
mod=importlib.import_module(a[0]); w=int(a[1]); T=time.time(); S=mod.start(dict(spp=int(a[2]),rx=w,ry=int(round(w*1050/1920/2)*2),gpu=False,q=float(a[3]))); D='/home/claude/work/film/out/'+a[5]+'/'; os.makedirs(D,exist_ok=True); print('>> set',round(time.time()-T,1),flush=True)
for f in eval(a[4]):
    n='%04d'%(f if f==int(f) else 5000+int(round(f*2))); 
    if os.path.exists(D+n+'.exr'): continue
    mod.frame(S,f); S.shot(D+n+'.exr'); print('>>',f,round(time.time()-T,1),flush=True)
