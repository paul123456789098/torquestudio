#!/usr/bin/env python3
"""Freeze patches for the three Torque pages (home, /design-for-igaming, /design-for-saas). Run once from the repo root.
Found by measuring on a real machine (Chrome on an Apple M5, live site): the browser reports which script held each long
frame, and every WebGL / canvas call that waits for the GPU process was timed. The pattern behind most freezes: the GPU
process is busy drawing the page's own 3D, and any call that needs an answer from it right now (create a context, read a
canvas back, ask if a shader linked) stops the page until the GPU catches up - 100-800 ms at a time.

  T1 all three  glass maps. Each glass panel gets two generated images (refraction, highlight) encoded with toDataURL().
                The canvases were GPU-backed, so each encode was a readback through the busy GPU: idle callbacks of
                190-365 ms on the home page (four in the first six seconds), toDataURL up to 182 ms on iGaming.
                The two canvases are now CPU canvases (willReadFrequently); nothing goes to the GPU. Output is
                byte-identical (checked on 48 panel sizes at 1x, 2x, 3x).
  T2 niche      team portraits. Both portraits created their WebGL context, shader and video in one callback the moment
                they came within 700 px - in the middle of the scroll: 791 + 408 ms (iGaming), 660 + 210 ms (SaaS).
                They now start 1800 px ahead, one at a time, in idle moments, and wait (up to 1.2 s) while the page is
                being scrolled.
  T3 niche      three.js asked the GPU, synchronously, for the link status and both shader logs of every new program
                (checkShaderErrors): getProgramParameter up to 104 ms a call. Off, as on the home page since 16 Dec.
  T4 home       the loader's 3D letter compiled its shaders inside its first frame (one 674 ms callback at the end of
                app.js). It compiles in the background first (compileAsync) and starts turning when ready.
  T5 niche      the hero's shadow map was 4096 x 4096 and was redrawn on nearly every frame (measured: with that pass
                skipped the first screen went from 73-82 to 82-97 frames a second on an M5, and the page's own governor
                had already lowered the canvas from 1890 to 1285 px wide to keep up). It is 2048 x 2048 now with the
                blur radius halved (7 -> 3.5 texels), so the shadow is as soft, over the same distance, as before; the
                pass shades a quarter of the pixels. This is the one patch that can change pixels: shadow edges only.
  T6 niche      the four 3D icons of "How it works" have their own WebGL context. It was created, sized and drawn for
                the first time the moment the section came within 1800 px, i.e. in the middle of a scroll (measured on an
                M5: 263-367 ms in getContext, then 235 ms in the render loop on the first frame). Now the context is
                created in the first pause of the scroll (at most 2.4 s later, at once if the icons are already on screen),
                and the first frame of all four icons is drawn right after their shaders are ready, before the icons are
                switched on, so that work is no longer inside a scroll frame.
  T7 niche      three.js reads a shader's uniform and attribute tables the first time it draws with it, inside the frame
                (getProgramParameter / getActiveUniform: a synchronous question to the GPU process; measured on an M5:
                231 calls, 332 ms in total, 104 ms the longest). In the lab 15 of 26 shaders were first used inside a
                frame, 14-23 s after they had been compiled. Now the tables are read where the shaders are compiled
                ahead: under the loader for the first look, and one shader per idle moment for each later look.
  T8 niche      every hero word builds its letters with a new material and disposes the old word's materials; when the
                last one goes, three.js deletes the shader, and the next word compiles and links it again inside a frame
                (lab: 2 links inside frames in 70 s, same shader both times). The letters' materials are no longer
                disposed (they hold no textures; geometry still is), so the shader is compiled once.
Apart from T5 nothing here changes what is drawn. Every patch is an exact, unique string replacement."""
import hashlib, os, re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')


class File:
    def __init__(self, rel):
        self.rel, self.path = rel, os.path.join(ROOT, rel)
        self.s = open(self.path, encoding='utf-8').read()

    def rep(self, old, new, tag, count=1):
        n = self.s.count(old)
        assert n == count, f'{self.rel} {tag}: anchor found {n} times'
        self.s = self.s.replace(old, new)

    def save(self):
        open(self.path, 'w', encoding='utf-8', newline='').write(self.s)
        print('  patched', self.rel)


def bump(page, js_rel, name='app.js'):
    """the page names its script with ?v=<hash>: give it the new file's hash so no browser keeps the old one"""
    h = hashlib.sha1(open(os.path.join(ROOT, js_rel), 'rb').read()).hexdigest()[:8]
    p = File(page)
    old = sorted(set(re.findall(re.escape(name) + r'\?v=[0-9a-f]+', p.s)))
    assert len(old) == 1, f'{page}: {old}'
    p.s = p.s.replace(old[0], name + '?v=' + h)
    p.save()


pages = {'index.html': None, 'design-for-igaming/index.html': 'design-for-igaming/app.js', 'design-for-saas/index.html': 'design-for-saas/app.js'}

# T4 home loader
a = File('app.js')
a.rep('var it=performance.now();(function $(de){if(!document.getElementById("loader3d")){',
      'var it=performance.now(),go3=function(){it=performance.now();(function $(de){if(!document.getElementById("loader3d")){', 'T4 start')
a.rep('a.render(Ee,q)})(it)})();', 'a.render(Ee,q)})(it)};a.compileAsync?a.compileAsync(Ee,q).then(go3,go3):go3()})();', 'T4 end')
a.save()

# T3 niche renderers
for js, main, lut in (('design-for-igaming/app.js', 'at', 'gs=new Mr('), ('design-for-saas/app.js', 'vt', 'jr=new gr(')):
    f = File(js)
    f.rep('powerPreference:"high-performance"}),' + lut, 'powerPreference:"high-performance"}),' + lut.replace('=new ', f'=({main}.debug.checkShaderErrors=!1,new '), 'T3 main renderer')
    f.s = f.s  # close the bracket opened above: the constructor call ends at the first ");" after it
    i = f.s.index(lut.replace('=new ', f'=({main}.debug.checkShaderErrors=!1,new '))
    j = f.s.index(',32,32,32)', i) + len(',32,32,32)')
    f.s = f.s[:j] + ')' + f.s[j:]
    f.rep('}catch{return}h.toneMapping=' + main + '.toneMapping,', '}catch{return}h.debug.checkShaderErrors=!1,h.toneMapping=' + main + '.toneMapping,', 'T3 second renderer')
    f.save()

# T5 niche hero shadow
for js in ('design-for-igaming/app.js', 'design-for-saas/app.js'):
    f = File(js)
    f.rep('.shadow.mapSize.set(4096,4096);', '.shadow.mapSize.set(2048,2048);', 'T5 shadow size')
    f.rep('.shadow.radius=7;', '.shadow.radius=3.5;', 'T5 shadow radius')
    f.save()

# T6 niche icon renderer: create in a scroll pause, draw the first frame before switching on
import re as _re
for js in ('design-for-igaming/app.js', 'design-for-saas/app.js'):
    f = File(js)
    t = f.s
    wm = _re.findall(r'(\w+)=e\.some\(Boolean\)\?1:0', t); assert len(wm) == 1, (js, 'T6 wm', wm)
    wait = 'for(let w=0;w<16&&!%s&&performance.now()<(window.TQ&&window.TQ.quiet||0);w++)await new Promise(N=>setTimeout(N,150));' % wm[0]
    a = _re.findall(r'let \w+,\w+;try\{\w+=document\.createElement\("canvas"\),\w+=new \w+\(\{canvas:\w+,antialias:!0,alpha:!0,powerPreference:"high-performance"\}\)\}catch\{return\}', t)
    assert len(a) == 1, (js, 'T6 ctx', a)
    f.rep(a[0], wait + a[0], 'T6 create in a pause')
    b = _re.search(r'Promise\.all\((\w+)\.map\((\w+)=>(\w+)\.compileAsync\(\2\.sc,(\w+)\)\.catch\(\(\)=>\{\}\)\)\)\.then\(\(\)=>\{(\w+)=1\}\)', t)
    c = _re.search(r'(\w+)\.copy\((\w+)\.value\),\2\.value\.set\(0,0,0\),\w+\.forEach\(', t)
    d = _re.search(r'(\w+)\.setViewport\((\w+)\*(\w+),0,\3,\3\),\1\.setScissor\(\2\*\3,0,\3,\3\),\1\.render\((\w+)\.sc,(\w+)\)', t)
    assert b and c and d, (js, 'T6 shape')
    T, h, m, A = b.group(1), b.group(3), b.group(4), b.group(5); G, V = c.group(1), c.group(2); P = d.group(3)
    assert d.group(1) == h and d.group(5) == m
    warm = ('.then(async()=>{' + wait + 'try{' + G + '.copy(' + V + '.value),' + V + '.value.set(0,0,0),' + T + '.forEach((b,u)=>{' + h + '.setViewport(u*' + P + ',0,' + P + ',' + P + '),'
            + h + '.setScissor(u*' + P + ',0,' + P + ',' + P + '),' + h + '.render(b.sc,' + m + ')}),' + V + '.value.copy(' + G + ')}catch{}' + A + '=1})')
    old = b.group(0)
    f.rep(old, old[:old.index('.then(')] + warm, 'T6 first frame early')
    f.save()

# T7 niche: read shader tables where the shaders are compiled ahead; T8: keep the letters' shader
for js in ('design-for-igaming/app.js', 'design-for-saas/app.js'):
    f = File(js)
    t = f.s
    rd = _re.findall(r'\(async\(\)=>\{await \w+\.ready;', t); assert len(rd) == 1, (js, 'T7 ready', rd)
    fc = _re.findall(r'try\{await (\w+)\.compileAsync\((\w+),(\w+)\)\}catch\{\}', t); assert len(fc) == 1, (js, 'T7 first', fc)
    R = fc[0][0]
    f.rep(rd[0], rd[0] + 'let __W=new Set,__pw=async y=>{for(let p of[...(' + R + '.info.programs||[])]){if(__W.has(p))continue;try{if(p.isReady&&!p.isReady())continue}catch{}y&&await y();'
          'try{p.getUniforms(),p.getAttributes()}catch{}__W.add(p)}};', 'T7 helper')
    cp = _re.findall(r'await \w+\("compiled"\),', t); assert len(cp) == 1, (js, 'T7 compiled', cp)
    f.rep(cp[0], 'await __pw(),' + cp[0], 'T7 first look')
    w = _re.search(r'try\{await (\w+)\.compileAsync\((\w+)\.g,\w+,\w+\)\}catch\{\}(await \w+\(\2\))', t); assert w and w.group(1) == R, (js, 'T7 warm')
    idle = _re.findall(r'\(async\(\)=>\{let (\w+)=\(\)=>new Promise\(', t); assert len(idle) == 1, (js, 'T7 idle', idle)
    old = w.group(0)
    f.rep(old, old[:-len(w.group(3))] + 'await __pw(' + idle[0] + ');' + w.group(3), 'T7 later looks')
    d = _re.findall(r'(\w)\.geometry&&\(\1\.geometry\.dispose\(\),\1\.material\.dispose\(\)\)', t); assert len(d) == 1, (js, 'T8', d)
    v = d[0]
    f.rep(v + '.geometry&&(' + v + '.geometry.dispose(),' + v + '.material.dispose())', v + '.geometry&&' + v + '.geometry.dispose()', 'T8 keep the letters shader')
    f.save()

for page, js in pages.items():
    p = File(page)
    # T1 glass maps
    p.rep('for(var g=m.getContext("2d").createImageData(o,s),M=v.getContext("2d").createImageData(o,s),',
          'for(var g=m.getContext("2d",{willReadFrequently:!0}).createImageData(o,s),M=v.getContext("2d",{willReadFrequently:!0}).createImageData(o,s),', 'T1 glass maps')
    if js:
        # T2 portraits
        p.rep("function __lz(c,f){if(!('IntersectionObserver' in window))return f();var o=new IntersectionObserver(function(e){if(e[0].isIntersecting){o.disconnect();f()}},{rootMargin:'700px'});o.observe(c)}",
              "var __lzq=[],__lzon=0,__lzs=0;addEventListener('scroll',function(){__lzs=performance.now()},{passive:true});"
              "function __lzrun(){var w=0;(function go(){if(!__lzq.length){__lzon=0;return}if(performance.now()-__lzs<140&&w++<10)return setTimeout(go,120);w=0;var f=__lzq.shift();(window.requestIdleCallback||setTimeout)(function(){try{f()}catch(e){}setTimeout(go,80)},{timeout:300})})()}"
              "function __lz(c,f){if(!('IntersectionObserver' in window))return f();var o=new IntersectionObserver(function(e){if(e[0].isIntersecting){o.disconnect();__lzq.push(f);if(!__lzon){__lzon=1;__lzrun()}}},{rootMargin:'1800px'});o.observe(c)}", 'T2 portraits')
    p.save()

bump('index.html', 'app.js')
bump('design-for-igaming/index.html', 'design-for-igaming/app.js')
bump('design-for-saas/index.html', 'design-for-saas/app.js')
