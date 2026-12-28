# builds every part and writes GLBs. Used by the container (geometry) and by the bake jobs (same geometry, same UV2).
import sys,os
from lib import *
import rack,bed,units
from mathutils import noise
SIM=os.environ.get('SONDE_SIM') or (os.path.expanduser('~/claude-blend/assets/re_sonde/sim/') if os.path.isdir(os.path.expanduser('~/claude-blend')) else '/home/claude/work/bl/sim/')
def plug():
    """LC uniboot plug, y=0 is the faceplate, the cable leaves at y=-41"""
    G=Group('plug')
    G.add(box(10.4,16,7.6,.7,2,(0,-6.2,0)),'ceramic'); G.add(box(11.4,9,8.6,1.0,3,(0,-14.5,0)),'ceramic')
    for s in(1,-1):
        G.add(box(2.9,12.5,1.1,.35,2,(s*2.7,-8.6,4.9)),'ceramic',tr()@Matrix.Rotation(-.07,4,'X')); G.add(box(3.4,3.2,1.6,.4,2,(s*2.7,-14.6,5.6)),'ceramic')
    pr=[(4.6,-18.6),(4.7,-20.2),(4.2,-21)]
    for i in range(7): y=-21.4-i*2.7; r=4.1-i*.24; pr+=[(r,y),(r,y-1.5),(r-.62,y-1.8),(r-.62,y-2.4)]
    pr+=[(2.45,-41),(1.95,-41.2)]
    G.add(lathe(pr,28,'Y',caps=False),'white'); return G.build()
def lightmap_uv(o,angle=66,margin=.0015):
    """UV2: smart projection, packed, for light"""
    me=o.data; me.uv_layers.active=me.uv_layers['UV2']
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT')
    bpy.ops.uv.smart_project(angle_limit=math.radians(angle),island_margin=margin,area_weight=0,correct_aspect=False,scale_to_bounds=False); bpy.ops.object.mode_set(mode='OBJECT')
    me.uv_layers.active=me.uv_layers['UVMap']
def grid_uv2(o,pad=.012):
    me=o.data; a=me.uv_layers['UVMap'].data; b=me.uv_layers['UV2'].data
    for x,y in zip(a,b): y.uv=(pad+x.uv[0]*(1-2*pad),pad+x.uv[1]*(1-2*pad))
def bedroom():
    """returns the parts of the room; local origin = bottom of the bed unit"""
    R={}; bed.mats()
    G=bed.room(); R['room']=G.build(); G=Group('props'); bed.furniture(G,False); R['props']=G.build(); R['globe']=bed.lamp_globe()
    for tag,mor in(('N',False),('M',True)):
        G=Group('duvet'+tag); G.add(bed.thicken(bed.from_grid(SIM+('dm.bin' if mor else 'dn.bin')),4.4,3 if mor else 1),'duvet'); R['duvet'+tag]=G.build(angle=75)
        G=Group('pillow'+tag); G.add(bed.pillow(-66,6,bed.TZ+6,72,48,17,math.pi/2-.06,1.7,(.1,-.05,3.2,.35) if not mor else (.0,-.05,5.2,.22)),'pillow'); R['pillow'+tag]=G.build(angle=80)
    G=Group('sock'); bed.sock(G); R['sock']=G.build(angle=80)
    G=Group('mug'); bed.mug(G); R['mug']=G.build()
    return R
def uvs(R):
    for n in('room','props'): lightmap_uv(R[n])
    for n in('duvetN','duvetM'): grid_uv2(R[n])
    for n in('pillowN','pillowM','sock','mug','globe'): lightmap_uv(R[n],80,.01)
def all_parts():
    reset(); rack.materials(); units.mats(); mat('white',(.80,.79,.76),0,.4); mat('ceramic',(.72,.69,.60),0,.35)
    P={'shell':rack.shell(),'blade':rack.blade(),'clock':rack.clock(),'ledger':rack.ledger(),'bedframe':rack.bedframe(),'plug':plug()}
    f=os.path.join(os.path.dirname(os.path.abspath(rack.__file__)),'SGX.ttf'); P['d4']=rack.digit('4',f); P['d0']=rack.digit('0',f)
    B=bedroom(); uvs(B); P.update(B)
    Q={'panel':units.panel(),'ringA':units.ringhandle('ringA','cream'),'ringB':units.ringhandle('ringB','ink'),'toggle':units.toggle(),'fcap':units.fcap(),'key':units.key(),'keytag':units.keytag(),'drawer':units.drawer(),'lid':units.lid(),'bay':units.bay(7),'blank1':units.blank(1,'blank1'),'blank2':units.blank(2,'blank2'),'blank3':units.blank(3,'blank3'),'blank4':units.blank(4,'blank4'),'spans':units.spans(),'rail1':units.rail1(),'plan2':units.plan(2,'plan2'),'plan3':units.plan(3,'plan3'),'slot':units.slot()}
    return P,Q
def glb(objs,path):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs.values(): o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=path,export_format='GLB',use_selection=True,export_apply=True,export_yup=True,export_materials='EXPORT',export_animations=False,export_normals=True,export_texcoords=True,export_tangents=False)
    print('GLB',path,os.path.getsize(path)//1024,'KB')
if __name__=='__main__':
    P,Q=all_parts(); glb(P,'/home/claude/work/bl/s1.glb'); glb(Q,'/home/claude/work/bl/s2.glb')
    dg=bpy.context.evaluated_depsgraph_get(); print({n:(lambda m:(m.calc_loop_triangles(),len(m.loop_triangles))[1])(o.evaluated_get(dg).data) for n,o in {**P,**Q}.items()})
