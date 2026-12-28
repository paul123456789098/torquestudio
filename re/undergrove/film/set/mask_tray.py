# which part of each pixel is coloured lid: same lens, same frame, no light
import os; os.environ.setdefault('SHOT','traylg')
from parts import *; import tray as Y, json
from mathutils import Quaternion
sc=reset(); Y.build(.05,0,(0,)); K=lambda n,c:(lambda m:m.done(m.n('Emission',{0:(*c,1),1:1.})))(Mat(n)); W_,G_,K_=K('mw',(1,0,0)),K('mg',(0,1,0)),K('mk',(0,0,0))
for o in list(D.objects):
    if o.type!='MESH': continue
    if o.name.startswith(('ld','lid','drop','leaves','crumbs','gobo')) and not o.name.startswith('Lp'): o.hide_render=True; continue
    m=W_ if o.name=='Lp' else G_ if o.name=='Lt' else W_ if o.name[-1]=='p' and o.name[0]=='c' and o.name[1:-1].isdigit() else G_ if o.name[-1]=='t' and o.name[0]=='c' and o.name[1:-1].isdigit() else K_
    o.data.materials.clear(); o.data.materials.append(m)
for l in [o for o in D.objects if o.type=='LIGHT']: l.hide_render=True
w=sc.world; w.node_tree.nodes['Background'].inputs[1].default_value=0.; w.node_tree.links.clear()
c=json.load(open(OUT+'/cam_tray.json'))[12]; W=2048; cam=camera((6,640,96),(6,-20,6),42,5.6,(Y.CX,28,0),W,int(W*9/16)); p=np.array(c['p']); M=Matrix([[*B(np.array(c['r']))],[*B(np.array(c['u']))],[*B(-np.array(c['f']))]]).transposed(); cam.location=Vector(B(p)); cam.rotation_quaternion=M.to_quaternion(); cam.data.dof.focus_distance=c['s']; cam.data.dof.aperture_fstop=c['a']/1000
sc.cycles.max_bounces=0; sc.cycles.filter_width=1.5; out(OUT+'/tray_mask.exr',48,0.,denoise=False); log('ok')
