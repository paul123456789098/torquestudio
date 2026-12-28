# the stand itself, seen straight on: five moments of every seat, each light on its own layer. in the browser any seat can be any of them
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
_here=os.path.dirname(os.path.abspath(__file__)); _s=open(_here+'/film_b.py').read().split("LIST=[int(q)")[0]; exec(compile(_s,_here+'/film_b.py','exec'))
from night import masts, TW
for o in list(s.objects):
    if o.name.startswith(('ballslive','heroballs')): bpy.data.objects.remove(o)
for o in list(s.objects):
    if o.name.startswith(('lamps',)) : pass
SL=[o for o in s.objects if o.type=='LIGHT'][0]; SL.lightgroup='sun'; s.world.lightgroup='sky'
lm_=masts(s,K,(),(1,1,1,1))
for a_,e_ in lm_: a_.lightgroup='masts'
az2,el2=math.radians(P.get('az2',197)),math.radians(P.get('el2',10)); S2=sun(-np.array([math.cos(az2)*math.cos(el2),math.sin(az2)*math.cos(el2),math.sin(el2)]),P['sunk'],(1,1,1),.6); S2=S2 or [o for o in s.objects if o.type=='LIGHT' and o is not SL and o.data.type=='SUN'][0]; S2.lightgroup='dawn'
cam.data.lens=29; aim(cam,(*PC[:2],P.get('lens',29),PC[3],PC[4])); s.render.use_motion_blur=False; cam.data.dof.use_dof=False
AMT=[0,.46,.67,.84,1.0]
# which seat is behind every pixel
v0=np.zeros((n,3),'f'); v0[ok]=np.c_[(col[ok]+1)/256.,(row[ok]+1)/256.,np.ones(ok.sum())]
for o in s.objects:
    if o.type=='MESH' and 'var' in o.data.attributes:
        a=o.data.attributes['var']; a.data.foreach_set('vector',(v0 if len(a.data)==n and o.name.startswith(('panslive','seats')) else np.zeros((len(a.data),3),'f')).ravel()); o.data.update()
m=M('ids'); at=m.t.nodes.new('ShaderNodeAttribute'); at.attribute_type='INSTANCER'; at.attribute_name='var'; e=m.n('Emission',{'Color':at.outputs['Color'],'Strength':1.}); m.t.links.new(e.outputs[0],m.out.inputs['Surface']); s.view_layers[0].material_override=m.m
w=bpy.data.worlds.new('k'); s.world=w; w.use_nodes=True; w.node_tree.nodes.clear()
for o in list(s.objects):
    if o.type=='LIGHT': bpy.data.objects.remove(o)
c=s.cycles; c.samples=1; c.use_adaptive_sampling=False; c.use_denoising=False; c.pixel_filter_type='BOX'; c.filter_width=.01; c.max_bounces=0; im=s.render.image_settings
if hasattr(im,'media_type'): im.media_type='IMAGE'
im.file_format='OPEN_EXR'; im.color_depth='32'; im.color_mode='RGB'; im.exr_codec='ZIP'; s.view_settings.view_transform='Raw'; s.view_layers[0].use_pass_mist=False
for f in (0,2,4):
    s.frame_set(f); r_=r.copy(); r_[:,0]=UP+(DN-UP)*np.where(ok,AMT[f],0); feed(pans,f,r0=r_,r1=r_); s.frame_set(f); bpy.context.view_layer.update(); s.render.filepath=f"{P['out']}{f}.exr"; bpy.ops.render.render(write_still=True); print('ID',f,flush=True)
np.savez(P['out']+'_seats.npz',P=B.P[ok],col=col[ok],row=row[ok],W=np.stack([w_[ok] for w_ in(W1,W2,W3,W4)]))
