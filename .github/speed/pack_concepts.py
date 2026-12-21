#!/usr/bin/env python3
"""Load-weight patches for the concept sites under lp/site/ (run once from the repo root; needs gltfpack on PATH or $GLTFPACK).

What was wrong: three of the sites carried their 3D models inside index.html as base64 text, uncompressed
(lucky 5.1 MB of text, opply 5.0 MB, spille 1.1 MB), so the page itself was 2-3 MB on the wire before anything could
run; boom fetched 5 MB of models whose geometry was stored as raw floats.

  M1 models leave the html and become files in x/ (fetched in parallel with the page, preloaded from <head>).
  M2 raw-float geometry is packed with meshopt (gltfpack -cc). Every attribute stays Float32 in the same local
     coordinates (-vpf -vtf -vnf), node transforms, node/mesh/material names and the attribute set are unchanged
     (-kn -km -ke -kv; mesh names are restored after packing), so page code that renames, re-parents, clones or
     re-materials meshes sees the same data. Precision: 16 bits of the bounding box / of the unit range.
  M3 the pages that had no meshopt decoder get it (meshoptimizer's meshopt_decoder.js, 29 KB) and hand it to GLTFLoader.
  M4 lucky's environment map (.hdr) leaves the html too; the two scenes wait for it before they read it.

Every code patch is an exact, unique string replacement; the script stops if an anchor is not found exactly once.
"""
import base64, hashlib, json, os, re, struct, subprocess, sys, tempfile

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lp', 'site')
GLTFPACK = os.environ.get('GLTFPACK', 'gltfpack').split()
DECODER = os.environ.get('MESHOPT_DECODER')  # path to meshoptimizer/meshopt_decoder.cjs
PACK = ['-cc', '-vpf', '-vtf', '-vnf', '-vp', '16', '-vt', '16', '-vn', '16', '-vc', '16', '-kn', '-km', '-ke', '-kv']


def glb_json(b):
    n = struct.unpack('<I', b[12:16])[0]
    return json.loads(b[20:20 + n]), n


def set_glb_json(b, j):
    _, n = glb_json(b)
    body = json.dumps(j, separators=(',', ':')).encode()
    body += b' ' * (-len(body) % 4)
    rest = b[20 + n:]
    out = b'glTF' + struct.pack('<II', 2, 12 + 8 + len(body) + len(rest)) + struct.pack('<I', len(body)) + b'JSON' + body + rest
    return out


def pack(raw):
    """meshopt-pack a glb; keep names; refuse if the structure changed."""
    with tempfile.TemporaryDirectory() as d:
        a, o = os.path.join(d, 'a.glb'), os.path.join(d, 'o.glb')
        open(a, 'wb').write(raw)
        subprocess.run(GLTFPACK + ['-i', a, '-o', o] + PACK, check=True, stdout=subprocess.DEVNULL)
        out = open(o, 'rb').read()
    ja, _ = glb_json(raw)
    jb, _ = glb_json(out)
    f32 = lambda v: struct.unpack('<f', struct.pack('<f', v))[0]
    norm = lambda n: [n.get('name'), n.get('mesh'), n.get('children')] + [[f32(x) for x in n[k]] if k in n else None for k in ('translation', 'rotation', 'scale', 'matrix')]
    assert [norm(n) for n in ja.get('nodes', [])] == [norm(n) for n in jb.get('nodes', [])], 'nodes changed'
    assert [m.get('name') for m in ja.get('materials', [])] == [m.get('name') for m in jb.get('materials', [])], 'materials changed'
    assert len(ja['meshes']) == len(jb['meshes']), 'mesh count changed'
    for ma, mb in zip(ja['meshes'], jb['meshes']):
        assert [p.get('material') for p in ma['primitives']] == [p.get('material') for p in mb['primitives']], 'primitives changed'
        for pa, pb in zip(ma['primitives'], mb['primitives']):
            assert sorted(pa['attributes']) == sorted(pb['attributes']), 'attributes changed'
            for k, v in pb['attributes'].items():
                if not k.startswith('COLOR'):
                    assert jb['accessors'][v]['componentType'] == 5126, k + ' is not float'
        if 'name' in ma:
            mb['name'] = ma['name']
    return set_glb_json(out, jb)


class Page:
    def __init__(self, site):
        self.dir = os.path.join(ROOT, site)
        self.path = os.path.join(self.dir, 'index.html')
        self.s = open(self.path, encoding='utf-8').read()
        self.site = site
        self.preload = []

    def rep(self, old, new, tag, count=1):
        n = self.s.count(old)
        assert n == count, f'{self.site} {tag}: anchor found {n} times'
        self.s = self.s.replace(old, new)

    def put(self, data, ext):
        name = hashlib.sha1(data).hexdigest()[:12] + ext
        open(os.path.join(self.dir, 'x', name), 'wb').write(data)
        return 'x/' + name

    def take_b64(self, pattern, ext, do_pack=False, preload=True):
        """pattern has one group = the base64 text; the whole match is replaced by the file's url (in quotes)."""
        m = re.search(pattern, self.s)
        assert m, f'{self.site}: inline asset not found: {pattern[:40]}'
        data = base64.b64decode(m.group(1))
        before = len(data)
        if do_pack:
            data = pack(data)
        url = self.put(data, ext)
        self.s = self.s[:m.start()] + '"' + url + '"' + self.s[m.end():]
        if preload:
            self.preload.append(url)
        print(f'  {self.site}: {url}  {before // 1024} KB -> {len(data) // 1024} KB')
        return url

    def repack_file(self, url, preload=False):
        raw = open(os.path.join(self.dir, url), 'rb').read()
        new = self.put(pack(raw), '.glb')
        self.rep('"' + url + '"', '"' + new + '"', 'asset url ' + url)
        os.remove(os.path.join(self.dir, url))
        if preload:
            self.preload.append(new)
        print(f'  {self.site}: {url} -> {new}  {len(raw) // 1024} KB -> {os.path.getsize(os.path.join(self.dir, new)) // 1024} KB')

    def add_decoder(self, before_script_anchor):
        js = open(DECODER, encoding='utf-8').read()
        js = js[:js.index("if (typeof exports === 'object'")]  # keep only `var MeshoptDecoder = (...)();`
        assert js.lstrip().startswith('//') and 'var MeshoptDecoder' in js
        self.rep(before_script_anchor, '<script>' + js.strip() + ';window.MeshoptDecoder=MeshoptDecoder</script>\n' + before_script_anchor, 'decoder')

    def save(self):
        if self.preload:
            links = ''.join(f'<link rel="preload" as="fetch" crossorigin href="{u}">' for u in self.preload)
            self.rep('</head>', links + '</head>', 'preload')
        open(self.path, 'w', encoding='utf-8').write(self.s)
        print(f'  {self.site}: index.html {os.path.getsize(self.path) // 1024} KB')


def lucky():
    p = Page('lucky')
    p.take_b64(r'"data:model/gltf-binary;base64,([A-Za-z0-9+/=]{3000000,})"', '.glb', do_pack=True)        # wheel
    p.take_b64(r'"data:model/gltf-binary;base64,([A-Za-z0-9+/=]{1000,})"', '.glb', do_pack=True, preload=False)  # chip (below the fold)
    p.take_b64(r'"data:application/octet-stream;base64,([A-Za-z0-9+/=]{1000,})"', '.hdr')
    p.add_decoder('<script>window.__A={')
    # models and the environment map are fetched (each once), not decoded from text in the page
    p.rep('var cE=new vc,m0=s=>new Promise((e,t)=>cE.parse(p0(sr[s]),"",e,t)),cp=null;function hE(){return cp||(cp=new Mc().parse(p0(sr.hdr))),cp}',
          'var cE=new vc().setMeshoptDecoder(window.MeshoptDecoder),__ab={},__get=s=>__ab[s]||(__ab[s]=fetch(sr[s]).then(r=>{if(!r.ok)throw new Error(sr[s]+" "+r.status);return r.arrayBuffer()})),__hdr=null,__hdrP=__get("hdr").then(b=>{__hdr=b}),m0=s=>__get(s).then(b=>new Promise((e,t)=>cE.parse(b,"",e,t))),cp=null;function hE(){return cp||(cp=new Mc().parse(__hdr)),cp}',
          'fetch assets')
    p.rep('let t=new va;t.environment=g0(e),t.environmentIntensity=.85;', 'let t=new va;await __hdrP;t.environment=g0(e),t.environmentIntensity=.85;', 'wheel waits for hdr')
    p.rep('await pE(n);let i=new va;i.environment=g0(n),', 'await pE(n);await __hdrP;let i=new va;i.environment=g0(n),', 'chips wait for hdr')
    p.save()


def opply():
    p = Page('opply')
    p.take_b64(r'(?<="glb": )"([A-Za-z0-9+/=]{1000000,})"', '.glb', do_pack=True)
    p.add_decoder('<script>window.__OPPLY_ASSETS={')
    p.rep('e=await new Promise((l,c)=>new Ku().parse(CR(i.glb),"",l,c)),',
          'e=await fetch(i.glb).then(l=>{if(!l.ok)throw new Error(i.glb+" "+l.status);return l.arrayBuffer()}).then(b=>new Promise((l,c)=>new Ku().setMeshoptDecoder(window.MeshoptDecoder).parse(b,"",l,c))),',
          'fetch glb')
    p.save()


def spille():
    p = Page('spille')
    p.take_b64(r'(?<="glb": )"([A-Za-z0-9+/=]{100000,})"', '.glb')  # already meshopt-packed: only leaves the html
    p.rep('fetch("data:application/octet-stream;base64,"+Xn.glb)', 'fetch(Xn.glb)', 'fetch glb')
    p.save()


def boom():
    p = Page('boom')
    for u in ('x/a77d4cdefedc.glb', 'x/cb3a39893602.glb', 'x/d65a688b6906.glb'):
        p.repack_file(u)
    p.add_decoder('<script>window.__A={')
    p.rep('new cd().parse(e,"",t,n)', 'new cd().setMeshoptDecoder(window.MeshoptDecoder).parse(e,"",t,n)', 'decoder to loader')
    p.save()


if __name__ == '__main__':
    assert DECODER and os.path.exists(DECODER), 'set MESHOPT_DECODER to meshoptimizer/meshopt_decoder.cjs'
    for f in (lucky, opply, spille, boom):
        if len(sys.argv) < 2 or f.__name__ in sys.argv[1:]:
            f()
