"""White cyc studio as a photographer would build it round polished metal: big soft key, tall strips, black flags, one brand-blue card.
Object stands at the origin on a white table (z=-1 is the table for a unit coin). Camera looks from -Y."""
import bpy, bl, math
from mathutils import Vector
def softcard(name,loc,size,target=(0,0,0),col=(1,1,1),k=1.,edge=.25,grad=0.,cam=True):
    """emissive card whose edge falls off, optionally graded top to bottom"""
    bpy.ops.mesh.primitive_plane_add(size=1); o=bpy.context.object; o.name=name; o.scale=(size[0],size[1],1); o.location=loc
    o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('Z','Y').to_euler()
    m=bpy.data.materials.new(name); m.use_nodes=True; t=bl.NT(m); t.N.remove(t.b)
    uv=t.n('TexCoord').outputs['Generated']; x,y,z=t.xyz(uv)[0:3]
    def fall(v):
        a=t.mapr(v,0,edge,0,1); a.node.interpolation_type='SMOOTHSTEP'; b=t.mapr(v,1,1-edge,0,1); b.node.interpolation_type='SMOOTHSTEP'; return t.math('MULTIPLY',a,b)
    f=t.math('MULTIPLY',fall(x),fall(y))
    if grad: f=t.math('MULTIPLY',f,t.mapr(y,0,1,1-grad,1))
    e=t.n('Emission'); e.inputs[0].default_value=(*col,1); t.L.new(t.math('MULTIPLY',f,k),e.inputs[1])
    tr=t.n('BsdfTransparent'); mx=t.n('MixShader'); t.L.new(f,mx.inputs[0]); t.L.new(tr.outputs[0],mx.inputs[1]); t.L.new(e.outputs[0],mx.inputs[2]); t.L.new(mx.outputs[0],t.out.inputs[0])
    o.data.materials.append(m); o.visible_camera=cam; o.visible_shadow=False; return o
def build(table=-1.0, room=True):
    sc=bpy.context.scene; w=sc.world or bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.80,.86,1,1); w.node_tree.nodes['Background'].inputs[1].default_value=.0
    wall=bl.principled('wall',(.82,.83,.85),0,.9)
    if room:
        bpy.ops.mesh.primitive_cube_add(size=1,location=(0,-1,4.2)); o=bpy.context.object; o.scale=(17,19,11.4); o.name='room'; o.data.materials.append(wall)
        for p in o.data.polygons: p.flip()
        bpy.ops.mesh.primitive_plane_add(size=1,location=(0,-1,table)); o=bpy.context.object; o.scale=(16.9,18.9,1); o.name='table'; o.data.materials.append(bl.principled('table',(.90,.91,.93),0,.55))
    C=[]
    C.append(softcard('key',(-4.2,-3.6,6.2),(5.6,4.2),k=9.,edge=.30))              # large overhead key, front left
    C.append(softcard('window',(-6.2,-6.4,1.7),(2.3,5.2),(0,0,.4),k=6.5,edge=.16,grad=.45))     # tall window left of camera
    C.append(softcard('strip',(6.0,-3.4,1.5),(.95,6.4),(0,0,.3),k=11.,edge=.30))     # strip right
    C.append(softcard('rimL',(-5.2,4.6,2.2),(1.1,6.0),(0,0,.2),k=9.,edge=.30))      # rim from behind left
    C.append(softcard('rimR',(5.4,4.8,2.6),(2.6,5.0),(0,0,.2),k=5.5,edge=.35))
    C.append(softcard('blue',(3.4,-7.6,.4),(3.6,3.4),(0,0,0),col=(.05,.20,1.0),k=1.7,edge=.40)) # brand blue bounce, front right
    C.append(softcard('flagC',(.2,-7.9,2.0),(3.2,7.2),(0,0,.4),col=(.004,.008,.03),k=1.,edge=.22)) # the dark behind the camera
    C.append(softcard('flagL',(-7.4,-1.2,1.2),(3.0,7.0),(0,0,.3),col=(.004,.006,.02),k=1.,edge=.25))
    C.append(softcard('flagR',(7.6,.9,1.4),(3.4,7.5),(0,0,.3),col=(.003,.006,.02),k=1.,edge=.25))
    C.append(softcard('flagT',(1.9,.2,7.6),(3.6,5.2),(0,0,0),col=(.004,.008,.03),k=1.,edge=.30))
    return C
def pano(path,w=2048,spp=96,loc=(0,0,0),gpu=False):
    c=bpy.data.cameras.new('pano'); c.type='PANO'
    try: c.panorama_type='EQUIRECTANGULAR'
    except Exception: c.cycles.panorama_type='EQUIRECTANGULAR'
    o=bl.link(bpy.data.objects.new('pano',c)); o.location=loc; o.rotation_euler=(math.radians(90),0,0); bpy.context.scene.camera=o
    sc=bl.setup(w,w//2,spp,gpu=gpu); sc.cycles.max_bounces=6; sc.render.image_settings.file_format='OPEN_EXR'; sc.render.image_settings.color_depth='16'; sc.render.image_settings.exr_codec='DWAA'
    sc.render.image_settings.color_mode='RGB'; bl.render(path); sc.render.image_settings.file_format='PNG'
