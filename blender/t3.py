import sys,time; sys.path.insert(0,'/home/claude/re-spiko/blender')
import bl,movement,export,bpy,math
t=time.time(); bl.reset(); mats={}
P=movement.build('/home/claude/work/r/everett-bold.ttf'); print('built',time.time()-t); O=[];G={}
for p in P:
    for mn,g in p.M.items():
        if not g.f: continue
        if mn not in mats: mats[mn]=bl.principled(mn)
        o=bl.obj(p.name+'.'+mn,export.fix_winding(g),mats[mn]); o.location=p.pivot; O.append(o); G[o.name]=p.name
bpy.context.view_layer.update(); print('objects',len(O),sum(len(o.data.polygons) for o in O),sorted(mats)); 
S=[o for o in O if G[o.name]=='mv']; 
if '--ao' in sys.argv: export.bake_ao(O,64,.35); print('ao',time.time()-t)
export.dump('/home/claude/work/r/movement',O,G); print('t',time.time()-t)
