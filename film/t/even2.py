import sys,os
for n_ in ('desk','props','desk2'): exec(compile(open('/home/claude/film/bl/%s.py'%n_).read(),n_,'exec'))
sc=start(96,54,64,denoise=False); desk2(); SUN=[o for o in bpy.data.objects if o.type=='LIGHT' and o.lightgroup=='sun']; SKY=[o for o in bpy.data.objects if (o.type=='LIGHT' and o.lightgroup=='sky') or o.name.startswith('pane')]; WB=bpy.context.scene.world.node_tree.nodes['Background'].inputs[1]; WK=WB.default_value
print('EV',[(o.name,o.location[:],o.data.energy,o.data.size,o.data.size_y) for o in SUN+SKY if o.type=='LIGHT'])
sys.path.insert(0,'/home/claude/film'); from grade import load,comb
for w in ('sky','sun'):
    for o in SUN: o.hide_render=w=='sky'
    for o in SKY: o.hide_render=w=='sun'
    WB.default_value=WK if w=='sky' else 0.
    for x,y in ((400,540),(550,1200),(900,2100),(900,2700),(500,3200)):
        c=above(x,y,120); shoot('/tmp/n/d/ev.exr'); q=comb(load('/tmp/n/d/ev.exr')); print('EV',w,x,y,np.round(np.median(q.reshape(-1,3),0),3),flush=True)
