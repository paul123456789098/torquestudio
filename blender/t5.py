import sys,time; sys.path.insert(0,'/home/claude/re-spiko/blender')
import bl,props,export,bpy,math
t=time.time(); bl.reset(); mats={}
P=props.build('/home/claude/work/r/everett-bold.ttf','/home/claude/work/old/logo.svg'); print('built',time.time()-t); O=[];G={}
for p in P:
    for mn,g in p.M.items():
        if not g.f: continue
        if mn not in mats: mats[mn]=bl.principled(mn)
        o=bl.obj(p.name+'.'+mn,export.fix_winding(g),mats[mn]); o.location=p.pivot; O.append(o); G[o.name]=p.name
bpy.context.view_layer.update(); 
for n in dict.fromkeys(G.values()): print(n,sum(len(o.data.polygons) for o in O if G[o.name]==n))
if '--ao' in sys.argv:
    for n,dist in (('sleeve',.6),('slot',.3),('wheel',.35),('rack',.3),('rackend',.3),('winA',.8),('winB',.8),('word',.6),('porc',.35)):
        for o in O: o.hide_render=G[o.name]!=n or o.name.endswith('.ink')
        export.bake_ao([o for o in O if G[o.name]==n and not o.name.endswith('.ink')],96,dist); print('ao',n,round(time.time()-t))
    for o in O: o.hide_render=False
export.dump('/home/claude/work/r/props',O,G,{'porc.porc':props.porc_weights}); print('t',time.time()-t)
