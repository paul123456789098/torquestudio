FILM_BL=FILM+'/bl'
for n_ in ('desk','props','desk2'): exec(compile(open(FILM_BL+'/%s.py'%n_).read(),n_,'exec'))
sc=start(2560,1440,256); sc.cycles.adaptive_threshold=.007; desk2(); SUN=[o for o in bpy.data.objects if o.type=='LIGHT' and o.lightgroup=='sun']; SKY=[o for o in bpy.data.objects if (o.type=='LIGHT' and o.lightgroup=='sky') or o.name.startswith('pane')]; WB=bpy.context.scene.world.node_tree.nodes['Background'].inputs[1]; WK=WB.default_value; c=tile2(0)
def lamp(u):
    k=int(u)
    for o in SUN: o.hide_render=k%2==0
    for o in SKY: o.hide_render=k%2==1
    WB.default_value=WK if k%2==0 else 0.; c.location=(756/PX,-(TH_*(k//2+.5)-10)/PX,120)
FINISHED=roll('desk6',[(k,k) for k in (4,5,6,7)],lamp,c,left=left)
