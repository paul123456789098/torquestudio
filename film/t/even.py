import sys,os
for n_ in ('desk','props','docs'): exec(compile(open('/home/claude/film/bl/%s.py'%n_).read(),n_,'exec'))
sc=start(96,54,48,denoise=False); docs(); SUN=[o for o in bpy.data.objects if o.type=='LIGHT' and o.lightgroup=='sun']; SKY=[o for o in bpy.data.objects if (o.type=='LIGHT' and o.lightgroup=='sky') or o.name.startswith('pane')]; WB=bpy.context.scene.world.node_tree.nodes['Background'].inputs[1]; WK=WB.default_value
sys.path.insert(0,'/home/claude/film'); from grade import load,comb
for w in ('sky','sun'):
    for o in SUN: o.hide_render=w=='sky'
    for o in SKY: o.hide_render=w=='sun'
    WB.default_value=WK if w=='sky' else 0.
    for x,y in ((700,300),(2120,430),(2120,150),(3140,430),(4170,430),(5020,430),(5020,680)):
        c=above(x,y,120); shoot('/tmp/n/d/ev.exr'); q=comb(load('/tmp/n/d/ev.exr')); print('EV',w,x,y,np.round(np.median(q.reshape(-1,3),0),3),flush=True)
