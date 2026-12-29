# where every token is at every moment: what the page needs to move them smoothly between two frames
import sys,os,json; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
import numpy as np, film as FI, moves as MV
F=FI.open_set(rain=60,coins=True,table=True,faq=False)
cx=[[float(v) for v in (x,y,z,T,dr)] for x,y,z,q0,T,ax,sp,dr,o in F.cx]; U=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'frames.json')))['CG']; import coins as CN
from mathutils import Vector
# which way every token faces in every frame, as the film itself puts it
N=[]
for u in U:
    t=max(0,(u-.10)/.90)*128; CN.show(F,F.coins,t); N.append([(*(o.rotation_quaternion@Vector((0,0,1))),*o.location,0. if o.hide_render else 1.) for o in list(F.coins)+[c[-1] for c in F.cx]])
np.savez('/home/claude/film/coins_page.npz',p=F.cp[...,:3],ct=np.array(F.ct,float),cx=np.array(cx,float),n=np.array(N,np.float32)); print('extra',len(cx),'shown',int((np.array(F.ct)<1e8).sum()),np.array(N).shape,flush=True)
