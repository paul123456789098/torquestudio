# the corner of a house at night with one lit window; the valley shows to the left of it
import sys, os, math, time, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bpy, stage, house, mats as M
from kit import rotz
A = dict(a.split('=') for a in (globals().get('ARGS') or sys.argv[1:]) if '=' in a); W = int(A.get('w', 800)); spp = int(A.get('spp', 24)); out = A.get('o', '/tmp/s8b'); s = stage.reset(None if A.get('gpu') else False); C = s.collection
W0 = house.WIN['front']; house.cfg(win=dict(house.WIN, front=[(-3.65, .72, .92, 1.62), (-1.95, .72, .92, 1.62), (1.95, .72, .92, 1.62), (3.65, .72, .92, 1.62), (-3.35, 3.30, 1.06, 1.66), (-.9, 3.42, .88, 1.46), (1.4, 3.42, .88, 1.46), (3.65, 3.42, .88, 1.46)])); obs = house.build(lit=False, under=False)
for k in ('inner',): obs[k].hide_render = False
wx, wz = -3.35, 3.30 + .83; gl = obs['glass']; gl.pass_index = 5
bk = bpy.data.meshes.new('room'); bk.from_pydata([(wx - .9, -2.9, wz - 1.2), (wx + .9, -2.9, wz - 1.2), (wx + .9, -2.9, wz + 1.2), (wx - .9, -2.9, wz + 1.2)], [], [(0, 1, 2, 3)]); bk.materials.append(M.glow('roomg', (1., .62, .34), 1.1)); o = bpy.data.objects.new('room', bk); C.objects.link(o); L = []
l = bpy.data.lights.new('in', 'AREA'); l.size = 1.1; l.energy = 26; l.color = (1., .58, .28); q = bpy.data.objects.new('in', l); q.location = (wx, -2.85, wz + .1); q.rotation_euler = (math.radians(90), 0, 0); q.visible_camera = False; C.objects.link(q); L.append(q)
l = bpy.data.lights.new('porchl', 'POINT'); l.energy = 34; l.color = (1., .55, .24); l.shadow_soft_size = .06; q = bpy.data.objects.new('porchl', l); q.location = (-1.0, -6.6, 5.2); C.objects.link(q); stage.group('porch', [q]); stage.group('room', L + [o])
moon, d = stage.sky(-3.5 + 6, 160., .05, .22, (.62, .80, 1.), size=1.5); stage.group('sky', [moon]); s.world.lightgroup = 'sky'
cam = stage.camera((-5.05, -9.4, 4.30), (-5.05, 0, 4.30), 36., fstop=8., focus=5.7); stage.settings(W, round(W * .547), spp, bounces=6, transparent=True); stage.multi(out); stage.note(out, win=[wx, -3.7, wz, 1.06, 1.66])
