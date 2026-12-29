# measures how bright the label of the hero jar is in every raw frame -> lab.json
import sys,json,glob,os; sys.path.insert(0,'/home/claude/work/film')
import numpy as np; from look import load; from comp import loada; from grade import _m
from concurrent.futures import ProcessPoolExecutor
M='/home/claude/work/film/mac/'
def lab(q):
    n,f,p,m=q; a=loada(p)[0] if n=='v' else load(p); h,w=a.shape[:2]; m=np.array(m,float); z=.40; y0=-.41; W=m[13]*y0+m[14]*z+m[15]; x=((m[1]*y0+m[2]*z+m[3])/W*.5+.5)*w; y=(.5-(m[5]*y0+m[6]*z+m[7])/W*.5)*h; r=max(6,int(w*.02)); x,y=int(x),int(y); b=a[max(0,y-r):max(0,y+r),max(0,x-r):max(0,x+r)]; return round(float((b@np.array([.2126,.7152,.0722])).mean()),4) if b.size>30 else None
if __name__=='__main__':
    P=json.load(open('sel_p.json')); out={}; J=[]
    for up in ('','p_'):
        mv=json.load(open('/home/claude/work/src2/%s_v.json'%('p' if up else 'm')))
        for n,fr,ds in (('s',range(36,53),['psh'] if up else ['s1']),('l',range(0,31),['pln3','pln'] if up else ['ln2']),('v',[0,1,2,3,4,5,6,7,8,9,10,11,12]+list(range(192,209)),['pb'] if up else ['v2'])):
            for f in fr:
                p=[M+d+'/%04d.exr'%f for d in ds if os.path.exists(M+d+'/%04d.exr'%f)]
                if p: J.append((up+n,(n,f,p[0],list(_m(up+n,f)) if n!='v' else mv[f]['m'])))
    with ProcessPoolExecutor(2) as ex:
        for (k,q),L in zip(J,ex.map(lab,[q for _,q in J])):
            if L: out.setdefault(k,{})[q[1]]=L
    json.dump(out,open('lab.json','w')); print({k:list(v.items()) for k,v in out.items()})
