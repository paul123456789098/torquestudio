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
Nothing here changes what is drawn. Every patch is an exact, unique string replacement."""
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
