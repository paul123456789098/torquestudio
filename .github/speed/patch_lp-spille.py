#!/usr/bin/env python3
"""Speed patches for Spillehallen, lp/site/spille/ (run once on a clean main, from the repo root).

Nothing here changes what is drawn. What was wrong, by size of the waste, and what each patch does:

AT REST
  R1 the whole scene (97 draws, every pixel of the screen) was drawn 60 times a second at any depth of the page, although
     after the camera stops only one thing moves: the pulse of the green button on the machine. Every number the picture
     depends on is now remembered; if none changed, nothing is drawn. If only the button's light changed, only the
     rectangle around the button and its glow is drawn again (scissor; the objects outside it are skipped). The rest of
     the canvas stays as it is, for that the context keeps its buffer (preserveDrawingBuffer).
  R2 where the button is outside the screen and nothing moves, the frame loop stops. It starts again on scroll, on a
     change of layout or size, on a pointer over the canvas, on a tap, when a texture arrives, when the tab comes back.
  R3 the camera approaches its place for ever (a fraction of the rest in every frame). It is put there when less than
     0.00001 is left: 0.02 of a pixel.
EVERY FULL FRAME (scroll, reels, drag)
  F1 parts that look the same (16 chrome, 5 lamp sockets, 3 black lacquer, ...) each had a material of its own, so the
     page's own merging step never joined them. Now one mesh per look: 97 draws -> 59 together with F2. Left apart: what
     moves or changes, the grill (its pattern follows the part's own coordinates) and every part that shares a plane with
     a part of another look: there the last bit of a position decides which of the two is seen.
  F2 the 16 glows are one mesh instead of 16 sprites: same positions, colours and blending.
  F4 only the camera moves on scroll, yet the position of every object was worked out again; now only when the machine is
     turned, a reel spins or a button is pressed.
  F3 the floor and the hall were drawn before the machine that covers them; now after it, so covered pixels are not shaded.
START
  S1 the shaders were started after the model had arrived, and the first frame waited for them on the main thread. Now they
     are built while the model is on its way, the page waits for the driver without blocking and reads the uniform tables
     one program at a time; the same for the environment map.
  S2 textures go to the graphics card one by one before the first frame, later ones (lobby, game screen, small screens)
     when they are ready and not inside a frame; the lobby picture is put together right after the first frame, not before it. The small screens were sent twice, the first time empty.
  S3 the nine pictures of the lobby screen were requested only after the model had arrived and had been parsed.
  S4 the sign on top of the machine was extruded after the model had arrived; now while it is on its way.
LOAD
  L1 the model carried texture coordinates for materials that have no texture; removed, everything else bit for bit.
     861 KB -> 742 KB, with the host's gzip 468 -> 423 KB.
PAGE
  D1 the arrow hint of the first screen keeps swaying while it is off screen; now it is paused there.
  D2 the counting prize built a new number format on every frame; now one is kept.

Every patch is an exact, unique string replacement; the script stops if an anchor is not found exactly once.
"""
import hashlib, json, os, struct

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '..', '..', 'lp', 'site', 'spille')

# the three surfaces that add lines to the shader: moved into the library as they are, used by the model and by the look-ahead
PAINT = r'''["#include <color_fragment>",`#include <color_fragment>
diffuseColor.rgb *= mix(0.2, 1.0, smoothstep(0.1, 1.85, vWY));`]'''
GRILL = r'''["#include <color_fragment>",`#include <color_fragment>
vec2 gg = fract(vObj.xy * 230.0) - 0.5; float hole = 1.0 - smoothstep(0.24, 0.3, length(gg)); float fw = clamp(fwidth(vObj.x * 230.0), 0.0, 1.0); diffuseColor.rgb *= mix(1.0, 0.08, hole * (1.0 - fw) + 0.45 * fw);`]'''
PANEL = r'''["#include <emissivemap_fragment>",`#include <emissivemap_fragment>
    float gy = clamp((vObj.y + 0.1) / 0.2, 0.0, 1.0);
    vec3 base = mix(vec3(0.05, 0.62, 1.0), vec3(0.01, 0.06, 0.62), smoothstep(0.0, 1.0, gy));
    float core = 1.0 - smoothstep(0.0, 0.32, abs(vObj.x) / 0.3) * 0.25;
    totalEmissiveRadiance = base * core * 1.35 * uPow;`]'''

LIB = r'''/* what is drawn and when */
var tqOn=1,tqZ=0,tqD=1,tqN=0,tqS=[],tqA=null,tqV=-1,tqT=[],tqL=null,tqTop=null,
/* a value the picture depends on: if it changed, the next frame is drawn in full */
tqC=v=>{let c=tqS[tqN]!==v;c&&(tqS[tqN]=v,tqD=1);tqN++;return c},
/* the frame loop sleeps while nothing moves; this starts it again */
tqW=()=>{tqOn||(tqOn=tqZ=1,requestAnimationFrame(Ch))},
/* a message, because chained timers are clamped to 4 ms */
tqMc=new MessageChannel,tqMq=[],tqTick=()=>new Promise(r=>{tqMq.push(r);tqMc.port2.postMessage(0)});tqMc.port1.onmessage=()=>tqMq.shift()();
/* a pause only when the page has been held for a while: every pause also lets other work in front of the first frame */
var tqLast=0,tqStep=async()=>{performance.now()-tqLast>8&&(await tqTick(),tqLast=performance.now())};
/* what the first frame can do without waits until it is on screen */
var tqGo,tqFirst=new Promise(r=>{tqGo=r});
/* wait for the driver without holding the page, then read the uniform tables one program at a time, so that no frame waits for a shader */
var tqWarm=async()=>{let P=()=>[...qt.info.programs],n=0;for(;P().some(p=>!p.isReady())&&n++<1500;)await new Promise(r=>setTimeout(r,6));for(let p of P())await tqStep(),p.getUniforms(),p.getAttributes()};
/* the environment map's own three shaders, with a target of the kind it draws to */
var tqEnv=async()=>{Cx._setSize(256);Cx._allocateTargets();let t=new Bn(1,1,{type:wr,format:Kt,colorSpace:Pt,depthBuffer:!1}),b=new Ct({name:"PMREM.Background",side:kt,depthWrite:!1,depthTest:!1}),c=new bt;qt.setRenderTarget(t);for(let o of [new nt(new Pi,b),Ph,new nt(Cx._lodPlanes[0],Cx._blurMaterial)])qt.compile(o,c);qt.setRenderTarget(null);await tqWarm();return()=>{b.dispose();t.dispose()}};
/* every kind of surface the machine will have, on an empty triangle: the driver builds their shaders while the model is on its way. The keys must match exactly, otherwise the shader is simply built again */
var tqGlowM=t=>new $t({uniforms:{map:{value:t}},blending:rr,depthWrite:!1,transparent:!0,toneMapped:!1,
vertexShader:"attribute vec3 tqM; attribute vec4 tqK; varying vec2 vT; flat varying vec4 vK; void main(){ vT = uv; vK = tqK; vec4 mvPosition = vec4( tqM, 1.0 ); mvPosition.xy += position.xy; gl_Position = projectionMatrix * mvPosition; }",
fragmentShader:"uniform sampler2D map; varying vec2 vT; flat varying vec4 vK;\nvoid main(){ vec4 diffuseColor = vK; diffuseColor *= texture2D( map, vT ); vec3 outgoingLight = diffuseColor.rgb;\n#include <opaque_fragment>\n#include <colorspace_fragment>\n}"});
var tqAhead=async()=>{let g=new St,s=new ur,t=new Ts(yo),L=[],a=m=>{m.fog=!1;L.push(m);s.add(new nt(g,m));return m};for(let [k,n] of [["position",3],["normal",3],["uv",2]])g.setAttribute(k,new gt(new Float32Array(3*n),n));
a(new Ke);a(new Ke({side:Ft}));a(new Ke({emissiveMap:t}));a(new Ke({map:t,emissiveMap:t}));a(new Ke({transparent:!0}));fo(a(new Ke),tqPaint);fo(a(new Ke),tqGrill);fo(a(new Ke),tqPanel,{uPow:Nh});a(new Ct({alphaMap:t,transparent:!0}));a(tqGlowM(t));
qt.compile(mn,rn);await tqTick();qt.compile(s,rn,mn);await tqWarm();return L};
/* textures one at a time */
var tqTex=async()=>{let s=new Set([Wx]);mn.traverse(o=>{let m=o.material;if(m)for(let k of ["map","emissiveMap","alphaMap"])m[k]&&s.add(m[k])});for(let t of s)t.version>0&&(await tqStep(),qt.initTexture(t))};
/* the two extruded shapes of the sign on top do not need the model: worked out while it is on its way, one task each */
var tqPill=(b,m)=>{let x=m/2,_=new Rs,I=b/2-x;return _.moveTo(-I,-x),_.lineTo(I,-x),_.absarc(I,0,x,-Math.PI/2,Math.PI/2,!1),_.lineTo(-I,x),_.absarc(-I,0,x,Math.PI/2,Math.PI*1.5,!1),_},tqSign=async()=>{await tqTick();let a=new yr(tqPill(.62-.02,.25-.02),{depth:.15,bevelEnabled:!0,bevelThickness:.012,bevelSize:.01,bevelSegments:8,curveSegments:48}),l=tqPill(.62,.25);l.holes.push(tqPill(.62-.05,.25-.05));await tqTick();return[a,new yr(l,{depth:.012,bevelEnabled:!0,bevelThickness:.006,bevelSize:.005,bevelSegments:8,curveSegments:64})]};
/* parts that look the same get the same key: no light of their own, no texture, not see-through. Left out: the grill (its pattern follows its own coordinates) and every part that shares a plane with a part of another look, because there the last bit of its position decides which one is seen */
var tqApart=["fascia","reelbezel","reelbezel_in","ticket","ticketlip","reelback","side","side001","spk","spk001"],tqSame=o=>{let m=o.material;if(!m.isMeshStandardMaterial||m.isMeshPhysicalMaterial||m.transparent||m.map||m.emissiveMap||m.emissive.r+m.emissive.g+m.emissive.b>0||o.parent!==Lt||tqApart.includes(o.name))return m.uuid+"|"+Object.keys(o.geometry.attributes).sort();return[m.color.r,m.color.g,m.color.b,m.metalness,m.roughness,m.envMapIntensity,m.fog,m.side].join()};
/* the part's vertices in the machine's coordinates; full floats, so that turning a part does not round its compact normals again */
var tqFlat=(g,m)=>{let r=new St;for(let k of ["position","normal"]){let a=g.attributes[k],n=a.itemSize,o=new Float32Array(a.count*n);for(let i=0;i<a.count;i++)for(let c=0;c<n;c++)o[i*n+c]=a.getComponent(i,c);r.setAttribute(k,new gt(o,n))}g.index&&r.setIndex(g.index.clone());return r.applyMatrix4(m)};
'''

GLOW = r'''/* all glows in one draw: the sprite's own arithmetic, the centre in camera space is worked out here */
var tqGlow=(()=>{let n=_f.length,g=new St,P=new Float32Array(n*12),U=new Float32Array(n*8),I=[],q=new gt(new Float32Array(n*12),3),c=new gt(new Float32Array(n*16),4),v=new C;q.usage=c.usage=35048;
_f.forEach((h,i)=>{let s=h.sp.scale.x*.5;[[-1,-1],[1,-1],[1,1],[-1,1]].forEach(([x,y],k)=>{P.set([x*s,y*s,0],i*12+k*3);U.set([x*.5+.5,y*.5+.5],i*8+k*2)});let b=i*4;I.push(b,b+1,b+2,b,b+2,b+3)});
g.setAttribute("position",new gt(P,3));g.setAttribute("uv",new gt(U,2));g.setAttribute("tqM",q);g.setAttribute("tqK",c);g.setIndex(I);
let m=new nt(g,tqGlowM(Wx));
m.frustumCulled=!1;m.renderOrder=3;Bi.add(m);
return()=>{rn.updateMatrixWorld();Bi.updateWorldMatrix(!1,!1);_f.forEach((h,i)=>{v.copy(h.sp.position).applyMatrix4(Bi.matrixWorld).applyMatrix4(rn.matrixWorldInverse);let {color:k,opacity:a}=h.sp.material;for(let j=0;j<4;j++)q.array.set([v.x,v.y,v.z],i*12+j*3),c.array.set([k.r,k.g,k.b,a],i*16+j*4)});q.needsUpdate=c.needsUpdate=!0}})();
/* only what gives light changes its strength */
Mo=Mo.filter(({m:{emissive:e}})=>e.r+e.g+e.b>0);tqL=_o&&_o.material;
/* covered pixels of the floor and the hall are not worth shading: the machine first */
Lh.renderOrder=1;Sh.children.forEach(h=>{h.renderOrder=1});
/* the rectangle, in real pixels, that the pulsing button and its glow can touch; the objects that reach into it (or come within a pixel of it) get the second layer. Measured by the drawing area, which can be a pixel larger than the canvas */
var tqArea=()=>{if(!tqL)return{w:0};let p=qt.getPixelRatio(),W=Math.round(mi*p),H=Math.round(gi*p),a=[1e9,1e9,-1e9,-1e9],near=0,v=new C,V=rn.matrixWorldInverse,put=()=>{v.z>-.31&&(near=1);v.applyMatrix4(rn.projectionMatrix);a=[Math.min(a[0],v.x),Math.min(a[1],v.y),Math.max(a[2],v.x),Math.max(a[3],v.y)]},g=_o.geometry;g.boundingBox||g.computeBoundingBox();
let b=[g.boundingBox.min,g.boundingBox.max];for(let k=0;k<8;k++)v.set(b[k&1].x,b[k>>1&1].y,b[k>>2].z).applyMatrix4(_o.matrixWorld).applyMatrix4(V),put();
for(let h of _f)if(h.m===tqL)for(let k=0;k<4;k++)v.copy(h.sp.position).applyMatrix4(Bi.matrixWorld).applyMatrix4(V),v.x+=((k&1)-.5)*h.sp.scale.x,v.y+=((k>>1)-.5)*h.sp.scale.x,put();
near&&(a=[-1,-1,1,1]);let x=Math.max(0,Math.floor((a[0]*.5+.5)*W)-2),y=Math.max(0,Math.floor((a[1]*.5+.5)*H)-2),X=Math.min(W,Math.ceil((a[2]*.5+.5)*W)+2),Y=Math.min(H,Math.ceil((a[3]*.5+.5)*H)+2);if(X<=x||Y<=y)return{w:0};
let l=x-1,m=X+1,n=y-1,o=Y+1,F=new hr().setFromProjectionMatrix(new Le().set(W/(m-l),0,0,(W-m-l)/(m-l),0,H/(o-n),0,(H-o-n)/(o-n),0,0,1,0,0,0,0,1).multiply(rn.projectionMatrix).multiply(V));
let R=h=>{let g=h.geometry;if(!F.intersectsObject(h))return!1;if(h.isInstancedMesh)return!0;g.boundingBox||g.computeBoundingBox();return F.intersectsBox(g.boundingBox.clone().applyMatrix4(h.matrixWorld))};mn.traverse(h=>{(h.isMesh||h.isLight)&&(h.layers.mask=h.isLight||!h.frustumCulled||R(h)?3:1)});return{x,y,w:X-x,h:Y-y}};
var tqPart=({x,y,w,h})=>{let p=qt.getPixelRatio();qt.setScissor(x/p,y/p,w/p,h/p);qt.setScissorTest(!0);rn.layers.mask=2;qt.render(mn,rn);rn.layers.mask=1;qt.setScissorTest(!1)};
'''


class Page:
    def __init__(self):
        self.path = os.path.join(SITE, 'index.html')
        self.s = open(self.path, encoding='utf-8').read()

    def rep(self, old, new, tag):
        n = self.s.count(old)
        assert n == 1, f'{tag}: anchor found {n} times: {old[:90]}'
        self.s = self.s.replace(old, new)


def repack(url):
    """drop the texture coordinates of materials that have no texture. Every other byte of the packed geometry is copied as
    it is: a new packing could turn a triangle's corners round, and that decides which of two parts in one plane is seen"""
    src = os.path.join(SITE, url)
    b = open(src, 'rb').read()
    n = struct.unpack('<I', b[12:16])[0]
    j, bin_ = json.loads(b[20:20 + n]), b[20 + n + 8:]
    for m in j['meshes']:
        for p in m['primitives']:
            if j['materials'][p['material']]['name'] not in ('screen', 'led', 'reel0', 'reel1', 'reel2'):
                p['attributes'].pop('TEXCOORD_0', None)
    used = sorted({a for m in j['meshes'] for p in m['primitives'] for a in [p['indices'], *p['attributes'].values()]})
    acc = {a: k for k, a in enumerate(used)}
    for m in j['meshes']:
        for p in m['primitives']:
            p['indices'] = acc[p['indices']]
            p['attributes'] = {k: acc[a] for k, a in p['attributes'].items()}
    j['accessors'] = [j['accessors'][a] for a in used]
    keep = sorted({a['bufferView'] for a in j['accessors']} | {i['bufferView'] for i in j['images']})
    view = {v: k for k, v in enumerate(keep)}
    for x in j['accessors'] + j['images']:
        x['bufferView'] = view[x['bufferView']]
    out, plain, views = bytearray(), 0, [j['bufferViews'][v] for v in keep]
    for v in views:
        e = v.get('extensions', {}).get('EXT_meshopt_compression')
        c = e or v
        o = c.get('byteOffset', 0)
        out += bytes(-len(out) % 4)
        c['byteOffset'] = len(out)
        out += bin_[o:o + c['byteLength']]
        if e:
            v['byteOffset'], plain = plain, plain + v['byteLength'] + -v['byteLength'] % 4
    j['bufferViews'] = views
    j['buffers'][0]['byteLength'], j['buffers'][1]['byteLength'] = len(out), plain
    out += bytes(-len(out) % 4)
    js = json.dumps(j, separators=(',', ':'), ensure_ascii=False).encode()
    js += b' ' * (-len(js) % 4)
    data = struct.pack('<4sIII4s', b'glTF', 2, 12 + 8 + len(js) + 8 + len(out), len(js), b'JSON') + js + struct.pack('<I4s', len(out), b'BIN\0') + out
    print('model', len(b), '->', len(data))
    new = 'x/' + hashlib.sha1(data).hexdigest()[:12] + '.glb'
    open(os.path.join(SITE, new), 'wb').write(data)
    os.remove(src)
    return new


def main():
    p = Page(); r = p.rep

    # ---- load
    glb = repack('x/08e5ed735e5a.glb')
    lobby = ['7379cf64adef', '0f3e562415a7', 'ea97c900a232', 'd0266c783569', '0a450fa25844', 'a579ab8e7edc', '6ad1185fda23', 'da9d0aeb8dad', '127c20cc5bde']
    r('<link rel="preload" as="fetch" crossorigin href="x/08e5ed735e5a.glb">',
      f'<link rel="preload" as="fetch" crossorigin href="{glb}">' + ''.join(f'<link rel="preload" as="image" fetchpriority="low" href="x/{k}.webp">' for k in lobby), 'L1 S3 preload')
    r('"glb": "x/08e5ed735e5a.glb"', f'"glb": "{glb}"', 'L1 model')

    # ---- library
    r('fo(n,' + PAINT + ')', 'fo(n,tqPaint)', 'S1 paint')
    r('fo(n,' + GRILL + ')', 'fo(n,tqGrill)', 'S1 grill')
    r('fo(u,' + PANEL + ',{uPow:Nh})', 'fo(u,tqPanel,{uPow:Nh})', 'S1 sign')
    r('var Xn=window.__A;window.__dbg={};', 'var Xn=window.__A;window.__dbg={};' + LIB + 'var tqPaint=' + PAINT + ',tqGrill=' + GRILL + ',tqPanel=' + PANEL + ';', 'library')

    # ---- start
    r('antialias:!0,powerPreference:"high-performance"});qt.toneMapping=Rl;', 'antialias:!0,powerPreference:"high-performance",preserveDrawingBuffer:!0});qt.debug.checkShaderErrors=!1;qt.toneMapping=Rl;', 'R1 keep the buffer')
    r('var Cx=new Ss(qt);mn.environment=Cx.fromScene(Ph,.025).texture;', 'var Cx=new Ss(qt),tqEd=await tqEnv();mn.environment=Cx.fromScene(Ph,.025).texture;tqEd();', 'S1 environment shaders')
    r('t.onload=()=>e(t),t.src=i})', 't.onload=()=>{let n=()=>e(t);t.decode?t.decode().then(n,n):n()},t.src=i})', 'S2 decode before use')
    r('var Ih=new Ts(yo);Ih.colorSpace=ht;', 'var Ih=new Ts(yo);Ih.colorSpace=ht;Ih.version=0;tqT.push(Ih);', 'S2 no empty upload')
    r('Ih.needsUpdate=!0})();', 'Ih.needsUpdate=!0,qt.initTexture(Ih),tqW()})();', 'S2 small screens')
    r('e=await Promise.all(i.map(h=>uf(Xn.screens[h]))),t=ff(),', 'e=await Promise.all(i.map(h=>uf(Xn.screens[h])));await tqFirst;let t=ff(),', 'S2 lobby after the first frame')
    r('Fx().then(i=>{Dh=i,vo||(Et.emissiveMap=i,Et.needsUpdate=!0)})', 'Fx().then(i=>{qt.initTexture(i),tqW(),Dh=i,vo||(Et.emissiveMap=i,Et.needsUpdate=!0)})', 'S2 lobby')
    r('.then(t=>{e===i&&(Fs=t)})', '.then(t=>{e===i&&(t&&qt.initTexture(t),Fs=t)})', 'S2 game screen')
    r('let i=Nx.load(Xn.shadow),e=new nt(', 'let i=Nx.load(Xn.shadow,h=>{qt.initTexture(h);tqW()});tqT.push(i);let e=new nt(', 'R2 shadow texture arrives')
    r('requestAnimationFrame(Ch);document.documentElement.classList.add("ready")', 'tqPre.then(L=>tqWarm().then(()=>L.forEach(m=>m.dispose()))).then(tqTex).then(()=>requestAnimationFrame(Ch));document.documentElement.classList.add("ready")', 'S1 first frame')

    r('Vx=await new Promise((i,e)=>{fetch(Xn.glb)', 'tqPre=tqAhead(),tqSg=tqSign(),Vx=await new Promise((i,e)=>{fetch(Xn.glb)', 'S4 sign while the model travels')
    r('let c=new nt(new yr(t(r-.02,a-.02),{depth:.15,bevelEnabled:!0,bevelThickness:.012,bevelSize:.01,bevelSegments:8,curveSegments:48}),e);', 'let tqP=await tqSg,c=new nt(tqP[0],e);', 'S4 sign body')
    r('let l=t(r,a);l.holes.push(t(r-.05,a-.05));let h=new nt(new yr(l,{depth:.012,bevelEnabled:!0,bevelThickness:.006,bevelSize:.005,bevelSegments:8,curveSegments:64}),new Ke(', 'let h=new nt(tqP[1],new Ke(', 'S4 sign rim')
    r('Pr.textContent=o.toLocaleString("da-DK").replace(', 'Pr.textContent=tqNum.format(o).replace(', 'D2 one number format')
    r('if(Pr){let i=Pr.textContent,', 'if(Pr){let tqNum=new Intl.NumberFormat("da-DK"),i=Pr.textContent,', 'D2 one number format')

    # ---- fewer draws
    r('o.position.set(0,n,s),Lt.add(o);', 'o.position.set(0,n,s),Lt.add(o),tqTop=o;', 'F1 the sign on top')
    r('||n.parent!==Lt)return;let s=n.geometry,r=n.material.uuid+"|"+Object.keys(s.attributes).sort().join(",")+"|"+!!s.index;', '||n.parent!==Lt&&n.parent!==tqTop)return;let s=n.geometry,r=tqSame(n)+"|"+!!s.index;', 'F1 same look')
    r('let s=n.map(o=>o.geometry.clone().applyMatrix4(new Le().multiplyMatrices(i,o.matrixWorld))),r=Vl(s);', 'let q=n[0].material===n[1].material,s=n.map(o=>{let g=new Le().multiplyMatrices(i,o.matrixWorld);return q?o.geometry.clone().applyMatrix4(g):tqFlat(o.geometry,g)}),r=Vl(s);', 'F1 merge')
    r('n.renderOrder=3,Bi.add(n),_f.push({sp:n,', 'n.renderOrder=3,_f.push({sp:n,', 'F2 no sprites')
    r('var Xx={hero:{t:[0,1.3,.05]', GLOW + 'var Xx={hero:{t:[0,1.3,.05]', 'F2 F3 R1 one glow, rectangle')

    # ---- the frame
    r('t=Math.min(Kx.getDelta(),.05),n=performance.now()/1e3;', 't=Kx.getDelta(),n=performance.now()/1e3;t=tqZ?1/60:Math.min(t,.05);tqZ=0;', 'R2 first step after sleep')
    r('for(let h in s)lt[h]=sn(lt[h],s[h],r);yn||(po+=Nr,Nr*=.93,Math.abs(Nr)<4e-4&&(po*=1-t*.35)),', 'let tqQ=!yn;for(let h in s)lt[h]=sn(lt[h],s[h],r),Math.abs(lt[h]-s[h])<1e-5?lt[h]=s[h]:tqQ=!1;yn||(po+=Nr,Nr*=.93,Math.abs(Nr)<4e-4&&(po*=1-t*.35),Math.abs(Nr)<1e-6&&(Nr=0,Math.abs(po)<3e-5&&(po=0))),', 'R3 arrive')
    r('for(let h=mo.length-1;h>=0;h--){', 'let tqM=mo.length>0;tqM&&(tqD=1);for(let h=mo.length-1;h>=0;h--){', 'R1 pressed buttons')
    r('let l=performance.now();qt.render(mn,rn),Rh+=performance.now()-l,Th+=performance.now()-e,bo++,requestAnimationFrame(Ch)}',
      'tqN=0;for(let h in lt)tqC(lt[h]);tqM=tqC(po)||tqM;tqC(Nh.value);for(let h of Mo)h.m!==tqL&&tqC(h.m.emissiveIntensity);for(let h of ki)tqM=tqC(h.o.rotation.x)||tqM;mn.matrixWorldAutoUpdate=tqM;Et&&(tqC(Et.emissiveIntensity),tqC(Et.emissiveMap));for(let h of tqT)tqC(h.version);'
      'let l=performance.now(),u=tqL?tqL.emissiveIntensity:0,d=tqD;if(d)tqGlow(),qt.render(mn,rn),tqD=0,tqA=null,tqV=u,tqGo&&(setTimeout(tqGo,0),tqGo=0);else{tqA=tqA||tqArea();u!==tqV&&(tqA.w&&(tqGlow(),tqPart(tqA)),tqV=u)}'
      'Rh+=performance.now()-l,Th+=performance.now()-e,bo++;'
      'd||!tqQ||Nr||po||mo.length||fi>0||Dr.busy||!(af||Ir)||o<2.1||tqA.w||ki.some(h=>h.t0!==void 0)?requestAnimationFrame(Ch):tqOn=0}', 'R1 R2 draw what changed')

    # ---- what wakes the loop
    r('Ur={clientX:i.clientX,clientY:i.clientY}});', 'Ur={clientX:i.clientX,clientY:i.clientY},tqW()});', 'R2 hover')
    r('yn={x:i.clientX,y:i.clientY,sx:i.clientX,t:performance.now(),moved:0},Nr=0});', 'yn={x:i.clientX,y:i.clientY,sx:i.clientX,t:performance.now(),moved:0},Nr=0,tqW()});', 'R2 press')
    r('function yf(i){let e=i.userData.kind;', 'function yf(i){tqW();let e=i.userData.kind;', 'R2 tap')
    r('function Or(){if(Dr.busy)return;', 'function Or(){if(Dr.busy)return;tqW();', 'R2 spin')
    r('function Mf(i){if(!Et)return;', 'function Mf(i){if(!Et)return;tqW();', 'R2 another game')
    r('qt.setSize(mi,gi,!1),rn.aspect=mi/gi,', 'qt.setSize(mi,gi,!1),tqD=1,rn.aspect=mi/gi,', 'R1 new size')
    r('Math.min(t.height,innerHeight)*.5)})}function xf(){', 'Math.min(t.height,innerHeight)*.5)}),tqW()}function xf(){', 'R2 layout')
    r('addEventListener("resize",()=>Oh(!1));', 'addEventListener("resize",()=>Oh(!1));addEventListener("scroll",tqW,{passive:!0});{let i=()=>{document.hidden||(tqD=1,tqW())};document.addEventListener("visibilitychange",i);addEventListener("pageshow",i);Mn.addEventListener("webglcontextrestored",i)}'
      '{let i=Br(".turn");i&&new IntersectionObserver(e=>{i.style.animationPlayState=e[e.length-1].isIntersecting?"":"paused"}).observe(i)}', 'R2 D1 scroll, tab, hint')

    open(p.path, 'w', encoding='utf-8').write(p.s)


if __name__ == '__main__':
    main()
