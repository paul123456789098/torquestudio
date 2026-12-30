import sys; sys.path[:0]=['/home/claude/og/src','/home/claude/og/film/geo']
from kit import *; import letters as L
s=Set(); X=2.6; Y=46.; H=19.; TH=.9; HR=6.4   # the right wall is low: the garden comes over it
def txt(t,k,cap,x,z,br=.06,track=.02): g,w=L.line(t,k,cap,br,track); return translate(g,x,z),w
g,w=txt('WE POUR THE WALLS. THE SUN MAKES THE ROOMS.','sgc',1.66,0,0); print('text',w)
g=translate(g,2.6,2.5)
# left wall, seen from inside: runs away from the lens to the right of the text, so x of the sheet = y of the world. letters are cut 7 cm deep
wall=box(0,0,Y,H); slab(s,'left','sl',wall.difference(g),(-X,0,0),(0,1,0),(0,0,1),TH,uv0=(0,0),side='reveal',back=False) if False else None
# normal must look to +x: u=-y, v=z -> n=(-1..)? take u=(0,1,0), v=(0,0,1): n=(1,0,0)
slab(s,'left','sl',wall.difference(g),(-X,0,0),(0,1,0),(0,0,1),.07,side='reveal',back=False); slab(s,'left_in','ribd',g.buffer(.02),(-X-.07,0,0),(0,1,0),(0,0,1),.02,back=False)
slab(s,'right','sr',box(0,0,Y,HR),(X,Y,0),(0,-1,0),(0,0,1),.5,back=False)
boxm(s,'capL','cap',(-X-TH,0,H),(-X,Y,H+.02),faces='Z'); boxm(s,'capR','cap',(X,0,HR),(X+TH,Y,HR+.02),faces='Z')
for i in range(5): y=6.5+i*9.; boxm(s,'strut','fin',(-X,y-.24,HR-.62),(X,y+.24,HR+.0))
# floor with a rill of water that runs along the right third
rl=(.95,1.55); fl=box(-X,-6,X,Y).difference(box(rl[0],-6,rl[1],Y-3.0)); slab(s,'floor','sf',fl,(0,0,0),(1,0,0),(0,1,0),.32,uv0=(-X,-6),side='reveal',back=False); slab(s,'bed','reveal',box(rl[0]-.05,-6,rl[1]+.05,Y-2.9),(0,0,-.30),(1,0,0),(0,1,0),.05,back=False)
slab(s,'water','water',box(rl[0]-.01,-6,rl[1]+.01,Y-2.99),(0,0,-.045),(1,0,0),(0,1,0),.0,back=False,uv0=(0,0),hide='')
# end wall with the way through
door=box(-1.25,0,1.25,5.2); slab(s,'end','lw2',box(-X-.0,0,X,H).difference(door),(0,Y,0),(1,0,0),(0,0,1),3.2,uv0=(-X-9,0),side='reveal',back=False)
slab(s,'near','lw2',box(-X-20,0,X+20,H).difference(box(-X,0,X,H)),(0,0,0),(1,0,0),(0,0,1),.6,uv0=(-X-9,0),back=False)
s.save('/home/claude/og/film/geo/slit.npz')
# the floor inside the doorway, for the page only: the wall of the end is three metres thick, and the well is cut away for its first half metre
import numpy as np
_V=[];_F=[]
for x_,y0,y1,n in ((1.25,46.,49.2,8),(2.1,49.2,49.66,2)):
    k=len(_V); _V+=[(x,q,0.) for q in np.linspace(y0,y1,n+1) for x in(-x_,x_)]; _F+=[t for i in range(n) for t in((k+i*2,k+i*2+1,k+i*2+3),(k+i*2,k+i*2+3,k+i*2+2))]
_V=np.array(_V,np.float32); _F=np.array(_F,np.int32)
np.savez('/home/claude/og/film/geo/sill.npz',names=np.array(['sill|sf|0|0.0|']),V0=_V,F0=_F,U0=np.stack([_V[:,0]+2.6,_V[:,1]+6.],-1).astype(np.float32))
