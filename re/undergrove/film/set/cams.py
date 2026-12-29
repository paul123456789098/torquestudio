# camera of every frame, straight from the marks (no scene needed)
import json,math,sys,re
import numpy as np
from parts import *
import take1 as T1
O=OUT
def rec(p,t,up,a,s): p,t=np.array(p,float),np.array(t,float); f=nz((t-p)[None])[0]; r=nz(np.cross(f,np.array(up,float))[None])[0]; u=np.cross(r,f); R=lambda v:[round(float(x),6) for x in v]; return dict(p=[round(float(x),4) for x in p],r=R(r),u=R(u),f=R(f),a=round(float(a),3),s=round(float(s),3))
def fd(p,t,foc): p,t=np.array(p,float),np.array(t,float); f=nz((t-p)[None])[0]; return float((np.array(foc,float)-p)@f)
PL=json.load(open('plan.json'))
for nm,at in(('t1@',PL['t1']),('t1',None)):
    us,L=T1.flow_steps(T1.N1,at); o=[]
    for u in us: k=T1.track(u)[0]; o.append(rec(k[1:4],k[4:7],(0,1,0),k[7],fd(k[1:4],k[4:7],[0,k[2]*.6+k[5]*.4,k[8]])))
    json.dump(o,open(O+f'/cam_{nm}.json','w'))
json.dump([[round(float(x),4) for x in T1.track(u)[0]] for u in us],open(O+'/track_t1.json','w'))
src=open('takes.py').read(); a=src.index("    def spline("); b=src.index("    lens=42."); ns={}; exec('import numpy as np\n'+'\n'.join(l[4:] for l in src[a:b].splitlines()),ns); spline=ns['spline']
K=eval(re.search(r"K=(\[\(0,-9,88.*?\)\])",src).group(1)); [json.dump([(lambda k:rec(k[1:4],k[4:7],(0,1,0),11.,fd(k[1:4],k[4:7],(13,k[2]-6,3))))(spline(K,f)) for f in T_],open(O+f'/cam_{nm}.json','w')) for nm,T_ in(('cave',range(20)),('cave@',PL['cave']))]
json.dump([rec((3,-11,176),(8,-3.5,0),(0,1,0),9.,fd((3,-11,176),(8,-3.5,0),(13,-10,3)))],open(O+'/cam_under.json','w'))
V=118.; K=eval(re.search(r"K=(\[\(0,V-6.*?\)\])",src).group(1)); [json.dump([(lambda k:rec(k[1:4],k[4:7],(0,1,0),2.8,fd(k[1:4],k[4:7],(V,150,24))))(spline(K,f)) for f in T_],open(O+f'/cam_{nm}.json','w')) for nm,T_ in(('cellar',range(13)),('cellar@',PL['cellar']))]
import row as R; c4=R.STEP*2
for nm,T_ in(('row',range(57)),('row@',PL['row'])):
    o=[]
    for f in T_:
        i=(f-4)/10.
        if i<=4: p,t=R.rig(i); o.append(rec(p,t,(0,1,0),3.2,fd(p,t,R.STEP*(i-2)+np.array([-8,80,26]))))
        else:
            p,t=R.rig(4.); e=(f-44)/12.; ks=re.search(r"K=(\[\(0,\*o,\*t.*?\)\]); k=spline\(K,e\)",src).group(1); K=eval(ks,dict(o=p,t=t,c4=c4)); k=spline(K,e); o.append(rec(k[1:4],k[4:7],k[7:10],3.2+2.4*min(1,e*1.4),fd(k[1:4],k[4:7],c4+np.array([0,80+72*min(1,e*1.6),26*(1-min(1,e*1.6))]))))
    json.dump(o,open(O+f'/cam_{nm}.json','w'))
import tray as Y; x,z=Y.SLOTS[4]; K=eval(re.search(r"K=(\[\(0,x,140.*?\)\])",src).group(1),dict(x=x,z=z)); [json.dump([(lambda k:rec(k[1:4],k[4:7],k[7:10],5.6,fd(k[1:4],k[4:7],(k[1],29,k[3]-20))))(spline(K,f)) for f in T_],open(O+f'/cam_{nm}.json','w')) for nm,T_ in(('tray',range(13)),('tray@',PL['tray']))]
json.dump([rec((-98,40,560),(-98,92,0),(0,1,0),2.8,fd((-98,40,560),(-98,92,0),(0,70,18)))],open(O+'/cam_dusk.json','w')); print({n:len(json.load(open(f'{O}/cam_{n}.json'))) for n in('t1','cave','under','cellar','row','tray','dusk')})
