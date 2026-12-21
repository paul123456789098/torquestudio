#!/usr/bin/env python3
"""Code patches for the concept sites under lp/site/ (run once from the repo root, after pack_concepts.py).
Every patch is an exact, unique string replacement; the script stops if an anchor is not found exactly once.
Nothing here changes what is drawn; it changes when files are asked for.

all    D1  ?diag in the address loads the site's diagnostics panel (/tq-diag.js): device, GPU, frames a second, long tasks,
           errors. Ordinary visitors load nothing.
boom, fspin, spiko, vera, opply
       L1  the first screen's models and environment map were asked for only after the whole page (300-460 KB on the
           wire, with the 3D library inside it) had arrived and run, and then one after another: environment first,
           model when that was processed. They are now preloaded from <head>, so they travel together with the page.
           The page's own fetch() picks the preloaded response up (same url, same mode): one download, not two.
lucky, domain, spiko, opply
       R1  on phones (screen narrower than 760 px) the 3D is drawn at 1.5 device pixels per css pixel, as boom, vera,
           fspin and tx already do; these four drew at 2 (opply 1.75). That is 44% fewer pixels to shade every frame
           (opply 27%). Desktop is unchanged. This is the one patch that changes the picture: slightly softer 3D on phones.
causa  C1  the page fetched all five scrub videos (17.9 MB) at once, the moment it started, on every device, in
           parallel with the first screen's picture (plate.jpg, 597 KB, the largest paint) and the fonts.
           Now: the three films of the first screen start as before but at low network priority, the picture at high;
           the two films of the lower sections (walk 6.6 MB, dusk 2.2 MB) start when the first three have arrived.
           With one connection's bandwidth shared by fewer files, the first screen's films finish sooner and the lower
           ones no later than before (they were the last to finish anyway).
       C2  the two films preloaded from <head> (balL 2.3 MB, flight 4.5 MB) were downloaded twice and then scrubbed
           straight from the network: Chromium fails response.blob() on a preloaded fetch that is still arriving
           ("TypeError: Failed to fetch"; arrayBuffer() works), the page's catch branch then pointed the <video> at the
           url, and the video element fetched the file again in ranges. Reproduced on the unpatched page at 8 and
           40 Mbit/s; on an instant connection the preload is complete before the script runs and the bug hides.
           The body is now read with arrayBuffer() and wrapped in a Blob of the same type: one download, scrub from memory.
"""
import os, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lp', 'site')


class File:
    def __init__(self, rel):
        self.path = os.path.join(ROOT, rel)
        self.rel = rel
        self.s = open(self.path, encoding='utf-8').read()

    def rep(self, old, new, tag, count=1):
        n = self.s.count(old)
        assert n == count, f'{self.rel} {tag}: anchor found {n} times'
        self.s = self.s.replace(old, new)

    def save(self):
        open(self.path, 'w', encoding='utf-8').write(self.s)
        print('  patched', self.rel)


def causa():
    js = File('causa/assets/app.js')
    js.rep('function Cn(s,t){', 'function Cn(s,t,w){', 'C1 signature')
    js.rep('return/^(media\\/|\\.\\/|\\/|https?:)/.test(s)?fetch(s).then(e=>e.blob()).then(e=>{t.src=URL.createObjectURL(e),t.load()}).catch(()=>{t.src=s,t.load()}):(t.src=Pf(s,"video/mp4"),t.load()),',
           'return/^(media\\/|\\.\\/|\\/|https?:)/.test(s)?(i.p=Promise.resolve(w).then(()=>fetch(s,{priority:"low"})).then(e=>{if(!e.ok)throw 0;return e.arrayBuffer()}).then(e=>{t.src=URL.createObjectURL(new Blob([e],{type:"video/mp4"})),t.load()}).catch(()=>{t.src=s,t.load()})):(t.src=Pf(s,"video/mp4"),t.load()),',
           'C1 fetch order')
    js.rep('Bo=Cn(dr.walk,F("#verbFilm")),Wo=Cn(dr.dusk,F("#duskFilm")),',
           'Bo=Cn(dr.walk,F("#verbFilm"),Promise.all([tu,eu,Tn].map(x=>x&&x.p))),Wo=Cn(dr.dusk,F("#duskFilm"),Bo&&Bo.p),',
           'C1 lower films wait')
    js.save()
    h = File('causa/index.html')
    h.rep('<link rel="preload" href="assets/img/plate.jpg" as="image">', '<link rel="preload" href="assets/img/plate.jpg" as="image" fetchpriority="high">', 'C1 picture first')
    h.rep('<link rel="preload" href="media/balL.mp4" as="fetch" crossorigin>', '<link rel="preload" href="media/balL.mp4" as="fetch" crossorigin fetchpriority="low">', 'C1 film priority')
    h.rep('<link rel="preload" href="media/flight.mp4" as="fetch" crossorigin>', '<link rel="preload" href="media/flight.mp4" as="fetch" crossorigin fetchpriority="low">', 'C1 film priority 2')
    h.rep('<img class="hero__plate" id="plate" alt="">', '<img class="hero__plate" id="plate" alt="" fetchpriority="high">', 'C1 picture priority')
    h.save()


def preload(site, urls):
    h = File(site + '/index.html')
    for u in urls:
        assert os.path.exists(os.path.join(ROOT, site, u)), site + ': no file ' + u
        assert h.s.count(u) >= 1, site + ': page does not name ' + u
        assert ('href="' + u + '"') not in h.s, site + ': already preloaded ' + u
    h.rep('</head>', ''.join(f'<link rel="preload" as="fetch" crossorigin href="{u}">' for u in urls) + '</head>', 'L1 preload')
    h.save()


def asset(site, key):
    import re
    s = open(os.path.join(ROOT, site, 'index.html'), encoding='utf-8').read()
    m = re.search(r'"%s":\s*"(x/[0-9a-f]{12}\.\w+)"' % key, s)
    assert m, f'{site}: asset {key} not found'
    return m.group(1)


def boom():
    preload('boom', [asset('boom', k) for k in ('hdr_studio', 'glb_bomb', 'glb_loot')])


def fspin():
    preload('fspin', ['x/3a75e36f4278.bin', 'x/722cf4f145d9.glb', 'x/5925e1dab6f0.glb'])


def spiko():
    preload('spiko', ['x/3f7c70373b98.bin', 'x/b6d9268e279b.bin', 'x/bbd042ff2275.bin', 'x/76ba733a7346.bin', 'x/c5a65de48b5e.bin', 'x/76cfca8d3f7c.bin'])


def vera():
    preload('vera', [asset('vera', 'glb_lod'), asset('vera', 'glb')])


def opply():
    preload('opply', ['x/6256bb66734b.exr'])


def diag():
    for site in sorted(os.listdir(ROOT)):
        h = File(site + '/index.html')
        h.rep('</head>', "<script>try{if(/[?&]diag\\b/.test(location.search)){var s=document.createElement('script');s.src='/tq-diag.js?v=1';document.head.appendChild(s)}}catch(e){}</script></head>", 'D1 diag')
        h.save()


def dpr():
    for site, old, new in (
        ('lucky', 't.setPixelRatio(Math.min(window.devicePixelRatio,2)),t.outputColorSpace=', 't.setPixelRatio(Math.min(window.devicePixelRatio,innerWidth<760?1.5:2)),t.outputColorSpace='),
        ('domain', 'e.setPixelRatio(Math.min(devicePixelRatio||1,2)),e.outputColorSpace=', 'e.setPixelRatio(Math.min(devicePixelRatio||1,innerWidth<760?1.5:2)),e.outputColorSpace='),
        ('spiko', 'Xe.setPixelRatio(lv?.5:Math.min(devicePixelRatio,2))', 'Xe.setPixelRatio(lv?.5:Math.min(devicePixelRatio,innerWidth<760?1.5:2))'),
        ('opply', 'setPixelRatio(ah?1:Math.min(window.devicePixelRatio,1.75))', 'setPixelRatio(ah?1:Math.min(window.devicePixelRatio,innerWidth<760?1.5:1.75))'),
    ):
        h = File(site + '/index.html')
        h.rep(old, new, 'R1 phone pixel ratio')
        h.save()


SITES = [causa, boom, fspin, spiko, vera, opply, diag, dpr]

if __name__ == '__main__':
    for f in SITES:
        if len(sys.argv) < 2 or f.__name__ in sys.argv[1:]:
            f()
