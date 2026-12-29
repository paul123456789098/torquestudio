# only the motion of a take is worked out again, the pictures stay as they are
import sys,os,json,glob,time,numpy as np; import enc
from enc import *
def go(shot,mcrf=20,pics=None):
    t=time.time(); src=os.path.join(H,'exr',pics or dict(drop='drop3').get(shot,shot)); ids=[int(os.path.basename(f)[1:5]) for f in sorted(glob.glob(os.path.join(src,'f*.exr')))]; c=open(f'/tmp/{shot}_c.h264','rb').read()
    from flow import Flow; pl=[p for p in json.load(open(os.path.join(H,'plan.json'))) if p['name']==dict(drop='drop3').get(shot,shot)][0]; pl['spp']=1; mod=__import__(pl['module']); sh=mod.Shot(pl,False)
    if shot in('exit','fall'): S=pl['s' if shot=='exit' else 'u']; g0=sh.set; at=lambda f:float(np.interp(f,range(len(S)),S)); sh.set=lambda f:g0(at(f))
    fl=Flow(sh,TW,TH); fm=[];T=[]
    for a,b in zip(ids[:-1],ids[1:]):
        h=(a+b)/2; f,zA,_=fl.go(a,h); g,zB,_=fl.go(b,h)      # where things are half-way counts: that is where the eye would catch a mistake
        if shot=='exit': f=sh.belt_flow(fl,a,h,f,at); g=sh.belt_flow(fl,b,h,g,at)
        f=f*2; g=g*2
        R=dict(exit=8,fall=4,drop=4)[shot]; f,zA=fl.spread(f,zA,a,R); g,zB=fl.spread(g,zB,b,R)
        for q in(f,g): q[np.abs(q).max(-1)>420]=0
        if shot=='drop' and a<96: f=f*0; g=g*0; zB=zB*0+zA.max()
        k=float(max(4.,np.percentile(np.abs(f),99.95),np.percentile(np.abs(g),99.95))); fm.append(round(k*1.02,2)); T.append(tiles(f,g,np.minimum(zA,1e6),np.minimum(zB,1e6),fm[-1])[0])
    np.savez(f'/tmp/{shot}_tiles2.npz',T=np.stack(T),fm=np.array(fm)); T.append(T[-1]*0+128); fm.append(1.); m,_=x264(iter(T),TW*2,TH*3,mcrf,f'/tmp/{shot}_m2.h264',gray=True); meta=dict(n=len(ids),w=1920,h=1080,tw=TW,th=TH,pw=PW,g=GOP,fm=fm); print('motion',round(len(m)/1e3),'KB',round(time.time()-t),flush=True)
    if shot=='fall': meta['lag']=lag()
    if shot in('exit','fall'): meta['x']=1
    out=os.path.join(H,'..','assets',f't_{shot}.bin'); pack(shot,[S[i] for i in ids] if shot in('exit','fall') else ids,c,m,meta,out); print(out,round(os.path.getsize(out)/1e6,2),'MB')
go(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 20)
