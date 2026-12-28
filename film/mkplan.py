import json,numpy as np
def order(n):          # first a coarse take of the whole, then finer and finer
    seen=[];st=8
    while st>=1:
        seen+=[i for i in list(range(0,n,st))+[n-1] if i not in seen]; st//=2
    return list(dict.fromkeys(seen))
S1=[round(float(x),2) for x in np.arange(-345.,2426.,19.6)]
def pas(n,st,prev=None): f=[i for i in list(range(0,n,st))+[n-1]]; g=set() if prev is None else set(list(range(0,n,prev))+[n-1]); return [i for i in dict.fromkeys(f) if i not in g]
N2=97+58
def exit_(f): return dict(name='exit',module='exit',tag='f',frames=f,s=S1,w=1920,h=1080,spp=36)
def drop_(f): return dict(name='drop',module='drop',tag='f',frames=f,w=1920,h=1080,spp=36)
N3=91; U3=[round(float(x),5) for x in np.linspace(0,1,N3)]
def fall_(f): return dict(name='fall',module='fall',tag='f',frames=f,u=U3,w=1920,h=1080,spp=40)
AN=[round(float(x),2) for x in np.arange(-100,100.1,5)]; IDS=['nulla','kastel','vitrine','grava','parapet','subject']
def turn_(i,f): return dict(name='turn_'+i,module='turn',tag='f',frames=f,a=AN,id=i,w=1600,h=900,spp=36)
def drop_(f): return dict(name='drop2',module='drop',tag='f',frames=f,w=1920,h=1080,spp=36)
E1=len(S1)
P=[exit_(pas(E1,2)),drop_(pas(N2,8)),drop_(pas(N2,4,8)),drop_(pas(N2,2,4)),fall_(pas(N3,2))]+[turn_(i,list(range(0,41,4))) for i in IDS]+[turn_(i,list(range(2,41,4))) for i in IDS]+[drop_([f for f in range(1,97,2)])]+[turn_(i,list(range(1,41,2))) for i in IDS]+[fall_(pas(N3,1,2)),exit_(pas(E1,1,2)),drop_(pas(N2,1,2))]
json.dump(P,open('plan.json','w')); print(len(S1),[len(p['frames']) for p in P])
