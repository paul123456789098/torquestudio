"""Vertex AO for every metal part: alone (exploded view) and inside the assembled wheel. Stored as npz per part."""
import sys,os; SRC=os.path.abspath('hero.py'); exec(open('hero.py').read())
def vbake(o,spp,dist):
    sc=bpy.context.scene; sc.cycles.samples=spp; sc.world.light_settings.distance=dist; me=o.data
    if 'ao' not in me.color_attributes: me.color_attributes.new('ao','FLOAT_COLOR','POINT')
    me.color_attributes.active_color=me.color_attributes['ao']
    for q in bpy.context.selected_objects: q.select_set(False)
    o.select_set(True); bpy.context.view_layer.objects.active=o; t=time.time(); bpy.ops.object.bake(type='AO',target='VERTEX_COLORS'); a=np.empty(len(me.vertices)*4,np.float32); me.color_attributes['ao'].data.foreach_get('color',a); print('AO',o.name,len(me.vertices),round(time.time()-t,1),flush=True); return a.reshape(-1,4)[:,0]
if __name__=='__main__':
    # light unit check
    reset(False,64); l=area('t',(0,0,10),(1,1),100,(1,1,1),(0,0,0)); m=M('w'); m.N.remove(m.b); d=m.n('ShaderNodeBsdfDiffuse',i={'Color':(1,1,1,1)}); m.L.new(d.outputs[0],m.N['Material Output'].inputs[0]); mesh('p',[(-.1,-.1,0),(.1,-.1,0),(.1,.1,0),(-.1,.1,0)],[(0,1,2,3)],None,m)
    bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value=0; c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=.1; o=bpy.data.objects.new('c',c); bpy.context.scene.collection.objects.link(o); o.location=(0,0,1); bpy.context.scene.camera=o
    s=bpy.context.scene; s.render.resolution_x=s.render.resolution_y=8; s.render.image_settings.file_format='OPEN_EXR'; s.render.filepath='/tmp/u.exr'; bpy.ops.render.render(write_still=True); im=bpy.data.images.load('/tmp/u.exr'); a=np.array(im.pixels[:]); print('UNIT radiance for 100W 1m2 =',float(a[0]*math.pi*100))
    out={}
    for asm in(0,1):
        reset(False,16); P=parts(); T=np.load('tyre.npz'); blk=M('b'); x=PITCH
        if asm: mesh('tyre2',T['ov']*.001,T['of'],T['on'],blk,(x,0,AX)); mesh('tyre2i',T['iv']*.001,T['if_'],T['in_'],blk,(x,0,AX))
        O={}
        for n in('rim','nut','axle','disc','bell','bobbins','caliper'):
            a=P[n]; O[n]=mesh(n,a[1],a[3],a[2],blk,(x,0,AX) if asm else (list(P).index(n)*2.,0,AX))
        for n,o in O.items(): out[f'{n}_{asm}']=vbake(o,48,.35 if asm else .16)
    for n in('plate','lamp'):
        reset(False,16); a=parts()[n]; o=mesh(n,a[1],a[3],a[2],M('b')); out[f'{n}_0']=vbake(o,48,.2)
    np.savez_compressed('ao.npz',**{k:v.astype(np.float16) for k,v in out.items()})
