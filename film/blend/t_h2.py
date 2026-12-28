import sys, math; sys.path.insert(0, '/home/claude/film/bl')
import bpy, stage, house, mats
s = stage.reset(False)
def put(obs, x, y, yaw=0):
    e = bpy.data.objects.new('e', None); s.collection.objects.link(e); [setattr(o, 'parent', e) for o in obs.values()]; e.location = (x, y, .78); e.rotation_euler = (0, 0, yaw)
house.cfg(**house.CABIN); put(house.build(grip=.62), -16, 0, .3); house.cfg(); put(house.build(), 0, 0, 0.2); house.cfg(**house.WING); put(house.build(porch=False, door=False, grip=0, chim=True), 26, 0.6, 0.0); house.cfg(); put(house.build(grip=1.25), 17.4, 0, 0.)
gm = bpy.data.meshes.new('gr'); gm.from_pydata([(-300, -300, 0), (300, -300, 0), (300, 300, 0), (-300, 300, 0)], [], [(0, 1, 2, 3)]); gm.materials.append(mats.flat('soil', (.10, .11, .05))); s.collection.objects.link(bpy.data.objects.new('gr', gm))
stage.sky(15, -142, .10, 4.); stage.camera((4, -60, 5), (4, 0, 5), 40); stage.settings(1100, 380, 16); stage.shoot('/tmp/h2.png')
