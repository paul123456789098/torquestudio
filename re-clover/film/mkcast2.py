# second take of the lift: higher, clear of the stone, planted on its stem. python3.13 mkcast2.py [light]
import json,math,numpy as np,sys,os,time
from t4light import light
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a)))); SIG=[1.5,.62,.05]; TILT,MX,MY=52,.55,-.35
t=json.load(open('todo/30_cast.json')); F={f[0]:f[1] for f in t['frames']}; order=[f[0] for f in t['frames']]
def centre(l,up,spin):
    P=np.array((0,0,-.3)); PV=np.array((.55,-1.2,-.3)); a,b=math.radians(spin*l),math.radians(TILT*l); Rz=np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]]); Rx=np.array([[1,0,0],[0,math.cos(b),-math.sin(b)],[0,math.sin(b),math.cos(b)]]); return Rz@Rx@(P-PV)+PV+np.array((MX*l,MY*l,up*l))
for i in range(33,49):
    k=f'{i:03d}'; o=F[k]; l=ss(-.06,1.,(i-34)/8) if i>=35 else 0; a=max(0,i-42)/6; up,spin=2.62+.18*a,11+6*a; o['dist']=str(round(float(np.interp(i,[33,42,48],[30,34.8,34.2])),3)); o['lz']=str(round(1.85*l,3))
    for q in ('lift','cz','cw','spin','up'): o.pop(q,None)
    if l>0:
        c=centre(l,up,spin); f0=np.array((0,-1.4,0)); f=f0+(c-f0)*min(1,l*1.6); o.update(lift=str(round(l,4)),cz=f'L{k}',cw=str(round(ss(0,.35,l),3)),spin=str(round(spin,3)),up=str(round(up,3)),fx=str(round(float(f[0]),3)),fy=str(round(float(f[1]),3)),fz=str(round(float(f[2]),3)))
        if 'light' in sys.argv:
            t0=time.time(); m=light(l,-48,13,up,TILT,spin,MX,MY,SIG,7_000_000); np.savez_compressed(f'data/L{k}.npz',F=m.astype(np.float16)); print(k,round(l,3),round(float(m.max()),2),round(time.time()-t0,1),'s',flush=True)
t['args']=' '.join(x if not x.startswith('tilt=') else f'tilt={TILT}' for x in t['args'].split()); t['frames']=[[k,F[k]] for k in order]; json.dump(t,open('todo/30_cast.json','w')); k=json.load(open('todo/31_kcast.json')); k['args']=t['args']; k['frames']=[['048',F['048']]]; json.dump(k,open('todo/31_kcast.json','w')); print(F['038'],F['048'])
