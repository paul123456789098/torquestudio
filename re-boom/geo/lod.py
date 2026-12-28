"""light versions of every object, built by the same generators with fewer steps; AO is taken from the dense mesh"""
import sys,os,numpy as np;sys.path.insert(0,'.')
import lib
from lib import Q
from scipy.spatial import cKDTree
HI='../assets/mesh/'
def ao(d):
    for f in sorted(os.listdir(d)):
        if not f.endswith('.npz'): continue
        l=dict(np.load(d+f));h=np.load(HI+f);A=h['AO'] if 'AO' in h else np.ones(len(h['P']),np.float32);out=np.ones(len(l['P']),np.float32)
        for g in np.unique(l['G']):
            m=l['G']==g;k=(h['G']==g) if (h['G']==g).any() else np.ones(len(h['P']),bool)
            t=cKDTree(np.c_[h['P'][k],h['N'][k]*.03]);dist,i=t.query(np.c_[l['P'][m],l['N'][m]*.03],k=4);w=1/(dist+1e-4);out[m]=(A[k][i]*w).sum(1)/w.sum(1)
        l['AO']=out;np.savez(d+f,**l)
def build(d,**q):
    os.makedirs(d,exist_ok=True)
    for k,v in q.items(): setattr(Q,k,v)
    import importlib,objects,tray
    objects.OUT=d;tray.OUT=d
    objects.shell();objects.badge();objects.coins();objects.chip();objects.plaque();objects.panel();tray.tray();tray.gland()
    src=open('letters.py').read().replace("'../assets/mesh/{ch}.npz'","'"+d+"{ch}.npz'");exec(compile(src,'letters','exec'),{'__name__':'x'})
    ao(d)
if __name__=='__main__':
    # l: moving frames, m: small or many
    build('../assets/lod_l/',lod=True,arc=.36,ang=2.9,len=6.,rev=.40,edge=15,corner=3,rows=.40)
    build('../assets/lod_s/',lod=True,arc=.22,ang=6.5,len=8.,rev=.18,edge=8,corner=2,rows=.25)
    import objects;objects.OUT='../assets/lod_x/';os.makedirs(objects.OUT,exist_ok=True);objects.plaque_far();ao(objects.OUT)
