import sys,time; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from paths import font,out,LOGO
import bl,movement,export,bpy,math
t=time.time(); bl.reset(); mats={}
P=movement.build(font()); print('built',time.time()-t); O=[];G={}
for p in P:
    for mn,g in p.M.items():
        if not g.f: continue
        if mn not in mats: mats[mn]=bl.principled(mn)
        o=bl.obj(p.name+'.'+mn,export.fix_winding(g),mats[mn]); o.location=p.pivot; O.append(o); G[o.name]=p.name
bpy.context.view_layer.update(); print('objects',len(O),sum(len(o.data.polygons) for o in O),sorted(mats)); 
S=[o for o in O if G[o.name]=='mv']; 
T=[o for o in O if o.name.split('.')[-1] in ('print','ink')]; print('text',[o.name for o in T])
if '--ao' in sys.argv:
    for o in T: o.hide_render=True
    export.bake_ao([o for o in O if o not in T],64,.35); print('ao',time.time()-t)
export.dump(out('movement'),O,G); print('t',time.time()-t)
