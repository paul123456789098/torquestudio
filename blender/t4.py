import sys,time; sys.path.insert(0,'/home/claude/re-spiko/blender')
import bl,coin,faces,geo,export,bpy,math,logo
from collections import defaultdict
t=time.time(); bl.reset(); mats={}; O=[]; G={}
def add(n,mn,g,grp):
    if mn not in mats: mats[mn]=bl.principled(mn)
    o=bl.obj(grp+'.'+n,export.fix_winding(g),mats[mn]); O.append(o); G[o.name]=grp
# shell shared by all four
for n,m,g in (('rimf','pol',coin.rim_front()),('beads','pol',coin.beads()),('ring','edge',coin.ring_blue()),('band','pol',coin.band()),('caps','blue',coin.caps())): add(n,m,g,'shell')
add('field','sun_eur',coin.field(),'eur'); add('porc','blue',coin.porcupine(),'eur'); add('stars','blue',coin.stars(),'eur')
W=['/home/claude/work/r/face_eur.png','/home/claude/work/r/face_usd.png','/home/claude/work/r/face_gbp.png','/home/claude/work/r/face_chf.png']
coin.face_map(W[0],[P for P,J in logo.porcupine()]+coin.star_shapes())
for w,p in zip(('usd','gbp','chf'),W[1:]):
    M,c=faces.build(w); dx=-.092 if w=='chf' else 0.
    add('field','sun_'+w,coin.field(.9 if w=='chf' else .6135),w); add('porc','redm' if w=='chf' else 'blue',coin.porcupine(dx=dx),w)
    if w!='chf':
        q=geo.Mesh(); geo.disc_grid(.612,.9,coin.zfield,14,360,q); v,f,n=q.get(); q=geo.Mesh(); q.add(v,f,n); add('floor','pol',q,w)
    for mn,g in M.items(): add(mn,mn,g,w)
    S=faces.face_shapes(w); 
    if w=='chf': S=S+[__import__('numpy').array(x.exterior.coords)[:-1] for x in c['red'].geoms]
    coin.face_map(p,S,1536,.9 if w=='chf' else .612)
bpy.context.view_layer.update(); print('built',time.time()-t,len(O),sum(len(o.data.polygons) for o in O))
# AO per face with the shell present, the other faces hidden
for w in ('eur','usd','gbp','chf'):
    for o in O: o.hide_render=G[o.name] not in (w,'shell')
    export.bake_ao([o for o in O if G[o.name]==w or (w=='eur' and G[o.name]=='shell')],64,.35)
for o in O: o.hide_render=False
import numpy as np
for o in O:
    if o.name.endswith('.floor'):
        a=o.data.color_attributes['Col']; c=np.full(len(a.data)*4,.72,np.float32); a.data.foreach_set('color',c)
O=[o for o in O if o.name not in ('gbp.field','gbp.porc','gbp.floor','gbp.blue')]
print('ao',time.time()-t); export.dump('/home/claude/work/r/coin',O,G); print('t',time.time()-t)
