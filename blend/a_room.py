# The room the page hangs in, seen from the wall: a full turn of light for everything that shines.
from dm import *
R3 = np.random.default_rng(11)
def flat(name, col, rough=.7, coat=0., h=None, hd=1., metal=0., sheen=0.): return NT(name).done(col, rough, metal, h=h, hd=hd, coat=coat, sheen=sheen)
def glow(name, col, k):
    q = NT(name); e = q.n('Emission'); q.put(e.inputs[0], col); q.put(e.inputs[1], k); q.t.links.new(e.outputs[0], q.out.inputs[0]); return q.mt
def cloth(name, col, thin=.5):
    q = NT(name); d = q.n('BsdfDiffuse'); t = q.n('BsdfTranslucent'); m = q.n('MixShader'); q.put(d.inputs[0], col); q.put(t.inputs[0], col); q.put(m.inputs[0], thin); q.t.links.new(d.outputs[0], m.inputs[1]); q.t.links.new(t.outputs[0], m.inputs[2]); q.t.links.new(m.outputs[0], q.out.inputs[0]); return q.mt
def b(name, lo, hi, mat, bev=.004, seg=2): return box(name, tuple(h-l for l, h in zip(lo, hi)), bev, mat, tuple((l+h)/2 for l, h in zip(lo, hi)), seg)
def build():
    X, Y, Z = 3.4, -7.2, 3.1; white = flat('white', (.90, .89, .86), .8); page = flat('page', (.93, .90, .85), .9); frame = flat('frame', (.88, .87, .83), .35, coat=.4)
    q = NT('oak'); p = q.obj(); s = q.sep(p); pl = q.m('FLOOR', q.mul(s[0], 7.6)); off = q.m('FRACT', q.mul(q.m('SINE', q.mul(pl, 91.7)), 43.1)); g = q.noise(q.comb(q.mul(q.add(s[1], q.mul(off, 9.)), .9), q.mul(s[0], 16.), off), 1., 5, .6); seam = q.m('ABSOLUTE', q.m('SUBTRACT', q.m('FRACT', q.mul(s[0], 7.6)), .5)); c = q.mix(q.mr(g, .3, .7), (.40, .27, .155), (.66, .49, .32)); c = q.mix(q.mul(off, .35), c, (.46, .32, .19)); c = q.mix(q.mr(seam, .47, .497), c, (.05, .03, .015)); oak = q.done(c, .32, coat=.35, coat_r=.18)
    b('floor', (-X, Y, -.1), (X, 0, 0), oak, 0); b('ceil', (-X, Y, Z), (X, 0, Z+.1), white, 0); b('pagew', (-X, 0, 0), (X, .1, Z), page, 0); b('back', (-X, Y-.1, 0), (X, Y, Z), flat('back', (.82, .78, .71), .85), 0); b('right', (X, Y, 0), (X+.1, 0, Z), flat('rightw', (.74, .73, .69), .85), 0)
    W = [(-2.55, -.62), (-5.15, -3.22)]; z0, z1 = .14, 2.90; t = .24
    for a, c_ in ((-0.62, 0.), (-3.22, -2.55), (Y, -5.15)): b('lw', (-X-t, a, 0), (-X, c_, Z), white, 0)
    for a, c_ in W:
        b('sill', (-X-t, a, 0), (-X, c_, z0), white, 0); b('lint', (-X-t, a, z1), (-X, c_, Z), white, 0); b('board', (-X-.05, a-.06, z0-.03), (-X+.14, c_+.06, z0+.012), frame, .008)
        for y in (a, a+(c_-a)/3, a+(c_-a)*2/3, c_): b('fv', (-X-.13, y-.032, z0), (-X-.06, y+.032, z1), frame, .006)
        for z in (z0, z0+(z1-z0)*.25, z0+(z1-z0)*.5, z0+(z1-z0)*.75, z1): b('fh', (-X-.125, a, z-.026), (-X-.065, c_, z+.026), frame, .006)
        for side, yy in ((1, c_+.02), (-1, a-.02)): # linen at both sides, gathered
            nu, nv = 70, 30; u, v = np.meshgrid(np.linspace(0, 1, nu), np.linspace(0, 1, nv), indexing='ij'); w_ = .34+.10*v; y = yy+side*(.10-u*w_*1.0); x = -X+.11+.045*np.sin(u*34+side)*(.6+.5*v)+.02*np.sin(u*61+2); z = 2.98-v*2.95; mesh('cur', np.stack([x, y, z], -1).reshape(-1, 3), grid(nu, nv), None, cloth('linen%s%d' % (yy, side), (.86, .82, .73), .55))
        r = tube('rod', [(-X+.11, y, 2.99) for y in np.linspace(a-.45, c_+.45, 12)], .012, brass('rodb', rough=.25), 14)
    for s_, n_ in ((1, 'c1'), (0, 'c2')): b(n_, (-X, Y, Z-.10+.05*s_), (X, Y+.05+.05*s_, Z), frame, .01); b(n_, (X-.05-.05*s_, Y, Z-.10+.05*s_), (X, 0, Z), frame, .01)
    b('skb', (-X, Y, 0), (X, Y+.02, .14), frame, .006); b('skr', (X-.02, Y, 0), (X, 0, .14), frame, .006)
    # books
    pal = [(.0, .030, .045), (1., .15, .010), (.80, .74, .62), (.24, .12, .055), (.02, .02, .022), (.62, .40, .10), (.36, .44, .42), (.55, .10, .05), (.86, .83, .76)]; bm = [flat('bk%d' % i, k, .55, coat=.15) for i, k in enumerate(pal)]; wal = flat('walnut', (.17, .085, .040), .4, coat=.25); x0, x1 = -2.75, -.35
    for x in (x0, (x0+x1)/2, x1): b('sv', (x-.018, Y+.02, 0), (x+.018, Y+.34, 2.45), wal)
    for i in range(7):
        z = .06+i*.39; b('sh', (x0, Y+.02, z-.016), (x1, Y+.34, z+.016), wal)
        if i == 6: break
        x = x0+.03
        while x < x1-.06:
            if abs(x-(x0+x1)/2) < .05: x += .06; continue
            if R3.random() < .10: x += R3.uniform(.06, .24); continue
            w = R3.uniform(.018, .052); h = R3.uniform(.20, .33); d = R3.uniform(.17, .25); b('b', (x, Y+.06, z+.017), (x+w, Y+.06+d, z+.017+h), bm[R3.integers(len(bm))], .003, 1); x += w+.002
    b('hall', (1.30, Y-.02, 0), (2.25, Y+.004, 2.12), glow('hallg', (1., .86, .68), 1.7), 0)
    for a, c_ in (((1.20, Y, 0), (1.30, Y+.035, 2.20)), ((2.25, Y, 0), (2.35, Y+.035, 2.20)), ((1.20, Y, 2.12), (2.35, Y+.035, 2.24))): b('arch', a, c_, frame, .006)
    # sofa, cushions, rug, table
    v = NT('velvet'); vp = v.obj(); nap = v.noise(vp, 3.2, 3, .6); vel = v.done(v.mix(nap, (.002, .040, .055), (.008, .085, .105)), .7, sheen=.9); y0 = -6.35; b('seat', (-.15, y0, .16), (2.25*.98, y0+.92, .44), vel, .07, 5); b('bk', (-.15, y0-.02, .40), (2.2, y0+.24, .86), vel, .09, 5)
    for x in (-.36, 2.05): b('arm', (x, y0, .14), (x+.24, y0+.92, .62), vel, .08, 5)
    for x, k, r_ in ((.18, (1., .16, .012), .2), (.62, (.84, .80, .70), -.12), (1.72, (1., .16, .012), .1)): c = b('cu', (x-.22, y0+.24, .46), (x+.22, y0+.42, .88), flat('cu%s' % x, k, .8, sheen=.5), .085, 6); c.rotation_euler = (.28, r_, 0)
    b('rug', (-1.6, -4.7, 0), (1.9, -2.1, .016), flat('rug', (.80, .75, .65), .95, sheen=.4), .006); b('rug2', (-1.35, -4.45, .014), (1.65, -2.35, .019), flat('rugo', (.62, .20, .06), .95, sheen=.4), 0); b('rug3', (-1.28, -4.38, .017), (1.58, -2.42, .022), flat('rugc', (.80, .75, .65), .95), 0)
    lathe('tab', [(0, .40), (.46, .40), (.47, .41), (.47, .435), (.46, .445), (0, .445)], 80, wal).location = (.3, -3.5, 0); lathe('tl', [(0, 0), (.20, 0), (.20, .02), (.035, .05), (.03, .40)], 40, brass('tb', rough=.3)).location = (.3, -3.5, 0); vz = lathe('vase', [(0, .445), (.05, .445), (.085, .52), (.075, .62), (.032, .70), (.04, .72)], 60, flat('vase', (.90, .88, .83), .25, coat=.6)); vz.location = (.42, -3.42, 0)
    # tall dark cabinet keeps the right side of every metal deep; pictures; orange chair
    cab = flat('cab', (.0025, .024, .032), .32, coat=.35); b('cab', (X-.46, -3.7, .09), (X, -1.15, 2.22), cab, .01)
    for y in np.linspace(-3.7, -1.15, 5)[1:-1]: b('gap', (X-.464, y-.004, .12), (X-.455, y+.004, 2.19), flat('gp', (.0, .0, .0), 1.), 0)
    for i, (y, w, h) in enumerate(((-4.55, .62, .82), (-5.5, .82, .58), (-6.35, .5, .68))): b('pf', (X-.035, y-w/2, 1.62-h/2), (X, y+w/2, 1.62+h/2), wal, .004); b('pm', (X-.039, y-w/2+.03, 1.62-h/2+.03), (X-.03, y+w/2-.03, 1.62+h/2-.03), flat('mt%d' % i, (.88, .86, .80), .6), 0); b('pc', (X-.042, y-w/2+.12, 1.62-h/2+.12), (X-.035, y+w/2-.12, 1.62+h/2-.12), flat('pt%d' % i, [(1., .16, .012), (.0, .035, .05), (.62, .40, .10)][i], .5), 0)
    lea = flat('leather', (.62, .145, .022), .42, coat=.15); b('ch1', (1.55, -4.95, .20), (2.35, -4.15, .43), lea, .09, 5); c = b('ch2', (2.20, -4.95, .34), (2.44, -4.15, .95), lea, .10, 5)
    # plant by the window
    lathe('pot', [(0, 0), (.15, 0), (.19, .30), (.205, .30), (.205, .345), (.18, .345), (.17, .28), (0, .27)], 60, flat('terra', (.50, .20, .10), .8)).location = (-2.75, -5.55, 0); lf = NT('leaf'); lm = cloth('leafm', (.035, .125, .038), .32)
    for i in range(26):
        a = i*2.39996+R3.uniform(-.2, .2); L = R3.uniform(.5, .95); up = R3.uniform(.75, 1.75); u = np.linspace(0, 1, 16); wv = np.linspace(-1, 1, 7); U, V_ = np.meshgrid(u, wv, indexing='ij'); wd = .115*np.sin(np.pi*U**.8)**.8; r_ = .10+U*L; zz = .3+up*(U**.55)-1.0*L*U**2.6; px, py = np.cos(a), np.sin(a); x = px*r_-py*V_*wd; y = py*r_+px*V_*wd; mesh('lf', np.stack([x-2.75, y-5.55, zz-.05*np.abs(V_)], -1).reshape(-1, 3), grid(16, 7), None, lm); tube('st', spline([(-2.75, -5.55, .28), (-2.75+px*.06, -5.55+py*.06, .3+up*.2), (-2.75+px*.11, -5.55+py*.11, .3+up*.12)], 10), .006, lm, 6)
    lathe('lp', [(0, 0), (.15, 0), (.15, .018), (.012, .03), (.012, 1.55)], 30, brass('lpb', rough=.25)).location = (2.62, -6.55, 0); lathe('ls', [(.13, 1.82), (.24, 1.45)], 60, glow('shade', (1., .74, .44), 2.0)).location = (2.62, -6.55, 0)
    gl = lathe('pend', [(0, 2.12)]+[(.27*math.sin(t_), 2.40-.28*math.cos(t_)) for t_ in np.linspace(.05, 3.09, 40)]+[(0, 2.68)], 60, flat('globe', (.92, .90, .85), .6)); gl.location = (-.35, -3.75, 0); tube('pc', [(-.35, -3.75, z) for z in np.linspace(2.67, 3.1, 4)], .004, wal, 8)
    s = bpy.context.scene; w = bpy.data.worlds.new('sky'); s.world = w; w.use_nodes = True; nt = w.node_tree; nt.nodes.clear(); o = nt.nodes.new('ShaderNodeOutputWorld'); bg = nt.nodes.new('ShaderNodeBackground'); tc = nt.nodes.new('ShaderNodeTexCoord'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); rp = nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(tc.outputs['Generated'], sp.inputs[0]); mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value = -.5; mr.inputs[2].default_value = 1.; nt.links.new(sp.outputs[2], mr.inputs[0]); nt.links.new(mr.outputs[0], rp.inputs[0])
    el = rp.color_ramp.elements; el[0].position = .0; el[0].color = (.10, .12, .07, 1); el[1].position = 1.; el[1].color = (.42, .60, .92, 1)
    for pos, c in ((.27, (.16, .20, .10, 1)), (.36, (.60, .62, .52, 1)), (.44, (1., .95, .86, 1)), (.62, (.84, .92, 1., 1))): e = el.new(pos); e.color = c
    nt.links.new(rp.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = 11.; nt.links.new(bg.outputs[0], o.inputs[0])
    l = bpy.data.lights.new('sun', 'SUN'); l.energy = 26.; l.angle = math.radians(.6); l.color = (1, .90, .76); so = link(bpy.data.objects.new('sun', l)); so.rotation_euler = Vector((-.62, .30, .40)).to_track_quat('Z', 'Y').to_euler()
def shoot(w, spp, name='room'):
    s = bpy.context.scene; s.unit_settings.scale_length = 1.; cm = bpy.data.cameras.new('pano'); co = link(bpy.data.objects.new('pano', cm)); cm.type = 'PANO'; cm.clip_start = .01
    try: cm.panorama_type = 'EQUIRECTANGULAR'
    except Exception: cm.cycles.panorama_type = 'EQUIRECTANGULAR'
    co.location = (0, -.55, 1.5); co.rotation_euler = (math.pi/2, 0, -math.pi/2); s.camera = co; s.render.resolution_x, s.render.resolution_y = w, w//2; s.cycles.samples = spp; s.cycles.use_denoising = True; s.cycles.max_bounces = 10; s.cycles.diffuse_bounces = 6; s.cycles.caustics_reflective = False; s.cycles.sample_clamp_indirect = 12
    s.view_settings.view_transform = 'AgX'; s.render.image_settings.file_format = 'OPEN_EXR'; s.render.image_settings.color_depth = '16'; s.render.image_settings.color_mode = 'RGB'; s.render.image_settings.exr_codec = 'ZIP'; s.render.filepath = f'{OUT}/{name}.exr'; t = time.time(); bpy.ops.render.render(write_still=True); print('pano', round(time.time()-t, 1), 's')
    im = bpy.data.images.load(f'{OUT}/{name}.exr'); im.colorspace_settings.name = 'Non-Color'; a = np.empty(w*(w//2)*im.channels, np.float32); im.pixels.foreach_get(a); a = a.reshape(w//2, w, im.channels)[:, :, :3]; np.save(f'{OUT}/{name}.npy', a.astype(np.float16)); print('pano', a.shape, 'mean', a.mean((0, 1)).round(3), 'max', a.max())
if __name__ == '__main__':
    reset(); build(); shoot(int(os.environ.get('RW', 2048 if MAC else 640)), int(os.environ.get('RS', 420 if MAC else 40)))
