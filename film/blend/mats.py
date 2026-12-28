# skins of the set: paint that has seen weather, wood, brick, slate, old glass
import bpy, os
from kit import Nt, material, image, col
T = os.environ.get('FTEX') or ('/home/claude/film/tex/' if os.path.isdir('/home/claude/film/tex') else os.path.expanduser('~/claude-blend/assets/re_domain/film/tex/'))
_c = {}
def once(f):
    def g(*a, **k):
        q = (f.__name__, a, tuple(sorted(k.items())))
        if q not in _c or _c[q].name not in bpy.data.materials: _c[q] = f(*a, **k)
        return _c[q]
    return g
def tx(t, n, vec, ch=None, **k): c = t.img(image(T + n + '.png'), vec, **k); return c if ch is None else t.sep(c)[ch]
@once
def paint(name='paint', base='#efe9dc', rough=.52, worn=.02, dirt=.5, under=(.20, .155, .115), low=-.75, coat=0., brush=.10, hue=.05):
    m, t, b = material(name); uv = t.uv(.42, .42); rnd = t.attr('rnd'); ch = tx(t, 'chips', uv); c = t.sep(ch); ob = t.obj(.21); n1 = t.sep(tx(t, 'noise', ob, box=True)); z = t.new('ShaderNodeSeparateXYZ'); tc = t.new('ShaderNodeTexCoord'); t.l.new(tc.outputs['Object'], z.inputs[0])
    wd = t.sep(tx(t, 'wood', t.uv(.7, 1.4))); lowz = t.rng(z.outputs[2], low, low + 1.5, 1., 0.) # rain splashes the first metre and a half
    tone = t.mix(t.math('MULTIPLY', t.math('SUBTRACT', rnd, .5), 1.), base, base); v = t.math('ADD', t.math('MULTIPLY', t.math('SUBTRACT', rnd, .5), hue * 2), 1.); v = t.math('ADD', v, t.math('MULTIPLY', t.math('SUBTRACT', c[1], .5), brush)); hs = t.new('ShaderNodeHueSaturation'); t.put(hs.inputs['Value'], v); t.put(hs.inputs['Color'], col(base)); cl = hs.outputs[0]
    g = t.math('MULTIPLY', t.rng(n1[0], .35, .95), dirt); g = t.math('ADD', t.math('MULTIPLY', g, .35), t.math('MULTIPLY', t.math('MULTIPLY', lowz, t.rng(n1[1], .1, .8)), dirt * .9)); g = t.math('ADD', g, t.math('MULTIPLY', t.rng(c[2], .72, 1.), dirt * .22)); cl = t.mix(t.math('MULTIPLY', g, .62, clamp=True), cl, (.17, .135, .095))
    if worn > 0:
        th = t.math('SUBTRACT', 1 - worn, t.math('MULTIPLY', lowz, worn * 2.2)); k = t.math('GREATER_THAN', c[0], th); old = t.mix(wd[1], (under[0] * .45, under[1] * .45, under[2] * .45), (under[0] * 1.5, under[1] * 1.5, under[2] * 1.55)); cl = t.mix(k, cl, old)
        h = t.math('SUBTRACT', t.math('MULTIPLY', c[1], .10), t.math('MULTIPLY', t.rng(c[0], 1 - worn * 3 - .01, 1 - worn), .0)); h = t.math('SUBTRACT', h, t.math('MULTIPLY', k, .5)); r = t.mix(k, rough, .85)
    else: h = t.math('MULTIPLY', c[1], .10); r = rough
    h = t.math('ADD', h, t.math('MULTIPLY', wd[0], .22)); t.put(b.inputs['Base Color'], cl); r2 = t.math('ADD', r if hasattr(r, 'links') is False else t.sep(r)[0], t.math('MULTIPLY', t.math('SUBTRACT', n1[1], .5), .16)); t.put(b.inputs['Roughness'], r2); t.put(b.inputs['Normal'], t.bump(h, .0016)); b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .14; return m
@once
def timber(name='timber', dark=(.070, .045, .028), light=(.215, .150, .095), rough=.72, grey=.0, scale=1., bump=.0022):
    m, t, b = material(name); w = t.sep(tx(t, 'wood', t.uv(.55 * scale, 1.15 * scale))); rnd = t.attr('rnd'); f = t.math('ADD', t.math('MULTIPLY', w[1], .9), t.math('MULTIPLY', t.math('SUBTRACT', rnd, .5), .5), clamp=True); c = t.mix(f, dark, light); n = t.sep(tx(t, 'noise', t.obj(.6), box=True))
    if grey: c = t.mix(t.math('MULTIPLY', t.rng(n[1], .2, .8), grey), c, (.205, .195, .180))
    c = t.mix(t.math('MULTIPLY', t.rng(n[0], .4, 1.), .45), c, (dark[0] * .5, dark[1] * .5, dark[2] * .5)); t.put(b.inputs['Base Color'], c); t.put(b.inputs['Roughness'], t.math('ADD', rough, t.math('MULTIPLY', t.math('SUBTRACT', w[1], .5), .2))); t.put(b.inputs['Normal'], t.bump(t.math('SUBTRACT', w[0], t.math('MULTIPLY', w[2], .8)), bump)); return m
@once
def slate(name='slate', a=(.018, .046, .054), c=(.045, .088, .098), moss=.12): # tar shingles with mineral grit
    m, t, b = material(name); g = t.sep(tx(t, 'grit', t.uv(1.9, 1.9))); rnd = t.attr('rnd'); n = t.sep(tx(t, 'noise', t.obj(.16), box=True)); k = t.mix(rnd, a, c); k = t.mix(t.math('MULTIPLY', t.math('SUBTRACT', g[0], .0), .55), k, t.mix(rnd, (c[0] * 1.5, c[1] * 1.45, c[2] * 1.4), (.10, .10, .095)), 'MIX'); k = t.mix(t.math('MULTIPLY', t.rng(g[1], .55, 1.), .35), k, (.02, .028, .03)); k = t.mix(t.math('MULTIPLY', t.math('MULTIPLY', t.rng(g[2], .70, .82), t.rng(n[0], .45, .8)), moss * 5, clamp=True), k, (.095, .105, .040)); t.put(b.inputs['Base Color'], k); b.inputs['Roughness'].default_value = .78; b.inputs['Specular IOR Level'].default_value = .35; t.put(b.inputs['Normal'], t.bump(g[0], .0020)); return m
@once
def brick(name='brick'):
    m, t, b = material(name); rnd = t.attr('rnd'); n = t.sep(tx(t, 'noise', t.uv(1.3, 1.3))); o = t.sep(tx(t, 'noise', t.obj(.3), box=True)); c = t.ramp(rnd, [(0, (.150, .048, .030)), (.35, (.245, .078, .045)), (.7, (.300, .110, .062)), (1, (.170, .085, .062))]); c = t.mix(t.math('MULTIPLY', t.rng(n[1], .5, .95), .5), c, (.35, .25, .19)); c = t.mix(t.math('MULTIPLY', t.rng(o[0], .4, .95), .55), c, (.03, .026, .024)); t.put(b.inputs['Base Color'], c); b.inputs['Roughness'].default_value = .9; t.put(b.inputs['Normal'], t.bump(t.math('ADD', t.math('MULTIPLY', n[2], .4), n[1]), .003)); return m
@once
def mortar(name='mortar', c=(.30, .275, .24)):
    m, t, b = material(name); n = t.sep(tx(t, 'noise', t.obj(1.1), box=True)); t.put(b.inputs['Base Color'], t.mix(n[1], (c[0] * .55, c[1] * .55, c[2] * .55), c)); b.inputs['Roughness'].default_value = .95; t.put(b.inputs['Normal'], t.bump(n[1], .006)); return m
@once
def stone(name='stone'):
    m, t, b = material(name); n = t.sep(tx(t, 'noise', t.obj(.55), box=True)); g = t.sep(tx(t, 'grit', t.obj(1.4), box=True)); rnd = t.attr('rnd'); c = t.mix(rnd, (.115, .108, .098), (.255, .235, .205)); c = t.mix(t.math('MULTIPLY', n[1], .6), c, (.16, .13, .10)); c = t.mix(t.math('MULTIPLY', t.rng(g[2], .74, .84), .7), c, (.20, .21, .13)); t.put(b.inputs['Base Color'], c); b.inputs['Roughness'].default_value = .92; t.put(b.inputs['Normal'], t.bump(t.math('ADD', n[1], t.math('MULTIPLY', g[0], .25)), .02)); return m
@once
def metal(name='metal', c=(.62, .60, .57), rough=.34, dirt=.4, spec=1.):
    m, t, b = material(name); n = t.sep(tx(t, 'noise', t.obj(.9), box=True)); t.put(b.inputs['Base Color'], t.mix(t.math('MULTIPLY', t.rng(n[0], .35, .95), dirt), c, (c[0] * .35, c[1] * .33, c[2] * .3))); b.inputs['Metallic'].default_value = spec; t.put(b.inputs['Roughness'], t.math('ADD', rough, t.math('MULTIPLY', t.math('SUBTRACT', n[1], .5), .3))); t.put(b.inputs['Normal'], t.bump(n[1], .0012, .5)); return m
@once
def glass(name='glass', tint=(.93, .96, .95), f0=.055, wav=.006): # old panes: a thin sheet, never quite flat
    m = bpy.data.materials.new(name); m.use_nodes = True; t = Nt(m); t.n.clear(); o = t.new('ShaderNodeOutputMaterial'); g = t.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value = .0; g.inputs['Color'].default_value = (.97, .98, 1, 1); tr = t.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value = col(tint); lw = t.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .5; n = t.sep(tx(t, 'noise', t.uv(.35, .35))); nb = t.bump(n[0], wav, 1.); t.put(g.inputs['Normal'], nb); f = t.math('ADD', t.math('MULTIPLY', t.math('POWER', lw.outputs['Facing'], 4.), .8), f0 * 1.6); mx = t.new('ShaderNodeMixShader'); t.put(mx.inputs[0], f); t.l.new(tr.outputs[0], mx.inputs[1]); t.l.new(g.outputs[0], mx.inputs[2]); t.l.new(mx.outputs[0], o.inputs[0]); return m
@once
def cloth(name='cloth', c=(.72, .68, .60), trans=.45, scale=5.):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = Nt(m); t.n.clear(); o = t.new('ShaderNodeOutputMaterial'); w = t.sep(tx(t, 'weave', t.uv(scale, scale))); k = t.mix(w[1], (c[0] * .8, c[1] * .8, c[2] * .8), c); d = t.new('ShaderNodeBsdfDiffuse'); r = t.new('ShaderNodeBsdfTranslucent'); t.put(d.inputs[0], k); t.put(r.inputs[0], k); nb = t.bump(w[0], .0006); t.put(d.inputs['Normal'], nb); mx = t.new('ShaderNodeMixShader'); mx.inputs[0].default_value = trans; t.l.new(d.outputs[0], mx.inputs[1]); t.l.new(r.outputs[0], mx.inputs[2]); t.l.new(mx.outputs[0], o.inputs[0]); return m
@once
def glow(name='glow', c=(1., .52, .20), k=6.):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = Nt(m); t.n.clear(); o = t.new('ShaderNodeOutputMaterial'); e = t.new('ShaderNodeEmission'); e.inputs[0].default_value = col(c); e.inputs[1].default_value = k; t.l.new(e.outputs[0], o.inputs[0]); return m
@once
def flat(name='flat', c=(.5, .5, .5), rough=.9): m, t, b = material(name); b.inputs['Base Color'].default_value = col(c); b.inputs['Roughness'].default_value = rough; b.inputs['Specular IOR Level'].default_value = .2; return m
