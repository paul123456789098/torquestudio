# a print pegged to a line under warm bulbs; blank, the page puts the faces on it
import sys, os, math, time, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bpy, stage, mats as M
from kit import Batch, rotx, roty, rotz, material
from props import circ
from mathutils import Matrix
A = dict(a.split('=') for a in (globals().get('ARGS') or sys.argv[1:]) if '=' in a); W = int(A.get('w', 500)); spp = int(A.get('spp', 32)); v = int(A.get('v', 0)); out = A.get('o', '/tmp/s7c%d' % v); what = A.get('what', 'card')
s = stage.reset(False); C = s.collection; g = np.random.default_rng(3 + v)
if what == 'card':
    CW, CH = .30, .385; m, t, b = material('card'); n = t.sep(M.tx(t, 'noise', t.uv(2.4, 2.4))); w = t.sep(M.tx(t, 'weave', t.uv(9., 9.))); b.inputs['Base Color'].default_value = (.86, .84, .79, 1); b.inputs['Roughness'].default_value = .52; b.inputs['Specular IOR Level'].default_value = .35; b.inputs['Transmission Weight'].default_value = 0.; t.put(b.inputs['Normal'], t.bump(t.math('ADD', t.math('MULTIPLY', n[2], .3), t.math('MULTIPLY', w[0], .15)), .00035)); nx, ny = 41, 53; V = []; a1, a2, a3 = g.normal(0, 1, 3)
    for j in range(ny):
        for i in range(nx): u, q = i / (nx - 1) - .5, j / (ny - 1); V.append((u * CW, -.012 * (1 - q) ** 2 * (1 + .5 * a1) - .020 * (1 - q) ** 3 * abs(u * 2) ** 2 * (1.2 + a2 * .4) + .006 * math.sin(u * 7 + a3) * (1 - q), (q - 1) * CH))
    c = Batch('card', m); c.raw(V, [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(ny - 1) for i in range(nx - 1)], [(V[q][0], V[q][2]) for j in range(ny - 1) for i in range(nx - 1) for q in (j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i)], .5); o = c.done()
    pw = Batch('peg', M.timber('pegw', (.30, .20, .11), (.62, .45, .27), .6)); st = Batch('spring', M.metal('springm', (.45, .43, .40), .3, .4)); rp = Batch('line', M.cloth('linem', (.60, .54, .44), .05, 14.))
    for x in (-.098, .101):
        R = rotz(0) @ roty(g.normal(0, .05)); P = lambda p: np.array([x, 0, .004]) + R @ np.asarray(p, float); pw.boxes([P([0, -.0065, -.004]), P([0, .0065, -.004])], [(.0105, .0075, .074)] * 2, R, ch=.0014, seed=int(x * 1000)); st.sweep([P([.0068 * math.cos(q), -.011 + .0005 * q, .0068 * math.sin(q) + .004]) for q in np.linspace(0, 12, 60)], circ(.0008, 6)); st.boxes([P([0, -.0112, .013])], [(.012, .0012, .0016)], R, ch=.0003)
    rp.sweep([(x, .0, .010 + .06 * (x / .4) ** 2 * .2) for x in np.linspace(-.5, .5, 60)], circ(.0026, 8)); [q.done() for q in (pw, st, rp)]
    bulbs = []; 
    for p, e in (((-.34, -.16, .16), .55), ((.42, -.10, .13), .40), ((.05, -.9, .9), 2.2)): l = bpy.data.lights.new('bulb', 'POINT'); l.energy = e; l.color = (1., .56, .24); l.shadow_soft_size = .03 if e < 1 else .3; q = bpy.data.objects.new('bulb', l); q.location = p; C.objects.link(q); bulbs.append(q)
    stage.sky(3., 150., .30, 0., size=1.); bpy.context.view_layer.lightgroups.add(name='sky'); s.world.lightgroup = 'sky'; stage.group('warm', bulbs); cam = stage.camera((0, -3, -.165), (0, 0, -.165), 50); cam.data.type = 'ORTHO'; cam.data.ortho_scale = .40; H = round(W * 1.20)
if what == 'bulb': # one bulb and its socket
    gl = Batch('bg', M.glass('bglass', (.98, .90, .78), .06, .0)); so = Batch('bs', M.paint('sock', '#12110f', .4, 0, .2, brush=0.)); fi = Batch('bf', M.glow('fil', (1., .50, .16), 900.)); kk = np.linspace(0, 1, 40); gl.lathe([(np.interp(q, [0, .08, .3, .55, .78, .94, 1.], [.010, .0125, .0235, .0300, .0265, .0135, .0]) if False else .030 * math.sin(math.acos(max(-1, min(1, 1 - 2 * q)))) ** .9 * (1 if q > .5 else .36 + .64 * (q * 2) ** 1.25) + (.0095 * (1 - q * 2) ** 2 if q < .5 else 0), -.075 * q) for q in kk], (0, 0, 0), 48); so.cyl((0, 0, -.002), (0, 0, .034), .0135, 24); so.cyl((0, 0, .03), (0, 0, .055), .006, 14); [fi.sweep([(x, 0, -.012), (x * 1.1, 0, -.030), (x * .6, 0, -.052)], circ(.0010, 6)) for x in (-.009, -.003, .003, .009)]; [q.done() for q in (gl, so, fi)]; stage.sky(3., 150., .30, 0.); bpy.context.view_layer.lightgroups.add(name='sky'); s.world.lightgroup = 'sky'; vl = bpy.context.view_layer; stage.group('warm', [bpy.data.objects['bf']]); cam = stage.camera((0, -1, -.012), (0, 0, -.012), 50); cam.data.type = 'ORTHO'; cam.data.ortho_scale = .16; H = W
stage.settings(W, H, spp, bounces=5, transparent=True); stage.multi(out); stage.note(out, ortho=cam.data.ortho_scale)
